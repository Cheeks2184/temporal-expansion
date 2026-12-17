#!/usr/bin/env python3
"""M5a deterministic linear-algebra checks of lemmas used in
ym/proofs/maxwell-local.md (sections 3-4) and ym/proofs/maxwell-scale.md (section 2).

Numerical evidence only.  numpy only, single thread.

Checks
  A. trace identity  tr(P_B) - (1/2) #faces(B) = 1 + (1/2) sum_j v/n_j - (1/2) sum_{j<l} v/(n_j n_l)
     and diagonal of the Z^4 exact projection P equal to 1/2.
  B. restriction estimate (8): eigenvalues of Sigma_inf = res_D P res_D^* on S_D^ex lie in [c,1] with c
     bounded below as k grows (k = 2..5), and the same for Sigma_i = R_i R_i^* in an open box.
  C. P_B - res_B P res_B^* is positive semidefinite with trace given by A.
  D. maxwell-scale section 2: Schur complement on boundary chords dominates the boundary Gram matrix,
     which is an integer positive definite matrix (det >= 1).
  E. maxwell-scale section 2: diagonal of the open-box edge Hodge Green function Delta_1^{-1} stays O(1).
  F. maxwell-local scope bullet: variance of the unit-norm patch average on the M-torus is
     (1 - (k-1)^4/M^4)/2.
"""
import functools
import itertools
import sys
import numpy as np

print = functools.partial(print, flush=True)

np.set_printoptions(linewidth=160, precision=6, suppress=True)


# ----------------------------------------------------------------------------- open box complex
def box_complex(n):
    """Open box with n[j] vertices in direction j (4 directions).
    Returns vertex index map, edge list [(x,mu)], face list [(x,mu,nu)], d0 (E x V), d1 (F x E)."""
    n = tuple(n)
    verts = list(itertools.product(*[range(m) for m in n]))
    vid = {x: i for i, x in enumerate(verts)}
    edges = []
    for x in verts:
        for mu in range(4):
            if x[mu] + 1 < n[mu]:
                edges.append((x, mu))
    eid = {e: i for i, e in enumerate(edges)}
    faces = []
    for x in verts:
        for mu in range(4):
            for nu in range(mu + 1, 4):
                if x[mu] + 1 < n[mu] and x[nu] + 1 < n[nu]:
                    faces.append((x, mu, nu))

    def sh(x, mu):
        y = list(x)
        y[mu] += 1
        return tuple(y)

    d0 = np.zeros((len(edges), len(verts)))
    for (x, mu), i in eid.items():
        d0[i, vid[sh(x, mu)]] += 1
        d0[i, vid[x]] -= 1
    d1 = np.zeros((len(faces), len(edges)))
    for i, (x, mu, nu) in enumerate(faces):
        # (du)(x;mu,nu) = u_mu(x) + u_nu(x+mu) - u_mu(x+nu) - u_nu(x)
        d1[i, eid[(x, mu)]] += 1
        d1[i, eid[(sh(x, mu), nu)]] += 1
        d1[i, eid[(sh(x, nu), mu)]] -= 1
        d1[i, eid[(x, nu)]] -= 1
    assert np.abs(d1 @ d0).max() == 0
    return verts, vid, edges, eid, faces, d0, d1


# ----------------------------------------------------------------------------- infinite-lattice P
PAIRS = [(mu, nu) for mu in range(4) for nu in range(mu + 1, 4)]


def P_table(N, R):
    """Exact projection on the N^4 torus (zero mode removed), as a table
    T[a,b][dx] for displacements dx in [-R,R]^4.  For N large this approximates Z^4 with O(N^-4) error."""
    p = 2 * np.pi * np.fft.fftfreq(N)
    z = [np.exp(1j * p)[tuple(slice(None) if a == mu else None for a in range(4))] - 1 for mu in range(4)]
    z = [np.broadcast_to(zz, (N,) * 4) for zz in z]
    z2 = sum(np.abs(zz) ** 2 for zz in z)
    z2[0, 0, 0, 0] = 1.0
    T = {}
    idx = np.arange(-R, R + 1) % N
    sel = np.ix_(idx, idx, idx, idx)
    for a, (mu, nu) in enumerate(PAIRS):
        # row of D for face (mu,nu): (du)_{mu nu} = z_mu u_nu - z_nu u_mu
        rowa = {nu: z[mu], mu: -z[nu]}
        for b, (al, be) in enumerate(PAIRS):
            rowb = {be: z[al], al: -z[be]}
            acc = np.zeros((N,) * 4, dtype=complex)
            for c in rowa:
                if c in rowb:
                    acc = acc + rowa[c] * np.conj(rowb[c])
            acc = acc / z2
            acc[0, 0, 0, 0] = 0.0
            # P(x,a ; x',b) = (1/N^4) sum_p e^{ip(x-x')} Phat_ab(p)
            T[(a, b)] = np.real(np.fft.ifftn(acc))[sel].copy()
    return T


