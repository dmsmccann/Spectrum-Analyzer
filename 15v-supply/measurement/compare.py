#!/usr/bin/env python3
"""Compare the built 15 V supply with its KiCad schematic. See README.md.

Runs the schematic's own netlist in ngspice, reads the scope captures in data/
and writes comparison.svg, comparison.csv and simulation.csv to results/.
Needs only kicad-cli, ngspice and numpy. Missing captures are skipped.
"""
import argparse, csv, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
BOARD = HERE.parent
BINS = 360                      # points per mains cycle after averaging
NODES = {"tran": "/TRAN_OUT1", "pos": "/7815_IN", "neg": "/7915_IN",
         "p15": "/+15_REGULATED", "n15": "/-15_REGULATED", "tran2": "/TRAN_OUT2"}


def simulate(load, ratio, mains, unloaded=None, rectifier_only=False):
    """Return {signal: samples}, plus 't', for 6 settled mains cycles.

    rectifier_only: replace the input capacitors and regulators with 2.2k resistors.
    unloaded: "R903" or "R904" to leave the +15 V or -15 V output without a load.
    """
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        net = tmp / "board.cir"
        subprocess.run(["kicad-cli", "sch", "export", "netlist", "--format", "spice",
                        "-o", str(net), str(BOARD / "15v-supply.kicad_sch")],
                       check=True, capture_output=True)
        text = net.read_text()

        def sub(pattern, repl, s, count):
            s, n = re.subn(pattern, repl, s, flags=re.M)
            if n != count:
                sys.exit(f"Netlist has changed: {pattern!r} matched {n} times, expected {count}")
            return s

        if load is not None:
            text = sub(r"^(R90[34] \S+ \S+) \S+$", rf"\g<1> {load:g}", text, 2)
        if rectifier_only:
            text = sub(r"^(C91[01]|XU90[12]) .*\n", "", text, 4)
            text = sub(r"^\.end\s*$", "RX1 /7815_IN GND 2.2k\nRX2 /7915_IN GND 2.2k\n.end\n", text, 1)
        if unloaded:
            text = sub(rf"^({unloaded} \S+ \S+) \S+$", r"\g<1> 1e9", text, 1)
        if mains is not None:
            text = sub(r"SIN\( 0 \S+ 60 \)", f"SIN( 0 {mains * 2 ** .5:.3f} 60 )", text, 1)
        if ratio is not None:
            lib = (BOARD / "15v-supply-spice/xformer.lib").read_text()
            lp = float(re.search(r"^L1 +\S+ +\S+ +(\S+)", lib, re.M)[1])
            lib = sub(r"^(L[23] +\S+ +\S+) +\S+$", rf"\g<1> {lp / ratio ** 2:.6g}", lib, 2)
            (tmp / "xformer.lib").write_text(lib)
            text = sub(r'^\.include ".*xformer\.lib"$', '.include "xformer.lib"', text, 1)
        text = sub(r"^\.tran .*\n", "", text, 1)
        text = sub(r"^\.end\s*$", "", text, 1)
        text += (".control\nset wr_singlescale\ntran 20u 0.6 0.5 "
                 + ("4u" if rectifier_only else "20u")   # coarser steps can ring with no capacitors
                 + "\nwrdata out.txt "
                 + " ".join(f"v({n})" for n in NODES.values()) + "\nquit\n.endc\n.end\n")
        net.write_text(text)
        (tmp / ".spiceinit").write_text("set ngbehavior=ltps\n")
        run = subprocess.run(["ngspice", "-b", net.name], cwd=tmp, capture_output=True, text=True)
        out = tmp / "out.txt"
        if not out.exists():
            sys.exit("ngspice failed:\n" + run.stdout[-2000:] + run.stderr[-2000:])
        raw = np.loadtxt(out)
    t = np.arange(0.5, 0.6, 2e-5)
    d = {k: np.interp(t, raw[:, 0], raw[:, i + 1]) for i, k in enumerate(NODES)}
    d["t"] = t
    return d


