#!/usr/bin/env python3
"""Index-table version of su2box.Box (same physics, same conventions, faster sweeps).

Only the active half-checkerboard of one direction is gathered per sub-sweep, using
precomputed flat neighbour indices.  test_fast.py checks it against the transparent
np.roll implementation in su2box.py.
"""
import numpy as np
from su2box import Box, qmul, qconj, haar, dof_count  # noqa: F401


class FastBox(Box):
    def __init__(self, n, rng):
        super().__init__(n, rng)
        L = self.L
        V = L ** 4
        self.V = V
        site = np.arange(V).reshape(L, L, L, L)

        def shifted(s, axis, k):
            return np.roll(s, -k, axis=axis)  # value at x is site index of x + k e_axis

        self.tables = {}
        for mu in range(4):
            for p in range(2):
                act = site[self.masks[mu][p]]  # flat site ids of active links
                fA, fB, fC, bA, bB, bC = [], [], [], [], [], []
                for nu in range(4):
                    if nu == mu:
                        continue
                    s_mu = shifted(site, mu, 1)
                    s_nu = shifted(site, nu, 1)
                    s_mnu = shifted(site, nu, -1)
                    s_mu_mnu = shifted(s_mu, nu, -1)
                    m_ = self.masks[mu][p]
                    fA.append(nu * V + s_mu[m_])       # U_nu(x+mu)
                    fB.append(mu * V + s_nu[m_])       # U_mu(x+nu)
                    fC.append(nu * V + site[m_])       # U_nu(x)
                    bA.append(nu * V + s_mu_mnu[m_])   # U_nu(x+mu-nu)
                    bB.append(mu * V + s_mnu[m_])      # U_mu(x-nu)
                    bC.append(nu * V + s_mnu[m_])      # U_nu(x-nu)
                self.tables[(mu, p)] = dict(
                    act=mu * V + act,
                    fA=np.array(fA), fB=np.array(fB), fC=np.array(fC),
                    bA=np.array(bA), bB=np.array(bB), bC=np.array(bC))
        # central plaquette link ids
        n_ = self.n
        c = site[n_, n_, n_, n_]
        self.cent = []
        for mu in range(4):
            for nu in range(mu + 1, 4):
                cm = shifted(site, mu, 1)[n_, n_, n_, n_]
                cn = shifted(site, nu, 1)[n_, n_, n_, n_]
                self.cent.append((mu * V + c, nu * V + cm, mu * V + cn, nu * V + c))
        self.cent = np.array(self.cent)
        # all plaquettes (for the action and plane averages)
        self.plq = {}
        for mu in range(4):
            for nu in range(mu + 1, 4):
                valid = self.plaq_valid(mu, nu)
                s0 = site[valid]
                self.plq[(mu, nu)] = (mu * V + s0, nu * V + shifted(site, mu, 1)[valid],
                                      mu * V + shifted(site, nu, 1)[valid], nu * V + s0)

    @property
    def Uf(self):
        return self.U.reshape(4 * self.V, 4)

    def staple_active(self, mu, p):
        t = self.tables[(mu, p)]
        Uf = self.Uf
        f = qmul(qmul(Uf[t['fA']], qconj(Uf[t['fB']])), qconj(Uf[t['fC']]))
        b = qmul(qmul(qconj(Uf[t['bA']]), qconj(Uf[t['bB']])), Uf[t['bC']])
        return (f + b).sum(axis=0), t['act']

    def heatbath(self, beta):
        rng = self.rng
        Uf = self.Uf
        for mu in range(4):
            for p in range(2):
                S, act = self.staple_active(mu, p)
                k = np.linalg.norm(S, axis=-1)
                V = S / np.maximum(k, 1e-300)[:, None]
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
                Uf[act] = Unew

    def overrelax(self):
        Uf = self.Uf
        for mu in range(4):
            for p in range(2):
                S, act = self.staple_active(mu, p)
                k = np.linalg.norm(S, axis=-1)
                good = k > 1e-12
                Vc = qconj(S / np.maximum(k, 1e-300)[:, None])
                Uold = Uf[act]
                Unew = qmul(qmul(Vc, qconj(Uold)), Vc)
                Unew /= np.linalg.norm(Unew, axis=-1, keepdims=True)
                Unew[~good] = Uold[~good]
                Uf[act] = Unew

    def cool(self):
        Uf = self.Uf
        for mu in range(4):
            for p in range(2):
                S, act = self.staple_active(mu, p)
                k = np.linalg.norm(S, axis=-1)
                good = k > 1e-12
                Unew = qconj(S / np.maximum(k, 1e-300)[:, None])
                Uold = Uf[act]
                Unew[~good] = Uold[~good]
                Uf[act] = Unew

    def plaq_s(self, mu, nu):
        """s(U_p) = 1 - q0 for all valid (mu,nu) plaquettes (flat list)."""
        a, b, c, d = self.plq[(mu, nu)]
        Uf = self.Uf
        P = qmul(qmul(Uf[a], Uf[b]), qmul(qconj(Uf[c]), qconj(Uf[d])))
        return 1.0 - P[:, 0]

    def action(self):
        return float(sum(self.plaq_s(mu, nu).sum() for mu in range(4) for nu in range(mu + 1, 4)))

    def central_r2(self):
        Uf = self.Uf
        a, b, c, d = (self.cent[:, i] for i in range(4))
        P = qmul(qmul(Uf[a], Uf[b]), qmul(qconj(Uf[c]), qconj(Uf[d])))
        return 2.0 * (1.0 - P[:, 0])
