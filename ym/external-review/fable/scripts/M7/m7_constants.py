#!/usr/bin/env python3
"""Track M7: independent recomputation of the constants in ym/reviews/lsi-claim.md
section 4 and ym/proofs/star-band.md.

numpy only.  Run:  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 m7_constants.py

What is computed (all for the Wilson plaquette function s(Y) = 1 - Re Tr(Y)/n on SU(n)):
  A_n   = 6 s(z) = 6(1-cos(2pi/n)) = 12 sin^2(pi/n)      star action
  m_n   = n cos(2pi/n) - (n-2) cos(pi/(n-2))             n * (one-plaquette barrier from z)
  delta = pi - pi/(n-2) - 2pi/n
  J_n   = min_{0<=g<=delta} d_+(g) + 4(1-cos((delta-g)/4))   (exact, by dense grid)
  b_n   = 11 n^2/(12 pi^2)                               beta / log D on the one-loop trajectory
  xi_n  = b_n A_n = 11 (sin(pi/n)/(pi/n))^2
  exponents  b m_n/n   (eq. (3)),   b (m_n+4J_n)/n   (eq. (3a)),   6 b m_n/n (single-link saddle,
             an UPPER bound on any Arrhenius exponent obtainable from this well)
  eta_n = inf over closure(B) of (s(Y)-s(z))/s(z^{-1}Y)  (random + structured search; upper estimate
          of the true infimum, so "eta_n >= 1/4" is only supported, not proved, by this script)
It also brute-force tests the angular inequalities used in the proof on random points of closure(B).
"""
import math
import numpy as np

rng = np.random.default_rng(20261217)
pi = math.pi


def consts(n):
    a = 2 * pi / n
    bst = pi / (n - 2)
    r = pi - bst
    delta = r - a
    m = n * math.cos(a) - (n - 2) * math.cos(bst)
    g = np.linspace(0.0, delta, 2_000_001)
    dplus = n * math.cos(a) - np.cos(a + g) - (n - 1) * np.cos(a - g / (n - 1))
    tot = dplus + 4 * (1 - np.cos((delta - g) / 4))
    k = int(np.argmin(tot))
    J = float(tot[k])
    b = 11 * n * n / (12 * pi * pi)
    A = 6 * (1 - math.cos(a))
    xi = b * A
    return dict(n=n, a=a, bst=bst, r=r, delta=delta, m=m, J=J, gmin=float(g[k]), b=b, A=A, xi=xi,
                dplus_monotone=bool(np.all(np.diff(dplus) >= -1e-13)),
                dplus_end=float(dplus[-1]))


def sample_Bbar(n, N, boundary=False):
    """Random eigenangle vectors in closure(B): |theta_i| <= r, sum = 2 pi.
    If boundary, force one coordinate to +r or -r."""
    c = consts(n)
    r, a = c['r'], c['a']
    out = []
    while len(out) < N:
        # mixture of scales so that both the neighbourhood of z and the far region are sampled
        scale = rng.choice([0.02, 0.1, 0.3, 1.0, 3.0])
        u = rng.normal(size=n) * scale
        u -= u.mean()
        th = a + u
        if boundary:
            j = rng.integers(n)
            sgn = rng.choice([1.0, -1.0], p=[0.8, 0.2])
            th[j] = sgn * r
            # re-centre the others to restore the sum
            others = [i for i in range(n) if i != j]
            th[others] += (2 * pi - th.sum()) / (n - 1)
        if np.all(np.abs(th) <= r + 1e-15) and abs(th.sum() - 2 * pi) < 1e-12:
            out.append(th)
    return np.array(out)


def gamma_rel(th, a):
    """max absolute principal angle of z^{-1}U"""
    u = (th - a + pi) % (2 * pi) - pi
    return np.max(np.abs(u), axis=-1)