def load_csv(path):
    """Read time and two channels from a Siglent or Scopy CSV export."""
    rows, header = [], ""
    with open(path, encoding="utf-8-sig", errors="replace", newline="") as f:
        for line in f:
            cells = [c.strip() for c in re.split(r"[,;\t]", line.strip())]
            while cells and cells[-1] == "":
                cells.pop()
            try:
                rows.append([float(c) for c in cells])
            except ValueError:
                if not rows:
                    header += line
    if not rows:
        sys.exit(f"{path.name}: no numeric rows found")
    width = max(set(map(len, rows)), key=[len(r) for r in rows].count)
    a = np.array([r for r in rows if len(r) == width])
    if re.search(r"\bsample\b", header, re.I) and width >= 4:
        a = a[:, 1:]                       # Scopy starts with a sample number
    if a.shape[1] < 3:
        sys.exit(f"{path.name}: need time and two channels, found {a.shape[1]} columns")
    t, c1, c2 = a[:, 0], a[:, 1], a[:, 2]
    if np.any(np.diff(t) <= 0):
        sys.exit(f"{path.name}: the time column does not increase. Is it the first column?")
    if len(t) > 200000:                    # thin very long records
        k = len(t) // 100000
        t, c1, c2 = t[::k], c1[::k], c2[::k]
    return t, c1, c2


def fold(t, ref, *signals):
    """Average onto one mains cycle; phase 0 is the rising zero of ref's 60 Hz part."""
    t = t - t[0]
    span = t[-1]
    if span < 2 / 65:
        sys.exit(f"Capture is only {span * 1e3:.1f} ms. Record at least 2 mains cycles (33 ms).")

    def fit(f):
        m = np.column_stack([np.sin(2 * np.pi * f * t), np.cos(2 * np.pi * f * t), np.ones_like(t)])
        c, *_ = np.linalg.lstsq(m, ref, rcond=None)
        return np.sum((ref - m @ c) ** 2), c

    lo, hi = 45.0, 65.0
    for _ in range(4):
        fs = np.linspace(lo, hi, 41)
        f = fs[np.argmin([fit(x)[0] for x in fs])]
        step = fs[1] - fs[0]
        lo, hi = f - step, f + step
    c = fit(f)[1]
    phase = (f * t + np.arctan2(c[1], c[0]) / (2 * np.pi)) % 1
    idx = np.minimum((phase * BINS).astype(int), BINS - 1)
    n = np.bincount(idx, minlength=BINS)
    ok = n > 0
    x = (np.arange(BINS) + .5) / BINS
    return f, [np.interp(x, x[ok], np.bincount(idx, s, BINS)[ok] / n[ok], period=1)
               for s in (ref, *signals)]


def pp(y):
    return float(np.max(y) - np.min(y))


# ---------------------------------------------------------------- drawing
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e1e0d9"
COLOR = {"tran": "#257de0", "pos": "#f47230", "neg": "#00b894", "p15": "#f2a600", "n15": "#ee7fac", "tran2": "#008a17"}


