#!/usr/bin/env python3
"""M5a Monte Carlo test (numerical evidence only).

Wilson lattice gauge theory with weight exp(-beta * sum_f (1 - ReTr U_f / d)) on a periodic L^4 torus,
G = SU(2) (d = 2, h = 3) or G = U(1) (d = 1, h = 1).  Full Gibbs measure, no gauge fixing in the dynamics.

Observable (as in ym/proofs/maxwell-local.md): on every translate of the open 2^4 cube D choose a rooted
spanning tree, form the root-based holonomies of the fundamental cycles (tree-gauged chords) and take
X_e = sqrt(beta) * log in the orthonormal basis of the Lie algebra for (X,Y) = ReTr(X^* Y)/d.

Prediction (lattice Maxwell): Cov(X_e^a, X_e'^b) = delta_ab * C_ee',  C = A^+ P_D (A^+)^T, where A is d_1 of D
restricted to the chord columns and P_D is the Z^4 exact projection restricted to the faces of D.

usage: mc_patch.py GROUP L BETA NITER SEED       (L must be even: checkerboard updates)
"""
import functools
import itertools
import sys
import time
import numpy as np

from linalg_checks import box_complex, P_table, P_on_faces

print = functools.partial(print, flush=True)
np.set_printoptions(linewidth=170, precision=4, suppress=True)


# ------------------------------------------------------------------ group backends (component-first arrays)
class SU2:
    h = 3
    name = "SU(2)"

    @staticmethod
    def one(shape):
        u = np.zeros((4,) + shape)
        u[0] = 1.0
        return u

    @staticmethod
    def mul(a, b):
        # (a0 + i a.sigma)(b0 + i b.sigma) = a0 b0 - a.b + i (a0 b + b0 a - a x b).sigma
        return np.stack([
            a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3],
            a[0] * b[1] + b[0] * a[1] - (a[2] * b[3] - a[3] * b[2]),
            a[0] * b[2] + b[0] * a[2] - (a[3] * b[1] - a[1] * b[3]),
            a[0] * b[3] + b[0] * a[3] - (a[1] * b[2] - a[2] * b[1]),
        ])

    @staticmethod
    def inv(a):
        return np.stack([a[0], -a[1], -a[2], -a[3]])

    @staticmethod
    def retr_over_d(a):          # ReTr(U)/d
        return a[0]

    @staticmethod
    def log(a):
        """Coordinates x in R^3 with U = exp(i x.sigma); (X,X) = Tr(X^*X)/2 = |x|^2."""
        r = np.sqrt(a[1] ** 2 + a[2] ** 2 + a[3] ** 2)
        th = np.arctan2(r, a[0])
        fac = np.where(r > 1e-12, th / np.maximum(r, 1e-300), 1.0)
        return np.stack([a[1] * fac, a[2] * fac, a[3] * fac])

    @staticmethod
    def heatbath(A, beta, rng):
        """New link U with density prop. to exp(beta * (U A)_0), A = staple sum (quaternion, not unit)."""
        k = np.sqrt((A ** 2).sum(axis=0))
        V = A / k
        alpha = (beta * k).ravel()
        n = alpha.size
        w0 = np.empty(n)
        todo = np.arange(n)
        while todo.size:                      # Kennedy-Pendleton
            a = alpha[todo]
            m = todo.size
            r1 = 1.0 - rng.random(m)
            r2 = rng.random(m)
            r3 = 1.0 - rng.random(m)
            r4 = rng.random(m)
            delta = -(np.log(r1) + np.cos(2 * np.pi * r2) ** 2 * np.log(r3)) / a
            acc = r4 ** 2 <= 1.0 - delta / 2.0
            w0[todo[acc]] = 1.0 - delta[acc]
            todo = todo[~acc]
        w0 = w0.reshape(k.shape)
        rad = np.sqrt(np.maximum(0.0, 1.0 - w0 ** 2))
        ct = 2.0 * rng.random(k.shape) - 1.0
        st = np.sqrt(1.0 - ct ** 2)
        ph = 2 * np.pi * rng.random(k.shape)
        W = np.stack([w0, rad * st * np.cos(ph), rad * st * np.sin(ph), rad * ct])
        return SU2.mul(W, SU2.inv(V))         # U = W V^-1

    @staticmethod
    def overrelax(U, A):
        k = np.sqrt((A ** 2).sum(axis=0))
        Vi = SU2.inv(A / k)
        return SU2.mul(Vi, SU2.mul(SU2.inv(U), Vi))


class U1:
    h = 1
    name = "U(1)"

    @staticmethod
    def one(shape):
        return np.ones((1,) + shape, dtype=complex)

    @staticmethod
    def mul(a, b):
        return a * b

    @staticmethod
    def inv(a):
        return np.conj(a)

    @staticmethod
    def retr_over_d(a):
        return a[0].real

    @staticmethod
    def log(a):
        return np.angle(a)                    # shape (1, ...)

    @staticmethod
    def heatbath(A, beta, rng):
        # weight exp(beta Re(U A)) = exp(beta |A| cos(theta + arg A))
        th = rng.vonmises(-np.angle(A), beta * np.abs(A))
        return np.exp(1j * th)

    @staticmethod
    def overrelax(U, A):
        ph = A / np.abs(A)
        return np.conj(U) * np.conj(ph) ** 2


