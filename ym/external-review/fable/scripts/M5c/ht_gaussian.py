#!/usr/bin/env python3
"""M5c / ledger HT: independent checks of the Gaussian ingredients of
ym/reviews/purity-uv-audit.md sections 3-6.  NumPy only, one thread.

Checks (all floating point, no enclosures):
  A. open-box transverse spectrum: nonzero eigenvalues of d1^T d1 on an open
     m1 x m2 x m3 box equal 4 sum_i sin^2(pi n_i/(2 m_i)) with multiplicity
     (k(n)-1)_+, k(n) = number of nonzero n_i   (section 6 claim).
  B. |det[U,D]| = 1 and the twisted periodic-time determinant
       det(K^* K) = prod_j 2 (cosh(q w_j) - cos theta)          (formula (7)),
     with my own BFS tree (different from the source's ordered tree).
  C. boundary pinning inequality (10): det H0 / det (H0)_II >= 1, with the
     boundary-restricted tree described in section 5, plus the largest
     Gaussian variances of chords and temporal variables (variance check).
  D. Stefan-Boltzmann limit: q^3 Phi(q)/(h vol) against pi^2/45, on the
     infinite lattice (momentum integral) and on finite open boxes, and the
     leading lattice artefact coefficient against (8/21) pi^2.
"""
import itertools
import math
import sys
import numpy as np


# ------------------------------------------------------------------ box complex
def box_complex(m):
    m1, m2, m3 = m
    vid = {}
    for x in range(m1):
        for y in range(m2):
            for z in range(m3):
                vid[(x, y, z)] = len(vid)
    edges = []      # (v_from, v_to, direction)
    eid = {}
    for (x, y, z) in vid:
        for d, (dx, dy, dz) in enumerate(((1, 0, 0), (0, 1, 0), (0, 0, 1))):
            w = (x + dx, y + dy, z + dz)
            if w in vid:
                eid[((x, y, z), d)] = len(edges)
                edges.append(((x, y, z), w, d))
    faces = []
    for (x, y, z) in vid:
        for (a, b) in ((0, 1), (0, 2), (1, 2)):
            da = [0, 0, 0]; da[a] = 1
            db = [0, 0, 0]; db[b] = 1
            pa = (x + da[0], y + da[1], z + da[2])
            pb = (x + db[0], y + db[1], z + db[2])
            pab = (pa[0] + db[0], pa[1] + db[1], pa[2] + db[2])
            if pab in vid:
                # circulation: e(x,a) + e(x+a,b) - e(x+b,a) - e(x,b)
                faces.append(((eid[((x, y, z), a)], 1), (eid[(pa, b)], 1), (eid[(pb, a)], -1), (eid[((x, y, z), b)], -1)))
    nv, ne, nf = len(vid), len(edges), len(faces)
    d0 = np.zeros((ne, nv))
    for i, (v, w, d) in enumerate(edges):
        d0[i, vid[v]] = -1
        d0[i, vid[w]] = 1
    d1 = np.zeros((nf, ne))
    for i, f in enumerate(faces):
        for e, s in f:
            d1[i, e] = s
    return vid, edges, eid, faces, d0, d1


def transverse_eigs(d0, d1):
    nv = d0.shape[1]
    ne = d0.shape[0]
    ev = np.linalg.eigvalsh(d1.T @ d1)
    ntr = ne - (nv - 1)
    assert np.all(np.abs(ev[: ne - ntr]) < 1e-9), "kernel of curl^2 bigger than gradients?"
    return ev[ne - ntr:]


def formula_eigs(m):
    out = []
    for n in itertools.product(*[range(mi) for mi in m]):
        k = sum(1 for x in n if x)
        lam = 4 * sum(math.sin(math.pi * ni / (2 * mi)) ** 2 for ni, mi in zip(n, m))
        out.extend([lam] * max(k - 1, 0))
    return np.sort(np.array(out))