def check_inequalities(n, N=200000):
    c = consts(n)
    a, r, m, delta = c['a'], c['r'], c['m'], c['delta']
    th = sample_Bbar(n, N)
    cs = np.cos(th).sum(axis=1)
    viol_A = float(np.max(cs - n * math.cos(a)))                      # Claim A: <= 0
    thb = sample_Bbar(n, N, boundary=True)
    csb = np.cos(thb).sum(axis=1)
    viol_B = float(np.max(csb - (n - 2) * math.cos(c['bst'])))        # Claim B: <= 0
    # excess >= d_+(min(gamma, delta))
    g = np.minimum(gamma_rel(th, a), delta)
    dplus = n * math.cos(a) - np.cos(a + g) - (n - 1) * np.cos(a - g / (n - 1))
    excess = n * math.cos(a) - cs
    viol_d = float(np.max(dplus - excess))                             # <= 0
    # eta: (s(Y)-s(z))/s(z^{-1}Y) = excess / sum(1-cos(u))
    u = th - a
    den = (1 - np.cos(u)).sum(axis=1)
    mask = den > 1e-9
    eta_rand = float(np.min(excess[mask] / den[mask]))
    # structured family: one angle at a+g, others equal (the extremal family of the proof)
    gg = np.linspace(1e-4, delta, 200001)
    ex = n * math.cos(a) - np.cos(a + gg) - (n - 1) * np.cos(a - gg / (n - 1))
    de = (1 - np.cos(gg)) + (n - 1) * (1 - np.cos(gg / (n - 1)))
    eta_fam = float(np.min(ex / de))
    # two-level family: k angles at a+g (g<=delta), n-k at a - k g/(n-k)
    eta_two = 1e9
    for k in range(1, n):
        low = a - k * gg / (n - k)
        ok = low >= -r
        ex2 = n * math.cos(a) - k * np.cos(a + gg[ok]) - (n - k) * np.cos(low[ok])
        de2 = k * (1 - np.cos(gg[ok])) + (n - k) * (1 - np.cos(k * gg[ok] / (n - k)))
        eta_two = min(eta_two, float(np.min(ex2 / de2)))
    return viol_A, viol_B, viol_d, min(eta_rand, eta_fam, eta_two), math.cos(a)


