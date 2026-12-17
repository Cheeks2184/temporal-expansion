#!/usr/bin/env python3
"""M11 item 4: checks of the elementary spectral controls in
ym/reviews/bounded-window.md (control 1) and ym/reviews/spectral-alternatives.md.

(a) bounded-window control 1: for a cap D on the matrix order, the gapless
    measure  mu = sum_{j<D} delta_{A+j*delta} + eps * rho,  rho(dE)=2E/m^2 on (0,m),
    passes every principal test of order <= D of
        K(h,k) = int p(e^{-tau E}) e^{-(h+k)E} dmu(E),  p(x)=(1-x)(q-x),  q=e^{-m tau},
    for all node sets in [0,B]; order D+1 detects it.
    - computes the extrapolation constant C_D = sup sum_k |Q_k|^2 over E in (0,m)
      and random / nearly coalescing node sets (Q = interpolant of u^{(E-A)/delta});
    - with eps = 0.5 * min_j p(x_j) / (C_D * max|p|) evaluates the least
      eigenvalue of many capped matrices (should be >= 0 up to rounding) and of
      order D+1 matrices along the null direction g(E_j)=0 (should be < 0).
(b) spectral-alternatives section 2: W(z)=sum 4^{-n} prod_{i<n}(z-z_i) e_n with
    H e_n = e_n/n has h(W(z_k)) = 1/k (exact rationals), while inf spec = 0.
(c) section 4.3: two-atom diagonal exponents at t_k=k and t_k=sqrt(log k).
(d) section 4.4: inverse moments of e^{-1/E} dE on (0,1) are finite and
    (int E^{-n})^{1/n} is unbounded.

Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 spectral_controls_check.py
"""
import math
from fractions import Fraction

import numpy as np

GLX, GLW = np.polynomial.legendre.leggauss(200)


def control_one(D, rng, m=1.0, tau=1.0, A=2.0, delta=0.7, B=1.5):
    q = math.exp(-m * tau)
    p = lambda x: (1 - x) * (q - x)
    Ej = A + delta * np.arange(D)
    pj = p(np.exp(-tau * Ej))
    Es = 0.5 * m * (GLX + 1)
    rho_w = 0.5 * m * GLW * 2 * Es / m ** 2  # rho(dE) = 2E/m^2 dE
    pE = p(np.exp(-tau * Es))  # negative on (0,m)

    def node_sets(k, trials):
        for _ in range(trials):
            mode = rng.integers(3)
            if mode == 0:
                h = rng.uniform(0, B, size=k)
            elif mode == 1:  # nearly coalescing cluster
                h = np.clip(rng.uniform(0, B) + 1e-3 * rng.standard_normal(k), 0, B)
            else:  # two clusters
                h = np.clip(np.where(rng.random(k) < 0.5, 0.0, B) + 1e-2 * rng.random(k) * np.array([1, -1])[rng.integers(2, size=k)], 0, B)
            h = np.unique(np.round(h, 12))
            if len(h) == k:
                yield h

    # extrapolation constant: g(E) = sum_k Q_k(E) g(E_k), least-norm Q over the D nodes
    C = 0.0
    for h in node_sets(D, 3000):
        u = np.exp(-delta * h)
        V = np.vander(u, D, increasing=True)  # V[i,k] = u_i^k
        for E in np.linspace(1e-6, m, 25):
            rhs = u ** ((E - A) / delta)
            try:
                Q = np.linalg.solve(V, rhs)
            except np.linalg.LinAlgError:
                continue
            if np.isfinite(Q).all() and np.linalg.cond(V) < 1e11:
                C = max(C, float((Q ** 2).sum()))
    eps = 0.5 * pj.min() / (C * np.abs(pE).max())

    def Kmat(h):
        hs = h[:, None] + h[None, :]
        Kh = (pj[None, None, :] * np.exp(-hs[:, :, None] * Ej[None, None, :])).sum(axis=2)
        Kl = (rho_w[None, None, :] * pE[None, None, :] * np.exp(-hs[:, :, None] * Es[None, None, :])).sum(axis=2)
        return Kh + eps * Kl, Kh, Kl

    worst_rel = np.inf
    for k in range(1, D + 1):
        for h in node_sets(k, 4000):
            K, Kh, Kl = Kmat(h)
            ev = np.linalg.eigvalsh(K)
            worst_rel = min(worst_rel, ev[0] / max(ev[-1], 1e-300))
    # order D+1: null direction of the D x (D+1) matrix [e^{-h_i E_j}]
    neg = []
    for h in node_sets(D + 1, 200):
        if np.min(np.diff(np.sort(h))) < 0.05:
            continue
        G = np.exp(-Ej[:, None] * h[None, :])  # D x (D+1)
        _, _, vt = np.linalg.svd(G)
        c = vt[-1]
        K, Kh, Kl = Kmat(h)
        neg.append((float(c @ K @ c), float(c @ Kh @ c), float(eps * (c @ Kl @ c))))
    neg = np.array(neg)
    print(f"  D={D}: C_D ~ {C:.3e}, eps = {eps:.3e}, min p(x_j) = {pj.min():.4f}")
    print(f"        capped orders <= {D}: worst (least eigenvalue)/(largest eigenvalue) over tests = {worst_rel:+.3e}")
    print(f"        order {D+1}, null direction: max over {len(neg)} node sets of c^T K c = {neg[:,0].max():+.3e} "
          f"(high-atom part max |.| = {np.abs(neg[:,1]).max():.1e}, soft part max = {neg[:,2].max():+.3e})")


