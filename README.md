# Wireless Charging: resonant inductive power transfer

![Power](https://img.shields.io/badge/power-electronics-yellow) ![LTspice](https://img.shields.io/badge/simulation-LTspice-blue) ![Python](https://img.shields.io/badge/tool-Python-green)

Academic project (Sep 2022). A high-efficiency power circuit that transfers energy between two coils with
no wire between them. I simulated it in **LTspice** first, then built and debugged a hardware prototype on
the bench, trying several topologies until energy transferred reliably between the two coils.

<p align="center">
  <img src="https://nourabid.netlify.app/images/wireless1.png" width="48%" alt="Wireless charger prototype">
  <img src="https://nourabid.netlify.app/images/wireless2.png" width="48%" alt="Wireless charger test">
</p>

## Principle

Two coupled coils are each tuned with a capacitor so both resonate at the drive frequency
(series-series compensation). At resonance the reactances cancel and power transfers through the
mutual inductance *M = k·√(L1·L2)*. The link efficiency is limited by the figure of merit *k·√(Q1·Q2)*:
better coupling and higher coil Q give higher efficiency.

```
  DC ──► driver (half/full bridge) ──► C1 ── L1  )))  L2 ── C2 ──► rectifier ──► load
                                            primary   secondary
```

## What I did

- Prototyped and optimized a high-efficiency power circuit for inductive energy transfer
- Compared several driver and compensation topologies in LTspice before building
- Debugged the prototype on the bench with an oscilloscope, up to a working power transfer between the two coils

## Design helper

`tools/wpt_calc.py` computes the resonant capacitors, coil Q, optimal load and maximum link efficiency
from the coil values:

```bash
python tools/wpt_calc.py --l1 24e-6 --l2 24e-6 --k 0.3 --f 100e3 --r1 0.15 --r2 0.15
```

The arguments above are example values; enter the values measured on your own coils.

## Skills shown

Power electronics · Resonant converters · LTspice · Magnetics · Prototyping · Hardware debugging · Oscilloscope

## License

MIT, © Nour Abid
