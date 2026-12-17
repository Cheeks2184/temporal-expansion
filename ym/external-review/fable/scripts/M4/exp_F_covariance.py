#!/usr/bin/env python3
"""Experiment F (track M4): is the limiting covariance the projection P onto exact 2-forms?

Identity boundary (no coherent flux), large beta.  Measured at the centre c, with F = Lie-algebra
projection of the plaquette (imaginary quaternion part; |F|^2 = Re tr(F^* F)/2):
   A = beta E |F_12(c)|^2                              Maxwell prediction g * 1/2      = 1.5
   B = beta E <F_12(c), Ad_{U_3(c)} F_12(c+e_3)>       Maxwell prediction g * 0.068875 = +0.2066
   C = beta E <F_12(c), Ad_{U_1(c)} F_12(c+e_1)>       Maxwell prediction g * -0.068875 = -0.2066
   D = beta E <F_12(c), F_13(c)>                       Maxwell prediction g * 0.107781 = +0.3233
(the numbers 0.068875 and 0.107781 come from maxwell_cov.py; D involves two plaquettes at the
same base sharing their direction-1 link, symbol q_2 conj(q_3)/|q|^2).  Finite n gives the Dirichlet-box Gaussian
rather than the infinite-lattice one, so agreement is expected only up to boundary corrections
that decay with n.  Numerical evidence only.

usage: exp_F_covariance.py n beta ntherm nmeas
"""
import sys, time
import numpy as np
from su2fast import FastBox, qmul, qconj


def blocked(x, nb=20):
    k = len(x) // nb
    b = x[: k * nb].reshape(nb, k).mean(axis=1)
    return x.mean(), b.std(ddof=1) / np.sqrt(nb)


def plaq(bx, x, mu, nu):
    U = bx.U
    xm = list(x); xm[mu] += 1
    xn = list(x); xn[nu] += 1
    return qmul(qmul(U[mu][tuple(x)], U[nu][tuple(xm)]), qmul(qconj(U[mu][tuple(xn)]), qconj(U[nu][tuple(x)])))


def main():
    n = int(sys.argv[1]); beta = float(sys.argv[2]); ntherm = int(sys.argv[3]); nmeas = int(sys.argv[4])
    bx = FastBox(n, np.random.default_rng(4242 + n))
    bx.set_identity()
    c = (n, n, n, n)
    t0 = time.time()
    for _ in range(ntherm):
        bx.sweep(beta, n_or=1)
    A = np.empty(nmeas); B = np.empty(nmeas); C = np.empty(nmeas); D = np.empty(nmeas)
    for i in range(nmeas):
        bx.sweep(beta, n_or=1)
        P0 = plaq(bx, c, 0, 1)
        c2 = (n, n, n + 1, n); c0 = (n + 1, n, n, n)
        U2 = bx.U[2][c]; U0 = bx.U[0][c]
        P2 = qmul(qmul(U2, plaq(bx, c2, 0, 1)), qconj(U2))
        P1 = qmul(qmul(U0, plaq(bx, c0, 0, 1)), qconj(U0))
        P02 = plaq(bx, c, 0, 2)
        A[i] = beta * (P0[1:] ** 2).sum()
        B[i] = beta * (P0[1:] * P2[1:]).sum()
        C[i] = beta * (P0[1:] * P1[1:]).sum()
        D[i] = beta * (P0[1:] * P02[1:]).sum()
    for name, v, pred in (("A |F12|^2", A, 1.5), ("B stacked", B, 3 * 0.068875), ("C in-plane", C, -3 * 0.068875), ("D 12 vs 13 same base", D, 3 * 0.107781)):
        m, e = blocked(v)
        print(f"n={n} beta={beta:.0f}  {name:22s} = {m:+.4f} +- {e:.4f}   infinite-lattice Maxwell: {pred:+.4f}")
    print(f"# {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
