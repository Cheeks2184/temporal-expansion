#!/usr/bin/env python3
"""Track M7: simplified string method (gradient step + equal-arc-length reparametrisation) for the
minimum-action path star -> vacuum of the SU(n) Wilson action on a periodic 3^4 lattice.

Purpose: probe whether collective relaxation of the other links lowers the pass below the
single-link saddle value 6 m_n/n (this is "open problem 1" of the external Eriksson 13 Dec 2026
paper; the project only proves the lower bound (m_n+4J_n)/n).  EVIDENCE ONLY: a string method
finds a locally optimal path near its starting path; it cannot exclude a lower pass elsewhere.

Usage: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 m7_string.py N SIGMA [ITERS] [KIND]
  SIGMA = size of the random perturbation applied to the interior images of the initial path.
  KIND  = single (default): initial path moves only the star link along a one-parameter subgroup
          spread : initial path = the same, but the random perturbation is replaced by a smooth
                   deformation in which the 18 neighbouring links of the star faces are rotated too
"""
import math
import sys
import importlib
import numpy as np

n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
sigma = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
iters = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
kind = sys.argv[4] if len(sys.argv) > 4 else "single"
sys.argv = [sys.argv[0], str(n), "3"]
m = importlib.import_module("m7_star_lattice")
rng = np.random.default_rng(7 + n)
pi = math.pi
I = np.eye(n, dtype=complex)


def log_su(W):
    """traceless anti-Hermitian X with exp(X) = W for batches of special unitary W (principal branch,
    with the 2*pi*k excess of the angle sum removed from the largest angles)."""
    c, s = math.cos(0.7), math.sin(0.7)
    H = c * 0.5 * (W + m.dag(W)) + s * (-0.5j) * (W - m.dag(W))      # Hermitian, commutes with W
    _, V = np.linalg.eigh(H)
    w = np.einsum('...ji,...jk,...ki->...i', np.conj(V), W, V)        # diagonal of V^dagger W V
    th = np.angle(w)
    k = np.rint(th.sum(axis=-1) / (2 * pi)).astype(int)
    if np.any(k != 0):
        order = np.argsort(-th, axis=-1)
        flat_th = th.reshape(-1, n)
        flat_or = order.reshape(-1, n)
        for idx, kk in enumerate(k.reshape(-1)):
            if kk > 0:
                flat_th[idx, flat_or[idx, :kk]] -= 2 * pi
            elif kk < 0:
                flat_th[idx, flat_or[idx, n + kk:]] += 2 * pi
        th = flat_th.reshape(th.shape)
    return (V * (1j * th)[..., None, :]) @ m.dag(V)


def reparam(path):
    M = len(path) - 1
    X = [log_su(path[i + 1] @ m.dag(path[i])) for i in range(M)]
    seg = np.array([math.sqrt(m.inner(x, x)) for x in X])
    cum = np.concatenate([[0.0], np.cumsum(seg)])
    new = [path[0]]
    for j in range(1, M):
        target = cum[-1] * j / M
        i = min(int(np.searchsorted(cum, target, side='right')) - 1, M - 1)
        f = (target - cum[i]) / max(seg[i], 1e-300)
        new.append(m.expm_ah(f * X[i]) @ path[i])
    new.append(path[-1])
    return new, cum[-1]


def fine_max(path, sub=8):
    best = -1.0
    for i in range(len(path) - 1):
        X = log_su(path[i + 1] @ m.dag(path[i]))
        for q in range(sub):
            best = max(best, m.action(m.expm_ah((q / sub) * X) @ path[i]))
    return best


def main():
    a = 2 * pi / n
    A = 6 * (1 - math.cos(a))
    b = pi / (n - 2)
    m_n = n * math.cos(a) - (n - 2) * math.cos(b)
    target = 6 * m_n / n
    M = 32
    path = []
    for t in np.linspace(1.0, 0.0, M + 1):
        ang = np.array([2 * pi * t / n] * (n - 1) + [-2 * pi * t * (n - 1) / n])
        U = m.identity_config()
        U[0, 0, 0, 0, 0] = np.diag(np.exp(1j * ang))
        path.append(U)
    print(f"=== string method SU({n}) 3^4, {M + 1} images, sigma={sigma}, kind={kind}, iters={iters} ===")
    print(f"star action {A:.9f}; single-link saddle excess 6 m_n/n = {target:.9f};"
          f" initial fine max excess = {fine_max(path) - A:.9f}")
    if sigma > 0:
        for i in range(1, M):
            if kind == "spread":
                # rotate every link by a smooth random field, strongest mid-path
                X = m.random_tangent(sigma * math.sin(pi * i / M))
            else:
                X = m.random_tangent(sigma)
            path[i] = m.retract(path[i], X)
        print(f"after perturbation: max image excess = {max(m.action(U) for U in path) - A:.6f}")
    dt = 0.05
    for it in range(iters + 1):
        if it % 250 == 0:
            Sv = [m.action(U) for U in path]
            imax = int(np.argmax(Sv))
            G = m.grad(path[imax])
            print(f"it {it:5d}: max image excess {max(Sv) - A:+.9f}  (image {imax}),"
                  f" |grad|^2 there {m.inner(G, G):.3e}, S(end images) {Sv[0] - A:+.2e} {Sv[-1]:.2e}")
        for i in range(1, M):
            path[i] = m.retract(path[i], -dt * m.grad(path[i]))
        path, length = reparam(path)
    fm = fine_max(path)
    Sv = np.array([m.action(U) for U in path])
    jumps = np.abs(np.diff(Sv))
    print(f"final: fine-resolution max excess along the string = {fm - A:.9f}   vs 6 m_n/n = {target:.9f}"
          f"   ratio {(fm - A) / target:.6f}")
    print(f"       path length {length:.4f}; largest action jump between consecutive images {jumps.max():.5f}"
          f" (a jump comparable to the star action {A:.3f} would mean the string broke)")


if __name__ == "__main__":
    main()
