# 110.7 MHz band-pass filter: checking and aligning the ugly-built filter

This filter passes the first IF and rejects the second mixer's image. It was built ugly-style in a shielded box, so **it has no PCB**. `110mhz.kicad_pcb` is empty on purpose.

The schematic matches [Kanga's drawing](https://kangaus.com/documentation/New%20SA/110_MHz_BPF_Sch.pdf) and Wes Hayward's shielded three-section design, in `literature/VHF-LC-Bandpass-Filter.pdf`.

> **Tune it to 110.7 MHz, not 110 MHz.** The second LO is 100 MHz and the resolution filters are 10.7 MHz, so the first IF is 110.7 MHz. A filter centered on 110 MHz loses about 1.5 dB more there.

## What good looks like

| | Calculated | Hayward's results |
|---|---|---|
| Loss at 110.7 MHz | 4.9 dB | About 5 dB |
| 3 dB bandwidth | 1.8 MHz | About 2 MHz |
| Rejection at the image, 89.3 MHz | 75 dB below the peak | 90 dB (his 1998 filter, at 90 MHz) |

The QST article asks for at least 80 dB of image rejection.

## 1. Look inside

- **Shields:** there is a wall between each pair of sections, soldered to the base along its length.
- **Coils:** L601 to L603 each have 11 turns of #18 wire, wound in the threads of a 1/4-20 screw. They are rigid and don't touch anything.
- **Coupling wires:** C603 and C605 are short insulated wires. Each starts at the trimmer end of an end coil, goes through a hole in the shield and ends near L602 without touching it.
- **Grounds:** leads to ground are short, especially on the trimmers and on L602.

## 2. Check with a meter

Disconnect both cables.

| Measure between | Expected |
|---|---|
| J601 center and J602 center | Open circuit |
| J601 center and ground | Open circuit |
| J602 center and ground | Open circuit |
| J601 center and the ungrounded side of C602 | Near 0 Ω |
| J602 center and the ungrounded side of C606 | Near 0 Ω |
| Ungrounded side of C604 and ground | Near 0 Ω, through L602 |

## 3. The trimmers

C602, C604 and C606 are **glass piston trimmers**, the type Hayward used in his best filter. They take several turns to cover their range, which makes the filter easy to set.

- Turn them gently, and stop when you feel the end of the travel. Forcing the screw can crack the glass or damage the thread.
- Look for cracked glass and loose solder joints.
- The design needs about 7 pF at each trimmer, including stray capacitance.
- A metal screwdriver can shift the tuning, so use a non-metallic tool if it fits. Otherwise, take the tool away before each reading.

## 4. Align it

You need a 50 Ω signal source at 110.7 MHz and a 50 Ω detector, such as a power meter or a spectrum analyzer. A tracking generator makes this much easier.

1. Measure the source level without the filter.
2. Connect the filter and set the source to **110.7 MHz**.
3. Adjust C602, C604 and C606 for the highest output. Repeat until there is no more improvement.
4. Check that no trimmer is at the end of its travel. The output should rise to a peak and then fall as you keep turning the same way. If it is still rising when the screw reaches its end, adjust that coil: spread its turns slightly if the trimmer is at minimum capacitance, or squeeze them if it is at maximum.
5. Sweep from **50 to 200 MHz**. There should be one main peak, at 110.7 MHz.
6. Measure the loss and the 3 dB bandwidth.
7. Fit the lid so that it makes good contact all the way round, then peak the trimmers again. If they can't be reached with the lid on, drill small access holes.

### If the result is wrong

| Symptom | Likely cause | Try |
|---|---|---|
| Two or three peaks, or bandwidth well over 2 MHz | Too much coupling | Shorten the coupling wires or move them away from L602 |
| High loss and narrow bandwidth | Too little coupling | Lengthen the coupling wires or move them closer to L602 |
| High loss with normal bandwidth | Lossy parts or a poor joint | Check solder joints, trimmers and grounds |
| Response changes when the lid is touched | Poor lid contact | Solder or clamp the lid all the way round |
| Poor rejection away from the peak | Leakage around the sections | Check the shield joints and the lid |

Change both coupling wires by the same small amount, then align again.

## 5. Measure the image rejection

Do this with the finished analyzer. The image appears 21.4 MHz above the real signal.

1. Apply a 40 MHz signal and set the analyzer so it reaches the reference level.
2. Leave the analyzer tuning alone and move the generator to **61.4 MHz** at the same level.
3. Raise the generator level or remove attenuation if you need more range, and allow for the change.
4. The drop in the displayed signal is the image rejection. Aim for at least 80 dB.
