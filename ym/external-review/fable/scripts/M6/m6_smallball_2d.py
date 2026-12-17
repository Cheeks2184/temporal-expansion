#!/usr/bin/env python3
"""M6 toy check (evidence only) of the mechanism behind the logarithm in
-log N_X(s) ~ s^-2 log(1/(Xs)):  on a FIXED small Neumann cube the event
{lambda_min^Neu <= s} is a small-ball event for the plaquette variables, with
probability ~ (X s)^(k/2), k = number of independent plaquette degrees of freedom.

2D, G = U(1), charge-1 probe, n x n sites, k = (n-1)^2 plaquettes.  In two
dimensions with free boundary the Wilson law makes the plaquette angles i.i.d.
with density ~ exp(X cos phi) (exact), so the field is sampled exactly:
axial gauge, theta_x = 0, theta_y(i,j) = sum_{i'<i} phi(i',j).

Prints P(lambda_min^Neu <= s) and the local log-log slope in s, to be compared
with k/2, for two couplings X (the curves should collapse in the variable X s).
Usage: python3 m6_smallball_2d.py n nsamples
"""
import sys
import numpy as np

def sample_lmin(n, X, ns, rng, batch=100000):
    out = []
    idx = lambda i, j: i * n + j
    while ns > 0:
        b = min(batch, ns); ns -= b
        phi = rng.vonmises(0.0, X, size=(b, n - 1, n - 1))
        thy = np.zeros((b, n, n - 1))                    # y-link at (i,j)->(i,j+1)
        thy[:, 1:, :] = np.cumsum(phi, axis=1)
        H = np.zeros((b, n * n, n * n), dtype=complex)
        for i in range(n):
            for j in range(n):
                if i + 1 < n:                             # x-link, trivial transport
                    a, c = idx(i, j), idx(i + 1, j)
                    H[:, a, a] += 1; H[:, c, c] += 1
                    H[:, a, c] -= 1; H[:, c, a] -= 1
                if j + 1 < n:
                    a, c = idx(i, j), idx(i, j + 1)
                    u = np.exp(1j * thy[:, i, j])
                    H[:, a, a] += 1; H[:, c, c] += 1
                    H[:, a, c] -= u; H[:, c, a] -= np.conj(u)
        out.append(np.linalg.eigvalsh(H)[:, 0])
    return np.concatenate(out)

def main():
    n = int(sys.argv[1]); ns = int(sys.argv[2])
    rng = np.random.default_rng(5)
    k = (n - 1) ** 2
    print(f"# 2D U(1) Neumann box {n}x{n} sites, k={k} plaquettes, {ns} samples; predicted slope k/2 = {k / 2}")
    for X in (4.0, 16.0):
        lam = sample_lmin(n, X, ns, rng)
        print(f"X={X}: median lambda_min = {np.median(lam):.4e}  (X*median = {X * np.median(lam):.3f})")
        xs = np.array([0.4, 0.2, 0.1, 0.05, 0.025, 0.0125])
        P = np.array([(lam <= t / X).mean() for t in xs])
        for a in range(len(xs)):
            slope = ""
            if a > 0 and P[a] > 0 and P[a - 1] > 0:
                slope = f"  local slope = {np.log(P[a - 1] / P[a]) / np.log(xs[a - 1] / xs[a]):.2f}"
            print(f"   X*s = {xs[a]:7.4f}   P(lambda_min <= s) = {P[a]:.3e}  (count {int(round(P[a] * ns))}){slope}")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
