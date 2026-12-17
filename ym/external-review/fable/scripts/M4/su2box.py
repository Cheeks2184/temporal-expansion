#!/usr/bin/env python3
"""SU(2) Wilson lattice gauge theory in a 4D box with FIXED tangential boundary links.

External-review track M4.  numpy only, single thread.

Conventions (match ym/proofs/wilson-moments.md):
  * box B_n = [-n,n]^4, stored as sites 0..m on each axis with m = 2n;
  * a link is "free" iff it is not contained in the boundary of the box, i.e.
    for direction mu: x_mu in 0..m-1 and every other coordinate in 1..m-1;
  * weight  exp(-beta * sum_p s(U_p)),  s(U) = 1 - Re tr(U)/2,
    chord r(U) = ||1-U||_HS / sqrt(2) = sqrt(2 s(U)) = 2 sin(theta/2);
  * M(0) = max of the six chords of the positive plaquettes based at the centre.

SU(2) elements are unit quaternions q = (q0, q1, q2, q3) <-> q0 + i q.sigma,
so Re tr(U)/2 = q0 and the inverse is the conjugate.

Updates: checkerboard heat bath (Kennedy-Pendleton for large alpha, Creutz
for small alpha) plus microcanonical overrelaxation.  Everything reported by
the driver scripts is numerical evidence only.
"""
import numpy as np


def qmul(a, b):
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    out = np.empty(np.broadcast(a0, b0).shape + (4,))
    # (a0 + i a.s)(b0 + i b.s) = a0 b0 - a.b + i (a0 b + b0 a - a x b).s
    out[..., 0] = a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3
    out[..., 1] = a0 * b1 + b0 * a1 - (a2 * b3 - a3 * b2)
    out[..., 2] = a0 * b2 + b0 * a2 - (a3 * b1 - a1 * b3)
    out[..., 3] = a0 * b3 + b0 * a3 - (a1 * b2 - a2 * b1)
    return out


def qconj(a):
    out = a.copy()
    out[..., 1:] *= -1.0
    return out


def haar(rng, shape):
    q = rng.normal(size=shape + (4,))
    q /= np.linalg.norm(q, axis=-1, keepdims=True)
    return q


