#!/usr/bin/env python3
"""Experiment C (track M4): central chord of low-action fillings of a Haar-random boundary.

The deterministic input behind the n^-2 term of wilson-moments.md is that near-minimisers
with ARBITRARY tangential boundary data have central chord O(n^-2).  Here: Haar-random
boundary, simulated annealing (heat bath + overrelaxation, beta raised geometrically), then
cooling (beta = infinity local updates).  Reported: final action, M(0) and M(0) n^2.
Two independent annealing chains per boundary are compared to expose metastability: the
chains need not reach the global minimum, so this is numerical evidence only.

usage: exp_C_minimizer_scaling.py n bseed nanneal ncool [beta_lo beta_hi]
"""
import sys
import time
import numpy as np
from su2fast import FastBox


def anneal(n, bseed, dseed, nanneal, ncool, blo, bhi):
    bx = FastBox(n, np.random.default_rng(dseed))
    bx.set_haar_boundary(np.random.default_rng(777 + bseed))
    bx.set_haar_free()
    betas = np.geomspace(blo, bhi, nanneal)
    for b in betas:
        bx.sweep(b, n_or=1)
    for _ in range(ncool):
        bx.cool()
    r2 = bx.central_r2()
    # energy inside the half-size central box (faces with all four corners within distance n/2 of the centre)
    return bx.action(), float(np.sqrt(r2.max())), float(np.sqrt(r2.mean()))


def main():
    n = int(sys.argv[1]); bseed = int(sys.argv[2])
    nanneal = int(sys.argv[3]); ncool = int(sys.argv[4])
    blo = float(sys.argv[5]) if len(sys.argv) > 5 else 2.0
    bhi = float(sys.argv[6]) if len(sys.argv) > 6 else 2.0e4
    for dseed in (11, 22):
        t0 = time.time()
        E, M, rms = anneal(n, bseed, 1000 * n + dseed, nanneal, ncool, blo, bhi)
        print(f"n={n} bseed={bseed} chain={dseed}: E_final={E:.4f}  M(0)={M:.6f}  M(0)*n^2={M*n*n:.4f}  "
              f"rms central chord*n^2={rms*n*n:.4f}  ({time.time()-t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
