#!/usr/bin/env python3
"""Finite-patch check of ym/reviews/mesoscopic-markov.md sections 1-3.

Builds, for an open spatial k-cube D with the ordered tree (direction 3 last),
the exact covariance of all tree-gauge chord readings of the infinite-lattice
Maxwell time slice (one colour),

        Cov = B^T C B,   C = 1/f(S),  f(s) = sqrt(s(s+4)),

where the columns of B are the fundamental cycles, inverts it to get the
marginal chord precision H_D, and then checks

  (i)   H_D <= K = f(S) as quadratic forms on zero-extended chord vectors
        (inequality (2) of the review), on random vectors and on u, v;
  (ii)  the loss <u,(K-H_D)u> against <u,Cu>/depth^2 (inequality (3));
  (iii) the cross precision <u,H_D v> of two separated planar curls against
        the whole-space value <u,K v>;
  (iv)  the canonical correlations between ALL chords of two separated boxes
        X, Y inside D conditional on the other chords of the patch -- the
        quantity that controls the best possible affinity of the Maxwell
        slice law with ANY law making X and Y conditionally independent --
        together with the review's bound det(1-D0^T D0)^(1/8) and the exact
        optimum prod_i t_i^(1/2) (2/(1+t_i))^(1/2), t_i = sqrt(1-sigma_i^2).

The covariance kernel c(x) of C is computed on a periodic torus of side NT
(zero mode dropped; cycles have zero total current so it never contributes).
"""
import sys
import numpy as np

NT = 128


def bump(t):
    out = np.zeros_like(t, dtype=float)
    m = (t > 0) & (t < 1)
    out[m] = np.exp(4.0 - 1.0 / (t[m] * (1.0 - t[m])))
    return out


def kernel_C(N):
    p = 2 * np.pi * np.fft.fftfreq(N)
    c1 = 2 - 2 * np.cos(p)
    s = c1[:, None, None] + c1[None, :, None] + c1[None, None, :]
    f = np.sqrt(s * (s + 4))
    finv = np.zeros_like(f)
    finv[f > 0] = 1.0 / f[f > 0]
    return np.fft.ifftn(finv).real, f


def build(k):
    """edges per direction, chord list, and B blocks (edges_dir x chords)."""
    edges = []
    eindex = []
    for d in range(3):
        rng_ = [range(k), range(k), range(k)]
        rng_[d] = range(k - 1)
        E = np.array([(x, y, z) for x in rng_[0] for y in rng_[1] for z in rng_[2]], dtype=int)
        edges.append(E)
        idx = -np.ones((k, k, k), dtype=int)
        idx[E[:, 0], E[:, 1], E[:, 2]] = np.arange(len(E))
        eindex.append(idx)

    def is_tree(d, x):
        if d == 2:
            return True
        if d == 1:
            return x[2] == 0
        return x[1] == 0 and x[2] == 0

    chords = [(d, tuple(x)) for d in range(3) for x in edges[d] if not is_tree(d, x)]
    nc = len(chords)
    Bd = [np.zeros((len(edges[d]), nc), dtype=np.float32) for d in range(3)]

    def add_path(col, y, sign):
        y1, y2, y3 = y
        if y1 > 0:
            Bd[0][eindex[0][np.arange(y1), 0, 0], col] += sign
        if y2 > 0:
            Bd[1][eindex[1][y1, np.arange(y2), 0], col] += sign
        if y3 > 0:
            Bd[2][eindex[2][y1, y2, np.arange(y3)], col] += sign

    for col, (d, x) in enumerate(chords):
        y = list(x)
        y[d] += 1
        add_path(col, x, +1.0)
        Bd[d][eindex[d][x], col] += 1.0
        add_path(col, tuple(y), -1.0)
    return edges, eindex, chords, Bd


def chord_vector(chords, field):
    """field: dict direction -> array (k,k,k); returns chord coefficient vector."""
    return np.array([field[d][x] for d, x in chords])


def K_form(k, a, b, f):
    """<a, K b> for zero-extended horizontal fields a, b (dict dir->(k,k,k))."""
    N = f.shape[0]
    tot = 0.0
    for d in (0, 1):
        A = np.zeros((N, N, N)); A[:k, :k, :k] = a[d]
        Bf = np.zeros((N, N, N)); Bf[:k, :k, :k] = b[d]
        tot += np.sum(np.conj(np.fft.fftn(A)) * f * np.fft.fftn(Bf)).real / N ** 3
    return tot


def planar_curl(k, L, off):
    idx = np.arange(k)
    def b1(o):
        return bump((idx - o) / L)
    psi = b1(off[0])[:, None, None] * b1(off[1])[None, :, None] * b1(off[2])[None, None, :]
    def Dstar(g, ax):
        out = -g.copy()
        sl_to = [slice(None)] * 3; sl_from = [slice(None)] * 3
        sl_to[ax] = slice(1, None); sl_from[ax] = slice(0, -1)
        out[tuple(sl_to)] += g[tuple(sl_from)]
        return out
    return {0: Dstar(psi, 1), 1: -Dstar(psi, 0)}


