#!/usr/bin/env python3
"""R1 adversarial check of the purely combinatorial statements in wilson-filling.md
sections 2-3 (independent of the project's filling_geometry.py).

  1. padding maps:  pi(i)=floor(iL/m) is a monotone surjection {0..m}->{0..L},
     sigma(i)=ceil(im/L) is strictly increasing, a right inverse of pi, with
     steps <= 2, for every L>=2 and m the least power of two >= L.
  2. expected multiplicity (section 3): for a random lower corner c uniform on
     w+1 consecutive integers, the expected number of pitch-h skeleton indices i
     with c+floor(i h L/m) = y is <= C(1/h+1/w); report the best constant C over
     all 1<=w<=R<=Rmax, all dyadic h<=m and all y.
     Also the tangential statement: the nondegenerate image intervals
     [pi(ih),pi((i+1)h)] partition [0,L].
  3. E S_h <= C (h/R) H  with H=(R/w)^2 A : exact worst-case ratio of the
     per-unit-square weight  h^2 * P(square is used at pitch h)  to  (h/R)(R/w)^2,
     including ridge squares, computed exactly from the 1-D probabilities.
  4. sum_h min{(h/R)H,(R/h)^3} <= C' min{H,H^{3/4}}: best constant over a grid.
  5. radii R_j = 2R - floor(R/2^j): w_j >= R/2^{j+2}, 1<=w_j<=R_j for j<J and
     R_J = 2R; the recursion z_j <= C'(1+j) + (3/4) z_{j+1} with terminal
     z_J = log(1+c R^4) stays bounded in R (evaluated numerically).
"""
import math
import sys
from fractions import Fraction

ok = True


def dyadic_ceiling(L):
    m = 1
    while m < L:
        m *= 2
    return m


# ---- 1. padding maps
for L in range(2, 400):
    m = dyadic_ceiling(L)
    pi = [(i * L) // m for i in range(m + 1)]
    sg = [-((-i * m) // L) for i in range(L + 1)]
    ok &= pi[0] == 0 and pi[m] == L and all(0 <= pi[i + 1] - pi[i] <= 1 for i in range(m))
    ok &= sg[0] == 0 and sg[L] == m and all(1 <= sg[i + 1] - sg[i] <= 2 for i in range(L))
    ok &= all(pi[sg[i]] == i for i in range(L + 1))
    ok &= m < 2 * L
print("1. padding maps pi, sigma verified for L=2..399:", ok)

# ---- 2./3. multiplicities
Rmax = 40
worst_mult = Fraction(0)
worst_ES = Fraction(0)
worst_case = None
for R in range(1, Rmax + 1):
    for w in range(1, R + 1):
        L = 2 * R + w
        m = dyadic_ceiling(L)
        ok &= m <= 6 * R
        h = 1
        while h <= m:
            lst = [(i * h * L) // m for i in range(m // h + 1)]
            # tangential partition
            nondeg = [(lst[i], lst[i + 1]) for i in range(m // h) if lst[i + 1] > lst[i]]
            ok &= nondeg[0][0] == 0 and nondeg[-1][1] == L and all(
                nondeg[k][1] == nondeg[k + 1][0] for k in range(len(nondeg) - 1))
            ok &= all(b - a <= h for a, b in nondeg)
            # normal coordinate b: relative position y - c ranges over a window; absolute y arbitrary.
            # count[t] = multiplicity of value t in the list
            count = {}
            for t in lst:
                count[t] = count.get(t, 0) + 1
            best = Fraction(0)
            # offsets c in {0..w} (relative to x_b-R-w); y relative likewise in 0..L+w
            for y in range(0, L + w + 1):
                tot = sum(count.get(y - c, 0) for c in range(w + 1))
                best = max(best, Fraction(tot, w + 1))
            worst_mult = max(worst_mult, best / (Fraction(1, h) + Fraction(1, w)))
            # 3. P(square lies in a pitch-h coarse rectangle) <= 2 normals * P(end) * E(mult)
            p_end = Fraction(2, w + 1)
            weight = h * h * 2 * p_end * best
            target = Fraction(h, R) * Fraction(R, w) ** 2
            if weight / target > worst_ES:
                worst_ES = weight / target
                worst_case = (R, w, h, m)
            h *= 2
print(f"2. tangential partition and rectangle side <= h verified: {ok}; "
      f"best constant in E(mult) <= C(1/h+1/w): C = {float(worst_mult):.4f}")
print(f"3. worst h^2 P(used at pitch h) / ((h/R)(R/w)^2) = {float(worst_ES):.4f} at (R,w,h,m)={worst_case}")

# ---- 4. the geometric sums
worst4 = 0.0
for R in [1, 2, 3, 5, 8, 16, 37, 64, 200, 1024, 10 ** 4, 10 ** 6]:
    for k in range(-40, 41):
        H = 10.0 ** (k / 4.0)
        tot = 0.0
        h = 1
        while h <= 6 * R:
            tot += min(h / R * H, (R / h) ** 3)
            h *= 2
        worst4 = max(worst4, tot / min(H, H ** 0.75))
print(f"4. sup over grid of sum_h min{{(h/R)H,(R/h)^3}} / min{{H,H^(3/4)}} = {worst4:.3f}")

# ---- 5. radii and the logarithmic recursion
worst_z0 = 0.0
for R in list(range(1, 3000)) + [10 ** 4, 10 ** 5 + 7, 2 ** 20, 2 ** 30 + 12345]:
    J = int(math.floor(math.log2(R))) + 1
    Rj = [2 * R - (R >> j) for j in range(J + 1)]
    ok &= Rj[0] == R and Rj[J] == 2 * R
    for j in range(J):
        wj = Rj[j + 1] - Rj[j]
        ok &= wj >= 1 and wj <= Rj[j] and wj * 2 ** (j + 2) >= R
    # recursion with a generous C: E_j <= d + C 2^{3j/2} E_{j+1}^{3/4}, d=0, start from all faces maximal
    C = 100.0
    logE = math.log(2.0 * 6 * (4 * R + 1) ** 4)
    for j in range(J - 1, -1, -1):
        logE = math.log(C) + 1.5 * j * math.log(2) + 0.75 * logE
    worst_z0 = max(worst_z0, logE)
print(f"5. radii conditions verified: {ok}; sup_R log E_R from the recursion with C=100, d=0: "
      f"{worst_z0:.3f} (bounded => (2))")

print("ALL COMBINATORIAL CHECKS PASS" if ok else "FAILURE")
sys.exit(0 if ok else 1)
