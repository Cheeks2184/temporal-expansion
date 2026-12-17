#!/usr/bin/env python3
"""Experiment A (track M4): L^p norms of the central chord M(0) with a Haar-random
tangential boundary, as a function of n and beta.

Claim under test (wilson-moments.md (1)):  ||M(0)||_p <= C (n^-2 + sqrt(p/beta)).
The script prints ||M(0)||_p for p = 2, 4, 8 and the ratio to b_p = n^-2 + sqrt(p/beta).
The boundary is drawn once per (n, bseed) and kept fixed while beta is raised
(low beta first, so the run is also an annealing schedule).  Numerical evidence only:
at large beta a single-chain heat bath may sit in a local minimum of the action.

usage: exp_A_random_boundary.py n bseed ntherm nmeas beta1 beta2 ...
"""
import sys
import time
import numpy as np
from su2fast import FastBox


def blocked_err(x, nb=20):
    k = len(x) // nb
    if k < 1:
        return float('nan')
    b = x[: k * nb].reshape(nb, k).mean(axis=1)
    return b.std(ddof=1) / np.sqrt(nb)


def main():
    n = int(sys.argv[1]); bseed = int(sys.argv[2])
    ntherm = int(sys.argv[3]); nmeas = int(sys.argv[4])
    betas = [float(x) for x in sys.argv[5:]]
    rng = np.random.default_rng(10_000 * n + bseed)
    bx = FastBox(n, rng)
    bx.set_haar_boundary(np.random.default_rng(777 + bseed))
    bx.set_haar_free()
    print(f"# n={n} bseed={bseed} free links={bx.nfree} ntherm={ntherm} nmeas={nmeas}")
    print("# beta  E_total  <M>  ||M||_2 (+-)  ||M||_4  ||M||_8  ratio2  ratio4  ratio8   [ratio_p = ||M||_p/(n^-2+sqrt(p/beta))]  secs")
    for beta in betas:
        t0 = time.time()
        for _ in range(ntherm):
            bx.sweep(beta, n_or=1)
        M = np.empty(nmeas); Es = np.empty(nmeas)
        for i in range(nmeas):
            bx.sweep(beta, n_or=1)
            M[i] = np.sqrt(bx.central_r2().max())
            Es[i] = bx.action() if i % 10 == 0 else np.nan
        norms = {p: (M ** p).mean() ** (1.0 / p) for p in (2, 4, 8)}
        err2 = blocked_err(M ** 2) / (2 * norms[2])
        ratios = {p: norms[p] / (n ** -2 + np.sqrt(p / beta)) for p in (2, 4, 8)}
        print(f"{beta:9.1f} {np.nanmean(Es):10.3f} {M.mean():.5f} {norms[2]:.5f} ({err2:.5f}) {norms[4]:.5f} {norms[8]:.5f} "
              f"{ratios[2]:.3f} {ratios[4]:.3f} {ratios[8]:.3f}  {time.time()-t0:.0f}s", flush=True)
    # final: cool to a local minimum and report its central chord
    for _ in range(400):
        bx.cool()
    Mmin = np.sqrt(bx.central_r2().max())
    print(f"# after 400 cooling sweeps from the last state: E={bx.action():.4f}  M(0)={Mmin:.6f}  M(0)*n^2={Mmin*n*n:.4f}", flush=True)


if __name__ == "__main__":
    main()