def main():
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    L = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    ctab, _ = kernel_C(NT)
    _, f64 = kernel_C(64)
    edges, eindex, chords, Bd = build(k)
    nc = len(chords)
    print(f"k={k}: edges per direction {len(edges[0])}, chords {nc}, torus for C: {NT}")
    Cov = np.zeros((nc, nc))
    for d in range(3):
        E = edges[d]
        diff = E[:, None, :] - E[None, :, :]
        Cd = ctab[diff[..., 0] % NT, diff[..., 1] % NT, diff[..., 2] % NT]
        Bf = Bd[d].astype(np.float64)
        Cov += Bf.T @ (Cd @ Bf)
        del diff, Cd, Bf
    w = np.linalg.eigvalsh(Cov)
    print(f"chord covariance: min eig {w[0]:.4e}, max eig {w[-1]:.4e} (positive definite: {w[0] > 0})")
    H = np.linalg.inv(Cov)
    H = 0.5 * (H + H.T)
    del Cov

    # (i) H_D <= K on random chord vectors
    rng = np.random.default_rng(7)
    worst = -np.inf
    for t in range(40):
        fld = {0: np.zeros((k, k, k)), 1: np.zeros((k, k, k))}
        vec = rng.standard_normal(nc)
        if t % 2:  # localised vectors as well
            vec *= (rng.random(nc) < 0.02)
        for (d, x), val in zip(chords, vec):
            fld[d][x] = val
        hq = vec @ H @ vec
        kq = K_form(k, fld, fld, f64)
        worst = max(worst, hq / kq)
    print(f"(i)  max over 40 random chord vectors of <w,H_D w>/<w,K w> = {worst:.6f}  (claim: <= 1)")

    # planar curls, u low, v shifted in direction 3
    c0 = (k - L) // 2
    for shift in (2 * L, 3 * L):
        z0 = max(1, (k - (shift + L)) // 2)
        if z0 + shift + L > k:
            continue
        u = planar_curl(k, L, (c0, c0, z0))
        v = planar_curl(k, L, (c0, c0, z0 + shift))
        uc, vc = chord_vector(chords, u), chord_vector(chords, v)
        # sanity: u, v vanish on tree links (direction 3 absent; bottom plane untouched)
        assert abs(u[0][:, 0, 0]).max() == 0 and abs(u[1][:, :, 0]).max() == 0
        uHu, vHv, uHv = uc @ H @ uc, vc @ H @ vc, uc @ H @ vc
        uKu, uKv = K_form(k, u, u, f64), K_form(k, u, v, f64)
        # <u, C u> on the torus
        N = 64
        finv = np.zeros_like(f64); finv[f64 > 0] = 1 / f64[f64 > 0]
        uCu = 0.0
        for d in (0, 1):
            A = np.zeros((N, N, N)); A[:k, :k, :k] = u[d]
            uCu += np.sum(np.abs(np.fft.fftn(A)) ** 2 * finv).real / N ** 3
        depth = min(z0 + 1, c0 + 1, k - 1 - (z0 + L))
        print(f"(ii) L={L}, shift={shift}, u at z0={z0}: <u,H_D u>={uHu:.6f}  <u,K u>={uKu:.6f}  "
              f"loss={uKu - uHu:.3e}  <u,Cu>={uCu:.4f}  loss*depth^2/<u,Cu> = "
              f"{(uKu - uHu) * depth ** 2 / uCu:.4f} (depth~{depth})")
        print(f"(iii)                 <u,H_D v>={uHv:+.6e}  <u,K v>={uKv:+.6e}  "
              f"whitened pair correlation = {uHv / np.sqrt(uHu * vHv):+.3e}")

    # (iv) canonical correlations between two separated boxes of chords
    print("(iv) all chords of two boxes X, Y (side Lb, gap g in direction 3), conditional on the rest of the patch")
    for Lb, gap in [(3, 1), (3, 2), (4, 1), (4, 2), (4, 3), (5, 2)]:
        c1 = (k - Lb) // 2
        z1 = (k - (2 * Lb + gap)) // 2
        if z1 < 1:
            continue
        def inbox(d, x, zlo):
            hi = [c1 + Lb, c1 + Lb, zlo + Lb]
            lo = [c1, c1, zlo]
            for i in range(3):
                top = hi[i] - (1 if i == d else 0)
                if not (lo[i] <= x[i] <= top):
                    return False
            return True
        X = [i for i, (d, x) in enumerate(chords) if inbox(d, x, z1)]
        Y = [i for i, (d, x) in enumerate(chords) if inbox(d, x, z1 + Lb + 1 + gap)]
        if not X or not Y or max(x[2] for d, x in [chords[i] for i in Y]) > k - 2:
            continue
        P = H[np.ix_(X, X)]; Q = H[np.ix_(Y, Y)]; Bx = H[np.ix_(X, Y)]
        def invsqrt(M):
            ww, vv = np.linalg.eigh(M)
            return (vv / np.sqrt(ww)) @ vv.T
        D0 = invsqrt(P) @ Bx @ invsqrt(Q)
        sv = np.linalg.svd(D0, compute_uv=False)
        t = np.sqrt(1 - sv ** 2)
        bound = np.exp(np.sum(np.log(1 - sv ** 2)) / 8)
        exact = np.exp(np.sum(0.5 * np.log(t) + 0.5 * np.log(2 / (1 + t))))
        print(f"   Lb={Lb} (vertices {Lb+1} per side), link gap={gap+1}: |X|={len(X)}, |Y|={len(Y)}, "
              f"top canonical corr={sv[0]:.4f}, sum sigma^2={np.sum(sv**2):.4f}, "
              f"det-bound on affinity={bound:.5f}, exact best product affinity={exact:.5f}")


if __name__ == "__main__":
    main()
