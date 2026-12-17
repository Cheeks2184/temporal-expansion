#!/usr/bin/env python3
"""Independent check of inequality (3) of ym/proofs/extensive.md.

Claim: T >= 0 (positive semidefinite), P an orthogonal projection (here a
coordinate projection, i.e. multiplication by an indicator), N = m d + r with
0 <= r < d, d <= N/2, p = N/d.  Then

    ( Tr(P T^N) / Tr(T^N) )^p  <=  Tr( (P T^d)^(m-1) P T^(d+r) ) / Tr(T^N).

This is NOT the project's script (ym/experiments/replication.py uses exact
integers); it is a floating-point test over random real PSD matrices that are
not entrywise nonnegative in general, with random coordinate projections,
including nondivisible N.  It also searches for a violation when T is merely
symmetric (not PSD), to confirm that positivity is the hypothesis that matters.
"""
import numpy as np

rng = np.random.default_rng(20261217)


def mpow_psd(evals, evecs, q):
    return (evecs * evals ** q) @ evecs.T


def one_case(n, N, d, psd=True, rank=None):
    A = rng.standard_normal((n, n if rank is None else rank))
    if psd:
        T = A @ A.T
    else:
        T = A + A.T  # symmetric, indefinite
    T /= np.linalg.norm(T, 2)
    w, V = np.linalg.eigh(T)
    if psd:
        w = np.clip(w, 0.0, None)
    m, r = divmod(N, d)
    keep = rng.random(n) < rng.uniform(0.2, 0.8)
    if not keep.any():
        keep[0] = True
    P = np.diag(keep.astype(float))
    TN = mpow_psd(w, V, N)
    Z = np.trace(TN)
    W = np.trace(P @ TN) / Z
    Td = mpow_psd(w, V, d)
    Tdr = mpow_psd(w, V, d + r)
    M = np.eye(n)
    for _ in range(m - 1):
        M = M @ P @ Td
    rhs = np.trace(M @ P @ Tdr) / Z
    lhs = W ** (N / d) if W > 0 else 0.0
    return lhs, rhs, W


def main():
    worst = -np.inf
    count = 0
    nondiv = 0
    for trial in range(20000):
        n = int(rng.integers(2, 9))
        N = int(rng.integers(2, 25))
        d = int(rng.integers(1, N // 2 + 1))
        rank = None if rng.random() < 0.7 else int(rng.integers(1, n + 1))
        lhs, rhs, W = one_case(n, N, d, psd=True, rank=rank)
        # relative slack; inequality claims lhs <= rhs
        gap = (lhs - rhs) / max(rhs, 1e-300)
        worst = max(worst, gap)
        count += 1
        nondiv += (N % d != 0)
    print(f"PSD cases: {count} (nondivisible: {nondiv}); "
          f"max relative (lhs-rhs)/rhs = {worst:.3e}  (<= ~1e-9 means no violation)")

    # Without positivity the statement should fail: look for violations with
    # symmetric indefinite T and even N (so that Tr T^N > 0).
    viol = 0
    tried = 0
    example = None
    for trial in range(20000):
        n = int(rng.integers(2, 7))
        N = 2 * int(rng.integers(1, 9))
        d = int(rng.integers(1, N // 2 + 1))
        lhs, rhs, W = one_case(n, N, d, psd=False)
        if not (0 <= W <= 1):
            continue
        tried += 1
        if lhs > rhs * (1 + 1e-9) + 1e-12:
            viol += 1
            if example is None:
                example = (n, N, d, lhs, rhs)
    print(f"indefinite symmetric T: {tried} admissible cases, {viol} violations; "
          f"first example (n,N,d,lhs,rhs) = {example}")

    # Tightness: P = identity gives equality; rank-one T gives equality.
    n, N, d = 5, 11, 3
    A = rng.standard_normal((n, 1))
    T = A @ A.T
    T /= np.linalg.norm(T, 2)
    w, V = np.linalg.eigh(T)
    w = np.clip(w, 0, None)
    P = np.diag((np.arange(n) < 2).astype(float))
    m, r = divmod(N, d)
    TN = mpow_psd(w, V, N)
    Z = np.trace(TN)
    W = np.trace(P @ TN) / Z
    M = np.eye(n)
    for _ in range(m - 1):
        M = M @ P @ mpow_psd(w, V, d)
    rhs = np.trace(M @ P @ mpow_psd(w, V, d + r)) / Z
    print(f"rank-one T, N=11, d=3: W^p = {W ** (N / d):.12f}, rhs = {rhs:.12f}, "
          f"W^m = {W ** m:.12f}  (for rank one rhs = W^m exactly; the inequality "
          f"then reduces to W^p <= W^m, true because W <= 1 and p >= m)")


if __name__ == "__main__":
    main()
