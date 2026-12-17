#!/usr/bin/env python3
"""Longer equipartition check for the sampler: identity boundary, beta*<E> against g*h/2.
usage: test_equipartition_long.py n beta nsweeps seed"""
import sys
import numpy as np
from su2fast import FastBox, dof_count
n = int(sys.argv[1]); beta = float(sys.argv[2]); nsw = int(sys.argv[3]); seed = int(sys.argv[4])
fb = FastBox(n, np.random.default_rng(seed)); fb.set_identity()
vals = []
for sw in range(nsw):
    fb.sweep(beta, n_or=1)
    if sw >= 2000:
        vals.append(beta * fb.action())
vals = np.array(vals)
nb = 50
blocks = vals[: len(vals) // nb * nb].reshape(nb, -1).mean(axis=1)
print(f"n={n} beta={beta:.0f} seed={seed} sweeps={nsw}: beta<E> = {vals.mean():.4f} +- {blocks.std(ddof=1)/np.sqrt(nb):.4f}   g h/2 = {1.5*dof_count(2*n):.1f}")
