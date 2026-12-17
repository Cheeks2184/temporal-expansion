#!/usr/bin/env python
"""Track M1a: position-space versus spectral formulas on the free scalar (mpmath).

Uses the spectral densities found by hand and confirmed in free_scalar_numpy.py part B:
   alpha(ds) = N sqrt(w) (3-w)^2/36 ds,  beta(ds) = N sqrt(w) w^2/30 ds,
   w = 1-4M^2/s,  N = pi / (4 (2 pi)^6),   in the convention
   <T_ab(x) T_cd(0)>_E = int dM_{ab,cd}(p) exp(-t E + i k.x),  dM as in eq. (1) of stress-power.md.

  E. shear.md eq. (2):  S(t) = int d^3x <T_12(t,x) T_12(0)>_E
        (i)   x-space Wick contraction with the Euclidean propagator (independent of any spectral formula)
        (ii)  momentum integral (1/(60 pi^2)) int k^6 exp(-2 w t)/w^2 dk
        (iii) (2 pi)^3/4 int s^{3/2} exp(-t sqrt s) beta(ds)
      and the local decay rate -S'/S -> 2M (= 2d): the upper bound m_2 <= 2d is attained.
  F. stress-power.md: C(t) = <T_00(t,0) T_00(0)>_E centred
        (i)   Wick: (1/2)[S''^2 + 3 S'^2/t^2 - 2 M^2 S'^2 + M^4 S^2]
        (ii)  2 pi int exp(-tE) B(E) dE,  B(E) = int_{[0,E^2]} (E^2-s)^{5/2} rho(ds), rho = alpha + 2 beta/3
        (iii) t^6 C(t) is decreasing; massless value 3/(2 pi^4 t^8); t^6 C -> 240 pi rho({0}).
  G. Bessel identities quoted in the two notes.
  H. massless case of U: S(t) t^5 constant (edge m_2 = 0 = d).

Run:  ~/.cache/ym-research/ym-venv/bin/python free_scalar_mpmath.py
"""
import mpmath as mp

mp.mp.dps = 20
pi = mp.pi
N = pi / (4 * (2 * pi) ** 6)


def prop(R, M):
    """Euclidean scalar propagator in 4 dimensions."""
    if M == 0:
        return 1 / (4 * pi ** 2 * R ** 2)
    return M * mp.besselk(1, M * R) / (4 * pi ** 2 * R)


def dprop(R, M, n):
    """First and second radial derivatives, in closed form (K_1' = -K_0 - K_1/x, K_0' = -K_1)."""
    if M == 0:
        return {1: -2 / (4 * pi ** 2 * R ** 3), 2: 6 / (4 * pi ** 2 * R ** 4)}[n]
    x = M * R
    K0, K1 = mp.besselk(0, x), mp.besselk(1, x)
    if n == 1:
        return M / (4 * pi ** 2) * (-M * K0 / R - 2 * K1 / R ** 2)
    if n == 2:
        return M / (4 * pi ** 2) * (M * M * K1 / R + 3 * M * K0 / R ** 2 + 6 * K1 / R ** 3)
    raise ValueError(n)


def shear_xspace(t, M):
    def integrand(r):
        R = mp.sqrt(t * t + r * r)
        S1, S2 = dprop(R, M, 1), dprop(R, M, 2)
        A = S1 / R
        Bc = (S2 - S1 / R) / R ** 2
        return 4 * pi * r ** 2 * (A * A + mp.mpf(2) / 3 * r ** 2 * A * Bc + mp.mpf(2) / 15 * r ** 4 * Bc * Bc)
    return mp.quad(integrand, [0, t, 4 * t, 20 * t + 40])


def shear_momentum(t, M):
    return mp.quad(lambda k: k ** 6 * mp.exp(-2 * mp.sqrt(k * k + M * M) * t) / (k * k + M * M), [0, 1, 10, mp.inf]) / (60 * pi ** 2)


def shear_spectral(t, M):
    if M == 0:
        f = lambda s: s ** 1.5 * mp.exp(-t * mp.sqrt(s)) * N / 30
        return (2 * pi) ** 3 / 4 * mp.quad(f, [0, 1, 100, mp.inf])
    def f(s):
        w = 1 - 4 * M * M / s
        return s ** 1.5 * mp.exp(-t * mp.sqrt(s)) * N * mp.sqrt(w) * w * w / 30
    return (2 * pi) ** 3 / 4 * mp.quad(f, [4 * M * M, 4 * M * M + 1, 100, mp.inf])


