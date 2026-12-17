#!/usr/bin/env python3
"""Experiment B (track M4): coherent abelian flux boundary data in SU(2).

Boundary data: restriction of U_2(x) = exp(a x_1 i sigma_3), a = eta/(2n)^2, other links 1
(wilson-boundary.md section 4; the 12-planes then have perimeter angle eta and every
minimiser has all 12-plaquette angles equal to a).  Control: eta = 0 (identity boundary).

Under test:
  (i)  necessity of n^-2:  beta*E[r_12(0)^2] should exceed the control by about
       beta*(2 sin(a/2))^2 when beta >> n^4 (deterministic regime);
  (ii) the "only if" mechanism of ym/reviews/wilson-centered-independent.md section 6:
       at a FIXED ratio c = n/beta^(1/4) the excess should stay near eta^2/(16 c^4)
       instead of being washed out by thermal fluctuations.
Printed: beta*E[r^2] for the central 12 plaquette, the mean of the other five central
orientations, and the average over all 12 plaquettes of the central 12-plane, for flux and
control, with blocked standard errors.  Numerical evidence only.

usage: exp_B_flux.py n eta ntherm nmeas beta1 beta2 ...
"""
import sys
import time
import numpy as np
from su2fast import FastBox


def blocked(x, nb=20):
    k = len(x) // nb
    b = x[: k * nb].reshape(nb, k).mean(axis=1)
    return x.mean(), b.std(ddof=1) / np.sqrt(nb)


def run(n, a, beta, ntherm, nmeas, seed):
    bx = FastBox(n, np.random.default_rng(seed))
    bx.set_flux(a)
    L = bx.L
    # indices of the 12-plaquettes (directions 0,1) lying in the central plane x_2 = x_3 = n
    valid = bx.plaq_valid(0, 1)
    plane = (bx.idx[2] == n) & (bx.idx[3] == n)
    sel = plane[valid]
    for _ in range(ntherm):
        bx.sweep(beta, n_or=1)
    c12 = np.empty(nmeas); coth = np.empty(nmeas); pl = np.empty(nmeas)
    for i in range(nmeas):
        bx.sweep(beta, n_or=1)
        r2 = bx.central_r2()
        c12[i] = r2[0]
        coth[i] = r2[1:].mean()
        pl[i] = 2.0 * bx.plaq_s(0, 1)[sel].mean()
    return [blocked(beta * v) for v in (c12, coth, pl)]


def main():
    n = int(sys.argv[1]); eta = float(sys.argv[2])
    ntherm = int(sys.argv[3]); nmeas = int(sys.argv[4])
    betas = [float(x) for x in sys.argv[5:]]
    a = eta / (2 * n) ** 2
    print(f"# n={n} eta={eta} a=eta/(2n)^2={a:.6f}  minimiser chord 2 sin(a/2)={2*np.sin(a/2):.6f}  ntherm={ntherm} nmeas={nmeas}")
    print("# beta  c=n/beta^.25 | flux: b<r12^2>(0)  b<r_other^2>(0)  plane-avg b<r12^2> | control: same three | "
          "excess(0)  excess(plane)  predicted beta*(2sin(a/2))^2")
    for beta in betas:
        t0 = time.time()
        f = run(n, a, beta, ntherm, nmeas, seed=1000 + n)
        c = run(n, 0.0, beta, ntherm, nmeas, seed=2000 + n)
        pred = beta * (2 * np.sin(a / 2)) ** 2
        ex0 = f[0][0] - c[0][0]; ex0e = np.hypot(f[0][1], c[0][1])
        exp_ = f[2][0] - c[2][0]; expe = np.hypot(f[2][1], c[2][1])
        print(f"{beta:9.1f} {n/beta**0.25:5.2f} | "
              f"{f[0][0]:.4f}({f[0][1]:.4f}) {f[1][0]:.4f}({f[1][1]:.4f}) {f[2][0]:.4f}({f[2][1]:.4f}) | "
              f"{c[0][0]:.4f}({c[0][1]:.4f}) {c[1][0]:.4f}({c[1][1]:.4f}) {c[2][0]:.4f}({c[2][1]:.4f}) | "
              f"{ex0:+.4f}({ex0e:.4f}) {exp_:+.4f}({expe:.4f}) {pred:.4f}   {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
