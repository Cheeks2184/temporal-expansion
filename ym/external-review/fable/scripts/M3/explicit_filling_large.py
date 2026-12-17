#!/usr/bin/env python3
"""Memory-lean evaluation of the *explicit* (uncooled) collar filling of
uniform_filling.py on larger boxes, to see the raw construction itself drop
below the uniform-field action and to check the surface law E_fill ~ N^3.

Only the filled field V (in the small-link gauge) is stored.  Because the
action is gauge invariant and V equals the gauge transform of the uniform
field on every tangential boundary link (chi = 1 at depth 0), undoing the
gauge reproduces the prescribed boundary links exactly; that identity is
verified to machine precision for N <= 24 by uniform_filling.py and is checked
here again on the boundary plaquette action.

Usage: python3 explicit_filling_large.py h N D [D ...]
"""
import sys
import time
import numpy as np
import su2lat as L
from uniform_filling import homotopy_H


def build_V(N, h, D):
    f = 2 * np.pi / h ** 2
    shape = (N + 1,) * 4
    x0 = np.arange(N + 1).reshape(-1, 1, 1, 1) * np.ones(shape, dtype=np.int64)
    x1 = np.arange(N + 1).reshape(1, -1, 1, 1) * np.ones(shape, dtype=np.int64)
    Om = L.qmul(L.qexp3(-f * h * (x0 // h) * x1), L.qconj(homotopy_H((x0 % h) / h, 2 * np.pi * x1 / h)))
    idx_depth = None
    V = np.empty((4,) + shape + (4,))
    g = np.arange(N + 1)
    d1 = np.minimum(g, N - g)
    depth = np.minimum.reduce(np.meshgrid(d1, d1, d1, d1, indexing="ij"))
    for mu in range(4):
        s = [slice(None)] * 4; s[mu] = slice(0, N); s = tuple(s)
        sp = [slice(None)] * 4; sp[mu] = slice(1, N + 1); sp = tuple(sp)
        Umu = L.qexp3(f * x0[s]) if mu == 1 else None
        left = L.qconj(Om[s])
        link = L.qmul(L.qmul(left, Umu), Om[sp]) if mu == 1 else L.qmul(left, Om[sp])
        dl = np.minimum(depth[s], depth[sp])
        chi = np.clip(1.0 - dl / D, 0.0, 1.0)
        V[mu][...] = np.array([1.0, 0, 0, 0])
        V[mu][s] = L.qpow(link, chi)
        del link, left, Umu, dl, chi
    return V, depth


def main():
    h = int(sys.argv[1]); N = int(sys.argv[2]); Ds = [int(a) for a in sys.argv[3:]]
    f = 2 * np.pi / h ** 2
    R = N / 2
    e_unif = N * N * (N + 1) ** 2 * (1 - np.cos(f))
    # action of the plaquettes lying in the boundary (frozen; identical for every filling)
    # 01-plaquettes with a transverse coordinate (x2 or x3) on the boundary, or lying in facets x0/x1 = 0,N: none of the latter
    n_bdry01 = N * N * ((N + 1) ** 2 - (N - 1) ** 2)
    e_bdry = n_bdry01 * (1 - np.cos(f))
    print(f"h={h} N={N} f={f:.5f} fR^2={f * R * R:.1f}  E_uniform={e_unif:.3f}  frozen boundary-plaquette action={e_bdry:.3f}")
    for D in Ds:
        t0 = time.time()
        V, depth = build_V(N, h, D)
        tot, parts = L.energy(V, split=True)
        # frozen boundary 01-plaquettes must carry exactly the uniform value
        P = L.plaquette(V, 0, 1)[..., 0]
        bd = np.zeros(P.shape, dtype=bool)
        bd[:, :, 0, :] = True; bd[:, :, N, :] = True; bd[:, :, :, 0] = True; bd[:, :, :, N] = True
        dev = float(np.abs((1 - P[bd]) - (1 - np.cos(f))).max())
        c = N // 2
        print(f"  D={D:3d}: E_fill={tot:.3f}  E_fill/E_unif={tot / e_unif:.4f}  E_fill/(f^1.5 R^3)={tot / (f ** 1.5 * R ** 3):.3f}"
              f"  (E_fill-E_bdry)/(N/h)^3={(tot - e_bdry) / (N / h) ** 3:.3f}"
              f"  boundary-plaquette deviation={dev:.1e}  central 01 action={1 - P[c, c, c, c]:.1e}  [{time.time() - t0:.0f}s]",
              flush=True)
        del V, P, bd


if __name__ == "__main__":
    main()