def rho_density(s, M):
    w = 1 - 4 * M * M / s if M != 0 else mp.mpf(1)
    return N * mp.sqrt(w) * ((3 - w) ** 2 / 36 + mp.mpf(2) / 3 * w * w / 30)


def C_wick(t, M):
    S0, S1, S2 = prop(t, M), dprop(t, M, 1), dprop(t, M, 2)
    return (S2 ** 2 + 3 * S1 ** 2 / t ** 2 - 2 * M * M * S1 ** 2 + M ** 4 * S0 ** 2) / 2


def C_spectral(t, M):
    # C(t) = 2 pi int rho(ds) int_{sqrt s}^inf exp(-tE) (E^2-s)^{5/2} dE = 2 pi int rho(ds) 15 z^3 K_3(z) / t^6, z = t sqrt s
    def f(s):
        z = t * mp.sqrt(s)
        return rho_density(s, M) * 15 * z ** 3 * mp.besselk(3, z)
    lo = 4 * M * M
    return 2 * pi * mp.quad(f, [lo, lo + 1, lo + 100, mp.inf]) / t ** 6


def main():
    M = mp.mpf(1)
    print("E. zero-momentum shear correlator of the free scalar, M = 1")
    for t in [mp.mpf('0.5'), mp.mpf(1), mp.mpf(3)]:
        a, b, c = shear_xspace(t, M), shear_momentum(t, M), shear_spectral(t, M)
        print(f"   t={mp.nstr(t, 3):>4}: x-space {mp.nstr(a, 15)}  momentum {mp.nstr(b, 15)}  eq.(2) {mp.nstr(c, 15)}"
              f"  rel.diff {mp.nstr(abs(a - c) / c, 3)}, {mp.nstr(abs(b - c) / c, 3)}")
    print("   local decay rate -d log S/dt (edge 2M = 2; threshold density (E-2M)^{5/2} gives 2 + 3.5/t + O(1/t^2)):")
    # rate = 2M + <eps>, eps = E - 2M, weight (E^2/4-M^2)^{5/2}/E * exp(-eps t); breakpoints scaled with 1/t
    wgt = lambda eps: ((2 * M + eps) ** 2 / 4 - M * M) ** mp.mpf('2.5') / (2 * M + eps)
    for t in [5, 10, 20, 40, 80, 320]:
        t = mp.mpf(t)
        pts = [0, 1 / t, 10 / t, 40 / t, mp.inf]
        num = mp.quad(lambda e: e * wgt(e) * mp.exp(-e * t), pts)
        den = mp.quad(lambda e: wgt(e) * mp.exp(-e * t), pts)
        rate = 2 * M + num / den
        print(f"   t={mp.nstr(t, 4):>6}: rate = {mp.nstr(rate, 12)}   rate - 3.5/t = {mp.nstr(rate - 3.5 / t, 12)}")
    print("F. centred energy-density correlator C(t) at zero spatial separation")
    prev = None
    for t in [mp.mpf('0.5'), mp.mpf(1), mp.mpf(2), mp.mpf(4), mp.mpf(8)]:
        a, b = C_wick(t, M), C_spectral(t, M)
        t6 = t ** 6 * a
        mono = '' if prev is None else ('  decreasing' if t6 < prev else '  NOT decreasing')
        prev = t6
        print(f"   M=1 t={mp.nstr(t, 3):>4}: Wick {mp.nstr(a, 15)}  spectral {mp.nstr(b, 15)}  rel.diff {mp.nstr(abs(a - b) / a, 3)}"
              f"  t^6 C = {mp.nstr(t6, 8)}{mono}")
    for t in [mp.mpf(1), mp.mpf(3)]:
        a = C_wick(t, mp.mpf(0))
        b = C_spectral(t, mp.mpf(0))
        print(f"   M=0 t={mp.nstr(t, 3)}: Wick {mp.nstr(a, 15)}  spectral {mp.nstr(b, 15)}  3/(2 pi^4 t^8) = {mp.nstr(3 / (2 * pi ** 4 * t ** 8), 15)}")
    # linear improvement  c (d_a d_b - eta_ab box) phi  on the massless field: contributes  c^2 (laplacian)^2 prop
    # at zero spatial separation; this is the "positive null contribution" with t^6 C -> const.
    t = mp.mpf(2)
    lap2 = 120 / (4 * pi ** 2 * t ** 6)         # (spatial Laplacian)^2 of 1/(4 pi^2 (t^2+r^2)) at r=0 (hand value)
    f = lambda x, y, z: 1 / (4 * pi ** 2 * (t * t + x * x + y * y + z * z))
    num = 0
    h = mp.mpf('1e-3')
    # numerical (laplacian)^2 by nested second differences
    def lap(g):
        return lambda x, y, z: (g(x + h, y, z) + g(x - h, y, z) + g(x, y + h, z) + g(x, y - h, z) + g(x, y, z + h) + g(x, y, z - h) - 6 * g(x, y, z)) / h ** 2
    num = lap(lap(f))(0, 0, 0)
    print(f"   linear improvement on the massless field: (Laplacian)^2 prop at r=0, t=2: numeric {mp.nstr(num, 10)}, 120/(4 pi^2 t^6) = {mp.nstr(lap2, 10)}  (exact t^-6 law, null atom)")

    print("G. identities quoted in the notes")
    z = mp.mpf('1.7')
    lhs = mp.quad(lambda y: mp.exp(-y) * (y * y - z * z) ** 2.5, [z, z + 5, mp.inf])
    print(f"   int_z^inf e^-y (y^2-z^2)^(5/2) dy = {mp.nstr(lhs, 15)},  15 z^3 K_3(z) = {mp.nstr(15 * z ** 3 * mp.besselk(3, z), 15)}")
    lhs = 120 * pi * mp.quad(lambda a: a * a * mp.exp(-a - z * z / (4 * a)), [0, 1, mp.inf])
    print(f"   120 pi int a^2 e^(-a - z^2/4a) da = {mp.nstr(lhs, 15)},  2 pi 15 z^3 K_3(z) = {mp.nstr(30 * pi * z ** 3 * mp.besselk(3, z), 15)}")
    s, t, r = mp.mpf('0.8'), mp.mpf('0.9'), mp.mpf('1.3')
    R = mp.sqrt(t * t + r * r)
    lhs = 4 * pi / r * mp.quadosc(lambda k: k * mp.sin(k * r) * mp.exp(-t * mp.sqrt(s + k * k)) / (2 * mp.sqrt(s + k * k)), [0, mp.inf], omega=r)
    mid = pi / 2 * mp.quad(lambda u: u ** -2 * mp.exp(-R * R / (4 * u) - s * u), [0, 1, mp.inf])
    rhs = 2 * pi * mp.sqrt(s) * mp.besselk(1, mp.sqrt(s) * R) / R
    print(f"   shell transform (shear.md): k-integral {mp.nstr(lhs, 12)}, subordination integral {mp.nstr(mid, 12)}, 2 pi sqrt(s) K_1/R {mp.nstr(rhs, 12)}")
    # bound  int u^-4 exp(-R^2/8u - s u/2) du <= C R^-6 exp(-R sqrt(s)/4): report the best constant seen
    worst = 0
    for RR in [mp.mpf('0.3'), 1, 3, 10, 30]:
        for ss in [mp.mpf('1e-6'), mp.mpf('0.01'), 1, 25]:
            val = mp.quad(lambda u: u ** -4 * mp.exp(-RR * RR / (8 * u) - ss * u / 2), [0, RR * RR / 8, mp.inf])
            worst = max(worst, val * RR ** 6 * mp.exp(RR * mp.sqrt(ss) / 4))
    print(f"   sup over a grid of R^6 e^(R sqrt(s)/4) int u^-4 e^(-R^2/8u - s u/2) du = {mp.nstr(worst, 8)}  (claim: bounded; 2*16^3 = 8192 is the hand bound)")

    print("H. massless free scalar: S(t) t^5 (spin-two density constant, edge 0)")
    for t in [mp.mpf(1), mp.mpf(4)]:
        a, c = shear_xspace(t, mp.mpf(0)), shear_spectral(t, mp.mpf(0))
        print(f"   t={mp.nstr(t, 3)}: x-space S t^5 = {mp.nstr(a * t ** 5, 12)}, eq.(2) S t^5 = {mp.nstr(c * t ** 5, 12)}, closed form 1/(80 pi^2) = {mp.nstr(1 / (80 * pi ** 2), 12)}")


if __name__ == "__main__":
    main()