# ------------------------------------------------------------------ trees
def bfs_tree(vid, edges):
    adj = {v: [] for v in vid}
    for i, (v, w, d) in enumerate(edges):
        adj[v].append((w, i))
        adj[w].append((v, i))
    root = (0, 0, 0)
    seen = {root}
    tree = set()
    queue = [root]
    while queue:
        v = queue.pop(0)
        for w, i in adj[v]:
            if w not in seen:
                seen.add(w)
                tree.add(i)
                queue.append(w)
    assert len(tree) == len(vid) - 1
    return tree


def boundary_tree(m, vid, eid):
    """Tree of purity-uv-audit section 5: restricts to a spanning tree of the boundary sphere."""
    m1, m2, m3 = m
    tree = set()
    top = m3 - 1
    for x in range(m1 - 1):                    # bottom face, ordered paths: x-run on y=0
        tree.add(eid[((x, 0, 0), 0)])
    for x in range(m1):                        # then y-runs
        for y in range(m2 - 1):
            tree.add(eid[((x, y, 0), 1)])
    for x in range(m1):                        # vertical columns over the perimeter
        for y in range(m2):
            if x in (0, m1 - 1) or y in (0, m2 - 1):
                for z in range(m3 - 1):
                    tree.add(eid[((x, y, z), 2)])
    for y in range(1, m2 - 1):                 # horizontal runs into the top-face interior
        for x in range(0, m1 - 2):
            tree.add(eid[((x, y, top), 0)])
    for x in range(1, m1 - 1):                 # interior columns stopping one below the top
        for y in range(1, m2 - 1):
            for z in range(0, m3 - 2):
                tree.add(eid[((x, y, z), 2)])
    assert len(tree) == len(vid) - 1, (len(tree), len(vid) - 1)
    return tree


def is_spanning_tree(nv, edge_pairs):
    parent = list(range(nv))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for a, b in edge_pairs:
        ra, rb = find(a), find(b)
        if ra == rb:
            return False
        parent[ra] = rb
    return len(edge_pairs) == nv - 1


# ------------------------------------------------------------------ periodic-time forms
def cylinder_matrix(d0, d1, tree, q, theta=0.0):
    """Rows: spatial faces and time faces of box x Z_q; columns: (chords a_k, non-root b_k).
    One colour, twist e^{i theta} on the seam (k = q-1 -> 0).  Returns K, chord list."""
    ne, nv = d0.shape
    nf = d1.shape[0]
    chords = [e for e in range(ne) if e not in tree]
    nc = len(chords)
    U = np.zeros((ne, nc))
    for j, e in enumerate(chords):
        U[e, j] = 1
    D = d0[:, 1:]                      # root = vertex 0 deleted
    nb = nv - 1
    ncol = q * (nc + nb)
    K = np.zeros((q * (nf + ne), ncol), dtype=np.complex128)
    for k in range(q):
        a0 = k * (nc + nb)
        b0 = a0 + nc
        kn = (k + 1) % q
        an = kn * (nc + nb)
        K[k * (nf + ne): k * (nf + ne) + nf, a0:a0 + nc] += d1 @ U
        r0 = k * (nf + ne) + nf
        K[r0:r0 + ne, a0:a0 + nc] += U
        K[r0:r0 + ne, b0:b0 + nb] += D
        tw = np.exp(1j * theta) if k == q - 1 else 1.0
        K[r0:r0 + ne, an:an + nc] += -tw * U
    return K, chords, U, D


def check_A():
    print("A. open-box transverse spectrum vs 4 sum sin^2(pi n_i/(2 m_i)), multiplicity (k(n)-1)_+")
    for m in ((2, 2, 2), (2, 3, 2), (3, 4, 5), (4, 4, 4), (5, 3, 6), (6, 6, 6)):
        vid, edges, eid, faces, d0, d1 = box_complex(m)
        ev = transverse_eigs(d0, d1)
        fe = formula_eigs(m)
        ok = len(ev) == len(fe)
        diff = float(np.max(np.abs(ev - fe))) if ok else float("nan")
        print(f"   box {m}: v={len(vid)} e={len(edges)} transverse={len(ev)} formula count={len(fe)} max|diff|={diff:.2e} min eig={ev.min():.5f}")


