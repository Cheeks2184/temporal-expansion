#!/usr/bin/env python3
"""Explicit filling of a box whose tangential boundary carries a uniform abelian
SU(2) field of strength f = 2 pi / h^2 (flux 2 pi per h x h cell), testing the
H^{3/4} bound (1) of ym/proofs/wilson-filling.md in the regime f R^2 >> 1.

Uniform field (axes 0,1 play x_1,x_2):  U_1(x) = exp(i f x_0 s3), others 1.
Every 01-plaquette is exp(i f s3) with action 1 - cos f; E_unif = N^2 (N+1)^2 (1-cos f).

Construction (reviewer's own, not taken from the project):
 1. abelian gauge g1(x) = exp(-i f h k x_1 s3), k = floor(x_0/h): makes the
    field h-periodic; the only large links are the "cell-crossing" 0-links
    exp(-i theta s3), theta = 2 pi x_1 / h, a loop winding once round U(1).
 2. non-abelian gauge w(s,theta) = H(s,theta)^-1, s = (x_0 mod h)/h, where
    H(s,theta) = e^{i theta s3/2} R_s e^{i theta s3/2} R_s^-1,
    R_s = exp(i (1-s)(pi/2) s1), is a null-homotopy in SU(2) of that loop
    (H(0,.)=1, H(1,theta)=exp(i theta s3)).  This uses pi_1(SU(2)) = 0 and is
    impossible inside U(1).  After Omega = g1*w every link is O(1/h) from 1.
 3. In that gauge set V_l = (U^Omega_l)^{chi(depth)} with chi = max(0,1-depth/D),
    depth = lattice distance of the link to the boundary of the box.  Tangential
    boundary links have chi = 1 (unchanged); beyond depth D the field is the
    trivial one.  Finally undo Omega and verify the boundary links agree.

Usage: python3 uniform_filling.py h N [cool_sweeps [nonoise]]
"""
import sys
import time
import numpy as np
import su2lat as L


def uniform_field(N, f):
    U = L.identity_field(N)
    x0 = np.indices((N + 1,) * 4)[0]
    U[1] = L.qexp3(f * x0)
    return U


def homotopy_H(s, theta):
    """H(s,theta) = e^{i theta s3/2} * exp(i (theta/2) n_s.sigma),
    n_s = (0, sin((1-s) pi), cos((1-s) pi))  (rotation of s3 about axis 1)."""
    a = L.qexp3(theta / 2)
    b = np.zeros(np.broadcast(s, theta).shape + (4,))
    ang = (1 - s) * np.pi
    b[..., 0] = np.cos(theta / 2)
    b[..., 2] = np.sin(theta / 2) * np.sin(ang)
    b[..., 3] = np.sin(theta / 2) * np.cos(ang)
    return L.qmul(a, b)


def small_link_gauge(N, h):
    f = 2 * np.pi / h ** 2
    idx = np.indices((N + 1,) * 4)
    x0, x1 = idx[0], idx[1]
    k = x0 // h
    xi = x0 % h
    g1 = L.qexp3(-f * h * k * x1)
    w = L.qconj(homotopy_H(xi / h, 2 * np.pi * x1 / h))
    return L.qmul(g1, w)


def depth_of_links(N, mu):
    idx = np.indices((N + 1,) * 4)
    d = np.minimum(idx, N - idx).min(0)             # depth of each site
    dn = np.empty_like(d)                             # depth of x+mu
    s = [slice(None)] * 4; s[mu] = slice(0, N); s = tuple(s)
    sp = [slice(None)] * 4; sp[mu] = slice(1, N + 1); sp = tuple(sp)
    dn[s] = d[sp]
    last = [slice(None)] * 4; last[mu] = slice(N, N + 1)
    dn[tuple(last)] = 0
    return np.minimum(d, dn)


def collar_filling(UO, N, D):
    V = UO.copy()
    for mu in range(4):
        chi = np.clip(1.0 - depth_of_links(N, mu) / D, 0.0, 1.0)
        V[mu] = L.qpow(UO[mu], chi)
    return V


