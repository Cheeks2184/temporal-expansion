#!/usr/bin/env python3
"""Correctness checks for su2box.py (external review track M4).

T1  quaternion algebra against explicit 2x2 matrices.
T2  free-link count equals 4 m (m-1)^3 and gauge-fixed count h of wilson-moments.md section 1.
T3  staple consistency: sum over free links of (local action change) matches the global action.
T4  equipartition: with identity boundary, beta*<E> -> g*h/2 = 3h/2 as beta -> infinity
    (exact Gaussian leading order; an independent check of the heat bath + overrelaxation).
T5  heat-bath x0 sampler against numerical quadrature of sqrt(1-x^2) exp(alpha x).
"""
import sys
import numpy as np
from su2box import Box, qmul, qconj, haar, dof_count


def q2m(q):
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex), np.array([[1, 0], [0, -1]], complex)]
    return q[0] * np.eye(2) + 1j * (q[1] * s[0] + q[2] * s[1] + q[3] * s[2])


def main():
    rng = np.random.default_rng(1)
    # T1
    a, b = haar(rng, (1,))[0], haar(rng, (1,))[0]
    err = np.abs(q2m(qmul(a, b)) - q2m(a) @ q2m(b)).max()
    err2 = np.abs(q2m(qconj(a)) - np.linalg.inv(q2m(a))).max()
    print(f"T1 quaternion product error {err:.2e}, inverse error {err2:.2e}")
    assert err < 1e-12 and err2 < 1e-12

    # T2
    for n in (1, 2, 3):
        bx = Box(n, rng)
        m = 2 * n
        print(f"T2 n={n} m={m}: free links {bx.nfree} (formula {4*m*(m-1)**3}), h={dof_count(m)}")
        assert bx.nfree == 4 * m * (m - 1) ** 3

    # T3: change one free link, compare global action difference with staple formula
    bx = Box(2, rng)
    bx.set_haar_boundary(rng)
    bx.set_haar_free()
    E0 = bx.action()
    mu = 2
    S = bx.staple(mu)
    pos = (1, 2, 3, 1)
    assert bx.free[mu][pos]
    Uold = bx.U[mu][pos].copy()
    Unew = haar(rng, (1,))[0]
    dE_pred = -(qmul(Unew, S[pos])[0] - qmul(Uold, S[pos])[0])
    bx.U[mu][pos] = Unew
    E1 = bx.action()
    print(f"T3 staple check: global dE {E1-E0:.12f}  staple-predicted dE {dE_pred:.12f}")
    assert abs((E1 - E0) - dE_pred) < 1e-10

    # T5
    for alpha in (0.0, 0.3, 1.5, 3.0, 20.0, 400.0):
        x = bx._sample_x0(np.full(200000, alpha))
        xs = np.linspace(-1, 1, 200001)
        w = np.sqrt(1 - xs ** 2) * np.exp(alpha * (xs - 1))
        mean_exact = (xs * w).sum() / w.sum()
        var_exact = (xs ** 2 * w).sum() / w.sum() - mean_exact ** 2
        print(f"T5 alpha={alpha:7.1f}: sample mean {x.mean():+.5f} exact {mean_exact:+.5f}; "
              f"sample var {x.var():.6f} exact {var_exact:.6f}")
        assert abs(x.mean() - mean_exact) < 6 * np.sqrt(var_exact / 200000) + 1e-4

    # T4
    for n, betas, nsw in ((1, (50.0, 400.0, 3200.0), 20000), (2, (200.0, 3200.0), 6000)):
        m = 2 * n
        h = dof_count(m)
        for beta in betas:
            bx = Box(n, np.random.default_rng(100 + n))
            bx.set_identity()
            vals = []
            for sw in range(nsw):
                bx.sweep(beta, n_or=1)
                if sw >= nsw // 5:
                    vals.append(beta * bx.action())
            vals = np.array(vals)
            # crude error bar from 20 blocks
            blocks = vals[: len(vals) // 20 * 20].reshape(20, -1).mean(axis=1)
            print(f"T4 n={n} beta={beta:8.1f}: beta<E> = {vals.mean():9.4f} +- {blocks.std(ddof=1)/np.sqrt(20):.4f}"
                  f"   3h/2 = {1.5*h:.1f}")
    print("all sampler checks passed (T4 is to be compared by eye: limit 3h/2 as beta grows)")


if __name__ == "__main__":
    main()
