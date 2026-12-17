#!/usr/bin/env python3
"""M11 item 1: independent check of ym/reviews/scan-entropy.md (latent 3-label model).

Model: labels x in {0,+,-}^3, height h(x)=M if both signs occur else #nonzero,
pi(x) = t^h(x)/Z.  Claims checked:

 (a) exact rational arithmetic: every move of the six-step cycle has heat-bath
     probability exactly 1/3 and every cycle state has probability t^M/Z;
     each single-colour heat bath picks label 0 with probability >= 1/3.
 (b) static factorisation D(nu) <= C sum_i E_i(nu) for small t with the
     prescribed C (r = 3 - 1/C), tested in the dual Brascamp-Lieb form
        E_pi prod_i f_i(x_{-i}) <= prod_i ||f_i||_{L^r(pi_{-i})}
     by monotone alternating maximisation from many starts (numerical
     evidence, not a certificate), and in the entropy form on point masses
     and random tilts.  Also shows the inequality FAILS for larger t, so the
     smallness of t is a real condition.
 (c) the 2->4 norm of s sweeps of the systematic scan: indicator lower bound
     and the claimed bound 3^{-3s} p^{-1/4}; also a random-scan comparison.

Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scan_entropy_check.py
"""
import itertools
import sys
from fractions import Fraction

import numpy as np

LAB = (0, 1, -1)
STATES = list(itertools.product(LAB, repeat=3))
IDX = {x: k for k, x in enumerate(STATES)}


def height(x, M):
    if 1 in x and -1 in x:
        return M
    return sum(1 for a in x if a != 0)


def law(t, M, exact=False):
    if exact:
        w = [Fraction(t) ** height(x, M) for x in STATES]
        Z = sum(w)
        return [a / Z for a in w]
    w = np.array([float(t) ** height(x, M) for x in STATES])
    return w / w.sum()


def kernel(pi, i, exact=False):
    """Heat-bath kernel resampling colour i (rows: from, cols: to)."""
    n = len(STATES)
    K = [[Fraction(0)] * n for _ in range(n)] if exact else np.zeros((n, n))
    for x in STATES:
        fibre = [x[:i] + (a,) + x[i + 1:] for a in LAB]
        tot = sum(pi[IDX[y]] for y in fibre)
        for y in fibre:
            K[IDX[x]][IDX[y]] = pi[IDX[y]] / tot
    return K


# ---------------------------------------------------------------- (a) exact
def check_cycle_exact():
    print("== (a) exact rational check of the cycle ==")
    M, t = 7, Fraction(1, 10)
    pi = law(t, M, exact=True)
    Ks = [kernel(pi, i, exact=True) for i in range(3)]
    cyc = [(-1, 1, -1), (1, 1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1), (-1, 1, 1), (-1, 1, -1)]
    order = [0, 1, 2, 0, 1, 2]
    ok = True
    for a, b, i in zip(cyc[:-1], cyc[1:], order):
        p = Ks[i][IDX[a]][IDX[b]]
        ok &= (p == Fraction(1, 3))
        print(f"  colour {i+1}: {a} -> {b}  prob = {p}")
    Z = sum(Fraction(t) ** height(x, M) for x in STATES)
    print("  all moves exactly 1/3:", ok)
    print("  every cycle state has prob t^M/Z:", all(pi[IDX[x]] == t ** M / Z for x in cyc))
    print("  Z == 1+6t+6t^2+2t^3+12t^M:", Z == 1 + 6 * t + 6 * t ** 2 + 2 * t ** 3 + 12 * t ** M)
    mn = min(Ks[i][IDX[x]][IDX[x[:i] + (0,) + x[i + 1:]]] for i in range(3) for x in STATES)
    print("  min over states/colours of P(update picks label 0) =", mn, ">= 1/3:", mn >= Fraction(1, 3))
    # reversed order also has a cycle
    cyc_r = [(-1, 1, -1), (-1, 1, 1), (-1, -1, 1), (1, -1, 1), (1, -1, -1), (1, 1, -1), (-1, 1, -1)]
    order_r = [2, 1, 0, 2, 1, 0]
    okr = all(Ks[i][IDX[a]][IDX[b]] == Fraction(1, 3) for a, b, i in zip(cyc_r[:-1], cyc_r[1:], order_r))
    print("  reversed scan order 3,2,1 also has a 1/3-cycle:", okr)


