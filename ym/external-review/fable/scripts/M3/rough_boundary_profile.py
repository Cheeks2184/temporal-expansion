#!/usr/bin/env python3
"""Rough-boundary test of (2)-(3) of ym/proofs/wilson-filling.md.

Tangential boundary links of {0..N}^4 are i.i.d. Haar (the roughest possible
data: boundary action ~ N^3).  The interior is cooled from a random start and
from an identity start.  Cooling only finds local minima, so this is NOT a
verification of the theorem (which concerns absolute minimisers); it reports
whether the cooled fields are compatible with
    E(B_r) <= C (1 + d),   E(B_r) -> small in the deep interior,
i.e. with an interior action that does not grow with the box.  Reported:
total action, action of plaquettes all of whose sites have depth >= k, and the
maximal plaquette chord at depth >= k.

Usage: python3 rough_boundary_profile.py N sweeps seed
"""
import sys
import numpy as np
import su2lat as L


def depth_profile(U):
    N = U.shape[1] - 1
    out = {}
    for k in range(0, N // 2):
        tot = 0.0
        mx = 0.0
        for mu in range(4):
            for nu in range(mu + 1, 4):
                P = L.plaquette(U, mu, nu)[..., 0]
                sl = []
                for ax in range(4):
                    n_ax = P.shape[ax]            # N along mu,nu ; N+1 otherwise
                    hi = (N - k - 1) if ax in (mu, nu) else (N - k)
                    sl.append(slice(k, hi + 1))
                Q = 1.0 - P[tuple(sl)]
                if Q.size:
                    tot += float(Q.sum())
                    mx = max(mx, float(np.sqrt(np.maximum(0, 2 * Q)).max()))
        out[k] = (tot, mx)
    return out


def main():
    N = int(sys.argv[1]); sweeps = int(sys.argv[2]); seed = int(sys.argv[3])
    rng = np.random.default_rng(seed)
    Ub = L.random_su2((4,) + (N + 1,) * 4, rng)
    masks = L.make_masks(N)
    for start in ("random", "identity"):
        U = Ub.copy()
        if start == "identity":
            for mu in range(4):
                fm = L.free_mask(N, mu)
                U[mu][fm] = np.array([1.0, 0, 0, 0])
        e0 = L.energy(U)
        for k in range(1, sweeps + 1):
            L.cool_sweep(U, masks, omega=1.0 if k <= 10 else 1.8)
        prof = depth_profile(U)
        print(f"N={N} seed={seed} start={start}: E_start={e0:.2f} E_cooled={L.energy(U):.4f} after {sweeps} sweeps")
        for k, (tot, mx) in prof.items():
            print(f"    depth>={k}: action = {tot:12.6f}   max plaquette chord = {mx:.5f}")


if __name__ == "__main__":
    main()
