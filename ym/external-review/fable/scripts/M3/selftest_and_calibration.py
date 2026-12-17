#!/usr/bin/env python3
"""(a) Self-tests of su2lat.py.  (b) Numerical check of the calibration argument
in ym/proofs/wilson-boundary.md section 4: with boundary data of the uniform
abelian field U_2(x)=exp(a x_1 X), a*(2R)^2 = eta < pi, no filling should have
lower action than the uniform field.  We cool from several random interiors.

Run:  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 selftest_and_calibration.py
"""
import sys
import numpy as np
import su2lat as L


def uniform_field(N, f):
    """U_1(x) = exp(i f x_0 sigma_3) (axes 0,1 play the role of x_1,x_2)."""
    U = L.identity_field(N)
    x0 = np.indices((N + 1,) * 4)[0]
    U[1] = L.qexp3(f * x0)
    return U


def selftest():
    rng = np.random.default_rng(1)
    N = 4
    U = L.random_su2((4,) + (N + 1,) * 4, rng)
    e0 = L.energy(U)
    g = L.random_su2((N + 1,) * 4, rng)
    e1 = L.energy(L.gauge_transform(U, g))
    print(f"gauge invariance of the action: |dE| = {abs(e0 - e1):.2e} (E = {e0:.4f})")
    assert abs(e0 - e1) < 1e-9
    # staple consistency: change one free link, compare exact dE with the staple formula
    masks = L.make_masks(N)
    mu = 2
    A = L.staple_sum(U, mu)
    fm = L.free_mask(N, mu)
    sites = np.argwhere(fm)
    x = tuple(sites[len(sites) // 2])
    V = U.copy()
    newq = L.random_su2((), rng)
    V[mu][x] = newq
    exact = L.energy(V) - e0
    pred = -(L.qmul(newq, A[x])[0] - L.qmul(U[mu][x], A[x])[0])
    print(f"staple formula: exact dE = {exact:.10f}, predicted = {pred:.10f}")
    assert abs(exact - pred) < 1e-9
    # cooling monotone, boundary untouched
    Ub = U.copy()
    es = [e0]
    for _ in range(5):
        L.cool_sweep(U, masks, omega=1.0)
        es.append(L.energy(U))
    for _ in range(5):
        L.cool_sweep(U, masks, omega=1.7)
        es.append(L.energy(U))
    print("cooling energies:", " ".join(f"{e:.3f}" for e in es))
    assert all(es[i + 1] <= es[i] + 1e-9 for i in range(len(es) - 1))
    for m in range(4):
        fixed = ~L.free_mask(N, m)
        assert np.array_equal(U[m][fixed], Ub[m][fixed])
    print("tangential boundary links untouched by cooling: OK")
    # uniform field plaquettes
    f = 0.3
    Uu = uniform_field(N, f)
    tot, parts = L.energy(Uu, split=True)
    n12 = N * N * (N + 1) ** 2
    print(f"uniform field: E = {tot:.10f}, expected N^2(N+1)^2(1-cos f) = {n12 * (1 - np.cos(f)):.10f};"
          f" non-12 part = {tot - parts[(0, 1)]:.2e}")
    assert abs(tot - n12 * (1 - np.cos(f))) < 1e-9


def calibration(N, eta, seeds, sweeps):
    n = N * N
    a = eta / n
    Uu = uniform_field(N, a)
    e_unif = L.energy(Uu)
    masks = L.make_masks(N)
    print(f"\ncalibration check: N={N} (R={N // 2}), eta=a*N^2={eta:.4f}, a={a:.5f}, E_uniform={e_unif:.8f}")
    lowest = np.inf
    for seed in seeds:
        rng = np.random.default_rng(seed)
        U = Uu.copy()
        for mu in range(4):
            fm = L.free_mask(N, mu)
            U[mu][fm] = L.random_su2((int(fm.sum()),), rng)
        for k in range(sweeps):
            L.cool_sweep(U, masks, omega=1.0 if k < 20 else 1.8)
        e = L.energy(U)
        # central 12 plaquette chord
        P = L.plaquette(U, 0, 1)
        c = N // 2
        chord = np.sqrt(max(0.0, 2 * (1 - P[c, c, c, c, 0])))
        lowest = min(lowest, e)
        print(f"  seed {seed}: E_cooled = {e:.8f}  (E - E_unif = {e - e_unif:+.3e}),"
              f" central 12-chord = {chord:.6f} vs 2 sin(a/2) = {2 * np.sin(a / 2):.6f}")
    print(f"  lowest cooled energy minus uniform energy: {lowest - e_unif:+.3e}"
          f"  (calibration argument predicts >= 0)")


if __name__ == "__main__":
    selftest()
    calibration(N=4, eta=0.45, seeds=[0, 1, 2], sweeps=600)
    calibration(N=4, eta=3.0, seeds=[0, 1, 2], sweeps=600)
    calibration(N=6, eta=3.0, seeds=[0, 1], sweeps=600)
    print("\nALL DONE")