# ------------------------------------------------- (b) Brascamp-Lieb constant
def marg_tables(pi):
    """P[k] as 3x3x3 tensor, and exterior marginals m_i (3x3)."""
    P = pi.reshape(3, 3, 3)
    return P, [P.sum(axis=i) for i in range(3)]


def bl_value(P, m, f, r):
    val = np.einsum('abc,bc,ac,ab->', P, f[0], f[1], f[2])
    nrm = [(m[i] * f[i] ** r).sum() ** (1.0 / r) for i in range(3)]
    return val / (nrm[0] * nrm[1] * nrm[2])


def bl_sup(pi, r, rng, starts=400, iters=4000, tol=1e-15):
    P, m = marg_tables(pi)
    best, bestf = 0.0, None
    inits = []
    # structured starts: constants, exterior atoms, pairs of atoms
    inits.append([np.ones((3, 3))] * 3)
    for x in STATES:
        k = [LAB.index(a) for a in x]
        f = []
        for i in range(3):
            g = np.full((3, 3), 1e-6)
            ext = [k[j] for j in range(3) if j != i]
            g[ext[0], ext[1]] = 1.0
            f.append(g)
        inits.append(f)
        f2 = [g + 1.0 for g in f]
        inits.append(f2)
    for _ in range(starts):
        scale = rng.choice([0.1, 1.0, 5.0, 20.0])
        inits.append([np.exp(scale * rng.standard_normal((3, 3))) for _ in range(3)])
    for f in inits:
        f = [g.copy() for g in f]
        prev = 0.0
        for _ in range(iters):
            g0 = np.einsum('abc,ac,ab->bc', P, f[1], f[2])
            f[0] = (g0 / m[0]) ** (1.0 / (r - 1))
            g1 = np.einsum('abc,bc,ab->ac', P, f[0], f[2])
            f[1] = (g1 / m[1]) ** (1.0 / (r - 1))
            g2 = np.einsum('abc,bc,ac->ab', P, f[0], f[1])
            f[2] = (g2 / m[2]) ** (1.0 / (r - 1))
            for i in range(3):
                f[i] = f[i] / (m[i] * f[i] ** r).sum() ** (1.0 / r)
            v = np.einsum('abc,bc,ac,ab->', P, f[0], f[1], f[2])
            if abs(v - prev) < tol * max(1.0, v):
                break
            prev = v
        if v > best:
            best, bestf = v, [g.copy() for g in f]
    return best, bestf


def entropy_form(pi, C, rng, trials=20000):
    """max over tested tilts nu of D(nu) - C sum_i E_i(nu)  (should be <= 0)."""
    P, m = marg_tables(pi)
    worst = -np.inf

    def gap(nu):
        N = nu.reshape(3, 3, 3)
        with np.errstate(divide='ignore', invalid='ignore'):
            D = np.nansum(np.where(N > 0, N * np.log(N / P), 0.0))
            s = 0.0
            for i in range(3):
                Ni = N.sum(axis=i)
                Di = np.nansum(np.where(Ni > 0, Ni * np.log(Ni / m[i]), 0.0))
                s += D - Di
        return D - C * s, D, s

    for k in range(27):
        nu = np.zeros(27)
        nu[k] = 1.0
        worst = max(worst, gap(nu)[0])
    for _ in range(trials):
        sc = rng.choice([0.3, 1.0, 3.0, 10.0, 30.0])
        nu = np.exp(sc * rng.standard_normal(27))
        if rng.random() < 0.5:  # tilt of pi rather than of uniform
            nu = nu * pi
        nu /= nu.sum()
        worst = max(worst, gap(nu)[0])
    return worst


