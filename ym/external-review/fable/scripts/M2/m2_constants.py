#!/usr/bin/env python3
"""Track M2: independent recomputation of the purity-route constants.

Run with the mpmath venv:
  ~/.cache/ym-research/ym-venv/bin/python m2_constants.py

Independent of ym/experiments/purity_threshold.py: different library (mpmath
instead of Arb), different quadrature (adaptive Gauss-Legendre in x instead of
a monotone Riemann sum in w = -log x).  Non-rigorous floating point at 40
digits; it is a cross-check, not a certificate.

Notation follows ym/proofs/purity.md:
  b(x) = (1, x)/(1+x)                      binary law
  E(x) = -log purity(b(x)) = 2 log(1+x) - log(1+x^2)
  H(b(x)) = log(1+x) - x log(x)/(1+x)      Shannon entropy
  Psi_d(E(x)) = d E(x) - 2 H(b(x)) + d H(b(x^2))   (d = 4 in the paper)
  U(S) = int_eta^{F*} dF / (-Psi(F)),  F* = -log S,  eta = 1/1000
  gamma(S) = log(1000/81) exp(-U(S))
"""
from mpmath import mp, mpf, log, exp, sqrt, findroot, quad

mp.dps = 40


def E(x):
    return 2 * log(1 + x) - log(1 + x * x)


def Hb(x):
    if x == 0:
        return mpf(0)
    return log(1 + x) - x * log(x) / (1 + x)


def Psi(x, d=4):
    return d * E(x) - 2 * Hb(x) + d * Hb(x * x)


def dE(x):
    return 2 / (1 + x) - 2 * x / (1 + x * x)


def x_of_purity(C):
    y = sqrt(2 * C - 1)
    return (1 - y) / (1 + y)


def purity_of_x(x):
    return (1 + x * x) / (1 + x) ** 2


def x_of_F(F):
    return x_of_purity(exp(-F))


print("== 1. Threshold S_* in d = 4 (paper: 0.94230552358627 < S_* < 0.94230552358628)")
xs = findroot(lambda x: Psi(x, 4), mpf("0.03"))
Ss = purity_of_x(xs)
print("   x_* =", mp.nstr(xs, 20), "  S_* =", mp.nstr(Ss, 20), "  F_* = -log S_* =", mp.nstr(-log(Ss), 12))
print("   sign Psi just below/above:", mp.nstr(Psi(xs * mpf("0.999")), 5), mp.nstr(Psi(xs * mpf("1.001")), 5))
assert mpf("0.94230552358627") < Ss < mpf("0.94230552358628")

print("== 2. Closed form check of Psi: 6 log(1+x) + 2 log x [x/(1+x) - 4x^2/(1+x^2)]")
for x in [mpf("0.001"), mpf("0.01"), mpf("0.03"), mpf("0.2")]:
    alt = 6 * log(1 + x) + 2 * log(x) * (x / (1 + x) - 4 * x * x / (1 + x * x))
    print("   x =", x, " Psi =", mp.nstr(Psi(x), 15), " closed form =", mp.nstr(alt, 15))
    assert abs(alt - Psi(x)) < mpf(10) ** -30

print("== 3. U(S) and gamma(S) = log(1000/81) exp(-U(S)); paper table .0318 .1888 .3731 .8285 1.2344")
eta = mpf(1) / 1000
x_eta = x_of_F(eta)
x_ext = mpf(1) / 2000          # the script's extended endpoint; E(1/2000) < eta
print("   x(eta) =", mp.nstr(x_eta, 12), " E(1/2000) =", mp.nstr(E(x_ext), 12), "< eta:", E(x_ext) < eta)
table = [("0.943", "0.0318"), ("0.95", "0.1888"), ("0.96", "0.3731"), ("0.98", "0.8285"), ("0.99", "1.2344")]
for S, claimed in table:
    xS = x_of_purity(mpf(S))
    f = lambda x: dE(x) / (-Psi(x))
    U_exact = quad(f, [x_eta, xS])
    U_ext = quad(f, [x_ext, xS])
    g_exact = log(mpf(1000) / 81) * exp(-U_exact)
    g_ext = log(mpf(1000) / 81) * exp(-U_ext)
    elem = log(mpf(S) / (1 - mpf(S)))   # elementary single-volume gap * n from p_0 >= S
    print(f"   S={S}: U={mp.nstr(U_exact, 10)}  gamma={mp.nstr(g_exact, 10)}"
          f" | extended U={mp.nstr(U_ext, 10)} gamma_ext={mp.nstr(g_ext, 10)}"
          f" | claimed {claimed}  ok={g_ext > mpf(claimed)}"
          f" | elementary one-box rate log(S/(1-S))={mp.nstr(elem, 6)}")

print("== 4. Divergence of U(S) at the threshold (rate -> 0): S = S_* + eps")
for eps in ["1e-3", "1e-4", "1e-5", "1e-6"]:
    S = Ss + mpf(eps)
    xS = x_of_purity(S)
    U = quad(lambda x: dE(x) / (-Psi(x)), [x_eta, (x_eta + xS) / 2, xS])
    print(f"   S - S_* = {eps}: U = {mp.nstr(U, 8)}  gamma = {mp.nstr(log(mpf(1000) / 81) * exp(-U), 6)}")