# ------------------------------------------------------------------ lattice
def shift(F, mu, s=1):
    """F(x) -> F(x + s e_mu); lattice axes are the last four."""
    return np.roll(F, -s, axis=F.ndim - 4 + mu)


def staple_sum(G, U, mu):
    A = 0.0
    for nu in range(4):
        if nu == mu:
            continue
        Unu_xmu = shift(U[nu], mu)
        up = G.mul(Unu_xmu, G.mul(G.inv(shift(U[mu], nu)), G.inv(U[nu])))
        dn = G.mul(G.inv(shift(Unu_xmu, nu, -1)), G.mul(G.inv(shift(U[mu], nu, -1)), shift(U[nu], nu, -1)))
        A = A + up + dn
    return A


def mean_action(G, U, beta):
    """Returns (mean of s_f, mean of exp(beta s_f / 2)) over all 6 L^4 faces."""
    tot = 0.0
    em = 0.0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            Pl = G.mul(G.mul(U[mu], shift(U[nu], mu)), G.mul(G.inv(shift(U[mu], nu)), G.inv(U[nu])))
            sf = 1.0 - G.retr_over_d(Pl)
            tot += sf.mean()
            em += np.exp(beta * sf / 2.0).mean()
    return tot / 6.0, em / 6.0


def sweep(G, U, beta, rng, parity, kind):
    for mu in range(4):
        for par in (0, 1):
            A = staple_sum(G, U, mu)
            new = G.heatbath(A, beta, rng) if kind == "hb" else G.overrelax(U[mu], A)
            U[mu] = np.where(parity == par, new, U[mu])


# ------------------------------------------------------------------ patch trees and readings
VERTS = list(itertools.product((0, 1), repeat=4))


def patch_trees(rng):
    edges = [(x, mu) for x in VERTS for mu in range(4) if x[mu] == 0]
    ordered = [(x, mu) for (x, mu) in edges if all(x[nu] == 0 for nu in range(mu + 1, 4))]
    gray = [i ^ (i >> 1) for i in range(16)]
    gv = [tuple((g >> c) & 1 for c in range(4)) for g in gray]
    path = []
    for a, b in zip(gv[:-1], gv[1:]):
        mu = [c for c in range(4) if a[c] != b[c]][0]
        path.append((a if a[mu] == 0 else b, mu))
    # a random spanning tree (random-weight Kruskal), fixed by the seed
    order = rng.permutation(len(edges))
    comp = {v: v for v in VERTS}

    def find(v):
        while comp[v] != v:
            v = comp[v]
        return v
    rnd = []
    for i in order:
        x, mu = edges[i]
        y = tuple(x[c] + (c == mu) for c in range(4))
        a, b = find(x), find(y)
        if a != b:
            comp[a] = b
            rnd.append(edges[i])
    return edges, {"ordered": ordered, "gray-path": path, "random": rnd}


def tree_parents(tree, root=(0, 0, 0, 0)):
    adj = {v: [] for v in VERTS}
    for (x, mu) in tree:
        y = tuple(x[c] + (c == mu) for c in range(4))
        adj[x].append((y, (x, mu), +1))
        adj[y].append((x, (x, mu), -1))
    order, seen, stack = [], {root}, [root]
    while stack:
        p = stack.pop()
        for (c, e, sgn) in adj[p]:
            if c not in seen:
                seen.add(c)
                order.append((c, p, e, sgn))
                stack.append(c)
    assert len(seen) == 16
    return order


def chord_logs(G, U, tree, chords, beta):
    """Scaled logs of tree-gauged chords for every translate of the 2^4 cube: array [chord, color, L,L,L,L]."""
    def link(e):
        x, mu = e
        F = U[mu]
        for c in range(4):
            if x[c]:
                F = shift(F, c)
        return F
    g = {(0, 0, 0, 0): G.one(U.shape[-4:])}
    for (c, p, e, sgn) in tree_parents(tree):
        g[c] = G.mul(g[p], link(e) if sgn > 0 else G.inv(link(e)))
    out = []
    for (x, mu) in chords:
        y = tuple(x[c] + (c == mu) for c in range(4))
        hol = G.mul(g[x], G.mul(link((x, mu)), G.inv(g[y])))
        out.append(np.sqrt(beta) * G.log(hol))
    return np.stack(out)


def prediction(tree, chords, Tab, R):
    verts, vid, edges, eid, faces, d0, d1 = box_complex((2, 2, 2, 2))
    P = P_on_faces(Tab, R, faces)
    A = d1[:, [eid[e] for e in chords]]
    Ap = np.linalg.pinv(A)
    return Ap @ P @ Ap.T