class Box:
    def __init__(self, n, rng):
        self.n = n
        self.m = m = 2 * n
        self.L = L = m + 1
        self.rng = rng
        self.U = np.zeros((4, L, L, L, L, 4))
        self.U[..., 0] = 1.0
        idx = np.indices((L, L, L, L))
        par = idx.sum(axis=0) % 2
        self.free = np.zeros((4, L, L, L, L), dtype=bool)
        self.exists = np.zeros((4, L, L, L, L), dtype=bool)
        for mu in range(4):
            ok = idx[mu] <= m - 1
            self.exists[mu] = ok
            fr = ok.copy()
            for nu in range(4):
                if nu != mu:
                    fr &= (idx[nu] >= 1) & (idx[nu] <= m - 1)
            self.free[mu] = fr
        self.masks = [[self.free[mu] & (par == p) for p in range(2)] for mu in range(4)]
        self.nfree = int(self.free.sum())
        # number of plaquettes in the closed box, per orientation
        self.idx = idx

    # ---- boundary / initial data -------------------------------------------------
    def set_identity(self):
        self.U[...] = 0.0
        self.U[..., 0] = 1.0

    def set_haar_boundary(self, rng_b):
        """Haar-random values on every non-free existing link (the tangential boundary)."""
        for mu in range(4):
            bd = self.exists[mu] & ~self.free[mu]
            self.U[mu][bd] = haar(rng_b, (int(bd.sum()),))

    def set_haar_free(self):
        for mu in range(4):
            fr = self.free[mu]
            self.U[mu][fr] = haar(self.rng, (int(fr.sum()),))

    def set_flux(self, a):
        """U_2(x) = exp(a x_1 i sigma_3), all other links identity (whole box).
        Directions are 0-based here: direction index 1 carries the phase a*x_0."""
        self.set_identity()
        x1 = self.idx[0].astype(float)
        self.U[1][..., 0] = np.cos(a * x1)
        self.U[1][..., 3] = np.sin(a * x1)
        # non-existing storage links back to identity
        ne = ~self.exists[1]
        self.U[1][ne] = np.array([1.0, 0, 0, 0])

    # ---- staples ----------------------------------------------------------------
    def staple(self, mu):
        U = self.U
        S = np.zeros_like(U[mu])
        Um = U[mu]
        for nu in range(4):
            if nu == mu:
                continue
            Un = U[nu]
            # forward: U_nu(x+mu) U_mu(x+nu)^-1 U_nu(x)^-1
            f = qmul(qmul(np.roll(Un, -1, axis=mu), qconj(np.roll(Um, -1, axis=nu))), qconj(Un))
            # backward: U_nu(x+mu-nu)^-1 U_mu(x-nu)^-1 U_nu(x-nu)
            Un_b = np.roll(Un, 1, axis=nu)
            b = qmul(qmul(qconj(np.roll(Un_b, -1, axis=mu)), qconj(np.roll(Um, 1, axis=nu))), Un_b)
            S += f + b
        return S

    def _sample_x0(self, alpha):
        """x0 with density sqrt(1-x0^2) exp(alpha x0) on [-1,1]; vectorised rejection."""
        rng = self.rng
        N = alpha.shape[0]
        x0 = np.empty(N)
        todo = np.arange(N)
        big = alpha > 2.0
        it = 0
        while todo.size:
            it += 1
            if it > 10000:
                raise RuntimeError("heat bath rejection loop did not terminate")
            al = alpha[todo]
            bg = big[todo]
            k = todo.size
            r1 = 1.0 - rng.random(k)
            r2 = rng.random(k)
            r3 = 1.0 - rng.random(k)
            r4 = rng.random(k)
            cand = np.empty(k)
            acc = np.zeros(k, dtype=bool)
            # Kennedy-Pendleton
            if bg.any():
                a_ = al[bg]
                delta = -(np.log(r1[bg]) + np.cos(2 * np.pi * r2[bg]) ** 2 * np.log(r3[bg])) / a_
                cand[bg] = 1.0 - delta
                acc[bg] = r4[bg] ** 2 <= 1.0 - 0.5 * delta
            # Creutz
            sm = ~bg
            if sm.any():
                a_ = np.maximum(al[sm], 1e-12)
                c = 1.0 + np.log1p((r1[sm] - 1.0) * (-np.expm1(-2.0 * a_))) / a_
                c = np.clip(c, -1.0, 1.0)
                cand[sm] = c
                acc[sm] = r4[sm] ** 2 <= 1.0 - c * c
            x0[todo[acc]] = cand[acc]
            todo = todo[~acc]
        return x0

    def heatbath(self, beta):
        rng = self.rng
        for mu in range(4):
            for p in range(2):
                mask = self.masks[mu][p]
                S = self.staple(mu)[mask]
                k = np.linalg.norm(S, axis=-1)
                ksafe = np.maximum(k, 1e-300)
                V = S / ksafe[:, None]
                bad = k < 1e-12
                if bad.any():
                    V[bad] = np.array([1.0, 0, 0, 0])
                x0 = self._sample_x0(beta * k)
                N = x0.shape[0]
                vec = rng.normal(size=(N, 3))
                vec /= np.linalg.norm(vec, axis=-1, keepdims=True)
                X = np.empty((N, 4))
                X[:, 0] = x0
                X[:, 1:] = vec * np.sqrt(np.maximum(0.0, 1.0 - x0 * x0))[:, None]
                Unew = qmul(X, qconj(V))
                Unew /= np.linalg.norm(Unew, axis=-1, keepdims=True)
                self.U[mu][mask] = Unew

    def overrelax(self):
        for mu in range(4):
            for p in range(2):
                mask = self.masks[mu][p]
                S = self.staple(mu)[mask]
                k = np.linalg.norm(S, axis=-1)
                good = k > 1e-12
                V = S / np.maximum(k, 1e-300)[:, None]
                Uold = self.U[mu][mask]
                # X = U V -> X^-1 ; U' = X^-1 V^-1 = V^-1 U^-1 V^-1
                Vc = qconj(V)
                Unew = qmul(qmul(Vc, qconj(Uold)), Vc)
                Unew /= np.linalg.norm(Unew, axis=-1, keepdims=True)
                Unew[~good] = Uold[~good]
                self.U[mu][mask] = Unew

    def cool(self):
        """beta = infinity local minimisation: U -> V^-1 (maximises Re tr(U Sigma))."""
        for mu in range(4):
            for p in range(2):
                mask = self.masks[mu][p]
                S = self.staple(mu)[mask]
                k = np.linalg.norm(S, axis=-1)
                good = k > 1e-12
                V = S / np.maximum(k, 1e-300)[:, None]
                Unew = qconj(V)
                Uold = self.U[mu][mask]
                Unew[~good] = Uold[~good]
                self.U[mu][mask] = Unew

    # ---- observables ------------------------------------------------------------
    def plaq_q0(self, mu, nu):
        """q0 = Re tr(U_p)/2 for every mu<nu plaquette based at x (valid where x+mu, x+nu exist)."""
        U = self.U
        P = qmul(qmul(U[mu], np.roll(U[nu], -1, axis=mu)),
                 qmul(qconj(np.roll(U[mu], -1, axis=nu)), qconj(U[nu])))
        return P[..., 0]

    def plaq_valid(self, mu, nu):
        return (self.idx[mu] <= self.m - 1) & (self.idx[nu] <= self.m - 1)

    def action(self):
        E = 0.0
        for mu in range(4):
            for nu in range(mu + 1, 4):
                q0 = self.plaq_q0(mu, nu)
                E += float((1.0 - q0)[self.plaq_valid(mu, nu)].sum())
        return E

    def central_r2(self):
        """r^2 = 2(1-q0) for the six positive plaquettes based at the centre, order (01,02,03,12,13,23)."""
        n = self.n
        out = []
        U = self.U
        c = (n, n, n, n)
        for mu in range(4):
            for nu in range(mu + 1, 4):
                cm = list(c); cm[mu] += 1
                cn = list(c); cn[nu] += 1
                a = U[mu][c]
                b = U[nu][tuple(cm)]
                cc = U[mu][tuple(cn)]
                d = U[nu][c]
                P = qmul(qmul(a, b), qmul(qconj(cc), qconj(d)))
                out.append(2.0 * (1.0 - P[0]))
        return np.array(out)

    def sweep(self, beta, n_or=2):
        self.heatbath(beta)
        for _ in range(n_or):
            self.overrelax()


def dof_count(m):
    """h = 4 m (m-1)^3 - (m-1)^4 gauge-fixed free links (wilson-moments.md section 1)."""
    return 4 * m * (m - 1) ** 3 - (m - 1) ** 4
