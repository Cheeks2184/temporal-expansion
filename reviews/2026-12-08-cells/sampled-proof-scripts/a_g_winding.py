"""Independent referee checks for notes 18, 19, 59 (claims A4, A5, A12).
Units c = t0 = 1.  All written from the statements, not from the repo scripts."""
import numpy as np
from math import pi, sqrt, log, exp, cos, sin


# ---------- A4: degenerate pair a = t and a~ = t / (1 + 0.1 cos ln t) ----------
def conformal_numeric(a_of_t, t1, t2, n=400001):
    # integrate dt / a(t) in the variable y = ln t (dt = t dy) with Simpson
    y = np.linspace(log(t1), log(t2), n)
    t = np.exp(y)
    f = t / a_of_t(t)
    h = y[1] - y[0]
    return h / 3 * (f[0] + f[-1] + 4 * f[1:-1:2].sum() + 2 * f[2:-1:2].sum())


def a_tilde(t):
    return t / (1 + 0.1 * np.cos(np.log(t)))


print("A4: conformal distance over one claimed return (should be 2*pi = %.10f)" % (2 * pi))
for y0 in (0.0, 0.7, pi, 4.0):
    t = exp(y0)
    L0 = conformal_numeric(lambda s: s, t, t * exp(2 * pi))
    L1 = conformal_numeric(a_tilde, t, t * exp(2 * pi))
    z1 = a_tilde(np.array([t * exp(2 * pi)]))[0] / a_tilde(np.array([t]))[0]
    print(f"  y0={y0:.3f}  coasting {L0:.10f}  perturbed {L1:.10f}  1+z ratio to e^2pi {z1/exp(2*pi):.12f}")

# acceleration t^2 a''/a by finite differences on a~ (independent of the J formulas)
for y0 in (0.0, pi):
    t = exp(y0)
    e = 1e-4 * t
    a0, ap, am = (a_tilde(np.array([x]))[0] for x in (t, t + e, t - e))
    print(f"  y0={y0:.3f}: t^2 a''/a finite difference = {t*t*(ap-2*a0+am)/(e*e)/a0:+.6f}",
          "(claimed +1/11=%.6f, -1/9=%.6f)" % (1 / 11, -1 / 9))

# DEC scan: need 0 < -t^2 Hdot < 3 (tH)^2
y = np.linspace(0, 2 * pi, 200001)
g = 1 + 0.1 * np.cos(y)
gp = -0.1 * np.sin(y)
gpp = -0.1 * np.cos(y)
J = 1 - gp / g
Jp = -gpp / g + (gp / g) ** 2
print("  J range", J.min(), J.max(), " claimed [8/9,10/9]=", 8 / 9, 10 / 9)
print("  max|J'|", np.abs(Jp).max(), " claimed <= 10/81 =", 10 / 81)
print("  DEC margins: min(J-J') =", (J - Jp).min(), " min(3J^2-(J-J')) =", (3 * J * J - (J - Jp)).min())


# ---------- A5: family g_n, exact inversion by Newton, compare with stated bounds ----------
def family(n, eps):
    def B(y):
        return y + eps / n**3 * (np.sin(2 * n * y) / 2 - np.sin(n * y))

    def g(y):
        return 1 + eps / n**2 * (np.cos(2 * n * y) - np.cos(n * y))

    return B, g


def reception(B, g, y, ell):
    Y = y + ell
    for _ in range(60):
        Y = Y - (B(Y) - B(y) - ell) / g(Y)
    return Y


print("\nA5: sup log errors over y in [0,2pi) and ell in {0.01,0.3,1,5,40}; acceleration gap = 3*eps")
eps = 1 / 50
for n in (1, 10, 100):
    B, g = family(n, eps)
    y = np.linspace(0, 2 * pi, 20001)
    worst_t = worst_z = 0.0
    for ell in (0.01, 0.3, 1.0, 5.0, 40.0):
        Y = reception(B, g, y, ell)
        u = Y - y
        log_dur = np.log(np.expm1(u) / np.expm1(ell))
        log_z = (u - ell) + np.log(g(y) / g(Y))
        worst_t = max(worst_t, np.abs(log_dur).max())
        worst_z = max(worst_z, np.abs(log_z).max())
    bt = 3 * eps / n**3 - log(1 - 2 * eps / n**2)
    bz = 3 * eps / n**3 + log((1 + 2 * eps / n**2) / (1 - 2 * eps / n**2))
    # acceleration at y=0 by finite differences of a(t) = t/g(ln t)
    e = 1e-5 / n
    a = lambda t: t / (1 + eps / n**2 * (cos(2 * n * log(t)) - cos(n * log(t))))
    acc = (a(1 + e) - 2 * a(1) + a(1 - e)) / e**2 / a(1)
    print(f"  n={n:4d} sup|dlog duration|={worst_t:.3e} (bound {bt:.3e})  sup|dlog(1+z)|={worst_z:.3e} (bound {bz:.3e})  accel={acc:.5f}")


