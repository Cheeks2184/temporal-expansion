"""Track M1b: independent test of the sphere bootstrap (ledger B) on the
canonical stress tensor of ONE free real scalar field in four Euclidean
dimensions, mass M (M=0 allowed).

Nothing here is imported from the project.  It checks, for the positive
control of ym/proofs/sphere.md:

  (a) r^6 C(r) nonincreasing and inequality (3)  -C'(2t) >= (3/t) C(2t);
  (b) the flux identity (4)  -C'(2t) = +-2 pi^2 t^3 int_{S^3} u.J d omega;
  (c) the actual size of the normalised third moment L(t) at all scales,
      against the claimed uniform bound 64*sqrt(2);
  (d) whether hypothesis (1) is satisfiable (q<1) and what gap bound (2)
      then returns, compared with the true gap M.

Conventions.  X = (d_0 phi, ..., d_3 phi, M phi).  Q_ab = (1/2):X^T A^{ab} X:
with A^{ab} = E_ab + E_ba - delta_ab * Id_5.  Wick:
  <Q_A(x) Q_B(y)>        = (1/2) tr(A D_xy B D_yx)
  <Q_A(x) Q_B(y) Q_C(z)> = tr(A D_xy B D_yz C D_zx)
with D_xy = <X(x) X(y)^T>.  eps_ab = (-1)^{[a=0]+[b=0]}.

Exponentials are factored out (scaled Bessel functions) so that large M*t does
not underflow:  D_xy = exp(-M|x-y|) * Ds_xy.

Run:  ~/.cache/ym-research/ym-venv/bin/python b_free_scalar.py
(single thread, pure Python + mpmath + python-flint, about a minute).
"""
import math
import sys
import mpmath as mp
from flint import arb, ctx

ctx.prec = 80

mp.mp.dps = 30
PI = math.pi


# ---------- propagator pieces (scaled by exp(+M rho)) ----------------------
def radial(M, rho, scaled=True, mpf=False):
    """Return (g, g', g'') of G(rho) = M K_1(M rho)/(4 pi^2 rho), each multiplied
    by exp(M rho) when scaled.  M = 0 gives 1/(4 pi^2 rho^2)."""
    if not mpf and M != 0:
        # fast path: Arb scaled Bessel functions (80-bit balls -> float)
        cf = 1 / (4 * PI ** 2)
        zf = float(M) * float(rho)
        za = arb(zf)
        k1 = float(za.bessel_k(1, scaled=True))
        k2 = float(za.bessel_k(2, scaled=True))
        if not scaled:
            k1, k2 = k1 * math.exp(-zf), k2 * math.exp(-zf)
        return (cf * M ** 2 * k1 / zf, -cf * M ** 3 * k2 / zf,
                cf * M ** 4 * (k1 / zf + 3 * k2 / zf ** 2))
    c = 1 / (4 * mp.pi ** 2)
    rho = mp.mpf(rho)
    if M == 0:
        g, g1, g2 = c / rho ** 2, -2 * c / rho ** 3, 6 * c / rho ** 4
    else:
        M = mp.mpf(M)
        z = M * rho
        e = mp.exp(z) if scaled else mp.mpf(1)
        k1, k2 = mp.besselk(1, z) * e, mp.besselk(2, z) * e
        g = c * M ** 2 * k1 / z
        g1 = -c * M ** 3 * k2 / z
        g2 = c * M ** 4 * (k1 / z + 3 * k2 / z ** 2)
    if mpf:
        return g, g1, g2
    return float(g), float(g1), float(g2)


def dmat(M, w, scaled=True, mpf=False):
    """5x5 matrix <X(x) X(y)^T> for w = x - y (list of 4 numbers)."""
    conv = mp.mpf if mpf else float
    w = [conv(v) for v in w]
    rho = mp.sqrt(sum(v * v for v in w)) if mpf else math.sqrt(sum(v * v for v in w))
    g, g1, g2 = radial(M, rho, scaled, mpf)
    Mv = conv(M)
    n = [v / rho for v in w]
    D = [[conv(0)] * 5 for _ in range(5)]
    for i in range(4):
        for j in range(4):
            D[i][j] = -(g2 * n[i] * n[j] + (g1 / rho) * ((1 if i == j else 0) - n[i] * n[j]))
        D[i][4] = Mv * g1 * n[i]
        D[4][i] = -Mv * g1 * n[i]
    D[4][4] = Mv * Mv * g
    return D, rho


def amat(a, b):
    A = [[0.0] * 5 for _ in range(5)]
    A[a][b] += 1.0
    A[b][a] += 1.0
    if a == b:
        for i in range(5):
            A[i][i] -= 1.0
    return A


