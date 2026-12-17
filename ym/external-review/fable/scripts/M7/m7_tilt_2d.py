#!/usr/bin/env python3
"""Track M7: sanity check of the tilt bound (1) of ym/reviews/lsi-claim.md (and its mixed-tilt
form (6) of ym/proofs/star-band.md) in exactly solvable two-dimensional cases.  The proof of (1)
is dimension independent; 2D is NOT the 4D statement, so this is a consistency check only.

On a 2D periodic torus with P plaquettes and couplings b_p the Wilson partition function is
    Z = sum_lambda prod_p  a_lambda(b_p)/d_lambda          (character expansion, genus 1)
  U(1):  a_k/d_k = exp(-b) I_k(b),            k in Z,           D = 2 n^2 = 2
  SU(2): a_j/d_j = exp(-b) (2/b) I_{2j+1}(b), 2j+1 = 1,2,3,..., D = 2 n^2 = 8
Claim (1):  Z(b tilted to (1-u) b on a set F)/Z(b) <= (1-u)^(-D|F|/2).

Run:  ~/.cache/ym-research/ym-venv/bin/python m7_tilt_2d.py      (needs mpmath)
"""
from mpmath import mp, mpf, besseli, exp, log

mp.dps = 30
KMAX = 160
_cache = {}


def coeffs(group, b):
    """vector of a_lambda(b)/d_lambda over the labels, cached per coupling"""
    key = (group, mp.nstr(b, 25))
    if key not in _cache:
        if group == "U(1)":
            half = [exp(-b) * besseli(k, b) for k in range(0, KMAX + 1)]
            _cache[key] = half[:0:-1] + half           # k = -KMAX..KMAX
        else:
            _cache[key] = [exp(-b) * 2 / b * besseli(m, b) for m in range(1, KMAX + 1)]
    return _cache[key]


def Z(group, bs):
    vecs = [coeffs(group, b) for b in bs]
    tot = mpf(0)
    for i in range(len(vecs[0])):
        t = mpf(1)
        for v in vecs:
            t *= v[i]
        tot += t
    return tot


for group, Dreal, gauss in (("U(1)", 2, "1/2"), ("SU(2)", 8, "3/8")):
    worst = mpf(0)
    ncase = 0
    for P in (4, 6, 9):                      # 2x2, 2x3, 3x3 tori
        for beta in (mpf("0.5"), mpf(2), mpf(8), mpf(40), mpf(150)):
            for u in (mpf("0.1"), mpf("0.5"), mpf("0.9"), mpf("0.99")):
                for nF in sorted({1, 2, P // 2, P}):
                    Z0 = Z(group, [beta] * P)
                    Zt = Z(group, [beta * (1 - u)] * nF + [beta] * (P - nF))
                    lhs = Zt / Z0
                    rhs = (1 - u) ** (-mpf(Dreal) / 2 * nF)
                    assert lhs <= rhs, (group, P, beta, u, nF, lhs, rhs)
                    worst = max(worst, log(lhs) / log(rhs))
                    ncase += 1
    print(f"{group}: {ncase} cases, all satisfy (1); worst log(lhs)/log(rhs) = {mp.nstr(worst, 8)}"
          f"  (must be <= 1; Gaussian large-beta value for a full tilt is about (dim G)/D = {gauss})")

# mixed tilts, eq. (6) of star-band.md
beta, P = mpf(30), 6
us = [mpf("0.3"), mpf("0.75"), mpf("0.95"), mpf(0), mpf(0), mpf("0.5")]
lhs = Z("SU(2)", [beta * (1 - u) for u in us]) / Z("SU(2)", [beta] * P)
rhs = mpf(1)
for u in us:
    rhs *= (1 - u) ** (-mpf(8) / 2)
print("mixed tilts (6), SU(2) 2x3 torus, beta=30:", mp.nstr(lhs, 10), "<=", mp.nstr(rhs, 10), bool(lhs <= rhs))
# tail check of the label truncation
print("truncation check: last retained coefficient / first, SU(2) beta=150:",
      mp.nstr(coeffs("SU(2)", mpf(150))[-1] / coeffs("SU(2)", mpf(150))[0], 5))