def main():
    print("== constants ==")
    hdr = ("n", "A_n=6s(z)", "m_n", "delta", "J_n(exact)", "argmin g", "b_n", "xi_n",
           "b*m/n (3)", "b(m+4J)/n (3a)", "6b*m/n (saddle)")
    print(" ".join(f"{h:>15s}" for h in hdr))
    rows = {}
    for n in list(range(5, 21)) + [30, 50, 100]:
        c = consts(n)
        rows[n] = c
        e3 = c['b'] * c['m'] / n
        e3a = c['b'] * (c['m'] + 4 * c['J']) / n
        e6 = 6 * c['b'] * c['m'] / n
        print(f"{n:15d} {c['A']:15.6f} {c['m']:15.6f} {c['delta']:15.6f} {c['J']:15.6f} "
              f"{c['gmin']:15.6f} {c['b']:15.6f} {c['xi']:15.6f} {e3:15.6f} {e3a:15.6f} {e6:15.6f}")
        assert c['dplus_monotone'] and abs(c['dplus_end'] - c['m']) < 1e-9
    print()
    print("n=4 control: m_4 =", 4 * math.cos(pi / 2) - 2 * math.cos(pi / 2), " cos(2pi/4) =", round(math.cos(pi / 2), 15))
    print("n=3 control: cos(2pi/3) =", math.cos(2 * pi / 3), "(negative: z is a local MAX of s, no well)")
    print()
    print("== the document's loose bounds at n=10 ==")
    c = rows[10]
    print("m_10 =", c['m'], "(claimed > 0.699)")
    print("delta_10 =", c['delta'], " 27pi/40 =", 27 * pi / 40, "(claimed > 2.12)")
    print("J_10 exact =", c['J'], "(claimed > 0.364)")
    print("110*(0.699+4*0.364) =", 110 * (0.699 + 4 * 0.364), " 24 pi^2 =", 24 * pi * pi)
    print("exponent with loose bounds 237.05/(12 pi^2) =", 237.05 / (12 * pi * pi))
    print("exponent with exact J_10 =", c['b'] * (c['m'] + 4 * c['J']) / 10)
    print("xi_5 =", rows[5]['xi'], " xi_10 =", rows[10]['xi'], " (claimed > 9.6 and > 10.64)")
    print("44/pi^2 =", 44 / pi ** 2, "(the n->... lower bound quoted in bare-star-information is for sinc>=2/pi)")
    h = 1.3
    for n in (10, 11):
        a = 2 * pi / n
        lb = math.cos(a) * (0.5 - h * h / 24 + (1 / (n - 1)) * (0.5 - h * h / (24 * (n - 1) ** 2))) - math.sin(a) * h / 6
        print(f"n={n}: Taylor lower bound for d_+(g)/g^2 on [0,1.3] = {lb:.6f} (claimed > 0.26)")
    a = pi / 6
    print("n>=12 (a<=pi/6, last term dropped):", math.cos(a) * (0.5 - h * h / 24) - math.sin(a) * h / 6)
    print("0.26*0.118*2.12^2/0.378 =", 0.26 * 0.118 * 2.12 ** 2 / 0.378, " 0.26*h^2 =", 0.26 * h * h)
    print("1/8 - pi^2/1536 =", 1 / 8 - pi ** 2 / 1536)
    print()
    print("== star-band constants (n>=10: eta=1/4, l=8.2, h=8.4) ==")

    def F(u):
        return (u - math.sin(u)) / (1 - math.cos(u))
    for n, ub in ((10, 2.23), (11, 2.23), (12, 2.45), (14, 2.45), (15, pi), (100, pi)):
        c = rows.get(n) or consts(n)
        a = c['a']
        print(f"n={n}: r-alpha={c['delta']:.5f} (<{ub:.2f}), F(ub)={F(ub):.5f}, "
              f"cos a - sin a F(ub) = {math.cos(a) - math.sin(a) * F(ub):.5f} (need >= 0.25)")
    print("eta*l =", 0.25 * 8.2, "  xi_10-(1-eta)h =", rows[10]['xi'] - 0.75 * 8.4)
    print()
    print("== brute-force test of the angular inequalities (random points of closure(B)) ==")
    print(f"{'n':>4s} {'max viol A':>12s} {'max viol B':>12s} {'max viol d+':>12s} {'eta_n (est)':>12s} {'cos a':>8s}")
    for n in (5, 6, 7, 8, 9, 10, 11, 12, 15, 20):
        vA, vB, vd, eta, ca = check_inequalities(n)
        print(f"{n:4d} {vA:12.3e} {vB:12.3e} {vd:12.3e} {eta:12.5f} {ca:8.5f}")
    print("(violations <= 0 up to rounding mean the inequality held on every sample)")
    print()
    print("== how large must D be before the n=10 statement 'gap < D^-2' has any content? ==")
    n = 10
    c = rows[n]
    d0 = 2 * n * n
    p = 11 * d0 + 2
    for label, expo in (("loose (document) 2.0015", 237.05 / (12 * pi * pi)),
                        ("exact J_10", c['b'] * (c['m'] + 4 * c['J']) / n)):
        # need (b log D)^p * D^(-expo) < D^-2, ignoring C_n:  (expo-2) x > p log(b x),  x = log D
        eps = expo - 2
        x = 10.0
        for _ in range(200):
            x = p * math.log(c['b'] * x) / eps
        print(f"{label}: margin {eps:.5f}; beta^{p} prefactor is beaten only for log D > {x:.4g} "
              f"(D > 10^{x / math.log(10):.4g}), ignoring C_n")
    K = 2 * 4 ** (3 * d0)
    print(f"star-band K_n = 2*eta^(-3 d0) = 2*4^{3 * d0}: log K_n = {math.log(2) + 3 * d0 * math.log(4):.2f}; "
          f"c < (a_*-a)/log K_n = {(237.05 / (12 * pi * pi) - 2.0005) / (math.log(2) + 3 * d0 * math.log(4)):.3e}; "
          f"degree >= 1 needs log D > {1 / ((237.05 / (12 * pi * pi) - 2.0005) / (math.log(2) + 3 * d0 * math.log(4))):.3e}")


if __name__ == "__main__":
    main()