def P_on_faces(T, R, faces):
    nF = len(faces)
    pid = {pr: i for i, pr in enumerate(PAIRS)}
    Tall = np.stack([np.stack([T[(a, b)] for b in range(6)]) for a in range(6)])   # [a,b,dx0..dx3]
    X = np.array([f[0] for f in faces])                                            # nF x 4
    A = np.array([pid[(f[1], f[2])] for f in faces])
    P = np.zeros((nF, nF))
    for i in range(nF):                                                            # row-wise, vectorised in j
        dx = X[i][None, :] - X + R
        P[i] = Tall[A[i], A, dx[:, 0], dx[:, 1], dx[:, 2], dx[:, 3]]
    return P


def exact_basis(d1):
    """Orthonormal basis of im d1 (columns)."""
    # eigen-decomposition of the (E x E) matrix d1^T d1 is much cheaper than an SVD of d1
    w, V = np.linalg.eigh(d1.T @ d1)
    keep = w > 1e-9 * w[-1]
    return (d1 @ V[:, keep]) / np.sqrt(w[keep])


# ----------------------------------------------------------------------------- checks
def check_A():
    print("== A. trace identity for open boxes")
    for n in [(2, 2, 2, 2), (3, 3, 3, 3), (3, 4, 5, 2), (4, 4, 4, 4), (5, 3, 4, 6)]:
        verts, vid, edges, eid, faces, d0, d1 = box_complex(n)
        v = len(verts)
        m = len(edges) - v + 1
        rank = np.linalg.matrix_rank(d1)
        lhs = m - 0.5 * len(faces)
        rhs = 1 + 0.5 * sum(v / nj for nj in n) - 0.5 * sum(v / (n[j] * n[l]) for j in range(4) for l in range(j + 1, 4))
        print(f"  n={n}: chords m_B={m} rank d1={rank} faces={len(faces)} lhs={lhs} rhs={rhs} ok={abs(lhs-rhs)<1e-9 and rank==m}")


