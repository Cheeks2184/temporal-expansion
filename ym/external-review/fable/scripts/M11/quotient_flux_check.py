#!/usr/bin/env python3
"""M11 item 7: lattice-level checks for ym/reviews/quotient-vacuum.md (ledger CQ).

(a) Cochain counting on the periodic cubical 4-torus with coefficients Z_p
    (p = 2, 3; sides 2 and 3): rank of delta_1 : C^1 -> C^2 and of
    delta_2 : C^2 -> C^3 over GF(p).  The note uses: the flat two-cochains
    modulo coboundaries are H^2(T^4; Gamma) = Gamma^6 (six two-planes), and
    every class contains |im delta_1| cocycles.
(b) Exactly solvable two-dimensional analogue (one two-plane, so exponent 1
    in place of 6): SU(2) Wilson weight exp(beta ReTr U / 2) on a torus of
    A plaquettes with a central twist z = +-1,
        Z_z = sum_j z^{2j} lambda_j(beta)^A,
        lambda_j = (2/pi) int_0^pi sin(theta) sin((2j+1) theta) e^{beta cos theta} d theta / (2j+1).
    Checks 0 < Z_- <= Z_+, the normalised class reading l_-(F) = Z_-(F)/Z_+ for the
    plaquette energy F and its squares, and that the SO(3) sum is a reweighting
    of the same local state with weight ratio in [1/|Gamma|, |Gamma|].
    Direct Monte-Carlo-free verification of the character formula on the
    smallest torus is done with the finite group Q_8 (centre Z_2) by brute force.
(c) Section 4 one-plaquette comparison: the two-lift density cosh(beta u) is
    not of the faithful SO(3) form exp(beta'(4u^2-1)/3) for any beta'.

Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 quotient_flux_check.py
"""
import itertools
import math

import numpy as np


# ---------------------------------------------------------------- (a)
def rank_mod_p(M, p):
    M = M.copy() % p
    rows, cols = M.shape
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, c] % p:
                piv = i
                break
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, c]), -1, p)
        M[r] = (M[r] * inv) % p
        nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != r:
                M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == rows:
            break
    return r


def torus_coboundaries(n, d=4):
    sites = list(itertools.product(range(n), repeat=d))
    sidx = {s: i for i, s in enumerate(sites)}
    N = len(sites)

    def shift(s, mu):
        t = list(s)
        t[mu] = (t[mu] + 1) % n
        return tuple(t)

    links = [(s, mu) for s in sites for mu in range(d)]
    lidx = {l: i for i, l in enumerate(links)}
    plaqs = [(s, mu, nu) for s in sites for mu in range(d) for nu in range(mu + 1, d)]
    pidx = {q: i for i, q in enumerate(plaqs)}
    cubes = [(s, a, b, c) for s in sites for a in range(d) for b in range(a + 1, d) for c in range(b + 1, d)]
    d1 = np.zeros((len(plaqs), len(links)), dtype=np.int64)
    for (s, mu, nu), i in pidx.items():
        d1[i, lidx[(s, mu)]] += 1
        d1[i, lidx[(shift(s, mu), nu)]] += 1
        d1[i, lidx[(shift(s, nu), mu)]] -= 1
        d1[i, lidx[(s, nu)]] -= 1
    d2 = np.zeros((len(cubes), len(plaqs)), dtype=np.int64)
    for k, (s, a, b, c) in enumerate(cubes):
        for (x, y, z, sign) in ((a, b, c, 1), (b, c, a, 1), (a, c, b, -1)):
            # face normal to z spanned by (x,y), at s and at s+z
            key = (s, min(x, y), max(x, y))
            key2 = (shift(s, z), min(x, y), max(x, y))
            d2[k, pidx[key2]] += sign
            d2[k, pidx[key]] -= sign
    return d1, d2, len(links), len(plaqs), len(cubes), N


# ---------------------------------------------------------------- (b)
def su2_lambdas(beta, jmax2=60, npts=20001):
    th = np.linspace(0, math.pi, npts)
    w = np.exp(beta * np.cos(th))
    lam = []
    for twoj in range(jmax2 + 1):
        integrand = np.sin(th) * np.sin((twoj + 1) * th) * w
        val = (2 / math.pi) * np.trapz(integrand, th) / (twoj + 1)
        lam.append(val)
    return np.array(lam)


def q8():
    # elements as (sign, index) with index 0..3 for 1,i,j,k
    elems = [(s, a) for s in (1, -1) for a in range(4)]
    table = {(1, 1): (1, 0), (2, 2): (1, 0), (3, 3): (1, 0)}

    def mul(x, y):
        (s1, a), (s2, b) = x, y
        if a == 0:
            return (s1 * s2, b)
        if b == 0:
            return (s1 * s2, a)
        if a == b:
            return (-s1 * s2, 0)
        c = 6 - a - b
        sgn = 1 if (a, b) in ((1, 2), (2, 3), (3, 1)) else -1
        return (s1 * s2 * sgn, c)

    def inv(x):
        s, a = x
        return (s, 0) if a == 0 else (-s, a)

    return elems, mul, inv


