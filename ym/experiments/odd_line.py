#!/usr/bin/env python3
"""Finite path regression for odd spatial insertions on a periodic line.

Run with ``python3 ym/experiments/odd_line.py`` from the repository root.
The checks use only Python's standard library and binary64 arithmetic. They
verify finite examples and path/matrix identities; they are not enclosures,
proofs of the general inequalities, or estimates for a continuum Wilson law.
See ../reviews/odd-line.md for the analytic statements and their hypotheses.
"""

from itertools import product
import math


# A positive-entry transfer with positive operator sign: K=R R^T. Its odd
# insertion A below is skew-adjoint and does not commute with K.
R = (
    (1.0, 0.2, 0.1),
    (0.2, 1.0, 0.3),
    (0.1, 0.4, 0.9),
)
Q = (-1.0, 0.0, 1.0)
TOL = 2e-11
EVEN_C = 2.5  # elementary even-period constant from the reviewed argument


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def matmul(a, b):
    n = len(a)
    return tuple(
        tuple(math.fsum(a[i][k] * b[k][j] for k in range(n)) for j in range(n))
        for i in range(n)
    )


def add_scaled(a, ca, b, cb):
    return tuple(
        tuple(ca * a[i][j] + cb * b[i][j] for j in range(len(a)))
        for i in range(len(a))
    )


def power(a, exponent):
    n = len(a)
    out = tuple(tuple(float(i == j) for j in range(n)) for i in range(n))
    for _ in range(exponent):
        out = matmul(out, a)
    return out


def trace_product(*matrices):
    out = matrices[0]
    for a in matrices[1:]:
        out = matmul(out, a)
    return math.fsum(out[i][i] for i in range(len(out)))


def max_abs(a):
    return max(abs(value) for row in a for value in row)


def make_transfer_and_insertion():
    raw = tuple(
        tuple(math.fsum(R[i][k] * R[j][k] for k in range(3)) for j in range(3))
        for i in range(3)
    )
    scale = max(max(row) for row in raw)
    t = tuple(tuple(x / scale for x in row) for row in raw)
    a = tuple(
        tuple(t[i][j] * (Q[j] - Q[i]) / 2.0 for j in range(3))
        for i in range(3)
    )
    require(all(t[i][j] > 0.0 for i in range(3) for j in range(3)),
            "transfer must have strictly positive path weights")
    require(all(abs(t[i][j] - t[j][i]) < TOL for i in range(3) for j in range(3)),
            "transfer must be symmetric")
    require(all(abs(a[i][j] + a[j][i]) < TOL for i in range(3) for j in range(3)),
            "insertion must be skew-adjoint")
    require(all(abs(a[i][j]) <= t[i][j] + TOL for i in range(3) for j in range(3)),
            "insertion must be entrywise dominated by transfer")
    commutator = matmul(t, a)
    other = matmul(a, t)
    commutator = tuple(
        tuple(commutator[i][j] - other[i][j] for j in range(3)) for i in range(3)
    )
    require(max_abs(commutator) > 1e-4, "chosen transfer and insertion commute")
    return t, a


def edge_observable(path, edge):
    return (Q[path[(edge + 1) % len(path)]] - Q[path[edge]]) / 2.0


def enumerate_line(t, n, sources):
    """Independently sum normalized cyclic paths and their exponential moment."""
    terms = []
    weighted = []
    for path in product(range(len(t)), repeat=n):
        weight = math.prod(t[path[i]][path[(i + 1) % n]] for i in range(n))
        score = math.fsum(sources[i] * edge_observable(path, i) for i in range(n))
        terms.append(weight)
        weighted.append(weight * math.exp(score))
    z = math.fsum(terms)
    moment = math.fsum(weighted) / z
    return z, moment


def edge_factors(t, a, sources):
    return tuple(
        add_scaled(t, math.cosh(s), a, math.sinh(s)) for s in sources
    )


def check_line(t, a, n, sources, constant, label):
    z_path, moment = enumerate_line(t, n, sources)
    z_matrix = trace_product(*(t for _ in range(n)))
    chord = trace_product(*edge_factors(t, a, sources)) / z_matrix
    require(abs(z_path - z_matrix) <= TOL * z_matrix,
            f"{label}: path and transfer normalizers disagree")
    require(moment <= chord + TOL, f"{label}: exponential exceeds pointwise chord")
    cost = constant * math.fsum(s * s for s in sources)
    log_moment = math.log(moment)
    require(log_moment <= cost + TOL,
            f"{label}: log moment {log_moment:.16g} exceeds {cost:.16g}")
    print(
        f"{label}: n={n}, log(E exp)={log_moment:.9g}, "
        f"chord-log={math.log(chord):.9g}, C*sum(s^2)={cost:.9g} PASS"
    )