def check_BC(T, R):
    print("== B. restriction estimate (8) for the infinite lattice: spectrum of res_D P res_D^* on S_D^ex")
    for k in [2, 3, 4, 5]:
        verts, vid, edges, eid, faces, d0, d1 = box_complex((k,) * 4)
        P = P_on_faces(T, R, faces)
        Q = exact_basis(d1)
        # range of res P res^* must lie in S_D^ex
        leak = np.abs(P - Q @ (Q.T @ P)).max()
        S = Q.T @ P @ Q
        ev = np.linalg.eigvalsh(S)
        print(f"  k={k}: dim S_D^ex={Q.shape[1]} faces={len(faces)} diag(P) in [{P.diagonal().min():.6f},{P.diagonal().max():.6f}]"
              f" leak outside exact space={leak:.2e}  eig min={ev[0]:.5f} max={ev[-1]:.5f}")
    print("== B'/C. open box B and patches: Sigma_i=R_i R_i^*, and P_B - res_B P res_B^* >= 0")
    for n, k in [((5, 5, 5, 5), 2), ((5, 5, 5, 5), 3), ((6, 5, 5, 4), 2)]:
        verts, vid, edges, eid, faces, d0, d1 = box_complex(n)
        QB = exact_basis(d1)                     # F x m_B
        v = len(verts)
        mB = QB.shape[1]
        fid = {f: i for i, f in enumerate(faces)}
        PinfB = P_on_faces(T, R, faces) if len(faces) <= 6000 else None
        if PinfB is not None:
            PB = QB @ QB.T
            Dm = PB - PinfB
            ev = np.linalg.eigvalsh((Dm + Dm.T) / 2)
            rhs = 1 + 0.5 * sum(v / nj for nj in n) - 0.5 * sum(v / (n[j] * n[l]) for j in range(4) for l in range(j + 1, 4))
            print(f"  B={n}: m_B={mB} min eig(P_B - res P res^*)={ev[0]:.2e}  trace={np.trace(Dm):.5f} formula={rhs:.5f}")
        for off in [(0, 0, 0, 0), (1, 1, 1, 1), (n[0] - k, n[1] - k, n[2] - k, n[3] - k), (0, 2, 1, 1)]:
            if any(off[c] + k > n[c] for c in range(4)):
                continue
            vD, vidD, eD, eidD, fD, d0D, d1D = box_complex((k,) * 4)
            QD = exact_basis(d1D)
            rows = [fid[(tuple(x[c] + off[c] for c in range(4)), mu, nu)] for (x, mu, nu) in fD]
            Rm = QD.T @ QB[rows, :]              # restriction S_B^ex -> S_D^ex in orthonormal bases
            leak = np.abs(QB[rows, :] - QD @ Rm).max()
            ev = np.linalg.eigvalsh(Rm @ Rm.T)
            msg = f"    k={k} offset={off}: eig(R R^*) in [{ev[0]:.5f},{ev[-1]:.5f}] leak={leak:.1e}"
            if PinfB is not None:
                Sinf = QD.T @ PinfB[np.ix_(rows, rows)] @ QD
                evd = np.linalg.eigvalsh(Rm @ Rm.T - Sinf)
                w, Vv = np.linalg.eigh(Sinf)
                Wh = Vv @ np.diag(w ** -0.5) @ Vv.T
                lam = np.linalg.eigvalsh(Wh @ (Rm @ Rm.T) @ Wh)
                kl = 0.5 * np.sum(lam - 1 - np.log(lam))
                msg += f"  min eig(Sigma_i-Sigma_inf)={evd[0]:.1e} tr={evd.sum():.4f}  KL(N(0,Sigma_i)||N(0,Sigma_inf))/color={kl:.4f}"
            print(msg)


def check_D():
    print("== D. boundary Schur complement vs boundary Gram matrix (maxwell-scale section 2)")
    for n in [(3, 3, 3, 3), (4, 4, 4, 4), (4, 3, 5, 3)]:
        verts, vid, edges, eid, faces, d0, d1 = box_complex(n)
        isb = {x: any(x[c] in (0, n[c] - 1) for c in range(4)) for x in verts}
        # edges in the boundary complex: both endpoints boundary and the edge lies in a boundary 3-face
        def e_in_bdry(e):
            x, mu = e
            return any(x[c] in (0, n[c] - 1) for c in range(4) if c != mu)
        def f_in_bdry(f):
            x, mu, nu = f
            return any(x[c] in (0, n[c] - 1) for c in range(4) if c not in (mu, nu))
        both = [e for e in edges if isb[e[0]] and isb[tuple(e[0][c] + (c == e[1]) for c in range(4))]]
        claim = all(e_in_bdry(e) for e in both)
        bedges = [e for e in edges if e_in_bdry(e)]
        # spanning trees by BFS: boundary tree on boundary complex, interior tree, one connector
        import collections
        def bfs_tree(vset, eset):
            adj = collections.defaultdict(list)
            for (x, mu) in eset:
                y = tuple(x[c] + (c == mu) for c in range(4))
                if x in vset and y in vset:
                    adj[x].append((y, (x, mu)))
                    adj[y].append((x, (x, mu)))
            root = sorted(vset)[0]
            seen = {root}
            tree = []
            dq = collections.deque([root])
            while dq:
                x = dq.popleft()
                for y, e in adj[x]:
                    if y not in seen:
                        seen.add(y)
                        tree.append(e)
                        dq.append(y)
            assert seen == set(vset), "not connected"
            return tree
        bverts = {x for x in verts if isb[x]}
        iverts = {x for x in verts if not isb[x]}
        tree = bfs_tree(bverts, bedges)
        if iverts:
            tree += bfs_tree(iverts, edges)
            # one connector edge
            for e in edges:
                x, mu = e
                y = tuple(x[c] + (c == mu) for c in range(4))
                if (x in iverts) != (y in iverts):
                    tree.append(e)
                    break
        assert len(tree) == len(verts) - 1
        tset = set(tree)
        bch = [e for e in bedges if e not in tset]
        ich = [e for e in edges if e not in tset and not e_in_bdry(e)]
        cb = [eid[e] for e in bch]
        ci = [eid[e] for e in ich]
        H = d1.T @ d1
        Hbb = H[np.ix_(cb, cb)]
        Hbi = H[np.ix_(cb, ci)]
        Hii = H[np.ix_(ci, ci)]
        Sch = Hbb - Hbi @ np.linalg.solve(Hii, Hbi.T) if ci else Hbb
        rowsb = [i for i, f in enumerate(faces) if f_in_bdry(f)]
        Gb = d1[np.ix_(rowsb, cb)].T @ d1[np.ix_(rowsb, cb)]
        evG = np.linalg.eigvalsh(Gb)
        evD = np.linalg.eigvalsh(Sch - Gb)
        sG, ldG = np.linalg.slogdet(Gb)
        sS, ldS = np.linalg.slogdet(Sch)
        print(f"  n={n}: edges w/ both endpoints on bdry all in bdry complex: {claim};  #bdry chords={len(cb)} #interior chords={len(ci)}"
              f"\n     min eig Gram_bdry={evG[0]:.4f} (integer matrix: {np.allclose(Gb, np.round(Gb))}) logdet Gram={ldG:.3f} logdet Schur={ldS:.3f}"
              f" min eig(Schur-Gram)={evD[0]:.2e}")


