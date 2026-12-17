#!/usr/bin/env python3
"""Numerical checks of the algebraic identities in ym/proofs/wilson-curvature.md
for random SU(2) links (far from the identity, so nothing is perturbative):

 (a) first variation: d/dt E(exp(t a) U)|_0 = <F, d_U a>, F = Lie-algebra
     projection of the plaquette, (d_U a)_ij = D_i a_j - D_j a_i,
     D_i v(x) = Ad_{U_i(x)} v(x+i) - v(x);
 (b) remainder bound (2): |s(U') - s(U) - <F,(d_U a)>| / (|d_U a|^2 + |U-I| b^2 + b^4)
     stays bounded over random samples, including large increments;
 (c) the exact cube identity P_ij (T_j P_ik) P_jk = (T_i P_jk) P_ik (T_k P_ij);
 (d) the Caccioppoli edge identity of section 3.

su(2) elements are stored as 3-vectors v <-> i v.sigma; then <X,Y> = ReTr(X*Y)/2
= x.y, exp(i v.sigma) = (cos|v|, sin|v| v/|v|), and Ad_q v = vector part of
q (0,v) q^-1.

Run: python3 wc_identities.py
"""
import numpy as np
import su2lat as L

rng = np.random.default_rng(7)


def qexp(v):
    n = np.sqrt((v * v).sum(-1))
    out = np.empty(v.shape[:-1] + (4,))
    out[..., 0] = np.cos(n)
    safe = np.where(n > 1e-300, n, 1.0)
    out[..., 1:] = (np.sin(n) / safe)[..., None] * v
    return out


def Ad(q, v):
    pv = np.zeros(v.shape[:-1] + (4,))
    pv[..., 1:] = v
    return L.qmul(L.qmul(q, pv), L.qconj(q))[..., 1:]


def roll(arr, mu, k=1):
    """periodic shift: result(x) = arr(x + k e_mu)."""
    return np.roll(arr, -k, axis=mu)


def plaq(U, i, j):
    return L.qmul(L.qmul(U[i], roll(U[j], i)), L.qmul(L.qconj(roll(U[i], j)), L.qconj(U[j])))


def energy(U):
    return sum(float((1 - plaq(U, i, j)[..., 0]).sum()) for i in range(4) for j in range(i + 1, 4))


def main():
    n = 4                                                # periodic 4^4 torus is enough for algebra
    U = L.random_su2((4,) + (n,) * 4, rng)
    a = 0.7 * rng.normal(size=(4,) + (n,) * 4 + (3,))    # su(2)-valued one-form
    # (a) first variation
    F = {(i, j): plaq(U, i, j)[..., 1:] for i in range(4) for j in range(i + 1, 4)}
    D = lambda i, v: Ad(U[i], roll(v, i)) - v
    dUa = {(i, j): D(i, a[j]) - D(j, a[i]) for (i, j) in F}
    analytic = sum(float((F[k] * dUa[k]).sum()) for k in F)
    eps = 1e-5
    Ep = energy(L.qmul(qexp(eps * a), U))
    Em = energy(L.qmul(qexp(-eps * a), U))
    numeric = (Ep - Em) / (2 * eps)
    print(f"(a) first variation: <F,d_U a> = {analytic:.8f}, central difference = {numeric:.8f},"
          f" |diff| = {abs(analytic - numeric):.2e}")
    assert abs(analytic - numeric) < 1e-6 * max(1, abs(analytic))
    # (b) remainder (2), per plaquette, for increments of several sizes
    worst = 0.0
    for scale in (1e-3, 1e-2, 0.1, 0.5, 1.0, 3.0, 10.0):
        for trial in range(3):
            # mix: links near identity and generic links, to probe the |U-I| b^2 term
            V = L.random_su2((4,) + (n,) * 4, rng)
            if trial == 1:
                V = qexp(0.05 * rng.normal(size=(4,) + (n,) * 4 + (3,)))
            if trial == 2:
                V = qexp(1e-3 * rng.normal(size=(4,) + (n,) * 4 + (3,)))
            b = scale * rng.normal(size=(4,) + (n,) * 4 + (3,))
            W = L.qmul(qexp(b), V)
            Dv = lambda i, v: Ad(V[i], roll(v, i)) - v
            for i in range(4):
                for j in range(i + 1, 4):
                    P = plaq(V, i, j); Pn = plaq(W, i, j)
                    d = Dv(i, b[j]) - Dv(j, b[i])
                    lin = (P[..., 1:] * d).sum(-1)
                    rem = np.abs((1 - Pn[..., 0]) - (1 - P[..., 0]) - lin)
                    nb = lambda v: np.sqrt((v * v).sum(-1))
                    bp = nb(b[i]) + nb(roll(b[j], i)) + nb(roll(b[i], j)) + nb(b[j])
                    chord = np.sqrt(np.maximum(0, 2 * (1 - P[..., 0])))
                    den = (d * d).sum(-1) + chord * bp ** 2 + bp ** 4
                    worst = max(worst, float((rem / den).max()))
    print(f"(b) remainder bound (2): sup of remainder/(|d_U a|^2 + |U-I| b_p^2 + b_p^4) over samples = {worst:.4f}")
    # (c) cube identity
    T = lambda i, P: L.qmul(L.qmul(U[i], roll(P, i)), L.qconj(U[i]))
    err = 0.0
    for i in range(4):
        for j in range(i + 1, 4):
            for k in range(j + 1, 4):
                Pij, Pik, Pjk = plaq(U, i, j), plaq(U, i, k), plaq(U, j, k)
                lhs = L.qmul(L.qmul(Pij, T(j, Pik)), Pjk)
                rhs = L.qmul(L.qmul(T(i, Pjk), Pik), T(k, Pij))
                err = max(err, float(np.abs(lhs - rhs).max()))
    print(f"(c) cube identity P_ij (T_j P_ik) P_jk = (T_i P_jk) P_ik (T_k P_ij): max deviation = {err:.2e}")
    assert err < 1e-12
    # (d) Caccioppoli edge identity <TG'-G, q^2 TG' - p^2 G> = |q TG' - p G|^2 - (q-p)^2 <TG',G>
    G = rng.normal(size=(n,) * 4 + (3,)); psi = rng.normal(size=(n,) * 4)
    i = 2
    TG = Ad(U[i], roll(G, i)); q = roll(psi, i)[..., None]; p = psi[..., None]
    lhs = ((TG - G) * (q * q * TG - p * p * G)).sum(-1)
    rhs = ((q * TG - p * G) ** 2).sum(-1) - (q - p)[..., 0] ** 2 * (TG * G).sum(-1)
    print(f"(d) Caccioppoli edge identity: max deviation = {float(np.abs(lhs - rhs).max()):.2e}")
    assert np.abs(lhs - rhs).max() < 1e-10
    print("ALL IDENTITY CHECKS PASSED")


if __name__ == "__main__":
    main()
