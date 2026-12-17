#!/usr/bin/env python3
"""M11 item 5: independent exact-rational audit of ym/reviews/purity-cube.md.

Written from the construction in sections 1-3 of the note (not a copy of the
note's own script): the repair integers D are chosen automatically from the
stated requirements, for L = 2, 3, 4, and the following are asserted:

 * A(t,s) and G(t,s) = A + K^{2ts} W are symmetric;
 * for every s the collected spectrum {x: multiplicity} has positive integer
   multiplicities, and the same holds in the other direction (same array);
 * the top level is simple for every s; for s >= L the top A-level is q with
   multiplicity q^{s-L}; for s > L the two top levels of G have ratio 1+2^{-s};
 * G(t,s) computed from the collected spectrum equals the closed formula;
 * seed purity of the four-dimensional array Z of (5) exceeds 1 - eps while
   the gap at every R > L equals log(1+2^{-R});
 * permutation symmetry and the trace property of Z on small tuples, by
   building the transfer spectrum in direction 1 explicitly for tiny sizes;
 * "one time step matters": G(L-1,L) >= q^L.

Run: python3 purity_cube_check.py
"""
import itertools
import math
from collections import defaultdict
from fractions import Fraction as F


def build(L, K, eta):
    q = K ** (2 * L + 1)
    terms = [(L, F(1), q, 1)]  # (j, d, u, D):  d * u^(t+s-j) * D^(-(t-j)(s-j))

    def base_coef(term, s):
        j, d, u, D = term
        return F(u) * F(D) ** (j - s), d * F(u * D ** j) ** (s - j)

    for k in range(L - 1, 0, -1):
        old = list(terms)
        us, ds = [], []
        for term in old:
            x, m = base_coef(term, k)
            assert x.denominator == 1 and x >= q and 0 < m < 1
            us.append(int(x))
            ds.append(1 - m)
        assert len(set(us)) == len(us), "bases at s=k must be distinct"
        lcm = 1
        for d in ds:
            lcm = lcm * d.denominator // math.gcd(lcm, d.denominator)
        D = lcm
        while True:
            ok = D > max(us)
            # new bases at s<k exceed all old bases there
            for s in range(1, k):
                old_max = max(base_coef(term, s)[0] for term in old)
                ok &= min(us) * D ** (k - s) > old_max
            seed_add = sum(d * F(u) ** (2 * L - k) * F(D) ** (-(L - k) ** 2) for d, u in zip(ds, us))
            ok &= seed_add < eta * q ** L / max(L - 1, 1)
            if ok:
                break
            D *= lcm if lcm > 1 else 2
            D *= 2 ** 8
        for d, u in zip(ds, us):
            terms.append((k, d, u, D))
    return q, terms, base_coef


def spectra(L, K, terms, base_coef, s):
    a = defaultdict(F)
    for term in terms:
        x, m = base_coef(term, s)
        a[x] += m
    specA = dict(a)
    w = defaultdict(F)
    w[F(K) ** (2 * s) * (1 + F(1, 2 ** s))] += 1
    for j in range(s):
        w[F(K) ** (2 * s) * F(1, 2 ** j)] += math.comb(s, j)
    g = defaultdict(F)
    for d in (specA, w):
        for x, m in d.items():
            g[x] += m
    return specA, dict(g)