def main():
    h = int(sys.argv[1]); N = int(sys.argv[2])
    sweeps = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    f = 2 * np.pi / h ** 2
    R = N / 2
    t0 = time.time()
    U = uniform_field(N, f)
    e_unif = L.energy(U)
    n12 = N * N * (N + 1) ** 2
    print(f"h={h} N={N} (R={R:g}) f=2pi/h^2={f:.5f}  f R^2={f * R * R:.2f}")
    print(f"E_uniform = {e_unif:.4f}  (= N^2 (N+1)^2 (1-cos f) = {n12 * (1 - np.cos(f)):.4f})")
    Om = small_link_gauge(N, h)
    UO = L.gauge_transform(U, Om)
    print(f"gauge check: E(U^Omega) - E_uniform = {L.energy(UO) - e_unif:+.2e};"
          f" max link chord in small gauge = {L.max_link_chord(UO):.4f}  (times h: {h * L.max_link_chord(UO):.3f});"
          f" original gauge max link chord = {L.max_link_chord(U):.4f}")
    # identity filling in the two gauges (cost of doing nothing clever)
    for name, W in (("original abelian gauge", U), ("abelian h-periodic gauge", L.gauge_transform(U, L.qexp3(
            -f * h * (np.indices((N + 1,) * 4)[0] // h) * np.indices((N + 1,) * 4)[1]))), ("small-link gauge", UO)):
        T = W.copy()
        for mu in range(4):
            fm = L.free_mask(N, mu)
            T[mu][fm] = np.array([1.0, 0, 0, 0])
        print(f"  identity interior in {name:26s}: E = {L.energy(T):.4f}")
    best = None
    for D in sorted({max(1, h // 2), h, (3 * h) // 2, 2 * h, 3 * h}):
        if 2 * D > N:
            continue
        V = collar_filling(UO, N, D)
        e = L.energy(V)
        print(f"  collar depth D={D:3d}: E_fill = {e:.4f}   E_fill/E_unif = {e / e_unif:.4f}"
              f"   E_fill/(f^1.5 R^3) = {e / (f ** 1.5 * R ** 3):.3f}   E_fill/(N/h)^3 = {e / (N / h) ** 3:.3f}")
        if best is None or e < best[0]:
            best = (e, D, V)
    e, D, V = best
    Uback = L.gauge_transform(V, L.qconj(Om))
    dev = 0.0
    for mu in range(4):
        fixed = ~L.free_mask(N, mu)
        s = [slice(None)] * 4; s[mu] = slice(0, N); s = tuple(s)
        dev = max(dev, float(np.abs((Uback[mu] - U[mu])[s][fixed[s]]).max()))
    print(f"best D={D}: after undoing Omega, max |U' - U| on tangential boundary links = {dev:.2e};"
          f" E(U') = {L.energy(Uback):.4f}")
    # interior flatness beyond the collar
    P01 = L.plaquette(Uback, 0, 1)
    c = N // 2
    print(f"central 01 plaquette action after filling = {1 - P01[c, c, c, c, 0]:.3e} (uniform: {1 - np.cos(f):.3e})")
    print(f"build time {time.time() - t0:.1f}s")
    if sweeps:
        masks = L.make_masks(N)
        W = Uback
        t1 = time.time()
        for k in range(1, sweeps + 1):
            L.cool_sweep(W, masks, omega=1.0 if k <= 5 else 1.8)
            if k in (1, 5, 10, 20, 50, 100, 200, 400, 800, 1600) or k == sweeps:
                ek = L.energy(W)
                print(f"  cooled from explicit filling, sweep {k:5d}: E = {ek:.4f}  E/E_unif = {ek / e_unif:.4f}"
                      f"  E/(f^1.5 R^3) = {ek / (f ** 1.5 * R ** 3):.3f}  [{time.time() - t1:.0f}s]", flush=True)
        if len(sys.argv) > 4 and sys.argv[4] == "nonoise":
            return
        # also: is the uniform field itself unstable?  cool uniform + small noise
        rng = np.random.default_rng(0)
        W = U.copy()
        for mu in range(4):
            fm = L.free_mask(N, mu)
            noise = L.random_su2((int(fm.sum()),), rng)
            noise[:, 0] = 30.0                               # small random rotation (~1/30 rad)
            noise /= np.sqrt((noise * noise).sum(-1))[:, None]
            W[mu][fm] = L.qmul(noise, W[mu][fm])
        t1 = time.time()
        for k in range(1, sweeps + 1):
            L.cool_sweep(W, masks, omega=1.0 if k <= 5 else 1.8)
            if k in (1, 5, 10, 20, 50, 100, 200, 400, 800, 1600) or k == sweeps:
                ek = L.energy(W)
                print(f"  cooled from uniform+noise,       sweep {k:5d}: E = {ek:.4f}  E/E_unif = {ek / e_unif:.4f}"
                      f"  [{time.time() - t1:.0f}s]", flush=True)


if __name__ == "__main__":
    main()
