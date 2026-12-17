#!/usr/bin/env python3
"""Experiment E (track M4): action profile E(B_r) and chord profile of an annealed
low-action filling of a Haar-random tangential boundary.

Inputs under test (taken as hypotheses by wilson-moments.md):
  wilson-filling.md (2)-(3):  for a minimiser, E(B_r) <= C (r/n)^sigma, in particular the
  action in the half box is bounded uniformly in n although the boundary action is ~ n^3;
  wilson-curvature.md: chords at depth d below the boundary are O(d^-2).
Printed: E(B_r) for r = 1..n (closed sub-cubes centred at the centre) and the maximal
plaquette chord over plaquettes contained in B_r.  Annealing need not reach the global
minimum: numerical evidence only.

usage: exp_E_profile.py n bseed nanneal ncool
"""
import sys
import time
import numpy as np
from su2fast import FastBox


def main():
    n = int(sys.argv[1]); bseed = int(sys.argv[2])
    nanneal = int(sys.argv[3]); ncool = int(sys.argv[4])
    t0 = time.time()
    bx = FastBox(n, np.random.default_rng(5000 + 10 * n + bseed))
    bx.set_haar_boundary(np.random.default_rng(777 + bseed))
    bx.set_haar_free()
    for b in np.geomspace(2.0, 2.0e4, nanneal):
        bx.sweep(b, n_or=1)
    for _ in range(ncool):
        bx.cool()
    Er = np.zeros(n + 1)
    Mr = np.zeros(n + 1)
    for mu in range(4):
        for nu in range(mu + 1, 4):
            valid = bx.plaq_valid(mu, nu)
            s = bx.plaq_s(mu, nu)
            # sup-distance from the centre of the farthest corner of each plaquette
            dist = np.zeros(bx.idx[0].shape, dtype=int)
            for k in range(4):
                lo = np.abs(bx.idx[k] - n)
                hi = np.abs(bx.idx[k] + (1 if k in (mu, nu) else 0) - n)
                dist = np.maximum(dist, np.maximum(lo, hi))
            dv = dist[valid]
            for r in range(1, n + 1):
                sel = dv <= r
                Er[r] += s[sel].sum()
                if sel.any():
                    Mr[r] = max(Mr[r], np.sqrt(2 * s[sel].max()))
    print(f"# n={n} bseed={bseed} nanneal={nanneal} ncool={ncool}  total action E(B_n)={Er[n]:.3f}  ({time.time()-t0:.0f}s)")
    print("# r   E(B_r)      max chord in B_r   max chord * (n-r+1)^2")
    for r in range(1, n + 1):
        print(f"{r:3d}  {Er[r]:10.5f}  {Mr[r]:.5f}  {Mr[r]*(n-r+1)**2:.4f}")
    sys.stdout.flush()


if __name__ == "__main__":
    main()
