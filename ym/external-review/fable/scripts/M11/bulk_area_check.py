#!/usr/bin/env python3
"""M11 item 6: independent checks for ym/reviews/bulk-comparison.md (ledger FS).

(a) Section 4 mechanism.  One plane of the example is the 2D Ising model in
    counting measure with bond weights 1 (agree) and q (disagree).  With the
    exact row transfer matrix (width n <= 12) compute
        X_t(n) = log( Tr T^t / lambda_0^t ),
    which the note says is log 2 + o(1) at t ~ c log n while the bulk part
    lim_n X_t(n)/n is exponentially small in t.  The 4D example has
    X_t(n^3) = 3 n^2 X_t^I(n).
(b) The torus identity  sum_{u,v} H_{u,v} = 2 I  by exact rational enumeration
    on 3x3, 3x4 and 4x4 tori at q = 1/5 and q = 3/7 (H_{u,v}: high-temperature
    sum with seam signs).
(c) Section 2: the exact formula X_t(n^3) = 3n log(1 + 2(1+q^{tn})^n/(1+q^{n^2})^t)
    and its limit 3 n log 3.
(d) Section 3 in its two-dimensional form, tested (not proved) on the 2D
    Ising array at weak coupling: F_r = 2 f(r,2r) - f(2r,2r) and
    Y(2r) = f(2r,2r) - (2r)^2 h with h from Onsager's formula; the note
    claims Y(2r) <= 14 F_r^2 whenever F_r <= 1/16.

Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 bulk_area_check.py
"""
import itertools
import math
from fractions import Fraction as F

import numpy as np


def transfer(n, q):
    """Symmetric row transfer matrix of the periodic width-n Ising strip, weights 1/q."""
    confs = ((np.arange(2 ** n)[:, None] >> np.arange(n)[None, :]) & 1) * 2 - 1
    dis_intra = ((confs != np.roll(confs, -1, axis=1)).sum(axis=1)) if n > 2 else (
        2 * (confs[:, 0] != confs[:, 1]) if n == 2 else np.zeros(2 ** n))
    ham = n - (confs @ confs.T + n) // 2  # number of disagreeing vertical bonds
    half = q ** (0.5 * dis_intra)
    return half[:, None] * (q ** ham.astype(float)) * half[None, :]


def log_trace(n, t, q, cache={}):
    key = (n, q)
    if key not in cache:
        cache[key] = np.linalg.eigvalsh(transfer(n, q))
    ev = cache[key]
    lam0 = ev[-1]
    return t * math.log(lam0) + math.log(np.sum((np.abs(ev) / lam0) ** t)), math.log(lam0), ev


def onsager_h(q, N=2000):
    K = -0.5 * math.log(q)
    th = (np.arange(N) + 0.5) * 2 * math.pi / N
    c1 = np.cos(th)[:, None] + np.cos(th)[None, :]
    val = np.log(math.cosh(2 * K) ** 2 - math.sinh(2 * K) * c1).mean()
    return math.log(2) + 0.5 * val - 2 * K


def exact_torus_identity(t, n, q):
    sites = [(i, j) for i in range(t) for j in range(n)]
    idx = {s: k for k, s in enumerate(sites)}
    bonds = []  # (a, b, wraps_t, wraps_n)
    for (i, j) in sites:
        bonds.append((idx[(i, j)], idx[((i + 1) % t, j)], i == t - 1, False))
        bonds.append((idx[(i, j)], idx[(i, (j + 1) % n)], False, j == n - 1))
    N = len(sites)
    I = F(0)
    H = {(u, v): F(0) for u in (1, -1) for v in (1, -1)}
    for bits in itertools.product((1, -1), repeat=N):
        wI = F(1)
        wH = {k: F(1) for k in H}
        for a, b, wt, wn in bonds:
            ss = bits[a] * bits[b]
            if ss < 0:
                wI *= q
            for (u, v) in H:
                sgn = (u if wt else 1) * (v if wn else 1)
                wH[(u, v)] *= (1 + sgn * q * ss)
        I += wI
        for k in H:
            H[k] += wH[k]
    scale = F(1, 2 ** N)
    Hs = {k: val * scale for k, val in H.items()}
    return I, Hs


