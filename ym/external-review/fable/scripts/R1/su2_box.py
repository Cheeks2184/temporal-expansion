"""SU(2) Wilson lattice gauge theory in the box B_n = [-n,n]^4 with FIXED tangential
boundary links (the setting of wilson-filling.md / wilson-moments.md).  numpy only.

Sites are indexed 0..N-1, N = 2n+1, centre at index n.  A link (x,mu) exists for
x_mu <= N-2; it is a boundary link iff some transverse coordinate is 0 or N-1.
Energy E = sum over plaquettes of s = 1 - (1/2) Re Tr U_p (no coupling factor).
"""
import itertools
import numpy as np
from su2 import qmul, qconj, haar


class Box:
    def __init__(self, n, rng):
        self.n = n
        self.N = N = 2 * n + 1
        self.rng = rng
        self.U = np.zeros((4, N, N, N, N, 4))
        self.U[..., 0] = 1.0
        idx = np.indices((N,) * 4)
        self.exists = np.stack([idx[mu] <= N - 2 for mu in range(4)])
        self.free = np.zeros((4, N, N, N, N), dtype=bool)
        for mu in range(4):
            m = idx[mu] <= N - 2
            for nu in range(4):
                if nu != mu:
                    m &= (idx[nu] >= 1) & (idx[nu] <= N - 2)
            self.free[mu] = m
        self.parity = (idx.sum(axis=0) % 2)
        self.idx = idx
        # plaquette (mu,nu) based at x exists iff x_mu<=N-2 and x_nu<=N-2
        self.pl_exists = {(mu, nu): (idx[mu] <= N - 2) & (idx[nu] <= N - 2)
                          for mu in range(4) for nu in range(mu + 1, 4)}

    # ---- boundary / initial data -------------------------------------------------
    def set_all_haar(self):
        self.U = haar(self.rng, (4,) + (self.N,) * 4)
        self._clean()

    def set_free_identity(self):
        self.U[self.free] = np.array([1.0, 0, 0, 0])

    def set_free_haar(self):
        H = haar(self.rng, (4,) + (self.N,) * 4)
        self.U[self.free] = H[self.free]

    def _clean(self):
        # nonexistent (wrap-around) links are set to identity; they are never used
        self.U[~self.exists] = np.array([1.0, 0, 0, 0])

    # ---- geometry ------------------------------------------------------------------
    def staple_sum(self, mu):
        U = self.U
        tot = np.zeros_like(U[mu])
        for nu in range(4):
            if nu == mu:
                continue
            Unu_xmu = np.roll(U[nu], -1, axis=mu)
            up = qmul(qmul(Unu_xmu, qconj(np.roll(U[mu], -1, axis=nu))), qconj(U[nu]))
            Unu_dn = np.roll(U[nu], 1, axis=nu)                 # U_nu(x-nu)
            Unu_dn_mu = np.roll(Unu_dn, -1, axis=mu)            # U_nu(x+mu-nu)
            Umu_dn = np.roll(U[mu], 1, axis=nu)                 # U_mu(x-nu)
            dn = qmul(qmul(qconj(Unu_dn_mu), qconj(Umu_dn)), Unu_dn)
            tot += up + dn
        return tot

    def plaq(self, mu, nu):
        U = self.U
        return qmul(qmul(U[mu], np.roll(U[nu], -1, axis=mu)),
                    qmul(qconj(np.roll(U[mu], -1, axis=nu)), qconj(U[nu])))

    def s_fields(self):
        return {k: np.where(self.pl_exists[k], 1.0 - self.plaq(*k)[..., 0], 0.0) for k in self.pl_exists}

    def energy(self, r=None, s=None):
        """E(B_r): plaquettes contained in the closed cube of radius r about the centre."""
        s = self.s_fields() if s is None else s
        if r is None:
            return float(sum(np.sum(v) for v in s.values()))
        n = self.n
        lo, hi = n - r, n + r
        tot = 0.0
        for (mu, nu), v in s.items():
            m = np.ones((self.N,) * 4, dtype=bool)
            for a in range(4):
                top = hi - 1 if a in (mu, nu) else hi
                m &= (self.idx[a] >= lo) & (self.idx[a] <= top)
            tot += float(np.sum(v[m]))
        return tot

    def M(self, x=None, s=None):
        """largest chord r = sqrt(2 s) of the six positive plaquettes based at x (default centre)."""
        s = self.s_fields() if s is None else s
        if x is None:
            x = (self.n,) * 4
        return float(np.sqrt(2.0 * max(v[x] for v in s.values())))

    def M_field(self, s=None):
        s = self.s_fields() if s is None else s
        return np.sqrt(2.0 * np.maximum.reduce([v for v in s.values()]))

    # ---- dynamics --------------------------------------------------------------------
    def cool_sweep(self):
        for mu in range(4):
            for par in (0, 1):
                A = self.staple_sum(mu)
                k = np.linalg.norm(A, axis=-1, keepdims=True)
                m = self.free[mu] & (self.parity == par) & (k[..., 0] > 1e-14)
                new = qconj(A) / np.where(k > 0, k, 1.0)
                self.U[mu][m] = new[m]

    def heatbath_sweep(self, beta):
        rng = self.rng
        for mu in range(4):
            for par in (0, 1):
                A = self.staple_sum(mu)
                m = self.free[mu] & (self.parity == par)
                Am = A[m]
                k = np.linalg.norm(Am, axis=-1)
                V = Am / np.maximum(k, 1e-300)[:, None]
                a = beta * k                    # weight exp(a x0) sqrt(1-x0^2)
                x0 = np.empty_like(a)
                todo = np.ones(a.shape, dtype=bool)
                big = a >= 1.5
                while np.any(todo):
                    t = np.nonzero(todo)[0]
                    at = a[t]
                    cnt = t.size
                    # Kennedy-Pendleton for large a
                    r1 = 1.0 - rng.random(cnt); r2 = rng.random(cnt); r3 = 1.0 - rng.random(cnt)
                    lam2 = -(np.log(r1) + np.cos(2 * np.pi * r2) ** 2 * np.log(r3)) / (2.0 * np.maximum(at, 1e-300))
                    acc_kp = rng.random(cnt) ** 2 <= 1.0 - lam2
                    x_kp = 1.0 - 2.0 * lam2
                    # plain rejection for small a
                    xu = rng.uniform(-1.0, 1.0, cnt)
                    acc_u = rng.random(cnt) <= np.sqrt(1.0 - xu * xu) * np.exp(at * (xu - 1.0))
                    bt = big[t]
                    acc = np.where(bt, acc_kp, acc_u)
                    val = np.where(bt, x_kp, xu)
                    x0[t[acc]] = val[acc]
                    todo[t[acc]] = False
                # random direction for the vector part
                vec = rng.normal(size=(a.size, 3))
                vec /= np.linalg.norm(vec, axis=-1, keepdims=True)
                X = np.concatenate([x0[:, None], np.sqrt(np.maximum(1 - x0 * x0, 0))[:, None] * vec], axis=-1)
                self.U[mu][m] = qmul(X, qconj(V))

    def cool(self, max_sweeps=5000, tol=1e-11, check=10):
        e_prev = self.energy()
        for it in range(1, max_sweeps + 1):
            self.cool_sweep()
            if it % check == 0:
                e = self.energy()
                if e_prev - e < tol * max(1.0, e):
                    return it, e
                e_prev = e
        return max_sweeps, self.energy()


def gauge_invariance_selftest(rng):
    """energy must be invariant under random gauge transformations at interior vertices."""
    b = Box(2, rng)
    b.set_all_haar()
    e0 = b.energy()
    N = b.N
    g = haar(rng, (N,) * 4)
    interior = np.ones((N,) * 4, dtype=bool)
    for a in range(4):
        interior &= (b.idx[a] >= 1) & (b.idx[a] <= N - 2)
    g[~interior] = np.array([1.0, 0, 0, 0])
    for mu in range(4):
        b.U[mu] = qmul(qmul(g, b.U[mu]), qconj(np.roll(g, -1, axis=mu)))
    b._clean()
    return abs(b.energy() - e0)