def check_E():
    print("== E. diagonal of open-box edge Hodge Green function Delta_1^{-1} (direction-0 edges)")
    for n in [4, 8, 16, 24, 32]:
        m = np.arange(1, n)
        lam_e = 4 * np.sin(np.pi * m / (2 * n)) ** 2                       # dd^* on n-1 edges
        j = np.arange(1, n)
        psi_e = np.sqrt(2.0 / n) * np.sin(np.pi * np.outer(m, j) / n)      # [mode, edge]
        mv = np.arange(0, n)
        lam_v = 4 * np.sin(np.pi * mv / (2 * n)) ** 2                      # d^*d on n vertices
        jv = np.arange(0, n)
        psi_v = np.cos(np.pi * np.outer(mv, jv + 0.5) / n)
        psi_v /= np.linalg.norm(psi_v, axis=1, keepdims=True)
        best = 0.0
        where = None
        for ie in sorted({0, (n - 1) // 2, n - 2}):
            for iv in sorted({0, n // 2}):
                we = psi_e[:, ie] ** 2
                wv = psi_v[:, iv] ** 2
                lam = (lam_e[:, None, None, None] + lam_v[None, :, None, None]
                       + lam_v[None, None, :, None] + lam_v[None, None, None, :])
                w = we[:, None, None, None] * wv[None, :, None, None] * wv[None, None, :, None] * wv[None, None, None, :]
                g = float((w / lam).sum())
                if g > best:
                    best, where = g, (ie, iv)
        print(f"  n={n}: max sampled diagonal entry = {best:.5f} at (edge pos, transverse pos)={where}")


def check_F():
    print("== F. variance of unit-norm patch average of F_01 on the periodic M-torus (exact part only)")
    for M, k in [(8, 3), (8, 5), (12, 4), (12, 7), (16, 5)]:
        p = 2 * np.pi * np.fft.fftfreq(M)
        z = [np.broadcast_to(np.exp(1j * p)[tuple(slice(None) if a == mu else None for a in range(4))] - 1, (M,) * 4) for mu in range(4)]
        z2 = sum(np.abs(zz) ** 2 for zz in z)
        z2[0, 0, 0, 0] = 1
        Ph = (np.abs(z[0]) ** 2 + np.abs(z[1]) ** 2) / z2
        Ph[0, 0, 0, 0] = 0
        w = np.zeros((M,) * 4)
        w[: k - 1, : k - 1, : k - 1, : k - 1] = 1.0 / (k - 1) ** 2
        wh = np.fft.fftn(w)
        var = float((np.abs(wh) ** 2 * Ph).sum() / M ** 4)
        print(f"  M={M} k={k}: var={var:.8f}  claimed (1-(k-1)^4/M^4)/2={(1-(k-1)**4/M**4)/2:.8f}")


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 32
    R = 6
    check_A()
    print(f"-- building P table from N={N} torus (proxy for Z^4), |dx|<= {R}")
    T = P_table(N, R)
    check_BC(T, R)
    check_D()
    check_E()
    check_F()