# ------------------------------------------------------------------ main
def main():
    gname, L, beta, niter, seed = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    G = {"su2": SU2, "u1": U1}[gname]
    assert L % 2 == 0
    rng = np.random.default_rng(seed)
    edges, trees = patch_trees(np.random.default_rng(12345))
    chords = {t: [e for e in edges if e not in set(tr)] for t, tr in trees.items()}
    print(f"group={G.name} L={L} beta={beta} niter={niter} seed={seed}; one iteration = 1 heat-bath + 2 overrelaxation sweeps")
    Tinf = P_table(32, 1)
    TL = P_table(L, 1)
    pred_inf = {t: prediction(trees[t], chords[t], Tinf, 1) for t in trees}
    pred_L = {t: prediction(trees[t], chords[t], TL, 1) for t in trees}

    coords = np.indices((L,) * 4).sum(axis=0) % 2
    U = np.stack([G.one((L,) * 4) for _ in range(4)])          # cold start
    therm = max(200, niter // 10)
    t0 = time.time()
    for _ in range(therm):
        sweep(G, U, beta, rng, coords, "hb")
        sweep(G, U, beta, rng, coords, "or")
    nblk = 10
    blk = niter // nblk
    acc = {t: np.zeros((nblk, 17, 17)) for t in trees}
    s2 = {t: np.zeros((nblk, 17)) for t in trees}     # block means of |X_e|^2 and |X_e|^4 (ratio taken per block,
    s4 = {t: np.zeros((nblk, 17)) for t in trees}     # not per configuration: avoids the O(1/sites) ratio bias)
    act = np.zeros(nblk)
    emo = np.zeros(nblk)
    for b in range(nblk):
        for _ in range(blk):
            sweep(G, U, beta, rng, coords, "hb")
            sweep(G, U, beta, rng, coords, "or")
            sweep(G, U, beta, rng, coords, "or")
            sa, se = mean_action(G, U, beta)
            act[b] += sa / blk
            emo[b] += se / blk
            for t in trees:
                X = chord_logs(G, U, trees[t], chords[t], beta)          # [17, h, L^4]
                X = X.reshape(17, G.h, -1)
                acc[t][b] += np.einsum("eax,fax->ef", X, X) / (G.h * X.shape[-1] * blk)
                n2 = (X ** 2).sum(axis=1)                                # |X_e|^2  [17, sites]
                s2[t][b] += n2.mean(axis=1) / blk
                s4[t][b] += (n2 ** 2).mean(axis=1) / blk
    print(f"time {time.time()-t0:.1f}s")
    a, da = act.mean(), act.std(ddof=1) / np.sqrt(nblk)
    print(f"beta*<s_f> = {beta*a:.5f} +- {beta*da:.5f}   (Maxwell prediction h/4 = {G.h/4:.4f})")
    print(f"<exp(beta s_f/2)> = {emo.mean():.5f} +- {emo.std(ddof=1)/np.sqrt(nblk):.5f}   (Gaussian value (4/3)^(h/2) = {(4/3)**(G.h/2):.5f})")
    for t in trees:
        C = acc[t].mean(axis=0)
        dC = acc[t].std(axis=0, ddof=1) / np.sqrt(nblk)
        for lab, Cp in (("Z^4 Maxwell", pred_inf[t]), (f"exact part on {L}^4 torus", pred_L[t])):
            w, V = np.linalg.eigh(Cp)
            Wh = V @ np.diag(w ** -0.5) @ V.T
            lam = np.linalg.eigvalsh(Wh @ C @ Wh)
            kl = 0.5 * np.sum(lam - 1 - np.log(lam))
            rel = np.linalg.norm(C - Cp) / np.linalg.norm(Cp)
            z = (C - Cp) / np.maximum(dC, 1e-12)
            print(f"tree={t:9s} vs {lab:26s}: rel Frobenius err={rel:.4f}  whitened eig in [{lam[0]:.4f},{lam[-1]:.4f}]"
                  f"  beta*(max-1)={beta*(lam[-1]-1):.2f}  Gaussian KL/color={kl:.5f}  rms z-score={np.sqrt((z**2).mean()):.2f}")
        d = np.diag(C)
        dp = np.diag(pred_inf[t])
        m4b = (s4[t] / s2[t] ** 2).mean(axis=1)
        k4 = m4b.mean()
        print(f"   diag MC   min/max = {d.min():.4f}/{d.max():.4f};  diag Z^4 prediction min/max = {dp.min():.4f}/{dp.max():.4f};"
              f"  max stat err on diag = {np.diag(dC).max():.4f}")
        print(f"   <|X_e|^4>/<|X_e|^2>^2 averaged over chords = {k4:.4f} +- {m4b.std(ddof=1)/np.sqrt(nblk):.4f}"
              f"   (Gaussian value {1+2.0/G.h:.4f})")
    t = "ordered"
    print("ordered tree, first 6x6 block of C_MC:\n", acc[t].mean(axis=0)[:6, :6])
    print("ordered tree, first 6x6 block of Z^4 Maxwell prediction:\n", pred_inf[t][:6, :6])


if __name__ == "__main__":
    main()
