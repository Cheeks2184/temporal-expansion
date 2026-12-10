from math import cos, fsum, pi, sqrt

# Dimensionful reference units: T0=1 s, V0=1 m^3, E0=1 J, and hbar=1 J s.
# Q is an action (J s), W and V are volumes (m^3), A has units s^2, b has s.
# Consequently lambda has J s/m^3 and g has m^3/(J s^2).
Q1, Q2 = 1.0, 1.7
W, A, b, hbar = 1.0, 1.0, 1.0, 1.0
T, V0 = 1.0, 1.0

def volume(x):
    return V0 * (1.0 + 0.35 * cos(2*pi*x) + 0.12 * __import__('math').sin(4*pi*x))

def h0(Q, V, lam):
    return sqrt((Q + lam*W)**2/A + (lam*V)**2/(b*b))

def minimize(Q, V, g):
    lo, hi = -Q/W, 0.0
    for _ in range(80):
        lam = (lo + hi)/2
        e = h0(Q, V, lam)
        slope = (W*(Q + lam*W)/A + lam*V*V/(b*b))/e + 2*V*g*lam
        if slope > 0:
            hi = lam
        else:
            lo = lam
    lam = (lo + hi)/2
    return h0(Q, V, lam) + V*g*lam*lam

def E0(Q, V):
    return Q*V/sqrt(A*V*V + b*b*W*W)

def simpson(fun, n=2000):
    assert n % 2 == 0
    dx = T/n
    return dx/3 * fsum((1 if i in (0,n) else 4 if i % 2 else 2) * fun(i/n) for i in range(n+1))

def relative_phase_shift(g):
    return simpson(lambda x: -((minimize(Q2, volume(x), g)-E0(Q2, volume(x))) -
                              (minimize(Q1, volume(x), g)-E0(Q1, volume(x))))/hbar)

analytic = -((Q2*Q2 - Q1*Q1)/(hbar)) * simpson(
    lambda x: volume(x)*W*W/(W*W + A*volume(x)**2/(b*b))**2
)
print(f"units: Q in J s; W,V in m^3; A in s^2; b in s; g in m^3/(J s^2); tau in s")
print(f"V range = [{min(volume(i/2000) for i in range(2001)):.12g}, {max(volume(i/2000) for i in range(2001)):.12g}] m^3 over [0, {T:g}] s")
print(f"analytic d(relative phase)/dg|0 = {analytic:.12g} [J s^2/m^3] (derivative units)")
print("g [m^3/(J s^2)]  finite-difference phase/g  relative error")
for g in (4e-2, 2e-2, 1e-2, 5e-3, 2.5e-3, 1.25e-3, 6.25e-4):
    fd = relative_phase_shift(g)/g
    err = abs((fd-analytic)/analytic)
    print(f"{g:.8g}  {fd:.12g}  {err:.8g}")

# Check quadrature stability independently at the analytic derivative.
for n in (500, 1000, 2000, 4000):
    val = -((Q2*Q2-Q1*Q1)/hbar) * simpson(
        lambda x: volume(x)*W*W/(W*W + A*volume(x)**2/(b*b))**2, n=n)
    print(f"Simpson n={n}: analytic derivative {val:.12g}")