print("== 5. EV chain: C*E <= .028 -> p0 >= .972 -> purity >= .972^2")
print("   .972^2 =", mpf("0.972") ** 2, " > S_*:", mpf("0.972") ** 2 > Ss, " > .943:", mpf("0.972") ** 2 > mpf("0.943"))
print("   largest admissible C*E for this route: 1 - sqrt(S_*) =", mp.nstr(1 - sqrt(Ss), 10))
xS = x_of_purity(mpf("0.972") ** 2)
U = quad(lambda x: dE(x) / (-Psi(x)), [x_eta, xS])
print("   gamma(.944784) =", mp.nstr(log(mpf(1000) / 81) * exp(-U), 8), "(paper quotes the weaker .0318)")

print("== 6. Section 4 constants")
print("   2.01^3 =", mpf("2.01") ** 3, "< 9;  log(1000/81) =", mp.nstr(log(mpf(1000) / 81), 12))
# (9): for the binary law (extremal), D_2(q) with q = b(x^2), versus F^2 with F = E(x).
worst = mpf(0)
for k in range(1, 2001):
    F = mpf(k) / 200000          # F in (0, 0.01]
    x = x_of_F(F)
    D2q = E(x * x)                # -log purity of b(x^2)
    worst = max(worst, D2q / F ** 2)
print("   sup over binary laws, F<=.01, of D_2(q)/F^2 =", mp.nstr(worst, 10), "(claim: <= 1)")
F3max = mpf(9) / 1000
print("   e^{F3}-1 <= 18 F(h)?  at F(h)=.001, F3=.009:", mp.nstr(exp(F3max) - 1, 8), "<=", mpf(18) / 1000)

print("== 7. Same argument in d dimensions (my extension, used for the 2D Ising test)")
for d in (2, 3, 4, 5):
    xd = findroot(lambda x: Psi(x, d), mpf("0.17") if d == 2 else mpf("0.05"))
    print(f"   d={d}: x_* = {mp.nstr(xd, 12)}  S_*^(d) = {mp.nstr(purity_of_x(xd), 12)}")

print("== 8. Explicit chain of reviews/purity-short-axis.md (.943 -> rate .01/n for n >= 10^4)")
xs_r = mpf("0.03026")
c_r = mpf(1) / 100
n_r = mpf(10) ** 4
h_r = 1 / n_r
print("   purity of b(0.03026) =", mp.nstr(purity_of_x(xs_r), 12), "< .943:", purity_of_x(xs_r) < mpf("0.943"))
print("   -log x_* =", mp.nstr(-log(xs_r), 10), " in (3.497, 3.5):", mpf("3.497") < -log(xs_r) < mpf("3.5"))
Eprime = lambda u: 2 * (1 - u) / ((1 + u) * (1 + u * u))
print("   min E'(u) on [0, 1.001 x_*] = E'(1.001 x_*) =", mp.nstr(Eprime(mpf("1.001") * xs_r), 10), "> 1.88:",
      Eprime(mpf("1.001") * xs_r) > mpf("1.88"))
Bfun = lambda x: x * x * (1 - 2 * log(x))
worst = mpf(0)
for k in range(1, 2001):
    x = xs_r * k / 2000
    worst = max(worst, (E(x) + mpf("1.003") * Bfun(x)) / x)
print("   sup_{0<x<=x_*} (E(x) + 1.003 B(x))/x =", mp.nstr(worst, 10), "< 2.183:", worst < mpf("2.183"))
r3 = ((1 + h_r) ** 3 - 1) / h_r
print("   (r^3-1)/h at h = 1e-4 =", mp.nstr(r3, 10), "<= 3.00031:", r3 <= mpf("3.00031"))
print("   untouched axes: 3.00031*2.183*h =", mp.nstr(mpf("3.00031") * mpf("2.183") * h_r, 8),
      "< 1.88*0.001 =", mp.nstr(mpf("1.88") * mpf("0.001"), 8))
print("   B(1.001x)/B(x) at x_* =", mp.nstr(Bfun(mpf("1.001") * xs_r) / Bfun(xs_r), 10), "<= 1.003")
# x^h >= exp(-(3.5 + c)/n): the review writes 1 - 3.5/n >= 0.99965; the exact worst case is slightly lower.
xh_claimed = mpf("0.99965")
xh_true = exp(-(mpf("3.5") + c_r) / n_r)
lhs_claimed = mpf("1.88") * mpf("3.487") * xh_claimed
lhs_true = mpf("1.88") * mpf("3.487") * xh_true
rhs = mpf("3.00031") * mpf("2.183")
print("   closing inequality 1.88*3.487*x^h > 3.00031*2.183:")
print("     with the review's x^h >= 0.99965:  ", mp.nstr(lhs_claimed, 10), ">", mp.nstr(rhs, 10), lhs_claimed > rhs)
print("     with the exact lower bound x^h >= exp(-3.51/n) =", mp.nstr(xh_true, 10), ":", mp.nstr(lhs_true, 10), ">", mp.nstr(rhs, 10), lhs_true > rhs)
print("   x_* e^c =", mp.nstr(xs_r * exp(c_r), 8), "< 1, so sum_{a>0} rho_a^m <= x_m <= exp(-c m/n)")