def check_B():
    print("B. |det[U,D]| and twisted determinant (7): log det K*K - sum_j log 2(cosh q w_j - cos theta)")
    for m in ((2, 3, 2), (3, 3, 3), (3, 4, 2)):
        vid, edges, eid, faces, d0, d1 = box_complex(m)
        tree = bfs_tree(vid, edges)
        lam = transverse_eigs(d0, d1)
        w = np.arccosh(1 + lam / 2)
        worst = 0.0
        for q in (2, 3, 5):
            for theta in (0.0, 0.7, math.pi):
                K, chords, U, D = cylinder_matrix(d0, d1, tree, q, theta)
                sign, ld = np.linalg.slogdet(K.conj().T @ K)
                ref = float(np.sum(np.log(2 * (np.cosh(q * w) - math.cos(theta)))))
                worst = max(worst, abs(ld - ref))
        detUD = abs(np.linalg.det(np.hstack([U, D])))
        print(f"   box {m}: chords={len(chords)} |det[U,D]|={detUD:.12f} max abs log-det difference over q in (2,3,5), theta in (0,0.7,pi) = {worst:.2e}")


def check_C():
    print("C. inequality (10) with the boundary-restricted tree; Gaussian variances at g=1")
    print("   box        q  n_var  k_pinned  logdetH0-logdet(H0)_II  logdet(boundary Gram)  max Var(chord)  M log(2M)  max Var(b)")
    for m, q in (((3, 3, 3), 2), ((3, 3, 3), 3), ((4, 4, 4), 2), ((4, 3, 5), 3), ((5, 5, 5), 2), ((6, 6, 6), 2), ((7, 7, 7), 2)):
        vid, edges, eid, faces, d0, d1 = box_complex(m)
        tree = boundary_tree(m, vid, eid)
        inv = {i: v for v, i in vid.items()}

        def on_bdry(p):
            return any(p[i] in (0, m[i] - 1) for i in range(3))
        bverts = [vid[p] for p in vid if on_bdry(p)]
        # boundary graph edges = edges lying in the boundary surface (both ends on it; m_i >= 3)
        bedges = [i for i, (v, w, d) in enumerate(edges) if on_bdry(v) and on_bdry(w)]
        remap = {v: j for j, v in enumerate(bverts)}
        pairs = [(remap[vid[edges[i][0]]], remap[vid[edges[i][1]]]) for i in bedges if i in tree]
        assert is_spanning_tree(len(bverts), pairs), "tree does not restrict to a spanning tree of the boundary"
        assert is_spanning_tree(len(vid), [(vid[edges[i][0]], vid[edges[i][1]]) for i in tree])
        K, chords, U, D = cylinder_matrix(d0, d1, tree, q, 0.0)
        K = K.real
        H0 = K.T @ K
        nc, nb = len(chords), len(vid) - 1
        pinned = []
        bset = set(bedges)
        for k in range(q):
            base = k * (nc + nb)
            for j, e in enumerate(chords):
                if e in bset:
                    pinned.append(base + j)
            for v in range(1, len(vid)):
                if on_bdry(inv[v]):
                    pinned.append(base + nc + (v - 1))
        pinned = np.array(sorted(pinned))
        mask = np.ones(H0.shape[0], dtype=bool)
        mask[pinned] = False
        ld0 = np.linalg.slogdet(H0)[1]
        ldI = np.linalg.slogdet(H0[np.ix_(mask, mask)])[1]
        # boundary Gram: rows whose support is inside pinned columns
        rows = [i for i in range(K.shape[0]) if np.all(K[i, mask] == 0) and np.any(K[i] != 0)]
        Kb = K[np.ix_(rows, pinned)]
        sgn, ldb = np.linalg.slogdet(Kb.T @ Kb)
        cov = np.linalg.inv(H0)
        var = np.diag(cov)
        vch = max(var[k * (nc + nb): k * (nc + nb) + nc].max() for k in range(q))
        vb = max(var[k * (nc + nb) + nc: (k + 1) * (nc + nb)].max() for k in range(q))
        M = max(m)
        print(f"   {str(m):10s} {q}  {H0.shape[0]:5d}  {len(pinned):6d}   {ld0-ldI:14.6f}        {ldb:14.6f} (sign {sgn:+.0f})   {vch:10.4f}   {M*math.log(2*M):8.3f}   {vb:8.4f}")


