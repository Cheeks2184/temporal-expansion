#!/usr/bin/env python3
"""Two small checks for ym/reviews/mesoscopic-markov.md.

(1) Section 1: the degree-n truncation of the cosine series of
    theta -> f(6(1-cos theta)), f(s) = sqrt(s(s+4)), is a polynomial p_n(s) of
    degree n with sup_{[0,12]} |f - p_n| = O(1/n).  Prints n * sup error.

(2) Section 3, inequality (6): for the centred Gaussian on R^N x R^N with
    whitened precision [[I, D],[D^T, I]], the supremum over ALL product
    densities q1(x) q2(y) of the affinity equals the operator norm of the
    kernel sqrt(gamma(x,y)).  For one pair with correlation parameter rho this
    norm is  alpha(rho) = sqrt(2h/(1+h)),  h = sqrt(1-rho^2)  (Gaussian
    eigenfunction), and the review's bound is (1-rho^2)^(1/8).  The script
    (a) verifies alpha <= bound on a grid, and (b) confirms alpha numerically
    by discretising the kernel and computing its largest singular value.
"""
import numpy as np


def cheb_check():
    Mq = 1 << 16
    th = (np.arange(Mq) + 0.5) * np.pi / Mq
    s = 6 * (1 - np.cos(th))
    F = np.sqrt(s * (s + 4))
    # cosine coefficients by midpoint rule (DCT-II by hand for a few hundred modes)
    nmax = 256
    m = np.arange(nmax + 1)
    a = np.array([2 / Mq * np.sum(F * np.cos(mm * th)) for mm in m])
    a[0] *= 0.5
    print("(1) cosine-series truncation of f(6(1-cos theta))")
    print("     n    sup|f-p_n|    n*sup    |a_n|*n^2")
    thf = np.linspace(0, np.pi, 20001)
    sf = 6 * (1 - np.cos(thf))
    Ff = np.sqrt(sf * (sf + 4))
    for n in [4, 8, 16, 32, 64, 128, 255]:
        pn = sum(a[mm] * np.cos(mm * thf) for mm in range(n + 1))
        err = np.abs(Ff - pn).max()
        print(f"   {n:4d}   {err:.5e}   {n*err:.4f}    {abs(a[n])*n*n:.4f}")


def opnorm_check():
    print("\n(2) best product affinity alpha(rho) vs bound (1-rho^2)^(1/8)")
    rho = np.linspace(0, 0.999, 2000)
    h = np.sqrt(1 - rho ** 2)
    alpha = np.sqrt(2 * h / (1 + h))
    bound = (1 - rho ** 2) ** 0.125
    print(f"   max over grid of alpha - bound = {np.max(alpha - bound):.3e}  (<= 0 required)")
    print("   rho    alpha(formula)   top singular value (numerical)   bound")
    x = np.linspace(-14, 14, 1401)
    dx = x[1] - x[0]
    for r in [0.1, 0.3, 0.6, 0.9]:
        hh = np.sqrt(1 - r * r)
        # sqrt of the density with precision [[1, r],[r, 1]]
        g = np.sqrt(hh / (2 * np.pi)) * np.exp(-(x[:, None] ** 2 + 2 * r * x[:, None] * x[None, :]
                                                 + x[None, :] ** 2) / 4)
        sv = np.linalg.svd(g * dx, compute_uv=False)[0]
        print(f"   {r:.1f}    {np.sqrt(2*hh/(1+hh)):.8f}        {sv:.8f}                  "
              f"{(1-r*r)**0.125:.8f}")


if __name__ == "__main__":
    cheb_check()
    opnorm_check()
