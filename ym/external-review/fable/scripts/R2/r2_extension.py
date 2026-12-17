#!/usr/bin/env python3
"""R2: numerical test of the deterministic extension estimate (5) of covariant-tail.md, section 2,
for U(1) link fields (the estimate is geometric; the group only enters through
bi-invariance + Cauchy-Schwarz).

Claim: for ANY configuration U on Q_{2m} = [-2m,2m]^4 there is W with the same tangential
boundary, identity on Q_m, and E(W;Q_{2m}) <= C E(U;Q_{2m}), C geometric.
Construction: z uniform in Q_{floor(m/2)}, F_z(x) = z + theta(x)(x-z),
theta(x) = max(0, |x|_inf/m - 1); W_{x,x+e_k} = U-transport along a fixed shortest
coordinate path from round(F_z(x)) to round(F_z(x+e_k)).

We test: (a) W = 0 on core links, (b) W = U on tangential boundary links,
(c) mean_z E(W_z)/E(U) and min_z E(W_z)/E(U) for several m and several input fields,
including fields whose energy is concentrated in one plaquette cluster.
Energy: sum over all plaquettes of the box of (1 - cos theta_p).
"""
import sys, time
import numpy as np

rng = np.random.default_rng(5)


def energy(th, N):
    """th: (4,N,N,N,N), th[k][x] is the link x->x+e_k (valid for x_k<N-1)."""
    E = 0.0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            sl = [slice(None)] * 4; sl[mu] = slice(0, N - 1); sl[nu] = slice(0, N - 1)
            a = th[mu][tuple(sl)]
            s2 = list(sl); s2[mu] = slice(1, N)
            b = th[nu][tuple(s2)]
            s3 = list(sl); s3[nu] = slice(1, N)
            c = th[mu][tuple(s3)]
            d = th[nu][tuple(sl)]
            E += (1 - np.cos(a + b - c - d)).sum()
    return E


def pullback(th, m, z):
    N = 4 * m + 1
    X = np.indices((N,) * 4) - 2 * m                      # centred coordinates
    r = np.abs(X).max(axis=0)
    theta = np.maximum(0.0, r / m - 1.0)
    zz = np.array(z).reshape(4, 1, 1, 1, 1)
    F = zz + theta * (X - zz)
    R = np.floor(F + 0.5).astype(int) + 2 * m             # fixed rounding rule, index coords
    assert R.min() >= 0 and R.max() <= N - 1
    # prefix sums along each axis: C[j][x] = sum_{t<x_j} th[j][..t..]
    C = []
    for j in range(4):
        c = np.cumsum(th[j], axis=j)
        c = np.roll(c, 1, axis=j)
        sl = [slice(None)] * 4; sl[j] = 0
        c[tuple(sl)] = 0.0
        C.append(c)
    W = np.zeros_like(th)
    for k in range(4):
        s_lo = [slice(None)] * 4; s_lo[k] = slice(0, N - 1)
        s_hi = [slice(None)] * 4; s_hi[k] = slice(1, N)
        a = [R[j][tuple(s_lo)] for j in range(4)]
        b = [R[j][tuple(s_hi)] for j in range(4)]
        acc = 0.0
        for j in range(4):
            p = [b[i] if i < j else a[i] for i in range(4)]
            p_hi = list(p); p_hi[j] = b[j]
            p_lo = list(p); p_lo[j] = a[j]
            acc = acc + C[j][tuple(p_hi)] - C[j][tuple(p_lo)]
        W[k][tuple(s_lo)] = acc
    return W, r


def checks(th, W, r, m):
    N = 4 * m + 1
    core_max = 0.0; bdry_max = 0.0
    for k in range(4):
        s_lo = [slice(None)] * 4; s_lo[k] = slice(0, N - 1)
        s_hi = [slice(None)] * 4; s_hi[k] = slice(1, N)
        r_lo = r[tuple(s_lo)]; r_hi = r[tuple(s_hi)]
        core = (r_lo <= m) & (r_hi <= m)
        bd = (r_lo == 2 * m) & (r_hi == 2 * m)
        w = W[k][tuple(s_lo)]; u = th[k][tuple(s_lo)]
        core_max = max(core_max, np.abs(w[core]).max())
        bdry_max = max(bdry_max, np.abs(w[bd] - u[bd]).max())
    return core_max, bdry_max