def svg(sim, meas, path, subtitle, rectifier=None):
    W, L, R = 1000, 80, 190
    x2 = np.arange(2 * BINS) / BINS * 1000 / 60
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 1060" '
           'font-family="system-ui,sans-serif" font-size="14">',
           f'<rect width="{W}" height="1060" fill="#fcfcfb"/>',
           f'<text x="{L}" y="34" font-size="21" font-weight="600" fill="{INK}">'
           '15 V supply: built board and KiCad simulation</text>',
           f'<text x="{L}" y="57" fill="{MUTED}">{subtitle}</text>',
           f'<path d="M{L} 80h36" stroke="{MUTED}" stroke-width="7" opacity=".35"/>'
           f'<text x="{L+44}" y="85" fill="{INK}">measured</text>'
           f'<path d="M{L+130} 80h36" stroke="{MUTED}" stroke-width="2"/>'
           f'<text x="{L+174}" y="85" fill="{INK}">simulated</text>']

    def panel(top, h, title, unit, lim, step, series):
        X = lambda v: L + v / x2[-1] * (W - L - R)
        Y = lambda v: top + h - (v - lim[0]) / (lim[1] - lim[0]) * h
        out.append(f'<text x="{L}" y="{top-12}" font-weight="600" fill="{INK}">{title}</text>')
        for v in np.arange(np.ceil(lim[0] / step) * step, lim[1] + step / 1e3, step):
            out.append(f'<path d="M{L} {Y(v):.1f}H{W-R}" stroke="{GRID}"/>'
                       f'<text x="{L-8}" y="{Y(v)+5:.1f}" text-anchor="end" fill="{MUTED}">{v:g}</text>')
        out.append(f'<text x="{L-54}" y="{top+h/2:.0f}" fill="{MUTED}" text-anchor="middle" '
                   f'transform="rotate(-90 {L-54} {top+h/2:.0f})">{unit}</text>')
        for v in range(0, 34, 5):
            out.append(f'<text x="{X(v):.1f}" y="{top+h+20}" text-anchor="middle" fill="{MUTED}">{v}</text>')
        for key, label, s, m, *shift in series:
            for y, style in ((m, 'stroke-width="7" opacity=".35"'), (s, 'stroke-width="2"')):
                if y is not None:
                    pts = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in zip(x2, np.tile(y, 2)))
                    out.append(f'<polyline points="{pts}" fill="none" stroke="{COLOR[key]}" '
                               f'stroke-linejoin="round" {style}/>')
            if label:
                y = Y(s[-1]) + (shift[0] if shift else 0)
                out.append(f'<path d="M{W-R+8} {y:.1f}h14" stroke="{COLOR[key]}" stroke-width="4"/>'
                           f'<text x="{W-R+28}" y="{y+5:.1f}" fill="{INK}">{label}</text>')

    names = {"tran": "Transformer (J901 top)", "pos": "7815 input", "neg": "7915 input",
             "p15": "+15 V output", "n15": "-15 V output",
             "tran2": "Transformer (J901 bottom)"}
    if rectifier is not None:
        stages = [("1. Transformer: two AC signals, out of phase", sim, ("tran", "tran2")),
                  ("2. Rectifier alone: ugly DC (simulated only; the board always has its capacitors)", rectifier, ("pos", "neg")),
                  ("3. With C910 and C911: smooth DC, not yet regulated", sim, ("pos", "neg")),
                  ("4. After the 7815 and 7915: regulated DC", sim, ("p15", "n15"))]
        for i, (title, src, ks) in enumerate(stages):
            panel(130 + i * 226, 165, title, "volts", (-26, 26), 10,
                  [(k, names[k].replace("Transformer (", "").rstrip(")"), src[k],
                    None if i == 1 else meas.get(k), (-10, 10)[j] if i < 2 else 0)
                   for j, k in enumerate(ks)])
        out.append(f'<text x="{(L+W-R)/2}" y="1030" text-anchor="middle" fill="{MUTED}">milliseconds</text></svg>')
        path.write_text("\n".join(out))
        return
    panel(130, 430, "How it works: AC in, raw DC, regulated DC", "volts", (-26, 26), 5,
          [(k, names[k], sim[k], meas.get(k)) for k in names if k != "tran2"])
    rip = [(k, sim[k] - sim[k].mean(), meas.get(k + "_ac")) for k in ("pos", "neg")]
    top = max(np.max(np.abs(y)) for _, s, m in rip for y in (s, m) if y is not None) * 1100
    step = next(s for s in (20, 50, 100, 200, 500, 1000, 5000) if top / s <= 4)
    for i, (k, s, m) in enumerate(rip):
        panel(620 + i * 210, 150, f"Ripple at the {names[k]}", "millivolts", (-top, top), step,
              [(k, names[k], s * 1e3, None if m is None else m * 1e3)])
    out.append(f'<text x="{(L+W-R)/2}" y="1030" text-anchor="middle" fill="{MUTED}">'
               'milliseconds, from the rising zero crossing of the transformer voltage</text></svg>')
    path.write_text("\n".join(out))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--load", type=float, help="load on each output, ohms (default: schematic, 50)")
    ap.add_argument("--one-load", action="store_true",
                    help="one load, moved: on +15 V for the pos captures, on -15 V for the neg captures")
    ap.add_argument("--simple", action="store_true",
                    help="show how it works, with no load; needs only transformer.csv, raw.csv and outputs.csv")
    ap.add_argument("--ratio", type=float, help="transformer primary to half-secondary ratio (default: model, 8)")
    ap.add_argument("--mains", type=float, help="mains voltage, V rms (default: schematic, 120.2)")
    ap.add_argument("--data", type=Path, default=HERE / "data")
    ap.add_argument("--out", type=Path, default=HERE / "results")
    a = ap.parse_args()
    if a.simple and (a.one_load or a.load):
        ap.error("--simple has no load; leave out --load and --one-load")
    if a.simple:
        a.load = 1e9

    keys = list(NODES)

    def cycle(unloaded=None, rectifier_only=False):
        raw = simulate(a.load, a.ratio, a.mains, unloaded, rectifier_only)
        _, folded = fold(raw["t"], raw["tran"], *(raw[k] for k in keys[1:]))
        return dict(zip(keys, folded))

    rectifier = None
    if a.simple:
        with ThreadPoolExecutor(2) as pool:
            sim, rectifier = pool.map(cycle, (None, None), (False, True))
    elif a.one_load:
        with ThreadPoolExecutor(2) as pool:
            sim, other = pool.map(cycle, ("R904", "R903"))
        sim["neg"], sim["n15"] = other["neg"], other["n15"]
    else:
        sim = cycle()

    meas, used = {}, []
    files = (("transformer", "tran2"), ("raw", None), ("outputs", None)) if a.simple else (("pos_dc", "pos"), ("neg_dc", "neg"), ("pos_ripple", "pos_ac"),
                      ("neg_ripple", "neg_ac"), ("outputs", None),
                      ("outputs_neg", None))
    for name, key in files:
        if name == "outputs_neg" and not a.one_load:
            continue
        f = a.data / f"{name}.csv"
        if not f.exists():
            print(f"skipped: {f} not found")
            continue
        used.append(name)
        t, c1, c2 = load_csv(f)
        if name == "raw":                  # flat DC with no load
            meas["pos"], meas["neg"] = np.full(BINS, c1.mean()), np.full(BINS, c2.mean())
            continue
        if name.startswith("outputs"):     # almost pure DC, so phase does not matter
            if name == "outputs":
                meas["p15"] = np.full(BINS, c1.mean())
            if name == "outputs_neg" or not a.one_load:
                meas["n15"] = np.full(BINS, c2.mean())
            continue
        freq, (ref, y) = fold(t, c1, c2)
        print(f"{name}: mains {freq:.2f} Hz")
        meas[key] = y - y.mean() if key.endswith("_ac") else y
        meas.setdefault("tran", ref)

    rows = [("Transformer positive peak, V", "tran", np.max), ("Transformer negative peak, V", "tran", np.min),
            ("7815 input mean, V", "pos", np.mean), ("7915 input mean, V", "neg", np.mean),
            ("7815 input ripple, V p-p", "pos_ac", pp), ("7915 input ripple, V p-p", "neg_ac", pp),
            ("+15 V output mean, V", "p15", np.mean), ("-15 V output mean, V", "n15", np.mean)]
    if a.simple:
        rows = [r for r in rows if not r[1].endswith("_ac")]
    a.out.mkdir(parents=True, exist_ok=True)
    print(f"\n{'':32}{'simulated':>10}{'measured':>10}{'diff %':>9}")
    with open(a.out / "comparison.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["quantity", "simulated", "measured", "difference_percent"])
        for label, key, fn in rows:
            s = float(fn(sim[key.removesuffix("_ac")]))
            m = float(fn(meas[key])) if key in meas else None
            d = None if m is None else (m / s - 1) * 100
            print(f"{label:32}{s:10.3f}" + ("" if m is None else f"{m:10.3f}{d:+9.1f}"))
            w.writerow([label, f"{s:.4f}", "" if m is None else f"{m:.4f}", "" if d is None else f"{d:.2f}"])
    np.savetxt(a.out / "simulation.csv",
               np.column_stack([np.arange(BINS) / BINS / 60, *(sim[k] for k in keys)]),
               delimiter=",", header="seconds," + ",".join(NODES.values()), comments="", fmt="%.6g")
    load = "No load" if a.simple else (
        f"Load {a.load or 50:g} Ω {'on one output at a time' if a.one_load else 'per output'}")
    sub = (f"{load}, transformer ratio {a.ratio or 8:g}:1, "
           f"mains {a.mains or 170 / 2 ** .5:.1f} V rms. "
           + ("Averaged over the captured cycles." if used else "No captures yet: simulation only."))
    plot = a.out / ("how-it-works.svg" if a.simple else "comparison.svg")
    svg(sim, meas, plot, sub, rectifier)
    print(f"\nWrote {plot}")


if __name__ == "__main__":
    main()