# ---------- A12: exponents 1/5 and 1/4 for the resonant family ----------
print("\nA12: resonant family g=1+A(cos 2ny - cos ny), A=beta/n^3, ell1=2pi, ell2=2pi*alpha (golden)")
beta = 0.02
alpha = (sqrt(5) - 1) / 2
rows = []
fib = [5, 8, 13, 21, 34, 55, 89, 144, 233]
for n in fib:
    A = beta / n**3
    B = lambda y, n=n, A=A: y + A / n * (np.sin(2 * n * y) / 2 - np.sin(n * y))
    g = lambda y, n=n, A=A: 1 + A * (np.cos(2 * n * y) - np.cos(n * y))
    y = np.linspace(0, 2 * pi / n, 4001)  # everything is 2pi/n periodic in y
    out = []
    for ell in (2 * pi, 2 * pi * alpha):
        # solve for D = Y - y - ell directly to avoid cancellation
        D = np.zeros_like(y)
        for _ in range(80):
            Yv = y + ell + D
            # B(Y)-B(y)-ell = D + A/n*(rip(nY)-rip(ny))
            rip = lambda v: np.sin(2 * v) / 2 - np.sin(v)
            sh = np.remainder(n * ell, 2 * pi)
            D = -(A / n) * (rip(n * y + sh + n * D) - rip(n * y))
        Yv = y + ell + D
        log_dur = np.log1p(np.expm1(D) / (-np.expm1(-ell)))
        sh = np.remainder(n * ell, 2 * pi)
        lg = lambda v: np.log1p(A * (np.cos(2 * v) - np.cos(v)))
        log_z = D + lg(n * y) - lg(n * y + sh + n * D)
        out.append((np.abs(log_dur).max(), np.abs(log_z).max()))
    dt = max(out[0][0], out[1][0])
    dz = max(out[0][1], out[1][1])
    acc = 3 * beta / n
    rows.append((n, dt, dz, acc))
    print(f"  n={n:4d} delta_t={dt:.3e} delta_z={dz:.3e} accel gap={acc:.3e}  "
          f"gap/delta_t^(1/5)={acc/dt**0.2:.3f}  gap/delta_z^(1/4)={acc/dz**0.25:.3f}  (first-path errs {out[0][0]:.1e},{out[0][1]:.1e})")
ns = np.log([r[0] for r in rows]);
print("  fitted slopes: d ln(delta_t)/d ln n = %.3f (claim -5), d ln(delta_z)/d ln n = %.3f (claim -4)" % (
    np.polyfit(ns, np.log([r[1] for r in rows]), 1)[0], np.polyfit(ns, np.log([r[2] for r in rows]), 1)[0]))

# Upper bound sanity: for the same family, the third-difference estimator used in the note
# must reproduce g''(0) within 4*N*G*delta/h^3 + 3*M*h.  Check that the stated inequality is not violated.
print("\nA12 upper-bound inequality check on the resonant family (estimator vs truth)")
for n in (13, 55, 233):
    A = beta / n**3
    P = lambda y: A / n * (np.sin(2 * n * y) / 2 - np.sin(n * y))
    # convergents p/q of alpha with q Fibonacci: use q=n-th neighbours
    for q, p in ((n, None),):
        p = round(q * alpha)
        h = abs(q * 2 * pi * alpha - p * 2 * pi)
        third = (P(3 * h) - 3 * P(2 * h) + 3 * P(h) - P(0)) / h**3
        truth = -3 * A * n * n
        print(f"  n={n}: h={h:.4e}  third difference/h^3={third:+.4e}  g''(0)={truth:+.4e}  |diff|={abs(third-truth):.2e}  3*M*h={3*9*beta*h:.2e}")
