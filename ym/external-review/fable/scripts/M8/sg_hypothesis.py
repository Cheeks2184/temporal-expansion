#!/usr/bin/env python3
"""M8 control (T4): the open hypothesis (2) of retained-gap.md in the free model.

Infinite spatial volume, 1+1 dimensional lattice scalar of bare mass mu0, block
average over centred blocks of side B plus independent noise as retained field
psi.  Probe f = psi(0,0) (one retained site).  With d = 1 - tau_1 and Theta the
reflection in time zero,

  B_ff(n) = nu[(Theta d f)(tau_n d f)]
          = int_{-pi}^{pi} dp/(2 pi)  hhat(p)^2 S(om)^2 (1-e^{-B om})^2 e^{-B om n} / (2 sinh om),   n >= 1,

where om = om(p) is the fine dispersion, hhat the spatial block form factor and
S the temporal one.  (Noise drops out: distinct retained sites.)

Hypothesis (2) asks for  liminf_n |B_ff(n)|^(1/n) <= e^{-m}  with one m > 0.

  massive  : holds with m = B*om(0) (energy gap per retained step), as it should
  massless : B_ff(n) ~ 1/(2 pi n^2), the rate -log(B_ff)/n -> 0, hypothesis FAILS, as it should
  hidden   : a massless sector entering the retained field with a small weight eps looks gapped
             at every lag below n* ~ (1/m) log(1/eps^2): the hypothesis is an n -> infinity
             statement and cannot be certified from finitely many lags.

Run:  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 sg_hypothesis.py
"""
import numpy as np


def Bff(n, B, mu0, npts=60001, pmin=1e-10):
    """B_ff(n) by trapezoid quadrature in u = log p on (pmin, pi], doubled by p -> -p symmetry."""
    h = (B - 1) // 2
    u = np.linspace(np.log(pmin), np.log(np.pi), npts)
    p = np.exp(u)
    # cosh(om) = 1 + (mu0^2 + 2 - 2 cos p)/2  <=>  sinh(om/2) = sqrt(mu0^2 + 4 sin^2(p/2))/2  (stable as p -> 0)
    om = 2.0 * np.arcsinh(0.5 * np.sqrt(mu0 ** 2 + 4.0 * np.sin(0.5 * p) ** 2))
    a = np.arange(-h, h + 1)
    hhat = np.cos(np.outer(p, a)).sum(axis=1) / B
    S = np.exp(np.outer(om, a)).sum(axis=1) / B
    # (1-e^{-B om})^2 / (2 sinh om) is regular as om -> 0 ( ~ B^2 om / 2 )
    w = (-np.expm1(-B * om)) ** 2 / (2.0 * np.sinh(om))
    integrand = hhat ** 2 * S ** 2 * w * np.exp(-B * om * n) * p      # Jacobian dp = p du
    du = u[1] - u[0]
    val = du * (integrand.sum() - 0.5 * (integrand[0] + integrand[-1]))
    return 2.0 * val / (2.0 * np.pi)


def table(B, mu0, lags):
    om0 = np.arccosh(1.0 + 0.5 * mu0 ** 2)
    print(f"  B={B} mu0={mu0}: energy gap per retained step B*om(0) = {B * om0:.6f}")
    print("       n        B_ff(n)       -log(B_ff)/n    B_ff(n+1)/B_ff(n)    n^2 * B_ff(n)")
    for n in lags:
        b0, b1 = Bff(n, B, mu0), Bff(n + 1, B, mu0)
        print(f"   {n:6d}   {b0:.6e}     {-np.log(b0) / n:9.6f}        {b1 / b0:9.6f}        {n * n * b0:.6e}")


if __name__ == "__main__":
    lags = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000]
    print("=" * 78)
    print("T4a massive free field: hypothesis (2) holds with m = B*om(0)")
    table(3, 0.2, [n for n in lags if n <= 500])
    print("=" * 78)
    print("T4b massless free field: polynomial decay, liminf |B_ff|^(1/n) = 1, hypothesis (2) fails")
    table(3, 0.0, lags)
    print(f"       expected asymptote of n^2 B_ff(n): 1/(2 pi) = {1 / (2 * np.pi):.6e}")
    print("=" * 78)
    print("T4c log-convexity of d -> B_ff(d) (positive transfer), both cases")
    for mu0 in (0.2, 0.0):
        vals = np.array([Bff(n, 3, mu0) for n in range(1, 60)])
        ok = np.all(vals[1:-1] ** 2 <= vals[:-2] * vals[2:] * (1 + 1e-9))
        print(f"  mu0={mu0}: B_ff > 0: {np.all(vals > 0)},  B(n+1)^2 <= B(n) B(n+2) for n=1..57: {ok}")
    print("=" * 78)
    print("T4d a massless sector seen with weight eps: psi = Q(phi_massive + eps*phi_massless) + noise")
    for eps in (1e-2, 1e-4):
        print(f"  eps={eps}:   n     local rate -log(B(n+1)/B(n))")
        for n in [1, 5, 10, 20, 30, 40, 60, 100, 200, 500]:
            b = lambda k: Bff(k, 3, 0.2) + eps ** 2 * Bff(k, 3, 0.0)
            print(f"            {n:5d}     {-np.log(b(n + 1) / b(n)):9.6f}")
    print("  the local rate equals the massive gap 0.599 over a window that grows like log(1/eps^2)/0.6,")
    print("  then collapses to 0: (2) correctly fails, but no finite set of lags detects it.")