def main():
    rng = np.random.default_rng(11)
    print("== (a) bounded-window control 1 ==")
    for D in (1, 2, 3, 4):
        control_one(D, rng)

    print("\n== (b) l^2 example W(z) ==")
    zs = [Fraction(0)]
    k = 1
    # a dense enumeration of dyadic rationals in [-1/2,1/2], distinct
    den = 2
    while len(zs) < 12:
        for num in range(-den // 2, den // 2 + 1):
            f = Fraction(num, den)
            if f not in zs:
                zs.append(f)
        den *= 2
    zs = zs[:12]  # z_1..z_12
    ok = True
    for kk in range(1, 13):
        zk = zs[kk - 1]
        comps = []
        for n in range(1, 20):
            c = Fraction(1, 4 ** n)
            for i in range(1, n):
                c *= (zk - zs[i - 1]) if i - 1 < len(zs) else 1
            comps.append(c)
        support = [n for n, c in enumerate(comps, start=1) if c != 0 and n <= 12]
        ok &= (max(support) == kk)
    print("  W(z_k) has top nonzero coordinate exactly k for k=1..12 (so h(W(z_k)) = 1/k):", ok)

    print("\n== (c) two-atom diagonal C_k(t)=(1-1/k)e^{-Mt}+(1/k)e^{-t/k}, M=1 ==")
    for kq in (10, 10 ** 3, 10 ** 6, 10 ** 12):
        def expo(t):
            return -math.log((1 - 1 / kq) * math.exp(-t) + math.exp(-t / kq) / kq) / t
        print(f"  k={kq:.0e}: exponent at t=k: {expo(float(kq)):.4e};  at t=sqrt(log k): {expo(math.sqrt(math.log(kq))):.4f}")

    print("\n== (d) inverse moments of e^{-1/E} on (0,1): int E^{-n} e^{-1/E} dE = Gamma(n-1,1) ==")
    for n in (2, 5, 10, 20, 40):
        # upper incomplete gamma Gamma(n-1,1) = (n-2)! e^{-1} sum_{j<=n-2} 1/j!
        val = math.factorial(n - 2) * math.exp(-1) * sum(1 / math.factorial(j) for j in range(n - 1))
        print(f"  n={n}: moment = {val:.4e}, n-th root = {val ** (1.0 / n):.3f}")


if __name__ == "__main__":
    main()
