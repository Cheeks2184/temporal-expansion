#!/usr/bin/env python3
"""M5a: numerical sanity check of the marginal entropy inequality (9) of ym/proofs/maxwell-local.md
on Gaussian test laws (numerical evidence only; Gaussians are the extremal case for inequalities of
Brascamp-Lieb type, so this probes the constant).

Setting: open box B = 4^4 (one color), S_B^ex = im d_1 with the standard Gaussian gamma, sixteen
vertex-disjoint 2^4 patches D_i at offsets in {0,2}^4, R_i = restriction S_B^ex -> S_{D_i}^ex,
Sigma_i = R_i R_i^*, W_i = Sigma_i^{-1/2} R_i.

Claim (9):  sum_i D((R_i)_* rho || N(0,Sigma_i)) <= C * D(rho || gamma),  C = || sum_i W_i^* W_i ||  <= 1/min eig(Sigma_i).
"""
import itertools
import numpy as np
from linalg_checks import box_complex, exact_basis

rng = np.random.default_rng(7)
verts, vid, edges, eid, faces, d0, d1 = box_complex((4, 4, 4, 4))
QB = exact_basis(d1)                                  # faces x m_B, orthonormal basis of S_B^ex
n = QB.shape[1]
fid = {f: i for i, f in enumerate(faces)}
vD, vidD, eD, eidD, fD, d0D, d1D = box_complex((2, 2, 2, 2))
QD = exact_basis(d1D)
Rs, Ws, cmins = [], [], []
for off in itertools.product((0, 2), repeat=4):
    rows = [fid[(tuple(x[c] + off[c] for c in range(4)), mu, nu)] for (x, mu, nu) in fD]
    R = QD.T @ QB[rows, :]                            # 17 x n
    S = R @ R.T
    w, V = np.linalg.eigh(S)
    cmins.append(w[0])
    Rs.append(R)
    Ws.append(V @ np.diag(w ** -0.5) @ V.T @ R)
frame = sum(W.T @ W for W in Ws)
fw, fV = np.linalg.eigh(frame)
print(f"dim S_B^ex = {n}; patches = {len(Rs)}; min eig Sigma_i over patches = {min(cmins):.5f} (1/c = {1/min(cmins):.4f})")
print(f"frame constant || sum W_i^* W_i || = {fw[-1]:.5f};  || sum R_i^* R_i || = {np.linalg.eigvalsh(sum(R.T @ R for R in Rs))[-1]:.5f} (<= 1 by disjoint faces)")


def kl_gauss(m, Lam):
    """D(N(m,Lam) || N(0,I))"""
    s, ld = np.linalg.slogdet(Lam)
    return 0.5 * (np.trace(Lam) - len(m) - ld + m @ m)


def ratio(m, Lam):
    D = kl_gauss(m, Lam)
    tot = 0.0
    for W in Ws:
        tot += kl_gauss(W @ m, W @ Lam @ W.T)         # whitened marginal vs standard Gaussian
    return tot / D, D, tot


worst = 0.0
v = fV[:, -1]                                          # top frame direction
tests = []
for t in (0.01, 0.1, 1.0, 10.0):
    tests.append((f"mean shift {t} along top frame vector", t * v, np.eye(n)))
    tests.append((f"variance inflation 1+{t} along top frame vector", np.zeros(n), np.eye(n) + t * np.outer(v, v)))
    tests.append((f"variance deflation 1/(1+{t}) along top frame vector", np.zeros(n), np.eye(n) - (t / (1 + t)) * np.outer(v, v)))
for j in range(12):
    A = rng.standard_normal((n, n)) * rng.choice([0.02, 0.1, 0.5])
    Lam = np.eye(n) + (A + A.T) / 2
    w = np.linalg.eigvalsh(Lam)
    if w[0] <= 0.05:
        Lam = Lam + (0.05 - w[0]) * np.eye(n)
    tests.append((f"random covariance #{j}", rng.standard_normal(n) * rng.choice([0.0, 0.1, 1.0]), Lam))
for name, m, Lam in tests:
    r, D, tot = ratio(m, Lam)
    worst = max(worst, r)
    print(f"  {name:55s} D(rho||gamma)={D:12.5f}  sum of marginal D={tot:12.5f}  ratio={r:.5f}")
print(f"max ratio over tests = {worst:.5f}  <=  frame constant {fw[-1]:.5f}: {worst <= fw[-1] + 1e-9}")