EPS = [[(-1) ** ((a == 0) + (b == 0)) for b in range(4)] for a in range(4)]
AM = [[amat(a, b) for b in range(4)] for a in range(4)]
# S[i][j][k][l] = sum_ab eps_ab A^{ab}_{ij} A^{ab}_{kl}
S = [[[[sum(EPS[a][b] * AM[a][b][i][j] * AM[a][b][k][l]
            for a in range(4) for b in range(4))
        for l in range(5)] for k in range(5)] for j in range(5)] for i in range(5)]
SNZ = [(i, j, k, l, S[i][j][k][l]) for i in range(5) for j in range(5)
       for k in range(5) for l in range(5) if S[i][j][k][l] != 0]


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(5)) for j in range(5)] for i in range(5)]


def transpose(A):
    return [[A[j][i] for j in range(5)] for i in range(5)]


def C_scaled(M, r, mpf=False):
    """exp(+2 M r) * C(r),  C(r) = sum_ab eps_ab <Q_ab(0) Q_ab(r e)>."""
    conv = mp.mpf if mpf else float
    D, _ = dmat(M, [-r, 0, 0, 0], True, mpf)   # x = 0, y = r e, w = x - y
    Dt = transpose(D)
    # (1/2) sum S_{ij,kl} D_{jk} Dt_{li}
    return sum(conv(s) * D[j][k] * Dt[l][i] for (i, j, k, l, s) in SNZ) / 2


def C_true(M, r):
    return mp.exp(-2 * mp.mpf(M) * r) * C_scaled(M, r, mpf=True)


def uJ_scaled(M, t, theta):
    """u.J with the factor exp(-M(t + |y-z| + 2t)) removed; returns
    (value, |y-z|).  x=0, y=t u, z=2t e, u=(cos th, sin th, 0, 0)."""
    cu, su = math.cos(theta), math.sin(theta)
    y = [t * cu, t * su, 0.0, 0.0]
    z = [2 * t, 0.0, 0.0, 0.0]
    D1, _ = dmat(M, [-y[0], -y[1], 0.0, 0.0])                 # D_{x y}
    D2, r2 = dmat(M, [y[0] - z[0], y[1] - z[1], 0.0, 0.0])    # D_{y z}
    D3, _ = dmat(M, z)                                        # D_{z x}
    Au = [[cu * AM[0][0][i][j] + su * AM[1][0][i][j] for j in range(5)] for i in range(5)]
    Mm = mul(mul(D1, Au), D2)
    # sum_ab eps tr(A D1 Au D2 A D3) = sum S_{ij,kl} Mm_{jk} D3_{li}
    return sum(s * Mm[j][k] * D3[l][i] for (i, j, k, l, s) in SNZ), r2


GLN = 12


def gauss_legendre(n):
    xs, ws = [], []
    for i in range(1, n + 1):
        x = math.cos(PI * (i - 0.25) / (n + 0.5))
        for _ in range(100):
            p0, p1 = 1.0, x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp
            x -= dx
            if abs(dx) < 1e-16:
                break
        xs.append(x)
        ws.append(2 / ((1 - x * x) * dp * dp))
    return xs, ws


GX, GW = gauss_legendre(GLN)


def sphere_moments(M, t, panels=48):
    """Return (int u.J d omega, int |u.J| d omega) with exponentials scaled by
    exp(+4 M t), i.e. relative to exp(-M t) exp(-M t) exp(-2 M t).
    d omega = (2/pi) sin^2(theta) d theta on [0, pi].  Graded mesh towards
    theta = 0 where the integrand concentrates when M t is large."""
    width = PI if M == 0 else min(PI, 8.0 / math.sqrt(max(M * t, 1e-12)))
    edges = [0.0] + [width * (k / panels) for k in range(1, panels + 1)]
    if width < PI:
        edges += [width + (PI - width) * (k / panels) for k in range(1, panels + 1)]
    signed = absolute = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        h = (hi - lo) / 2
        for x, w in zip(GX, GW):
            th = lo + h * (x + 1)
            val, r2 = uJ_scaled(M, t, th)
            damp = math.exp(-M * (r2 - t))        # exp(-M(|y-z| - t)) <= 1
            f = val * damp * (2 / PI) * math.sin(th) ** 2 * h * w
            signed += f
            absolute += abs(f)
    return signed, absolute


