#!/usr/bin/env python3
"""M9 toy: a massive Gaussian chain (1D lattice free field) retained by block averaging + noise.

Hidden field x on a ring of n*b sites with precision  Q = -Laplacian + m^2  (correlation
length 1/m in fine sites).  Retained field V_j = (block average of x over block j) + sigma*xi_j,
j = 0..n-1, with independent standard normal xi ("block-noise retention").

Exact Gaussian computations (binary64, Schur complements):
 (a) shielded information I(V_A : V_B | V_C): A and B are blocks of w retained sites on
     opposite sides of the ring, C = everything else, separation h on both sides.  Its decay
     rate in h is compared with the physical rate 2*m*b as m -> 0.
 (b) unshielded information I(V_A : V_B) for the same pair of blocks: decays at rate 2*m*b
     (twice the correlation rate), and its rate DOES go to zero with m.
 (c) the retained law is not Markov: the nearest-neighbour precision matrix of x becomes a
     dense precision matrix for V; the off-diagonal decay of that precision matrix ("the
     effective interaction") is what (a) measures, and it stays short-ranged at m -> 0.
"""
import math
import numpy as np


def retained_cov(n, b, m, sigma):
    N = n * b
    Q = np.zeros((N, N))
    idx = np.arange(N)
    Q[idx, idx] = 2.0 + m * m
    Q[idx, (idx + 1) % N] -= 1.0
    Q[idx, (idx - 1) % N] -= 1.0
    Cx = np.linalg.inv(Q)
    B = np.zeros((n, N))
    for j in range(n):
        B[j, j * b:(j + 1) * b] = 1.0 / b
    return B @ Cx @ B.T + sigma ** 2 * np.eye(n)


def cond_info(S, A, B, C):
    """I(A:B|C) in nats from the canonical correlations of the conditional law."""
    if C:
        K = np.linalg.solve(S[np.ix_(C, C)], S[np.ix_(C, A + B)])
        Sc = S[np.ix_(A + B, A + B)] - S[np.ix_(A + B, C)] @ K
    else:
        Sc = S[np.ix_(A + B, A + B)]
    a = len(A)
    Saa, Sbb, Sab = Sc[:a, :a], Sc[a:, a:], Sc[:a, a:]
    La = np.linalg.cholesky(Saa)
    Lb = np.linalg.cholesky(Sbb)
    R = np.linalg.solve(La, Sab) @ np.linalg.inv(Lb).T
    s = np.linalg.svd(R, compute_uv=False)
    return float(-0.5 * np.sum(np.log1p(-s ** 2)))


def geometry(n, w, h):
    """A = w sites starting at 0; B = w sites starting at w + h; ring of n retained sites.
    Requires n = 2w + 2h so that both gaps have length h."""
    A = list(range(0, w))
    B = list(range(w + h, 2 * w + h))
    C = [j for j in range(n) if j not in A and j not in B]
    return A, B, C


if __name__ == "__main__":
    b, sigma, w = 3, 1.0, 4
    print(f"block size b={b}, noise sigma={sigma}, |A|=|B|={w} retained sites, ring n=2w+2h")
    print("(a) shielded I(V_A:V_B|V_C) and (b) unshielded I(V_A:V_B); rates fitted between h=8 and h=14")
    print("     m       2mb       I_cond(h=4)  I_cond(h=8)  I_cond(h=14)  rate_cond   "
          "I_unc(h=8)   I_unc(h=14)  rate_unc")
    for m in (1.0, 0.3, 0.1, 0.03, 0.01, 0.003):
        vals_c, vals_u = {}, {}
        for h in (4, 8, 14):
            n = 2 * w + 2 * h
            S = retained_cov(n, b, m, sigma)
            A, B, C = geometry(n, w, h)
            vals_c[h] = cond_info(S, A, B, C)
            vals_u[h] = cond_info(S, A, B, [])
        rc = (math.log(vals_c[8]) - math.log(vals_c[14])) / 6
        ru = (math.log(vals_u[8]) - math.log(vals_u[14])) / 6
        print(f"     {m:<7} {2 * m * b:<9.4f} {vals_c[4]:.3e}    {vals_c[8]:.3e}    {vals_c[14]:.3e}"
              f"     {rc:7.4f}     {vals_u[8]:.3e}    {vals_u[14]:.3e}    {ru:7.4f}")
    print("    (on a ring both arcs contribute; for m*b*h << 1 the unshielded information saturates,")
    print("     i.e. rate_unc -> 0 with m, while rate_cond tends to a positive m-independent limit)")

    print("(c) effective interaction of the retained field: |precision(V)[0, r]| / precision(V)[0,0], n=40")
    for m in (1.0, 0.1, 0.01):
        P = np.linalg.inv(retained_cov(40, b, m, sigma))
        row = np.abs(P[0, :9]) / P[0, 0]
        print(f"     m={m:<5}: " + "  ".join(f"r={r}: {row[r]:.2e}" for r in (1, 2, 4, 6, 8)))
