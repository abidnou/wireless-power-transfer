#!/usr/bin/env python3
"""Series-series resonant inductive link: design helper.

Given coil inductances, mutual coupling and target frequency, prints the
resonant capacitors and the theoretical link efficiency at the optimal load.
Replace the default values with the ones measured on your coils.

    python wpt_calc.py --l1 24e-6 --l2 24e-6 --k 0.3 --f 100e3 --r1 0.15 --r2 0.15
"""
import argparse, math

ap = argparse.ArgumentParser()
ap.add_argument("--l1", type=float, default=24e-6, help="primary inductance [H]")
ap.add_argument("--l2", type=float, default=24e-6, help="secondary inductance [H]")
ap.add_argument("--k",  type=float, default=0.3,   help="coupling factor (0..1)")
ap.add_argument("--f",  type=float, default=100e3, help="operating frequency [Hz]")
ap.add_argument("--r1", type=float, default=0.15,  help="primary coil ESR [ohm]")
ap.add_argument("--r2", type=float, default=0.15,  help="secondary coil ESR [ohm]")
a = ap.parse_args()

w = 2 * math.pi * a.f
c1, c2 = 1 / (w**2 * a.l1), 1 / (w**2 * a.l2)
q1, q2 = w * a.l1 / a.r1, w * a.l2 / a.r2
fom = a.k * math.sqrt(q1 * q2)                        # figure of merit k*sqrt(Q1*Q2)
eta = fom**2 / (1 + math.sqrt(1 + fom**2))**2          # max efficiency at optimal load
rl_opt = a.r2 * math.sqrt(1 + fom**2)
m = a.k * math.sqrt(a.l1 * a.l2)

print(f"Resonant capacitors : C1 = {c1*1e9:.1f} nF, C2 = {c2*1e9:.1f} nF")
print(f"Quality factors     : Q1 = {q1:.0f}, Q2 = {q2:.0f}")
print(f"Mutual inductance   : M = {m*1e6:.2f} uH")
print(f"k*sqrt(Q1Q2)        : {fom:.1f}")
print(f"Optimal load        : {rl_opt:.2f} ohm")
print(f"Max link efficiency : {eta*100:.1f} % (coil losses only, excludes driver and rectifier)")