def psi(x):
    return -np.log1p(-np.exp(-x))


def check_D():
    print("D. Stefan-Boltzmann: q^3 Phi(q)/(h vol) vs pi^2/45 = %.8f" % (math.pi ** 2 / 45))
    sb = math.pi ** 2 / 45
    print("   infinite lattice (midpoint momentum grid n^3 over the octant [0,pi]^3):")
    import os
    n = int(os.environ.get("HT_D_N", "400"))
    print(f"     (grid n = {n}; the log singularity at k=0 is resolved only for q << n/pi)")
    k = (np.arange(n) + 0.5) * math.pi / n
    s2 = 2 * np.sin(k / 2) ** 2            # (1/2) khat_i^2
    qlist = [int(x) for x in os.environ.get("HT_D_Q", "2,3,4,6,8,12,16,24,32").split(",")]
    for q in qlist:
        tot = 0.0
        for i in range(n):                  # chunk over the first axis
            arg = 1 + s2[i] + s2[:, None] + s2[None, :]
            w = np.arccosh(arg)
            tot += psi(q * w).sum()
        # 2 polarisations, density d^3k/(2 pi)^3 over the full zone = 8 octants
        val = 2 * tot * (math.pi / n) ** 3 * 8 / (2 * math.pi) ** 3
        ratio = q ** 3 * val / sb
        print(f"     q={q:3d}  q^3 Phi/(h vol)={q**3*val:.8f}  ratio to SB={ratio:.6f}  (ratio-1) q^2={(ratio-1)*q*q:.4f}   [(8/21) pi^2 = {8*math.pi**2/21:.4f}]")
    print("   finite open cubic boxes of side m (exact mode sum with multiplicity (k(n)-1)_+):")
    for m in (16, 32, 64, 128):
        p = math.pi * np.arange(m) / m
        s2 = 2 * np.sin(p / 2) ** 2
        nz = (np.arange(m) > 0).astype(int)
        line = []
        for q in (4, 8, 16):
            tot = 0.0
            for i in range(m):
                arg = 1 + s2[i] + s2[:, None] + s2[None, :]
                kk = nz[i] + nz[:, None] + nz[None, :]
                mult = np.clip(kk - 1, 0, None)
                with np.errstate(divide="ignore", invalid="ignore"):
                    w = np.arccosh(arg)
                    term = np.where(mult > 0, mult * psi(q * np.where(mult > 0, w, 1.0)), 0.0)
                tot += term.sum()
            line.append(f"q={q}: {q**3*tot/m**3/sb:.4f}")
        print(f"     m={m:4d}  ratio to SB  " + "   ".join(line) + f"    (q/m = {4/m:.3f}, {8/m:.3f}, {16/m:.3f})")


if __name__ == "__main__":
    which = sys.argv[1:] or ["A", "B", "C", "D"]
    np.set_printoptions(linewidth=200)
    if "A" in which:
        check_A()
    if "B" in which:
        check_B()
    if "C" in which:
        check_C()
    if "D" in which:
        check_D()