def check(L, K, eta, smax):
    q, terms, base_coef = build(L, K, eta)

    def A(t, s):
        return sum(d * F(u) ** (t + s - j) * F(D) ** (-(t - j) * (s - j)) for (j, d, u, D) in terms)

    def W(t, s):
        return (1 + F(1, 2 ** s)) ** t + (1 + F(1, 2 ** t)) ** s - F(1, 2 ** (t * s))

    def G(t, s):
        return A(t, s) + F(K) ** (2 * t * s) * W(t, s)

    for s in range(1, smax + 1):
        specA, specG = spectra(L, K, terms, base_coef, s)
        assert all(x > 0 and m.denominator == 1 and m >= 1 for x, m in specA.items()), ("A mult", L, s)
        assert all(x > 0 and m.denominator == 1 and m >= 1 for x, m in specG.items()), ("G mult", L, s)
        topA = max(specA)
        if s >= L:
            assert topA == q and specA[topA] == q ** (s - L)
        else:
            assert topA >= q and specA[topA] == 1
        lv = sorted(specG, reverse=True)
        assert specG[lv[0]] == 1, ("simple top", L, s)
        if s > L:
            assert lv[0] / lv[1] == 1 + F(1, 2 ** s) and specG[lv[1]] == 1
        for t in range(1, smax + 1):
            assert G(t, s) == G(s, t)
            assert sum(m * x ** t for x, m in specG.items()) == G(t, s)

    assert F(1, K ** L) * W(L, L) < eta, 'note requires K^-L W(L,L) < eta'
    purity_2d = G(2 * L, L) / G(L, L) ** 2
    purity_4d = purity_2d ** (3 * L * L)
    assert G(L, L) < (1 + 2 * eta) * q ** L and G(2 * L, L) >= q ** (2 * L)
    assert G(L - 1, L) >= q ** L

    # four-dimensional array (5) on tiny tuples: symmetry and trace structure in direction 1
    def Z(n):
        val = F(1)
        for i, j in itertools.combinations(range(4), 2):
            rest = [n[h] for h in range(4) if h not in (i, j)]
            val *= G(n[i], n[j]) ** (rest[0] * rest[1])
        return val

    for n in [(1, 1, 2, 1), (2, 1, 1, 2), (1, 2, 2, 1)]:
        vals = {Z(p) for p in itertools.permutations(n)}
        assert len(vals) == 1
    # trace in direction 1 at transverse triple (1,1,2): Z(t,1,1,2) = G(t,1)^2 G(t,1)^2 G(t,2)^1 * G(1,1)^{2t} G(1,2)^{t} G(1,2)^{t}
    spec1 = spectra(L, K, terms, base_coef, 1)[1]
    spec2 = spectra(L, K, terms, base_coef, 2)[1]
    for t in (1, 2, 3):
        tr1 = sum(m * x ** t for x, m in spec1.items())
        tr2 = sum(m * x ** t for x, m in spec2.items())
        scal = G(1, 1) ** 2 * G(1, 2) ** 2  # raised to t below
        # pairs containing direction 1: (1,2):n3*n4=2, (1,3):n2*n4=2, (1,4):n2*n3=1 with transverse sides 1,1,2
        assert Z((t, 1, 1, 2)) == tr1 ** 2 * tr1 ** 2 * tr2 ** 1 * scal ** t
    return q, len(terms), purity_4d, [d for (_, _, _, d) in terms]


def main():
    for L, K, eta in ((2, 100, F(1, 100)), (3, 1000, F(1, 10 ** 8)), (4, 100, F(1, 10 ** 6))):
        smax = L + 4
        q, nterms, purity, Ds = check(L, K, eta, smax)
        one_minus = 1 - purity
        print(f"L={L} K={K} eta={float(eta):.0e}: q=K^{2*L+1}, {nterms} terms, "
              f"repair integers have {[len(str(d)) for d in sorted(set(Ds))]} digits")
        print(f"   all assertions passed for 1 <= s,t <= {smax}; 1 - purity(4D seed) = {float(one_minus):.3e} "
              f"(bound 1-(1+2eta)^(-6L^2) = {1 - (1 + 2*float(eta)) ** (-6 * L * L):.3e})")
        print("   gaps: " + ", ".join(f"R={R}: log(1+2^-{R})={math.log1p(2.0 ** -R):.5f}" for R in range(L + 1, L + 4))
              + f"   versus 1/L = {1.0 / L:.4f}")
        print(f"   equal-side purity upper bound at R=L+1: (2/3)^(3R^2) = {(2/3) ** (3 * (L + 1) ** 2):.3e}")


if __name__ == "__main__":
    main()