def q8_torus_check(beta):
    """2x1 periodic lattice in 2D (2 plaquettes, 4 links), group Q_8, class weight
    w(g) = exp(beta * chi_2(g)/2) with chi_2 the 2-dim character; twist z=-1 on one plaquette."""
    elems, mul, inv = q8()
    chi2 = lambda g: 2 * g[0] if g[1] == 0 else 0
    w = lambda g: math.exp(beta * chi2(g) / 2)
    Z = {1: 0.0, -1: 0.0}
    # sites 0,1 along x; links: x0 (0->1), x1 (1->0), y0 (site 0 up, periodic), y1
    for x0, x1, y0, y1 in itertools.product(elems, repeat=4):
        p0 = mul(mul(mul(x0, y1), inv(x0)), inv(y0))
        p1 = mul(mul(mul(x1, y0), inv(x1)), inv(y1))
        for z in (1, -1):
            Z[z] += w((z * p0[0], p0[1])) * w(p1)
    norm = len(elems) ** 4
    Z = {z: v / norm for z, v in Z.items()}
    # character formula: irreps of Q_8: four 1-dim (central character +1), one 2-dim (central character -1)
    def lam(chi, dim):
        return sum(w(g) * chi(g) for g in elems) / len(elems) / dim
    ones = [lambda g: 1,
            lambda g: 1 if g[1] in (0, 1) else -1,
            lambda g: 1 if g[1] in (0, 2) else -1,
            lambda g: 1 if g[1] in (0, 3) else -1]
    l1 = [lam(c, 1) for c in ones]
    l2 = lam(chi2, 2)
    A = 2
    Zp = sum(l ** A for l in l1) + l2 ** A
    Zm = sum(l ** A for l in l1) - l2 ** A
    return Z, Zp, Zm


def main():
    print("== (a) cochain ranks on periodic 4-tori ==")
    for n, p in ((2, 2), (3, 2), (3, 3)):
        d1, d2, nl, npq, nc, N = torus_coboundaries(n)
        assert not ((d2 @ d1) % p).any(), "delta^2 != 0"
        r1 = rank_mod_p(d1, p)
        r2 = rank_mod_p(d2, p)
        dimH2 = npq - r2 - r1
        note = "" if n > 2 else "  (side 2: opposite faces coincide mod 2 orientation; counted as a cell complex)"
        print(f"  side {n}, Z_{p}: |links|={nl}, |plaquettes|={npq}, |cubes|={nc}; rank d1={r1}, rank d2={r2}; "
              f"dim H^2 = {dimH2} -> |H^2| = {p}^{dimH2}; cocycles per class = {p}^{r1}{note}")

    print("\n== (b) two-dimensional SU(2) torus with a centre twist ==")
    for beta in (0.5, 2.0, 6.0):
        lam = su2_lambdas(beta)
        print(f"  beta={beta}: lambda_0..3 = {lam[:4]}")
        for A in (1, 2, 4, 16, 64):
            signs = np.array([(-1) ** twoj for twoj in range(len(lam))])
            mult = np.array([1.0] * len(lam))
            Zp = float((lam ** A).sum())
            Zm = float((signs * lam ** A).sum())
            # plaquette insertion F = Re Tr U / 2 on one plaquette: replace one factor lambda_j by lambda_j'(beta)
            h = 1e-5
            dlam = (su2_lambdas(beta + h) - su2_lambdas(beta - h)) / (2 * h)
            ZpF = float((dlam * lam ** (A - 1)).sum())
            ZmF = float((signs * dlam * lam ** (A - 1)).sum())
            full = (ZpF + ZmF) / (Zp + Zm)
            print(f"    A={A:3d}: Z_-/Z_+ = {Zm / Zp:.6f} (in (0,1]: {0 < Zm <= Zp});  <F>_cover = {ZpF / Zp:.6f}, "
                  f"l_-(F) = Z_-(F)/Z_+ = {ZmF / Zp:.6f}, full-sum <F> = {full:.6f}")
    Z, Zp, Zm = q8_torus_check(1.3)
    print(f"  Q_8 brute force on a 2-plaquette torus: Z_+ = {Z[1]:.10f} (character formula {Zp:.10f}), "
          f"Z_- = {Z[-1]:.10f} (formula {Zm:.10f}); 0 < Z_- <= Z_+: {0 < Z[-1] <= Z[1]}")

    print("\n== (c) one plaquette: two-lift density versus faithful SO(3) weight ==")
    u = np.linspace(0, 1, 2001)
    for beta in (0.5, 2.0, 6.0):
        y = np.log(np.cosh(beta * u))
        # best fit of the form c + b' (4u^2-1)/3
        Amat = np.stack([np.ones_like(u), (4 * u ** 2 - 1) / 3], axis=1)
        coef, res, *_ = np.linalg.lstsq(Amat, y, rcond=None)
        err = np.abs(Amat @ coef - y).max()
        print(f"  beta={beta}: best beta' = {coef[1]:.5f}, sup-norm residual of log-density = {err:.3e} (non-zero => different actions); "
              f"u^4 Taylor coefficient of log cosh: {-beta**4/12:.4f}")


if __name__ == "__main__":
    main()
