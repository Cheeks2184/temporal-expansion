#!/usr/bin/env python3
"""Experiment D2 (track M4): U(1) only, long annealing, to see whether the uniform flux
a = kappa/n is the lowest-action filling found.  Protocols: 'plasma' starts the anneal at
beta_hot = 0.8 (monopole plasma), 'warm' at beta_hot = 3.0 (Coulomb phase, few monopoles).
usage: exp_D2_u1_long.py n kappa nhot nanneal ncool
"""
import sys, time
import numpy as np
from exp_D_u1_vs_su2 import run_u1

n = int(sys.argv[1]); kappa = float(sys.argv[2])
nhot, nanneal, ncool = (int(x) for x in sys.argv[3:6])
a = kappa / n
for name, bhot in (("plasma", 0.8), ("warm", 3.0)):
    t0 = time.time()
    E0, E1, r, ang, mh, mc = run_u1(n, a, bhot, 5000.0, nhot, nanneal, ncool, seed=900 + n)
    print(f"U(1) n={n} kappa={kappa} {name:6s}: E_uniform={E0:.4f} E_final={E1:.4f} central angle={ang:+.5f} (a={a:.5f}) "
          f"chord*n={r*n:.4f} chord*n^2={r*n*n:.4f} monopole cubes hot/final={mh}/{mc} ({time.time()-t0:.0f}s)", flush=True)
