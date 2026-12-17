#!/usr/bin/env python3
"""M11 item 2: scaled-down check of the MECHANISM in ym/reviews/shield-poincare.md.

The real construction lives at scales r = 2^{8s} and cannot be enumerated.
This script tests, at small parameters and with all gates set to one, the three
mechanisms the note relies on for a single run of n slots with M signs each:

 (i)   single-sign heat-bath gap of the visible run law, graded law of the
       note  (H ... H, T_*, L ... L mixed over the length J) versus the naive
       all-or-nothing mixture (1-p) L^n + p H^n.  The note needs the first to
       stay bounded below as b grows; the second should collapse.
 (ii)  the Hardy constants used in section 3 (T_* alone, n=1).
 (iii) screening: for one sign A in slot 1 and one sign B in slot n,
       compare Cov(A,B)^2/2 (the scale of the unconditional mutual
       information) with the conditional mutual information given all other
       signs.

Exchangeability inside a slot makes the law a function of the plus-counts
(k_1..k_n); the heat-bath chain lumps exactly to a birth-death-type chain on
{0..M}^n.  The lumped gap is the gap of the permutation-symmetric sector only
(an upper bound for the full gap); the note's proof covers all sectors.

Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 shield_run_toy.py
"""
import itertools
import math

import numpy as np

GL_X, GL_W = np.polynomial.legendre.leggauss(80)


def slot_weights(M, b):
    """Per-configuration densities (relative to fair) of a slot with k plus signs,
    for the three slot laws L, H, T_* of the note. Returns arrays over k=0..M."""
    k = np.arange(M + 1)

    def dens(u):
        m = u / math.sqrt(M)
        return (1 + m) ** k * (1 - m) ** (M - k)

    L = np.ones(M + 1)
    H = dens(b)
    us = 0.5 * b * (GL_X + 1)
    ws = 0.5 * b * GL_W
    integ = sum(w * math.exp(-u) * dens(u) for u, w in zip(us, ws))
    T = 0.5 * L + 0.5 * (integ + math.exp(-b) * H)
    return L, H, T


def run_density(M, b, n, p, a, graded=True):
    """density w(k_1..k_n) relative to fair product, as an (M+1)^n array."""
    L, H, T = slot_weights(M, b)
    shape = (M + 1,) * n
    w = np.zeros(shape)

    def outer(vs):
        out = vs[0]
        for v in vs[1:]:
            out = np.multiply.outer(out, v)
        return out

    if not graded:
        return (1 - p) * outer([L] * n) + p * outer([H] * n)
    q = [p] + [a] * (n - 1) + [0.0]
    for j in range(n + 1):
        pij = np.prod(q[:j]) * (1 - q[j])
        slots = [H] * max(j - 1, 0) + ([T] if j >= 1 else []) + [L] * (n - j)
        w += pij * outer(slots)
    return w


def lumped_gap(M, n, w):
    """Spectral gap of rate-one single-sign heat bath, symmetric sector."""
    states = list(itertools.product(range(M + 1), repeat=n))
    idx = {s: i for i, s in enumerate(states)}
    N = len(states)
    binom = np.array([math.comb(M, k) for k in range(M + 1)], dtype=float)
    W = np.array([w[s] * np.prod([binom[k] for k in s]) for s in states])
    W /= W.sum()
    Q = np.zeros((N, N))
    for s in states:
        i = idx[s]
        for c in range(n):
            if s[c] > 0:
                t = s[:c] + (s[c] - 1,) + s[c + 1:]
                rate = s[c] * w[t] / (w[s] + w[t])
                Q[i, idx[t]] += rate
                Q[i, i] -= rate
            if s[c] < M:
                t = s[:c] + (s[c] + 1,) + s[c + 1:]
                rate = (M - s[c]) * w[t] / (w[s] + w[t])
                Q[i, idx[t]] += rate
                Q[i, i] -= rate
    d = np.sqrt(W)
    S = (d[:, None] * Q) / d[None, :]
    S = 0.5 * (S + S.T)
    ev = np.linalg.eigvalsh(S)
    return -ev[-2], abs(ev[-1])


