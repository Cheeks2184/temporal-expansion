#!/usr/bin/env python3
"""U(1) versus SU(2) for the same uniform-field boundary data.

Cooling preserves the abelian subgroup {exp(i theta s3)} exactly (staples of
abelian links are abelian), so starting from abelian interiors gives upper
bounds for the *U(1)* filling problem with the same tangential data, to be
compared with the non-abelian fillings of uniform_filling.py.

Starts (all abelian):
  A. the uniform field plus small abelian noise (tests stability inside U(1));
  B. identity interior in the abelian h-periodic gauge (a layer of 2 pi "Dirac
     flux" defects right at the boundary);
  C. random abelian interior (several seeds).
The run asserts that the off-diagonal quaternion components stay exactly zero.

Usage: python3 abelian_contrast.py h N sweeps
"""
import sys
import numpy as np
import su2lat as L
from uniform_filling import uniform_field


def abelian_noise(shape, rng, scale):
    return L.qexp3(scale * rng.normal(size=shape))


def cool(U, masks, sweeps, tag, e_unif):
    for k in range(1, sweeps + 1):
        L.cool_sweep(U, masks, omega=1.0 if k <= 5 else 1.8)
        if k in (10, 50, 100, 200, 400, 800) or k == sweeps:
            e = L.energy(U)
            print(f"  {tag}: sweep {k:4d}  E = {e:.4f}  E/E_unif = {e / e_unif:.4f}", flush=True)
    off = max(float(np.abs(U[..., 1]).max()), float(np.abs(U[..., 2]).max()))
    assert off == 0.0, off
    return L.energy(U)


def main():
    h = int(sys.argv[1]); N = int(sys.argv[2]); sweeps = int(sys.argv[3])
    f = 2 * np.pi / h ** 2
    U0 = uniform_field(N, f)
    e_unif = L.energy(U0)
    masks = L.make_masks(N)
    rng = np.random.default_rng(5)
    print(f"U(1) cooling, h={h} N={N} f={f:.5f} flux per 01-plane f N^2 = {f * N * N / (2 * np.pi):.2f} * 2pi,"
          f" E_uniform = {e_unif:.4f}")
    res = {}
    # A: uniform + abelian noise
    U = U0.copy()
    for mu in range(4):
        fm = L.free_mask(N, mu)
        U[mu][fm] = L.qmul(abelian_noise((int(fm.sum()),), rng, 0.05), U[mu][fm])
    res["A uniform+noise"] = cool(U, masks, sweeps, "A uniform+abelian noise  ", e_unif)
    # B: identity interior in abelian periodic gauge
    idx = np.indices((N + 1,) * 4)
    g1 = L.qexp3(-f * h * (idx[0] // h) * idx[1])
    U = L.gauge_transform(U0, g1)
    for mu in range(4):
        fm = L.free_mask(N, mu)
        U[mu][fm] = np.array([1.0, 0, 0, 0])
    print(f"  B start energy = {L.energy(U):.4f}")
    res["B identity/periodic gauge"] = cool(U, masks, sweeps, "B identity, periodic gauge", e_unif)
    # C: random abelian interiors
    for seed in (0, 1):
        r2 = np.random.default_rng(100 + seed)
        U = U0.copy()
        for mu in range(4):
            fm = L.free_mask(N, mu)
            U[mu][fm] = L.qexp3(r2.uniform(-np.pi, np.pi, size=int(fm.sum())))
        res[f"C random seed {seed}"] = cool(U, masks, sweeps, f"C random abelian seed {seed}  ", e_unif)
    print("summary (U(1) upper bounds):")
    for k, v in res.items():
        print(f"  {k:28s} E = {v:.4f}   E/E_unif = {v / e_unif:.4f}")


if __name__ == "__main__":
    main()
