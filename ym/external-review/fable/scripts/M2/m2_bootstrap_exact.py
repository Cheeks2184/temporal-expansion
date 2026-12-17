#!/usr/bin/env python3
"""Track M2: test of the purity bootstrap in its exact (non-asymptotic) form
on two exactly solvable reflection-positive lattice models.

Run:  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 m2_bootstrap_exact.py

purity.md (4)-(6) give, with no o(1) terms, for 1 < r <= 2, r n integral,
F = F(n) and every F-bar below log 2:

  F(r n) <= B_d(F, r) :=  r^d F - 2 r^(d-1) D_r(b(x(F)))
                          + sum_{j=0}^{d-1} r^(d-1-j) D_r(b(xbar_j^2)),
  Fbar_0 = F,  Fbar_{j+1} = r Fbar_j + D_r(b(xbar_j^2)),  xbar_j = x(Fbar_j),

where b(x) = (1,x)/(1+x), x(F) is the binary law of purity e^{-F} and
D_r(b(y)) = r log(1+y) - log(1+y^r).  (d = 4 is the paper; the same proof
gives every d, used here for d = 2.)  The asymptotic statement (7) is the
r = 1 + 1/n expansion of this bound.

Models:
  d = 4: free massive lattice scalar (m2_free_scalar.py), F(n) for the box
         (n, 2n, 2n, 2n).
  d = 2: Ising model via Kaufman's formula (m2_ising2d.py), F(n) for (n, 2n).

A row with F(rn) > B would contradict the bootstrap.
"""
import math
import numpy as np

import m2_free_scalar as S
import m2_ising2d as I


def x_of_F(F):
    C = math.exp(-F)
    y = math.sqrt(2 * C - 1)
    return (1 - y) / (1 + y)


def Dr_bin(y, r):
    return r * math.log1p(y) - math.log1p(y ** r)


def B(F, r, d):
    if F >= math.log(2):
        return float("inf")
    x0 = x_of_F(F)
    total = r ** d * F - 2 * r ** (d - 1) * Dr_bin(x0, r)
    Fbar = F
    for j in range(d):
        if Fbar >= math.log(2):
            return float("inf")
        xb = x_of_F(Fbar)
        cost = Dr_bin(xb * xb, r)
        total += r ** (d - 1 - j) * cost
        Fbar = r * Fbar + cost
    return total


def scalar_F(n, M):
    return S.F_of(n, S.omegas((2 * n,) * 3, M))


def run_scalar():
    print("== d = 4, free massive scalar, lattice mass M fixed; r = (n+1)/n and r = 2")
    for M in (0.25, 0.5):
        worst = -math.inf
        rows = []
        cache = {}
        ns = range(int(3.0 / M), int(12.0 / M) + 1)
        for n in ns:
            cache[n] = scalar_F(n, M)
        for n in ns:
            if n + 1 not in cache:
                continue
            F = cache[n]
            r = (n + 1) / n
            bound = B(F, r, 4)
            if math.isfinite(bound):
                worst = max(worst, cache[n + 1] - bound)
                rows.append((n, F, cache[n + 1], bound))
        print(f"   M={M}: {len(rows)} single steps with finite bound; max[F(n+1) - B_4] = {worst:+.4e}  ->  {'consistent' if worst <= 0 else 'VIOLATION'}")
        for n, F, Fn, bd in rows[:: max(1, len(rows) // 6)]:
            print(f"      n={n:3d} F(n)={F:.5e} F(n+1)={Fn:.5e} B_4={bd:.5e} (bound decreasing: {bd < F})")
    print("   doubling r = 2:")
    M = 0.5
    for n in (8, 10, 12, 14, 16, 20):
        F = scalar_F(n, M)
        F2 = scalar_F(2 * n, M)
        bd = B(F, 2.0, 4)
        print(f"      M={M} n={n:3d} (M n={M * n:4.1f}) F(n)={F:.4e} F(2n)={F2:.4e} B_4(F,2)={bd:.4e} ok={F2 <= bd}")


def run_ising():
    print("== d = 2, Ising (Kaufman), r = (n+1)/n")
    for K in (0.30, 0.40, 0.43, 0.435, 0.438, I.KC, 0.445, 0.45, 0.6):
        worst = -math.inf
        cnt = 0
        dec = 0
        nmax = 1500
        Fs = [None] * (nmax + 2)
        for n in range(2, nmax + 2):
            Fs[n] = I.F2(n, K)
        for n in range(2, nmax + 1):
            F = Fs[n]
            if F <= 1e-13:
                break
            bound = B(F, (n + 1) / n, 2)
            if math.isfinite(bound):
                cnt += 1
                worst = max(worst, Fs[n + 1] - bound)
                dec += bound < F
        phase = "critical" if abs(K - I.KC) < 1e-12 else ("disordered" if K < I.KC else "ordered")
        print(f"   K={K:.4f} ({phase}): {cnt} steps with finite bound, {dec} of them in the contracting range;"
              f" max[F(n+1) - B_2] = {worst:+.4e}  ->  {'consistent' if worst <= 1e-12 else 'VIOLATION'}")
    print("   doubling r = 2 in the disordered phase:")
    for K, n in ((0.30, 6), (0.30, 10), (0.40, 20), (0.40, 40), (0.43, 80), (0.43, 160)):
        F = I.F2(n, K)
        F2 = I.F2(2 * n, K)
        bd = B(F, 2.0, 2)
        print(f"      K={K} n={n:4d} F(n)={F:.4e} F(2n)={F2:.4e} B_2(F,2)={bd:.4e} ok={F2 <= bd}")


if __name__ == "__main__":
    run_scalar()
    run_ising()
