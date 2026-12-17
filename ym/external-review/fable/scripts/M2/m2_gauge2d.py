#!/usr/bin/env python3
"""Track M2: gauge-theory controls for the thermal / purity hypotheses.

Run (mpmath venv):  ~/.cache/ym-research/ym-venv/bin/python m2_gauge2d.py

(a) Exactly solvable confining gauge theory: SU(2) Wilson lattice gauge theory
    in two dimensions on a periodic M x N lattice.  With weight
    exp((beta/2) Re tr U_p) per plaquette, the character expansion gives
        Z(M, N) = c_0^(MN) * sum_j a_j^(M N),   a_j = I_{2j+1}(beta)/I_1(beta),
    j = 0, 1/2, 1, ...   The transfer matrix on a ring of N links acts on
    class functions of the holonomy; its normalised eigenvalues are a_j^N,
    each simple.  Every hypothesis can be evaluated in closed form:
        purity analogue P_2(n) = sum_j a_j^(4 n^2) / (sum_j a_j^(2 n^2))^2,
        X_b(L)  = log sum_j a_j^(L b),
        Y(b, n) = X_b + X_{2n-b} - 2 X_n  (ring of n links).
    The model has no local excitations (correlations of local gauge-invariant
    observables are ultralocal); the transfer gap is the flux-tube energy.

(b) Leading-order strong-coupling estimate in four dimensions (SU(2),
    u = a_{1/2}(beta)): the only surfaces that survive in
    F(n) = 2 log Z(n,2n,2n,2n) - log Z(2n,2n,2n,2n) at leading order are
    1x1 tubes winding the short direction (4n plaquettes, 3 orientations,
    (2n)^3 positions), so F(n) ~ 2 * 3 * (2n)^3 * u^(4n).  HEURISTIC: this
    is the first term of a cluster expansion that I did not control here.
"""
from mpmath import mp, mpf, besseli, log, exp, ceil

mp.dps = 30
S2 = mpf("0.750849825686")          # 2D threshold from m2_constants.py
S4 = mpf("0.94230552358628")


def a_list(beta, jmax=60):
    i1 = besseli(1, beta)
    return [besseli(k + 1, beta) / i1 for k in range(jmax)]   # k = 2j


def powsum(a, e):
    return sum(x ** e for x in a)


def P2(a, n):
    return powsum(a, 4 * n * n) / powsum(a, 2 * n * n) ** 2


print("== (a) 2D SU(2) Wilson lattice gauge theory on a torus")
for beta in (1, 4, 16, 64, 256):
    a = a_list(mpf(beta))
    sigma = -log(a[1])                     # string tension per plaquette, lattice units
    n = 1
    while P2(a, n) < S2:
        n += 1
    row = " ".join(f"{float(P2(a, m)):.4f}" for m in (1, 2, 4, 8, 16))
    print(f"   beta={beta:4d}: a_1/2={float(a[1]):.5f} sigma={float(sigma):.5f}  P_2(n=1,2,4,8,16)= {row}"
          f"  first n with P_2 >= S_*^(2): {n}  (sigma n^2 = {float(sigma * n * n):.3f})")
print("   sigma*n^2 at the threshold stays of order one as beta grows (n is rounded up to an integer): the seed is a fixed-physical-area condition.")
print("   LP / TF on a ring of L links (a = 1), b = ceil(c log L), beta = 4:")
a = a_list(mpf(4))
for c in (0.5, 2.0):
    for L in (8, 32, 128):
        b = int(ceil(c * log(L)))
        Xb = log(powsum(a, L * b))
        Y = Xb + log(powsum(a, L * (2 * L - b))) - 2 * log(powsum(a, L * L))
        print(f"     c={c} L={L:4d} b={b:2d}: X_b = {mp.nstr(Xb, 6)}  Y = {mp.nstr(Y, 6)}")

print("== (b) 4D SU(2) strong coupling, leading order (heuristic): F(n) ~ 48 n^3 u^(4n), m0 = -4 log u")
Fstar = -log(S4)
for beta in (mpf("0.5"), mpf(1), mpf("1.5"), mpf(2)):
    u = besseli(2, beta) / besseli(1, beta)
    m0 = -4 * log(u)
    n = 1
    while 48 * n ** 3 * u ** (4 * n) > Fstar:
        n += 1
    print(f"   beta={float(beta):.1f}: u={float(u):.4f} m0={float(m0):.3f}  smallest n with 48 n^3 u^(4n) <= F_*: {n}"
          f"  (m0*n = {float(m0 * n):.2f});  LP exponent alpha = 3 - c*m0 < 1 iff c > {float(2 / m0):.3f}")