def check_factorisation():
    print("\n== (b) static factorisation with prescribed C (dual BL form) ==")
    rng = np.random.default_rng(20261217)
    for C in (2.0, 1.25, 1.1, 1.05):
        r = 3.0 - 1.0 / C
        M = int(np.floor(max(3, 2.0 / (r - 2.0)) + 1e-9)) + 1
        print(f"  C={C}  r={r:.6f}  M={M}  (need M > max(3, 2/(r-2)) = {max(3, 2/(r-2)):.4f})")
        for t in (0.5, 0.3, 0.2, 0.1, 0.05, 0.02, 0.01, 0.003, 0.001):
            pi = law(t, M)
            sup, _ = bl_sup(pi, r, rng, starts=120)
            ent = entropy_form(pi, C, rng, trials=4000)
            print(f"    t={t:<6}  BL sup ~ {sup:.12f}  (holds iff <=1)   max tested [D - C*sum E_i] = {ent:+.3e}")
    # M too small: the atom test must fail for small t
    C = 1.25
    r = 3 - 1 / C
    Mbad = 6  # need M > 10
    print(f"  control: C={C}, r={r}, M={Mbad} violates M>2/(r-2)={2/(r-2):.1f}")
    for t in (0.1, 0.01, 0.001):
        pi = law(t, Mbad)
        sup, _ = bl_sup(pi, r, rng, starts=60)
        print(f"    t={t:<6}  BL sup ~ {sup:.6f}")


# --------------------------------------------------- (c) 2->4 norm of the scan
def norm_2_to_4(Pm, pi, rng, starts=60, iters=3000):
    """Numerical lower estimate of sup ||P f||_4 / ||f||_2 over f>=0 (power-type iteration)."""
    best = 0.0
    n = len(pi)
    inits = [np.eye(n)[k] + 1e-9 for k in range(n)] + [np.exp(rng.standard_normal(n)) for _ in range(starts)]
    for f in inits:
        f = f / np.sqrt((pi * f * f).sum())
        prev = 0.0
        for _ in range(iters):
            g = Pm @ f
            val = ((pi * g ** 4).sum()) ** 0.25
            # gradient step of ||Pf||_4^4 on the L2(pi) sphere: f <- P^* (Pf)^3
            f = (Pm.T @ (pi * g ** 3)) / pi
            f = f / np.sqrt((pi * f * f).sum())
            if abs(val - prev) < 1e-14 * max(1.0, val):
                break
            prev = val
        best = max(best, val)
    return best


def check_norm():
    print("\n== (c) 2->4 norm of s sweeps (latent chain) ==")
    rng = np.random.default_rng(7)
    C = 2.0
    r = 3 - 1 / C
    M = 5
    start = IDX[(-1, 1, -1)]
    for t in (0.05, 0.01, 0.002):
        pi = law(t, M)
        Ks = [np.array(kernel(pi, i)) for i in range(3)]
        sweep = Ks[0] @ Ks[1] @ Ks[2]  # transitions: colour 1 first
        rs = (Ks[0] + Ks[1] + Ks[2]) / 3.0
        p = pi[start]
        print(f"  C={C} M={M} t={t}: p = t^M/Z = {p:.3e}")
        for s in (1, 2, 3, 4, 6):
            Ps = np.linalg.matrix_power(sweep, s)
            end = start  # 3s moves: cycle has period 6 = two sweeps; target = state after 3s moves
            cyc = [(-1, 1, -1), (1, 1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1), (-1, 1, 1)]
            end = IDX[cyc[(3 * s) % 6]]
            f = np.zeros(27)
            f[end] = 1.0
            g = Ps @ f
            ratio_ind = ((pi * g ** 4).sum()) ** 0.25 / np.sqrt(pi[end])
            claimed = 3.0 ** (-3 * s) * p ** (-0.25)
            est = norm_2_to_4(Ps, pi, rng, starts=20)
            print(f"    s={s}: P^s(start,end)={Ps[start, end]:.6e} (3^-3s={3.0**(-3*s):.6e})  "
                  f"indicator ratio={ratio_ind:.4f}  claimed lower bd={claimed:.4f}  numeric 2->4 norm>={est:.4f}")
        # random scan comparison: stays in the 12-state conflict set w.p. >= 1/3 per step for type (a)
        j = 9
        Rj = np.linalg.matrix_power(rs, j)
        conf = np.array([1.0 if (1 in x and -1 in x) else 0.0 for x in STATES])
        g = Rj @ conf
        ratio = ((pi * g ** 4).sum()) ** 0.25 / np.sqrt((pi * conf).sum())
        print(f"    random scan, {j} single updates (=3 sweeps' worth), conflict-set indicator ratio = {ratio:.4f}")


if __name__ == "__main__":
    np.set_printoptions(precision=6, suppress=True)
    check_cycle_exact()
    check_factorisation()
    check_norm()
    sys.exit(0)
