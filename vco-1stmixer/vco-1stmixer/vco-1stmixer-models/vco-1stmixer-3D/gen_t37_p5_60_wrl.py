"""Generate a wound T37-6 toroid (VRML) for L_Toroid_Vertical_..._P5.60mm.

Core 9.53 OD x 5.21 ID x 3.25 mm, standing on edge. Leads drop through the
pads at (0, 0) and (0, -5.6) mm in 3D coordinates. Plain Python, no FreeCAD.
Usage: python gen_t37_p5_60_wrl.py output.wrl [turns]
"""
import math, sys
OUT = sys.argv[1]; TURNS = int(sys.argv[2]) if len(sys.argv) > 2 else 10
RO, RI, H, W, PITCH = 4.765, 2.605, 3.25, 0.27, 5.6    # mm; W = #30 wire diameter
YC, ZC = -PITCH / 2, RO + W + 0.1                      # core centre
def sub(a, b): return [x - y for x, y in zip(a, b)]
def cross(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def unit(a): n = math.sqrt(dot(a, a)); return [x / n for x in a]
def shape(pts, faces, rgb, shine):
    p = ",\n".join("%.5f %.5f %.5f" % tuple(c / 2.54 for c in q) for q in pts)  # KiCad: 0.1 in units
    f = ",\n".join(",".join(map(str, q)) + ",-1" for q in faces)
    return ("Shape { appearance Appearance { material Material { diffuseColor %s specularColor 0.3 0.3 0.3 "
            "shininess %s } }\n geometry IndexedFaceSet { creaseAngle 0.8 solid FALSE\n coord Coordinate { point [\n%s\n] }\n"
            " coordIndex [\n%s\n] } }\n" % (rgb, shine, p, f))
def core():
    c, h = 0.35, H / 2                                  # chamfered edges
    prof = [(RO, -h+c), (RO, h-c), (RO-c, h), (RI+c, h), (RI, h-c), (RI, -h+c), (RI+c, -h), (RO-c, -h)]
    n, m = 72, len(prof)
    pts = [[r*math.cos(2*math.pi*i/n), YC+y, ZC+r*math.sin(2*math.pi*i/n)] for i in range(n) for r, y in prof]
    return pts, [[i*m+j, i*m+(j+1)%m, (i+1)%n*m+(j+1)%m, (i+1)%n*m+j] for i in range(n) for j in range(m)]
def path():
    rc, a, b = (RO+RI)/2, (RO-RI)/2 + W/2, H/2 + W/2
    a0, a1, n = math.radians(-65), math.radians(245), 32
    steps = int((TURNS - 0.5) * n); mid = []
    for i in range(steps + 1):
        t, ang = 2*math.pi*i/n, a0 + (a1 - a0)*i/steps
        k = max(abs(math.sin(t)), abs(math.cos(t)))     # square path round the core section
        r, y = rc - a*math.sin(t)/k, b*math.cos(t)/k    # front face, bore, back face, outside
        mid.append([r*math.cos(ang), YC + y, ZC + r*math.sin(ang)])
    return [[0, 0, -3], [0, 0, 0.5], [0.3, -0.2, 0.9]] + mid + [[-0.3, -PITCH+0.2, 0.9], [0, -PITCH, 0.5], [0, -PITCH, -3]]
def tube(line, m=8):
    pts, u = [], [1, 0, 0]
    for i, p in enumerate(line):
        t = unit(sub(line[min(i+1, len(line)-1)], line[max(i-1, 0)]))
        u = unit([x - dot(u, t)*y for x, y in zip(u, t)]); v = cross(t, u)
        pts += [[p[k] + W/2*(math.cos(2*math.pi*j/m)*u[k] + math.sin(2*math.pi*j/m)*v[k]) for k in range(3)] for j in range(m)]
    f = [[i*m+j, i*m+(j+1)%m, (i+1)*m+(j+1)%m, (i+1)*m+j] for i in range(len(line)-1) for j in range(m)]
    return pts, f + [list(range(m)), [(len(line)-1)*m+j for j in range(m)]]
with open(OUT, "w", newline="\n") as f:
    f.write("#VRML V2.0 utf8\n" + shape(*core(), "0.85 0.75 0.10", 0.2) + shape(*tube(path()), "0.60 0.22 0.08", 0.6))
