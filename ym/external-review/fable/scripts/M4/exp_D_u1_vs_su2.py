#!/usr/bin/env python3
"""Experiment D (track M4): where simple connectivity matters.

Same boundary data for G = U(1) and for the abelian embedding in G = SU(2):
    U_2(x) = exp(i a x_1)   resp.  exp(a x_1 i sigma_3),   a = kappa / n,
so that every 12-plane carries total boundary flux 4 n^2 a = 4 kappa n >> 2 pi and the
candidate "uniform flux" filling has central 12 chord 2 sin(a/2) ~ kappa/n >> n^-2.

wilson-moments.md asserts central chords O(n^-2) at beta -> infinity for simply connected G,
and that this fails for non-simply-connected groups.  Heuristic for U(1): the real-valued
flux through a 12-plane can only change by 2 pi across a monopole world-line, whose cost
grows like n, so for small kappa the uniform flux survives.  For SU(2) the flux can unwind.

Protocol (both groups): start from the uniform-flux field, hold at beta_hot for nhot sweeps
(hot enough to create defects), anneal geometrically to beta_cold over nanneal sweeps, then
cool.  Report the final action, the uniform-flux action, and the central 12 chord against
kappa/n and against n^-2.  Numerical evidence only (annealing need not find the minimum).

usage: exp_D_u1_vs_su2.py n kappa beta_hot beta_cold nhot nanneal ncool
"""
import sys
import time
import numpy as np
from su2fast import FastBox


class U1Box:
    """U(1) Wilson box using the index tables of FastBox; links are unit complex numbers."""

    def __init__(self, n, rng):
        self.fb = FastBox(n, rng)
        self.n = n
        self.rng = rng
        self.u = np.ones(4 * self.fb.V, dtype=complex)

    def set_flux(self, a):
        fb = self.fb
        u = np.ones((4,) + (fb.L,) * 4, dtype=complex)
        u[1] = np.exp(1j * a * fb.idx[0])
        u[1][~fb.exists[1]] = 1.0
        self.u = u.reshape(-1).copy()

    def staple_active(self, mu, p):
        t = self.fb.tables[(mu, p)]
        u = self.u
        f = u[t['fA']] * np.conj(u[t['fB']]) * np.conj(u[t['fC']])
        b = np.conj(u[t['bA']]) * np.conj(u[t['bB']]) * u[t['bC']]
        return (f + b).sum(axis=0), t['act']

    def heatbath(self, beta):
        for mu in range(4):
            for p in range(2):
                S, act = self.staple_active(mu, p)
                k = np.abs(S)
                # density exp(beta Re(U S)) = exp(beta k cos(phi + arg S))
                phi = self.rng.vonmises(-np.angle(S), np.maximum(beta * k, 1e-12))
                self.u[act] = np.exp(1j * phi)

    def cool(self):
        for mu in range(4):
            for p in range(2):
                S, act = self.staple_active(mu, p)
                k = np.abs(S)
                good = k > 1e-12
                new = np.conj(S) / np.maximum(k, 1e-300)
                self.u[act] = np.where(good, new, self.u[act])

    def plaq(self, mu, nu):
        a, b, c, d = self.fb.plq[(mu, nu)]
        u = self.u
        return u[a] * u[b] * np.conj(u[c]) * np.conj(u[d])

    def action(self):
        return float(sum((1.0 - self.plaq(mu, nu).real).sum() for mu in range(4) for nu in range(mu + 1, 4)))

    def central12(self):
        a, b, c, d = self.fb.cent[0]
        u = self.u
        P = u[a] * u[b] * np.conj(u[c]) * np.conj(u[d])
        return abs(1.0 - P), float(np.angle(P))

    def monopole_count(self):
        """number of elementary 3-cubes with non-zero monopole charge (sum of the six
        principal-value plaquette angles around the cube, divided by 2 pi)."""
        fb = self.fb
        L = fb.L
        ang = {}
        for mu in range(4):
            for nu in range(mu + 1, 4):
                full = np.zeros((L,) * 4)
                full[fb.plaq_valid(mu, nu)] = np.angle(self.plaq(mu, nu))
                ang[(mu, nu)] = full
        tot = 0
        for (i, j, k) in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)):
            div = (np.roll(ang[(i, j)], -1, axis=k) - ang[(i, j)]
                   - np.roll(ang[(i, k)], -1, axis=j) + ang[(i, k)]
                   + np.roll(ang[(j, k)], -1, axis=i) - ang[(j, k)])
            ok = (fb.idx[i] <= fb.m - 1) & (fb.idx[j] <= fb.m - 1) & (fb.idx[k] <= fb.m - 1)
            q = np.rint(div[ok] / (2 * np.pi))
            tot += int(np.count_nonzero(q))
        return tot


def run_u1(n, a, bhot, bcold, nhot, nanneal, ncool, seed):
    bx = U1Box(n, np.random.default_rng(seed))
    bx.set_flux(a)
    E0 = bx.action()
    for _ in range(nhot):
        bx.heatbath(bhot)
    mono_hot = bx.monopole_count()
    for b in np.geomspace(bhot, bcold, nanneal):
        bx.heatbath(b)
    for _ in range(ncool):
        bx.cool()
    r, ang = bx.central12()
    return E0, bx.action(), r, ang, mono_hot, bx.monopole_count()


def run_su2(n, a, bhot, bcold, nhot, nanneal, ncool, seed):
    bx = FastBox(n, np.random.default_rng(seed))
    bx.set_flux(a)
    E0 = bx.action()
    for _ in range(nhot):
        bx.sweep(bhot, n_or=1)
    for b in np.geomspace(bhot, bcold, nanneal):
        bx.sweep(b, n_or=1)
    for _ in range(ncool):
        bx.cool()
    r2 = bx.central_r2()
    return E0, bx.action(), float(np.sqrt(r2[0])), float(np.sqrt(r2.max()))


def main():
    n = int(sys.argv[1]); kappa = float(sys.argv[2])
    bhot = float(sys.argv[3]); bcold = float(sys.argv[4])
    nhot = int(sys.argv[5]); nanneal = int(sys.argv[6]); ncool = int(sys.argv[7])
    a = kappa / n
    print(f"# n={n} kappa={kappa} a=kappa/n={a:.5f}  plane flux 4 n^2 a={4*n*n*a:.3f} rad  "
          f"uniform-flux chord={2*np.sin(a/2):.5f}  n^-2={n**-2.0:.5f}  beta {bhot}->{bcold}")
    t0 = time.time()
    E0, E1, r, ang, mh, mc = run_u1(n, a, bhot, bcold, nhot, nanneal, ncool, seed=31 + n)
    print(f"U(1) : E_uniform={E0:.4f}  E_final={E1:.4f}  central 12 chord={r:.5f} (angle {ang:+.5f}; a={a:.5f})  "
          f"chord*n={r*n:.4f}  chord*n^2={r*n*n:.4f}  monopole cubes hot/final={mh}/{mc}  ({time.time()-t0:.0f}s)", flush=True)
    t0 = time.time()
    E0, E1, r12, M = run_su2(n, a, bhot, bcold, nhot, nanneal, ncool, seed=57 + n)
    print(f"SU(2): E_uniform={E0:.4f}  E_final={E1:.4f}  central 12 chord={r12:.5f}  M(0)={M:.5f}  "
          f"chord*n={r12*n:.4f}  M*n^2={M*n*n:.4f}  ({time.time()-t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