def screening(M, b, n, p, a):
    """A = one sign of slot 1, B = one sign of slot n.  Exact Cov(A,B) and
    I(A:B | all other signs)."""
    w = run_density(M, b, n, p, a, graded=True)
    binomM = [math.comb(M, k) for k in range(M + 1)]
    binomR = [math.comb(M - 1, k) for k in range(M)]
    Ztot = sum(w[s] * np.prod([binomM[k] for k in s]) for s in itertools.product(range(M + 1), repeat=n)) / 2.0 ** (n * M)
    # joint of (A,B) and rest-counts: slots 1 and n have M-1 remaining signs
    EA = EB = EAB = 0.0
    cmi = 0.0
    mids = list(itertools.product(range(M + 1), repeat=n - 2))
    for k1 in range(M):
        for kn in range(M):
            for mid in mids:
                mult = binomR[k1] * binomR[kn] * np.prod([binomM[k] for k in mid]) / 2.0 ** (n * M)
                pj = np.zeros((2, 2))
                for sa in (0, 1):
                    for sb in (0, 1):
                        pj[sa, sb] = w[(k1 + sa,) + mid + (kn + sb,)] * mult / Ztot
                tot = pj.sum()
                EA += pj[1].sum() - pj[0].sum()
                EB += pj[:, 1].sum() - pj[:, 0].sum()
                EAB += pj[1, 1] + pj[0, 0] - pj[1, 0] - pj[0, 1]
                c = pj / tot
                pa = c.sum(axis=1, keepdims=True)
                pb = c.sum(axis=0, keepdims=True)
                cmi += tot * float((c * np.log(c / (pa * pb))).sum())
    return EAB - EA * EB, cmi


def main():
    print("== (ii) T_* alone (n=1, start probability p=1 so the law is T_*): symmetric-sector gap ==")
    for b in (1, 2, 3, 4, 6, 8):
        M = 4 * b * b
        L, H, T = slot_weights(M, b)
        gap, z = lumped_gap(M, 1, T)
        print(f"  b={b} M={M} eta={b/math.sqrt(M):.2f}: gap(T_*) = {gap:.4f}   (zero mode check {z:.1e})")

    print("\n== (i) run law, all gates 1, p=exp(-b^2), a=exp(-2b), eta=1/2 ==")
    for n in (1, 2):
        for b in (1, 2, 3, 4):
            M = 4 * b * b
            if (M + 1) ** n > 4500:
                continue
            p, a = math.exp(-b * b), math.exp(-2 * b)
            g1, _ = lumped_gap(M, n, run_density(M, b, n, p, a, graded=True))
            g0, _ = lumped_gap(M, n, run_density(M, b, n, p, a, graded=False))
            print(f"  n={n} b={b} M={M} p={p:.2e}: gap graded = {g1:.4f}   gap all-or-nothing = {g0:.3e}")
    print("  same with a fixed non-small start probability p=0.2 (isolates the bottleneck from the weight):")
    for n in (1, 2):
        for b in (1, 2, 3, 4):
            M = 4 * b * b
            if (M + 1) ** n > 4500:
                continue
            p, a = 0.2, math.exp(-2 * b)
            g1, _ = lumped_gap(M, n, run_density(M, b, n, p, a, graded=True))
            g0, _ = lumped_gap(M, n, run_density(M, b, n, p, a, graded=False))
            print(f"  n={n} b={b} M={M}: gap graded = {g1:.4f}   gap all-or-nothing = {g0:.3e}")

    print("\n== (iii) screening: Cov^2/2 versus conditional mutual information ==")
    for n, b in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2)):
        M = 4 * b * b
        p, a = math.exp(-b * b), math.exp(-2 * b)
        cov, cmi = screening(M, b, n, p, a)
        print(f"  n={n} b={b} M={M}: Cov(A,B) = {cov:.3e}  Cov^2/2 = {cov*cov/2:.3e}  "
              f"I(A:B|rest) = {cmi:.3e}  ratio CMI/(Cov^2/2) = {cmi/(cov*cov/2):.3e}")


if __name__ == "__main__":
    main()