def report(M, ts):
    print(f"\n=== mass M = {M} ===")
    print(f"{'t':>9} {'t^8 C(t)':>13} {'(2t)^6C(2t) ratio':>18} {'(3)ratio':>10} "
          f"{'Ward ratio':>12} {'L(t)':>10} {'L lower':>10}")
    rows = []
    prev6 = None
    for t in ts:
        Ct = C_true(M, t)
        C2 = C_true(M, 2 * t)
        dC2 = mp.diff(lambda r: C_true(M, r), 2 * t)
        ineq3 = -dC2 / (3 * C2 / t)                       # must be >= 1
        r6 = (2 * t) ** 6 * C2
        signed, absolute = sphere_moments(M, t)
        # scaled normalisation: C(t) sqrt(C(2t)) * exp(4 M t)
        norm = float(C_scaled(M, t, True) * mp.sqrt(C_scaled(M, 2 * t, True)))
        L = absolute / norm
        # Ward: -C'(2t) = +-2 pi^2 t^3 * signed * exp(-4Mt)
        ward = float(-dC2 * mp.exp(4 * mp.mpf(M) * t)) / (2 * PI ** 2 * t ** 3 * signed)
        Llow = float(-dC2 / (2 * mp.pi ** 2 * t ** 3 * Ct * mp.sqrt(C2)))
        mono = "" if prev6 is None else f"{float(r6 / prev6):.6f}"
        prev6 = r6
        rows.append((t, float(t ** 8 * Ct), L))
        print(f"{t:9.4f} {float(t**8*Ct):13.6e} {mono:>18} {float(ineq3):10.5f} "
              f"{ward:12.8f} {L:10.6f} {Llow:10.6f}")
    return rows


def bootstrap(M, t0, K, k=0):
    """q of (1) and the gap bound (2) of sphere.md."""
    q = 2 ** (8 + 2 * k) * (2 * mp.pi ** 2 * K / 3) ** 2 * t0 ** 8 * C_true(M, t0)
    return q, (-mp.log(q) / (2 * t0) if q < 1 else None)


if __name__ == "__main__":
    # dyadic ladder plus intermediate scales, in units 1/M
    ts = [2.0 ** n for n in range(-7, 8)]
    rows = report(1.0, ts)
    Lsup_dyadic = max(L for _, _, L in rows)
    fine = [10 ** (e / 8) for e in range(-16, 17)]
    Lfine = []
    for t in fine:
        _, absolute = sphere_moments(1.0, t)
        norm = float(C_scaled(1.0, t, True) * mp.sqrt(C_scaled(1.0, 2 * t, True)))
        Lfine.append(absolute / norm)
    Lsup = max(Lsup_dyadic, max(Lfine))
    print(f"\nsup of L over dyadic ladder: {Lsup_dyadic:.6f};"
          f" over 33 log-spaced t in [0.01,100]: {max(Lfine):.6f}")
    print(f"claimed uniform bound 64*sqrt(2) = {64*math.sqrt(2):.4f}")

    # fine monotonicity scan of r^6 C(r)
    grid = [10 ** (e / 40) for e in range(-120, 81)]
    vals = [grid[i] ** 6 * C_true(1.0, grid[i]) for i in range(len(grid))]
    print("r^6 C(r) nonincreasing on 201 log-spaced r in [1e-3,1e2]:",
          all(vals[i + 1] <= vals[i] for i in range(len(vals) - 1)))
    r8 = [grid[i] ** 8 * C_true(1.0, grid[i]) for i in range(len(grid))]
    print("r^8 C(r) nonincreasing on the same grid:",
          all(r8[i + 1] <= r8[i] for i in range(len(r8) - 1)),
          f"  r^8 C -> {float(r8[0]):.6e} as r->0")

    print("\nHypothesis (1) and bound (2) for the massive free scalar (true gap M = 1,"
          " stress edge 2):")
    print(f"{'t0':>7} {'K used':>10} {'q':>14} {'bound (2)':>12} {'bound/M':>9}")
    for label, K in (("actual sup L", Lsup), ("64*sqrt2", 64 * math.sqrt(2))):
        for t0 in (1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 40, 80):
            q, gap = bootstrap(1.0, t0, K)
            g = "fails (q>=1)" if gap is None else f"{float(gap):.6f}"
            print(f"{t0:7.1f} {K:10.4f} {float(q):14.6e} {g:>12} "
                  f"{'' if gap is None else f'{float(gap):.4f}':>9}   [{label}]")

    rows0 = report(0.0, [2.0 ** n for n in range(-3, 4)])
    L0 = rows0[0][2]
    c0 = rows0[0][1]
    q0 = 2 ** 8 * (2 * PI ** 2 * L0 / 3) ** 2 * c0
    print(f"\nmassless: L = {L0:.6f} (scale independent), t^8 C = {c0:.6e},"
          f" smallest possible q = {q0:.4f} (theorem forces q >= 1)")
