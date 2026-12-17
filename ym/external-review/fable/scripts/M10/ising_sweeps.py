#!/usr/bin/env python3
"""M10 control model for ledger SW: the 2->4 norm of heat-bath color sweeps.

sweep-propagation.md (1) asks for one integer s0 with
    || K_1 K_2 ... K_{s0*l} f ||_4 <= || f ||_2      for all f,
K_i = E_mu[ . | spins outside color i ], uniformly in the volume.  Here the law is
the nearest-neighbour Ising model on a ring (1D) or on an even torus (2D), the
tiles are single sites and l = 2 (checkerboard colors), all computed by exact
enumeration of the 2^n configurations.

For each (beta, lattice) the script reports
  a       top eigenvalue of A = K_o K_e K_o on mean-zero functions, so that
          ||(K_e K_o)^s||^2 on mean-zero L^2 equals a^(2s-1);
  s_gap   least s with 3 a^(2s-1) <= 1 (the necessary L^2 consequence of (1));
  s0      least s for which a monotone ascent of ||T f||_4 / ||f||_2 from many
          starts (constants plus slow modes, spikes, random) never exceeds 1.
The ascent f <- T^*((T f)^3) increases the convex objective ||T f||_4^4 on the
L^2 sphere, so every value above 1 that it finds is a rigorous violation; a
value of 1 is evidence, not proof, that (1) holds at that s.

numpy only, single thread, memory below 1 GB.
"""
import sys
import time
import numpy as np


class Ising:
    def __init__(self, shape, beta):
        self.shape = tuple(shape)
        self.beta = beta
        self.n = int(np.prod(shape))
        idx = np.arange(self.n).reshape(shape)
        nbrs = [set() for _ in range(self.n)]
        for ax, size in enumerate(shape):
            if size == 1:
                continue
            rolled = np.roll(idx, -1, axis=ax)
            for a, b in zip(idx.ravel(), rolled.ravel()):
                if a != b:
                    nbrs[a].add(int(b))
                    nbrs[b].add(int(a))
        self.nbrs = [sorted(s) for s in nbrs]
        # bond multiplicity (a ring of length 2 has a double bond)
        self.mult = {}
        for ax, size in enumerate(shape):
            if size == 1:
                continue
            rolled = np.roll(idx, -1, axis=ax)
            for a, b in zip(idx.ravel(), rolled.ravel()):
                key = (min(a, b), max(a, b))
                self.mult[key] = self.mult.get(key, 0) + 1
        coords = np.indices(shape).reshape(len(shape), -1).sum(axis=0)
        self.color = coords % 2
        N = 1 << self.n
        cfg = np.arange(N, dtype=np.int64)
        self.spins = [(((cfg >> i) & 1) * 2 - 1).astype(np.int8) for i in range(self.n)]
        energy = np.zeros(N)
        for (a, b), m in self.mult.items():
            energy += m * self.spins[a] * self.spins[b]
        w = np.exp(beta * (energy - energy.max()))
        self.mu = w / w.sum()
        # probability of spin +1 at site i given the others
        self.pplus = []
        for i in range(self.n):
            field = np.zeros(N)
            for j in self.nbrs[i]:
                field += self.mult[(min(i, j), max(i, j))] * self.spins[j]
            self.pplus.append(1.0 / (1.0 + np.exp(-2 * beta * field)))

    def site_update(self, f, i):
        bit = 1 << i
        N = f.shape[0]
        cfg = np.arange(N, dtype=np.int64)
        up = f[cfg | bit]
        dn = f[cfg & ~bit]
        p = self.pplus[i]
        return p * up + (1 - p) * dn

    def K(self, f, c):
        for i in range(self.n):
            if self.color[i] == c:
                f = self.site_update(f, i)
        return f

    def T(self, f, s):
        """(K_e K_o)^s f : rightmost acts first."""
        for _ in range(s):
            f = self.K(f, 1)
            f = self.K(f, 0)
        return f

    def Tstar(self, f, s):
        for _ in range(s):
            f = self.K(f, 0)
            f = self.K(f, 1)
        return f

    def norm(self, f, p):
        return float(np.sum(self.mu * np.abs(f) ** p) ** (1.0 / p))

    def top_A(self, iters=400, tol=1e-13):
        """Top eigenvalue of A = K_o K_e K_o on mean-zero functions."""
        rng = np.random.default_rng(1)
        mag = sum(self.spins).astype(float)
        best = 0.0
        for start in (mag, rng.standard_normal(mag.shape[0])):
            f = start - np.sum(self.mu * start)
            f /= self.norm(f, 2)
            lam = 0.0
            for _ in range(iters):
                g = self.K(self.K(self.K(f, 1), 0), 1)
                g -= np.sum(self.mu * g)
                new = float(np.sum(self.mu * f * g))
                nrm = self.norm(g, 2)
                if nrm == 0:
                    break
                f = g / nrm
                if abs(new - lam) < tol:
                    lam = new
                    break
                lam = new
            best = max(best, lam)
        return best

    def starts(self, rng, nrand=6):
        N = self.mu.shape[0]
        mag = sum(self.spins).astype(float)
        out = []
        for eps in (0.05, 0.5, -0.5):
            out.append(1.0 + eps * mag / self.n)
        stag = sum(((-1) ** int(self.color[i])) * self.spins[i] for i in range(self.n)).astype(float)
        out.append(1.0 + 0.3 * stag / self.n)
        for conf in (N - 1, 0, int(np.argmin(self.mu)), int(np.argmax(self.mu))):
            d = np.zeros(N)
            d[conf] = 1.0
            out.append(d)
        out.append((mag > 0).astype(float))
        out.append((mag == self.n).astype(float) + (mag == -self.n))
        for _ in range(nrand):
            out.append(np.abs(rng.standard_normal(N)))
            out.append(rng.standard_normal(N))
        return out

    def ratio_max(self, s, iters=60, rng=None):
        rng = rng or np.random.default_rng(0)
        best = 0.0
        for f in self.starts(rng):
            f = f / self.norm(f, 2)
            val = 0.0
            for _ in range(iters):
                g = self.T(f, s)
                new = self.norm(g, 4)
                h = self.Tstar(g ** 3, s)
                nh = self.norm(h, 2)
                if nh == 0:
                    break
                f = h / nh
                if new - val < 1e-13 and new > 0:
                    val = max(val, new)
                    break
                val = max(val, new)
            best = max(best, val)
        return best