def make_field(kind, m):
    N = 4 * m + 1
    th = np.zeros((4,) + (N,) * 4)
    X = np.indices((N,) * 4) - 2 * m
    r = np.abs(X).max(axis=0)
    if kind == 'iid':
        th = 0.3 * rng.standard_normal(th.shape)
    elif kind == 'core-centre':            # energy only within distance 1 of the origin
        th = 0.3 * rng.standard_normal(th.shape) * (r <= 1)
    elif kind == 'shell':                  # energy only in the shell m < |x| <= m+2
        th = 0.3 * rng.standard_normal(th.shape) * ((r > m) & (r <= m + 2))
    elif kind == 'boundary':               # energy only next to the outer boundary
        th = 0.3 * rng.standard_normal(th.shape) * (r >= 2 * m - 1)
    elif kind == 'one-link':               # a single excited link at a random point of Q_{m/2}
        p = rng.integers(2 * m - m // 2, 2 * m + m // 2 + 1, size=4)
        th[0][tuple(p)] = 1.0
    elif kind == 'uniform-flux':           # constant 01 flux (smooth, non-flat everywhere)
        th[1] = 0.02 * X[0]
    return th


def run(ms=(3, 4, 6, 8), nz=24):
    kinds = ['iid', 'core-centre', 'shell', 'boundary', 'one-link', 'uniform-flux']
    print("m  field          E(U)        mean_z E(W)/E(U)   min_z    max_z    core|W|max  bdry|W-U|max")
    for m in ms:
        N = 4 * m + 1
        for kind in kinds:
            th = make_field(kind, m)
            E0 = energy(th, N)
            ratios = []; cm = 0; bm = 0
            hm = m // 2
            if kind == 'one-link':
                # exact average over ALL z in Q_{floor(m/2)} is affordable only for small m;
                # otherwise sample, but always include the worst case z = defect site.
                zs = [tuple(int(v) for v in rng.integers(-hm, hm + 1, size=4)) for _ in range(nz)]
                p = np.argwhere(th[0] != 0)[0] - 2 * m
                zs.append(tuple(int(v) for v in p))
            else:
                zs = [tuple(int(v) for v in rng.integers(-hm, hm + 1, size=4)) for _ in range(nz)]
            for z in zs:
                W, r = pullback(th, m, z)
                c, b = checks(th, W, r, m)
                cm = max(cm, c); bm = max(bm, b)
                ratios.append(energy(W, N) / E0)
            ratios = np.array(ratios)
            extra = f"   [z=defect site: ratio {ratios[-1]:.1f}, prob (2*{hm}+1)^-4={1/(2*hm+1)**4:.1e}]" if kind == 'one-link' else ""
            mean = ratios[:-1].mean() if kind == 'one-link' else ratios.mean()
            print(f"{m:<2d} {kind:13s} {E0:11.3f}  {mean:10.3f}        {ratios.min():7.3f}  {ratios.max():8.3f}   {cm:.1e}     {bm:.1e}{extra}")


def exact_average_one_link(m=4):
    """Exact average over all z of E(W_z)/E(U) for single-link defects at several positions."""
    N = 4 * m + 1; hm = m // 2
    print(f"\nexact average over all (2*{hm}+1)^4 = {(2*hm+1)**4} centres z, m={m}, single excited link at p:")
    for p in [(0, 0, 0, 0), (1, 0, 0, 0), (hm, hm, hm, hm), (m, 0, 0, 0), (m + 1, 1, 0, 0), (2 * m - 1, 0, 0, 0)]:
        th = np.zeros((4,) + (N,) * 4)
        th[0][tuple(np.array(p) + 2 * m)] = 1.0
        E0 = energy(th, N)
        tot = 0.0; mx = 0.0; cnt = 0
        for z in np.ndindex(*(2 * hm + 1,) * 4):
            zc = tuple(int(v) - hm for v in z)
            W, r = pullback(th, m, zc)
            e = energy(W, N) / E0
            tot += e; mx = max(mx, e); cnt += 1
        print(f"   p={p}: mean_z ratio = {tot/cnt:.3f}, max_z ratio = {mx:.1f}")


if __name__ == "__main__":
    t0 = time.time()
    run()
    print(f"[{time.time()-t0:.0f}s]")
    exact_average_one_link(4)
    print(f"[{time.time()-t0:.0f}s]")
