"""Track M1b: best-case use of the sphere criterion on one free massive scalar
(M=1): for each starting scale t0 take K = max_n L(2^n t0) over the ladder
n = 0..6 (k = 0), then q and the bound (2) of ym/proofs/sphere.md.
Run:  ~/.cache/ym-research/ym-venv/bin/python b_best_constant.py
"""
import mpmath as mp
import b_free_scalar as B

M = 1.0


def L(t):
    _, a = B.sphere_moments(M, t)
    return a / float(B.C_scaled(M, t, True) * mp.sqrt(B.C_scaled(M, 2 * t, True)))


print(f"{'t0':>6} {'K=max_n L(2^n t0)':>18} {'argmax n':>9} {'q':>13} {'bound (2)/M':>12}")
for t0 in (1.0, 1.5, 2.0, 3.0, 4.0, 8.0, 16.0, 32.0, 64.0):
    ladder = [L(t0 * 2 ** n) for n in range(7)]
    K = max(ladder)
    q, gap = B.bootstrap(M, t0, K)
    print(f"{t0:6.1f} {K:18.6f} {ladder.index(K):9d} {float(q):13.5e} "
          f"{'q>=1' if gap is None else f'{float(gap):.4f}':>12}")