def main():
    print("== (a) low-temperature Ising plane: X_t(n) versus log 2 = %.6f ==" % math.log(2))
    for q in (0.05, 0.2):
        for n in (6, 8, 10, 12):
            row = []
            for t in (2, 4, 8, 16, 64):
                lt, l0, ev = log_trace(n, t, q)
                row.append(f"t={t}: {lt - t * l0:.6f}")
            split = math.log(ev[-1] / ev[-2])
            print(f"  q={q} n={n}: " + "  ".join(row) + f"   [log(l0/l1) = {split:.3e}]")
        # bulk part: slope in n of X_t(n) at fixed t
        for t in (2, 3, 4, 6, 8):
            x10 = log_trace(10, t, q)[0] - t * log_trace(10, t, q)[1]
            x12 = log_trace(12, t, q)[0] - t * log_trace(12, t, q)[1]
            print(f"     q={q} t={t}: slope (X_t(12)-X_t(10))/2 = {(x12 - x10) / 2:.3e}  (estimate of lim X_t(n)/n = p_t/3)")
    print("  4D consequence at q=0.05, n=12, t=8: X_t(n^3) = 3 n^2 X_t^I(n) = %.2f vs n^3 p_t ~ %.3e"
          % (3 * 144 * (log_trace(12, 8, 0.05)[0] - 8 * log_trace(12, 8, 0.05)[1]),
             12 ** 3 * 3 * ((log_trace(12, 8, 0.05)[0] - 8 * log_trace(12, 8, 0.05)[1])
                            - (log_trace(10, 8, 0.05)[0] - 8 * log_trace(10, 8, 0.05)[1])) / 2))

    print("\n== (b) exact torus identity sum_{u,v} H_{u,v} = 2 I ==")
    for (t, n) in ((3, 3), (3, 4), (4, 4)):
        for q in (F(1, 5), F(3, 7)):
            I, Hs = exact_torus_identity(t, n, q)
            tot = sum(Hs.values())
            print(f"  {t}x{n} q={q}: sum H = {float(tot):.10f}, 2I = {float(2 * I):.10f}, equal: {tot == 2 * I}, "
                  f"all H_uv > 0: {all(v > 0 for v in Hs.values())}, H/2 <= I <= 2H: {Hs[(1, 1)] / 2 <= I <= 2 * Hs[(1, 1)]}")

    print("\n== (c) section 2 exact formula ==")
    q = 0.5
    for n in (4, 8, 16, 32):
        b = max(1, math.ceil(2 * math.log(n)))
        X = 3 * n * math.log(1 + 2 * (1 + q ** (b * n)) ** n / (1 + q ** (n * n)) ** b)
        print(f"  n={n} b={b}: X_b(n^3) = {X:.6f}, 3 n log 3 = {3 * n * math.log(3):.6f}, bulk p_t = 0 exactly")

    print("\n== (d) 2D form of (3)=>(4) on the weak-coupling Ising array ==")
    for q in (0.9, 0.8, 0.7, 0.6):
        h = onsager_h(q)
        for r in (2, 3, 4, 5):
            f_r_2r = log_trace(2 * r, r, q)[0]
            f_2r_2r = log_trace(2 * r, 2 * r, q)[0]
            Fr = 2 * f_r_2r - f_2r_2r
            Y = f_2r_2r - (2 * r) ** 2 * h
            flag = "hypothesis F_r<=1/16 holds" if Fr <= 1 / 16 else "hypothesis fails"
            print(f"  q={q} r={r}: F_r = {Fr:.4e}  Y(2r) = {Y:.4e}  14 F_r^2 = {14 * Fr * Fr:.4e}  [{flag}; "
                  f"claim {'OK' if (Fr > 1/16 or Y <= 14 * Fr * Fr * (1 + 1e-9) + 1e-12) else 'VIOLATED'}]")


if __name__ == "__main__":
    main()