def s_gap(a):
    if a <= 0:
        return 1
    if a >= 1:
        return float("inf")
    s = 1
    while 3 * a ** (2 * s - 1) > 1:
        s += 1
        if s > 10 ** 7:
            return float("inf")
    return s


def find_s0(model, smax=60, tol=1e-9):
    lo = None
    for s in range(1, smax + 1):
        r = model.ratio_max(s)
        if r <= 1 + tol:
            lo = (s, r)
            break
        last = r
    return lo, (last if lo is None or lo[0] > 1 else None)


def main():
    t0 = time.time()
    print("== 1D Ising ring: s0 versus beta and L (colors = even/odd sites) ==")
    print("   beta   L     a=top(A)   tanh(2b)^2   s_gap    s0   max ratio at s0-1   at s0")
    for beta in (0.2, 0.5, 0.8, 1.0):
        for L in (4, 6, 8, 10, 12):
            m = Ising((L,), beta)
            a = m.top_A()
            sg = s_gap(a)
            s = max(1, sg - 1)
            prev = None
            found = None
            while s <= sg + 12:
                r = m.ratio_max(s)
                if r <= 1 + 1e-9:
                    found = (s, r)
                    break
                prev = r
                s += 1
            if found and found[0] == max(1, sg - 1) and found[0] > 1:
                # make sure s-1 really fails
                prev = m.ratio_max(found[0] - 1)
            print(f"   {beta:4.2f} {L:3d}   {a:9.6f}   {np.tanh(2*beta)**2:9.6f}   {sg:5}   "
                  f"{found[0] if found else '>'+str(sg+12):>4}   "
                  f"{(prev if prev is not None else float('nan')):12.8f}   "
                  f"{(found[1] if found else float('nan')):12.10f}")
    print(f"   [elapsed {time.time()-t0:.1f}s]")
    print()
    print("== 2D Ising on 4x4 torus (and 4x2, 2x2 for the volume trend): a and s_gap ==")
    print("   beta_c(infinite volume) = 0.4407")
    print("   beta   lattice    a=top(A)      1-a          s_gap")
    for beta in (0.2, 0.3, 0.44, 0.6, 0.8, 1.0):
        for shape in ((2, 2), (4, 2), (4, 4)):
            m = Ising(shape, beta)
            a = m.top_A(iters=3000)
            print(f"   {beta:4.2f}   {shape[0]}x{shape[1]}     {a:11.9f}   {1-a:10.3e}   {s_gap(a)}")
    print(f"   [elapsed {time.time()-t0:.1f}s]")
    print()
    print("== 2D Ising 4x4: full 2->4 test at high temperature ==")
    print("   beta   s_gap   s    max ratio found")
    for beta in (0.2, 0.3):
        m = Ising((4, 4), beta)
        a = m.top_A(iters=3000)
        sg = s_gap(a)
        for s in range(max(1, sg - 1), sg + 3):
            r = m.ratio_max(s, iters=40)
            print(f"   {beta:4.2f}   {sg:4d}  {s:3d}   {r:.10f}")
    print(f"   [elapsed {time.time()-t0:.1f}s]")


if __name__ == "__main__":
    sys.exit(main())
