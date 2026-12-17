#!/usr/bin/env python3
"""M8: high-precision confirmation of the retained-space dimension count of
gaussian_retained.py (test T2).  mpmath only (no numpy), 200 digits.

For every coarse momentum sector the pulled-back block vectors at coarse times
T = 1..B are  wt_l * x_l^T  with x_l = exp(-B omega_l).  The rank of that
B x B matrix is the dimension of the retained one-particle space in the
sector.  Double precision cannot resolve it for B >= 5 (Vandermonde).

Run:  ~/.cache/ym-research/ym-venv/bin/python rank_check_mp.py
"""
import mpmath as mp

mp.mp.dps = 200


def rank(M, tol):
    M = [row[:] for row in M]
    r = 0
    rows, cols = len(M), len(M[0])
    for c in range(cols):
        piv = max(range(r, rows), key=lambda i: abs(M[i][c]), default=None)
        if piv is None or abs(M[piv][c]) < tol:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(r + 1, rows):
            f = M[i][c] / M[r][c]
            for k in range(c, cols):
                M[i][k] -= f * M[r][k]
        r += 1
        if r == rows:
            break
    return r


for (B, Lc, mu0) in [(3, 6, '0.3'), (3, 7, '0.3'), (5, 6, '0.3'), (5, 8, '0.01'), (7, 8, '0.01')]:
    mu0 = mp.mpf(mu0)
    Ls = B * Lc
    h = (B - 1) // 2
    total = 0
    for c in range(Lc):
        js = [c + Lc * l for l in range(B)]
        cols = []
        for j in js:
            p = 2 * mp.pi * j / Ls
            om = mp.acosh(1 + (mu0 ** 2 + 2 - 2 * mp.cos(p)) / 2)
            hhat = sum(mp.cos(p * a) for a in range(-h, h + 1)) / B
            wt = hhat / mp.sqrt(2 * mp.sinh(om))
            cols.append((wt, mp.exp(-B * om)))
        # normalise each column by its largest entry so that the threshold is relative
        M = [[wt * x ** T / (abs(x) if True else 1) for (wt, x) in cols] for T in range(1, B + 1)]
        total += rank(M, mp.mpf(10) ** (-120))
    print(f"B={B} Lc={Lc} mu0={mp.nstr(mu0, 3)}: fine dim {Ls}, retained dim (200-digit elimination) {total}, "
          f"complement dim {Ls - total}")
