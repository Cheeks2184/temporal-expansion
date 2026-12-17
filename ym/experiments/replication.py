#!/usr/bin/env python3
"""Check (3) of proofs/extensive.md in finite transfer models with integers.

This tests the noncommuting and nondivisible cases, not the proof in general.
Use python3 ym/experiments/replication.py with assertions enabled.
"""
import random


def zeros(n, m):
    return [[0 for _ in range(m)] for _ in range(n)]


def matmul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    C = zeros(n, m)
    for i in range(n):
        for h in range(k):
            x = A[i][h]
            if x:
                for j in range(m):
                    C[i][j] += x * B[h][j]
    return C


def matpow(A, q):
    n = len(A)
    out = [[int(i == j) for j in range(n)] for i in range(n)]
    base = [row[:] for row in A]
    while q:
        if q & 1:
            out = matmul(out, base)
        q >>= 1
        if q:
            base = matmul(base, base)
    return out


def compress(A, S):
    return [[A[i][j] for j in S] for i in S]


def trace(A):
    return sum(A[i][i] for i in range(len(A)))


def make_psd_nonnegative(A):
    return matmul(A, [list(col) for col in zip(*A)])


def stats(T, S, N, d):
    # Clear the fractional exponent and trace normalization before comparison.
    m, r = divmod(N, d)
    TN = matpow(T, N)
    a = sum(TN[i][i] for i in S)
    b = trace(TN)
    X = compress(matpow(T, d), S)
    Y = compress(matpow(T, d + r), S)
    c = trace(matmul(matpow(X, m - 1), Y))
    lhs = a ** N
    rhs = (c ** d) * (b ** (N - d))
    return a, b, c, lhs, rhs


def check():
    rng = random.Random(20261217)
    nmat = ncase = nnondiv = 0
    failures = []
    for n in range(2, 6):
        for trial in range(30):
            k = rng.randrange(1, n + 1)
            A = [[rng.randrange(0, 5) for _ in range(k)] for _ in range(n)]
            if not any(x for row in A for x in row):
                A[0][0] = 1
            T = make_psd_nonnegative(A)
            nmat += 1
            # Exercise every nonempty state subset, including the full projector.
            for mask in range(1, 1 << n):
                S = [i for i in range(n) if mask & (1 << i)]
                for N in range(2, 13):
                    for d in range(1, N // 2 + 1):
                        a, b, c, lhs, rhs = stats(T, S, N, d)
                        assert b > 0 and a >= 0 and c >= 0
                        ncase += 1
                        if N % d:
                            nnondiv += 1
                        if lhs > rhs:
                            failures.append((n, trial, S, N, d, a, b, c, lhs, rhs))

    assert (nmat, ncase, nnondiv) == (120, 60480, 21840)
    print(f"random PSD/nonnegative matrices={nmat}; exact comparisons={ncase}; nondivisible={nnondiv}; failures={len(failures)}")
    if failures:
        print("first failure:", failures[0])
        raise SystemExit(1)

    # Explicit noncommuting compressed powers, with a very broad positive spectrum.
    L = 10**6
    A = [[L, 0], [1, 10], [0, 1]]
    T = make_psd_nonnegative(A)
    S = [0, 1]
    X = compress(matpow(T, 2), S)
    Y = compress(matpow(T, 3), S)
    XY, YX = matmul(X, Y), matmul(Y, X)
    comm = [[XY[i][j] - YX[i][j] for j in range(len(S))] for i in range(len(S))]
    assert any(x for row in comm for x in row)
    a, b, c, lhs, rhs = stats(T, S, 5, 2)
    assert lhs <= rhs
    # Nonzero eigenvalues of T equal eigenvalues of A^T A. By Rayleigh quotients,
    # lambda_max >= L^2+1 and lambda_min <= 101.
    print(f"extreme PSD case: L={L}, N=5,d=2,m=2,r=1, compressed_commutator_nonzero=True")
    print(f"positive-spectrum condition ratio lower bound={(L*L+1)}/101; exact inequality pass={lhs <= rhs}")


    # Without PSD, the claim fails even when all displayed ratios are defined.
    Tbad = [[0, 1], [1, 0]]  # eigenvalues +1,-1
    Sbad = [0]
    a, b, c, lhs, rhs = stats(Tbad, Sbad, 2, 1)
    assert b > 0 and a > 0 and c == 0 and lhs > rhs
    print(f"non-PSD counterexample: T=[[0,1],[1,0]], E={{0}}, N=2,d=1; a={a}, b={b}, c={c}; lhs={lhs}, rhs={rhs}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions in this regression")
    check()
