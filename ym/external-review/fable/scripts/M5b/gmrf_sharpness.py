#!/usr/bin/env python3
"""Counterexample search at the Gaussian level (track M5b).

Question: can a finite-range (Markov) Gaussian have large affinity with the
equal-time marginal of 4D lattice Maxwell theory?  The theorem under review
says  -log A >= c V_3/(R+1)^3  for every positive range-R Markov density.

Here the best candidates of a natural family are computed exactly in Fourier
space.  One colour, spatial torus, transverse (gauge-invariant) modes only;
both laws are flat along gauge orbits, which contributes affinity one.

  target precision on transverse modes:   f_T(s) = f(s) tanh(Lt kappa(s)/2),
        f(s) = sqrt(s(s+4)) = 2 sinh kappa,  2 cosh kappa = 2 + s,
        (Lt = time period; Lt = inf gives f.  Lt = 1 gives exactly s.)
  trial precision:  curl^T g(S) curl,  g a polynomial of degree n > 0 on (0,12],
        acting on transverse modes as  s g(s).  Its one-link conditionals have
        range at most n+2 in base-point graph distance.

  -log A / V_3 = 2 * int d^3p/(2pi)^3  phi( s g(s) / f_T(s) ),
        phi(r) = (1/2) log((1+r)/2) - (1/4) log r  >= 0.

The polynomial g is optimised by damped Newton iterations (the objective is
smooth; -log r is a barrier keeping g > 0).  This is an upper bound on the
minimal defect over the family, hence evidence about achievability/sharpness,
not a proof of optimality over all Markov fields.
"""
import numpy as np


def spectral_weights(n1=140, nbins=6000):
    """Quadrature for int d^3p/(2pi)^3 F(s(p)) as sum_j w_j F(s_j)."""
    u = (np.arange(n1) + 0.5) / n1
    p = np.pi * u ** 2                 # graded towards p = 0
    wp = 2 * u / n1                    # dp/pi
    c = 2 - 2 * np.cos(p)
    s = (c[:, None, None] + c[None, :, None] + c[None, None, :]).ravel()
    w = (wp[:, None, None] * wp[None, :, None] * wp[None, None, :]).ravel()
    edges = np.concatenate([[0.0], np.geomspace(s.min() * 0.999, 12.0, nbins)])
    idx = np.clip(np.searchsorted(edges, s) - 1, 0, len(edges) - 2)
    wsum = np.bincount(idx, weights=w, minlength=len(edges) - 1)
    ssum = np.bincount(idx, weights=w * s, minlength=len(edges) - 1)
    keep = wsum > 0
    return ssum[keep] / wsum[keep], wsum[keep]


def phi(r):
    return 0.5 * np.log((1 + r) / 2) - 0.25 * np.log(r)


def dphi(r):
    return (r - 1) / (4 * r * (1 + r))


def d2phi(r):
    return -0.5 / (1 + r) ** 2 + 0.25 / r ** 2


def target(s, Lt):
    f = np.sqrt(s * (s + 4))
    if Lt is None:
        return f
    kappa = np.arccosh(1 + s / 2)
    return f * np.tanh(Lt * kappa / 2)


def optimise(s, w, fT, n, a0=None, iters=400):
    x = 1 - s / 6.0
    T = np.polynomial.chebyshev.chebvander(x, n)        # (points, n+1)
    A = T * (s / fT)[:, None]                           # r = A @ a
    if a0 is None or len(a0) != n + 1:
        # weighted least squares start for r ~ 1, then repair positivity
        a = np.linalg.lstsq(A * np.sqrt(w)[:, None], np.sqrt(w), rcond=None)[0]
        if (A @ a <= 0).any():
            a = np.zeros(n + 1)
            a[0] = 1.0 / np.average(s / fT, weights=w)
    else:
        a = a0.copy()
    r = A @ a

    def obj(rr):
        return 2 * np.sum(w * phi(rr))

    val = obj(r)
    lam = 1e-8
    for _ in range(iters):
        g = 2 * A.T @ (w * dphi(r))
        Hm = 2 * (A * (w * np.maximum(d2phi(r), 0.0))[:, None]).T @ A   # PSD Gauss-Newton part
        step = None
        while lam < 1e12:
            try:
                step = np.linalg.solve(Hm + lam * np.diag(np.diag(Hm) + 1e-300), -g)
            except np.linalg.LinAlgError:
                lam *= 10
                continue
            t = 1.0
            ok = False
            while t > 1e-10:
                rn = A @ (a + t * step)
                if (rn > 0).all():
                    vn = obj(rn)
                    if vn < val:
                        ok = True
                        break
                t *= 0.5
            if ok:
                break
            lam *= 10
        if step is None or not ok:
            break
        a = a + t * step
        r = rn
        improved = val - vn
        val = vn
        lam = max(lam / 3, 1e-12)
        if improved < 1e-15 * max(val, 1e-300):
            break
    return val, a


def main():
    s, w = spectral_weights()
    print(f"quadrature: {len(s)} spectral bins, total weight {w.sum():.8f} (should be 1), "
          f"<s> = {np.sum(w * s):.6f} (should be 6)")
    degrees = [0, 1, 2, 3, 4, 6, 8, 10, 12, 16, 20, 24]
    print("\nLt = infinity (zero temperature slice): defect per site d(n) = -log A / V_3")
    print("    n   range<=n+2      d(n)        d(n)*(n+2)^3   d(n)*(n+1)^3")
    prev = None
    res_inf = {}
    for n in degrees:
        val, prev = optimise(s, w, target(s, None), n)
        res_inf[n] = val
        print(f"  {n:3d}   {n+2:4d}     {val:.6e}    {val*(n+2)**3:8.4f}      {val*(n+1)**3:8.4f}")
    print("\nfinite time period Lt (thermal slice): the same defect; Lt = 1 is exactly Markov")
    print("    n " + "".join(f"     Lt={Lt:<3d}  " for Lt in (1, 2, 4, 8, 16)) + "    Lt=inf")
    for n in [0, 1, 2, 4, 8, 12, 16, 24]:
        row = f"  {n:3d} "
        for Lt in (1, 2, 4, 8, 16):
            val, _ = optimise(s, w, target(s, Lt), n)
            row += f"  {val:.3e} "
        row += f"  {res_inf[n]:.3e}"
        print(row)


if __name__ == "__main__":
    main()