def check_symmetric_integer_pads(t, a):
    # Two unit-width odd cells are centered in symmetric one-step pads. The
    # central cells sit on edges 1 and 5 of a ten-step circle. Their literal
    # unmarked gaps are 3 and 5; after padding the residual gaps are 1 and 3.
    n = 10
    marked = ((1, 0.27), (5, -0.19))
    sources = [0.0] * n
    for edge, source in marked:
        sources[edge] = source
    z, moment = enumerate_line(t, n, sources)
    b = edge_factors(t, a, sources)
    direct_chord = trace_product(*b) / trace_product(*(t for _ in range(n)))

    # Each padded cell has the exact three-step kernel T (cosh(s)T+sinh(s)A) T.
    # The neighboring free kernels have literal integer lengths one and three.
    b1 = matmul(matmul(t, b[1]), t)
    b2 = matmul(matmul(t, b[5]), t)
    padded_chord = trace_product(b1, t, b2, power(t, 3)) / trace_product(
        *(t for _ in range(n))
    )
    require(abs(z - trace_product(*(t for _ in range(n)))) <= TOL * z,
            "padded example: path and transfer normalizers disagree")
    require(abs(direct_chord - padded_chord) <= TOL,
            "padded-cell regrouping changed the chord trace")
    require(moment <= direct_chord + TOL,
            "padded example: exponential exceeds chord trace")
    cost = EVEN_C * math.fsum(s * s for s in sources)
    log_moment = math.log(moment)
    require(log_moment <= cost + TOL,
            "padded example violates the even-period concentration bound")
    print(
        "integer pads: period=10, odd cell width=1, symmetric pads=1+1, "
        "literal gaps=(3,5), padded gaps=(1,3); "
        f"log(E exp)={log_moment:.9g}, C*sum(s^2)={cost:.9g} PASS"
    )


def path_distribution(t, n):
    paths, weights = [], []
    for path in product(range(len(t)), repeat=n):
        paths.append(path)
        weights.append(math.prod(t[path[i]][path[(i + 1) % n]] for i in range(n)))
    z = math.fsum(weights)
    return paths, tuple(w / z for w in weights)


def check_two_line_information(t):
    # Couple two otherwise independent four-step line paths by a bounded tilt
    # in one odd probe. The tilt preserves the true line marginals exactly.
    n = 4
    paths, mu = path_distribution(t, n)
    f = tuple(
        tuple(edge_observable(path, j) for j in range(n)) for path in paths
    )
    mean0 = math.fsum(mu[i] * f[i][0] for i in range(len(paths)))
    require(abs(mean0) < TOL, "reversal-symmetric reference has nonzero odd mean")
    eta = 0.55
    count = len(paths)
    joint = [[0.0] * count for _ in range(count)]
    mi_terms = []
    correlations = [0.0] * n
    for i in range(count):
        for j in range(count):
            density = 1.0 + eta * f[i][0] * f[j][0]
            require(density > 0.0, "two-line tilt is not positive")
            p = mu[i] * mu[j] * density
            joint[i][j] = p
            mi_terms.append(p * math.log(density))
            for edge in range(n):
                correlations[edge] += p * f[i][edge] * f[j][edge]
    mi = math.fsum(mi_terms)
    norm_sq = math.fsum(c * c for c in correlations)
    bound = 4.0 * EVEN_C * mi
    require(mi >= -TOL, "computed mutual information is negative")
    require(norm_sq <= bound + TOL,
            f"two-line information bound failed: {norm_sq:.16g} > {bound:.16g}")
    # Check both marginals, so D(P||Q) really is the mutual information.
    for i in range(count):
        row = math.fsum(joint[i])
        col = math.fsum(joint[j][i] for j in range(count))
        require(abs(row - mu[i]) < TOL and abs(col - mu[i]) < TOL,
                "tilt changed a one-line marginal")
    print(
        "two-line MI: n=4, ||corr||^2="
        f"{norm_sq:.9g} <= 4*C*I={bound:.9g} (I={mi:.9g}) PASS"
    )


def main():
    t, a = make_transfer_and_insertion()
    sources8 = (0.18, -0.11, 0.23, 0.07, -0.16, 0.09, 0.12, -0.20)
    check_line(t, a, 8, sources8, EVEN_C, "even-period path/trace check")
    sources9 = (0.15, -0.08, 0.19, 0.0, -0.13, 0.11, 0.04, -0.17, 0.09)
    check_line(t, a, 9, sources9, 7.5, "odd-period finite control")
    check_symmetric_integer_pads(t, a)
    check_two_line_information(t)
    print("scope: finite positive transfer, exhaustive paths, binary64 only; no continuum claim")


if __name__ == "__main__":
    main()
