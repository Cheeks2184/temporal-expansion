#!/usr/bin/env python3
"""Small finite-state regression for the thermal-fidelity slab bound.

Finite regression by an independent Luna worker, with a pair-sum stability
check added during integration. See ../proofs/thermal-fidelity.md.
Only Python's standard library and NumPy are used.  A slab is the complete
vertex string along w consecutive transfer edges, including both endpoints.
"""

from itertools import combinations, product
import math
import sys

import numpy as np


def z3_u1_with_potential():
    theta = 2.0 * np.pi * np.arange(3) / 3.0
    beta = 0.9
    potential = np.array([0.0, 0.19, -0.13])
    base = np.exp(beta * np.cos(theta[:, None] - theta[None, :]))
    d = np.diag(np.exp(-0.5 * potential))
    return d @ base @ d


def deterministic_positive_gram(m):
    i, j = np.indices((m, m))
    x = 2.4 * np.eye(m) + 0.28 * np.ones((m, m)) + 0.03 * ((i + 2 * j + 1) % m)
    return x @ x.T


def check_transfer(name, k):
    if k.ndim != 2 or k.shape[0] != k.shape[1]:
        raise AssertionError(f"{name}: K is not square")
    if not np.allclose(k, k.T, rtol=0.0, atol=2e-15):
        raise AssertionError(f"{name}: K is not symmetric")
    if float(k.min()) <= 0.0:
        raise AssertionError(f"{name}: K is not strictly positive entrywise")
    eig = np.linalg.eigvalsh(k)
    if float(eig.min()) <= 0.0:
        raise AssertionError(f"{name}: K is not positive definite")
    return k / float(k.max())


def y_from_eigenvalues(eig, n, b):
    """Evaluate Y stably from positive eigenvalues using pairwise cancellation."""
    vals = np.asarray(eig, dtype=float)
    if b < 1 or b > n:
        raise ValueError("require 1 <= b <= n")
    scale = float(vals.max())
    ratios = sorted((float(x / scale) for x in vals), reverse=True)
    if ratios[-1] <= 0.0:
        raise ValueError("this regression expects positive eigenvalues")

    # In Z_b Z_(2n-b) - Z_n², pair (a,c), a>=c, contributes
    # a^(2n-b) c^b [1-(c/a)^(n-b)]². Neither exponentials of large
    # positive numbers nor cancellations of almost equal traces enter.
    d = n - b
    pair_terms = []
    for a, c in combinations(ratios, 2):
        if d == 0 or a == c:
            continue
        log_ratio = math.log1p((c - a) / a) if c >= a / 2 else math.log(c) - math.log(a)
        loss = -math.expm1(d * log_ratio)
        pair_terms.append(a ** (2 * n - b) * c**b * loss**2)
    delta = math.fsum(pair_terms)
    sn = math.fsum(r**n for r in ratios)
    y = math.log1p(delta / (sn * sn))
    if y < 0.0:
        raise AssertionError(f"negative Y from PSD spectrum: {y}")
    return y


def fidelity_bound(y):
    # expm1 keeps the stated bound accurate as Y tends to zero.
    return math.sqrt(2.0 * math.expm1(0.5 * y)) * math.exp(0.25 * y)


def slab_paths(m, w):
    return list(product(range(m), repeat=w + 1))


def slab_marginal(k, n, w, q):
    """Endpoint/transfer-power formula for the joint law of two full slabs."""
    m = k.shape[0]
    r = n - 2 * w - q
    if q < 1 or r < 1:
        raise ValueError("slabs must be disjoint with positive gaps")
    paths = slab_paths(m, w)
    internal = np.array([
        math.prod(float(k[p[t], p[t + 1]]) for t in range(w)) for p in paths
    ])
    starts = np.array([p[0] for p in paths], dtype=int)
    ends = np.array([p[-1] for p in paths], dtype=int)
    kq = np.linalg.matrix_power(k, q)
    kr = np.linalg.matrix_power(k, r)
    bridges_forward = kq[ends[:, None], starts[None, :]]
    bridges_return = kr[ends[None, :], starts[:, None]]
    z = float(np.trace(np.linalg.matrix_power(k, n)))
    p = internal[:, None] * internal[None, :] * bridges_forward * bridges_return / z
    return p


def brute_marginal(k, n, w, q):
    """Enumerate every cyclic path and group by the two complete slab strings."""
    m = k.shape[0]
    paths = slab_paths(m, w)
    index = {p: i for i, p in enumerate(paths)}
    out = np.zeros((len(paths), len(paths)), dtype=float)
    z = float(np.trace(np.linalg.matrix_power(k, n)))
    second_start = w + q
    for x in product(range(m), repeat=n):
        weight = math.prod(float(k[x[t], x[(t + 1) % n]]) for t in range(n)) / z
        a = tuple(x[: w + 1])
        c = tuple(x[second_start : second_start + w + 1])
        out[index[a], index[c]] += weight
    return out


def allowed_qs(n, w, b):
    return [q for q in range(1, n - 2 * w) if q >= b / 2 and n - 2 * w - q >= b / 2]


def interleaved_product_marginal(pa, pb, ma, mb, w):
    """Put a componentwise product law in the composite-state path ordering."""
    paths_a, paths_b = slab_paths(ma, w), slab_paths(mb, w)
    paths_total = slab_paths(ma * mb, w)
    index_total = {p: i for i, p in enumerate(paths_total)}
    component_rows = []
    for a in paths_a:
        for b in paths_b:
            component_rows.append(index_total[tuple(a[t] * mb + b[t] for t in range(w + 1))])
    out = np.zeros((len(paths_total), len(paths_total)), dtype=float)
    for ia, arow in enumerate(component_rows):
        for ib, brow in enumerate(component_rows):
            out[arow, brow] = pa[ia // len(paths_b), ib // len(paths_b)] * pb[ia % len(paths_b), ib % len(paths_b)]
    return out


def run_slab_regressions(models):
    checks = 0
    for name, k in models:
        for n, b in ((8, 2), (9, 2), (9, 3)):
            w = 2
            qs = allowed_qs(n, w, b)
            if len(qs) < 2:
                continue
            y = y_from_eigenvalues(np.linalg.eigvalsh(k), n, b)
            bound = fidelity_bound(y)
            marginals = {q: slab_marginal(k, n, w, q) for q in qs}
            for q1, q2 in combinations(qs, 2):
                tv = 0.5 * float(np.abs(marginals[q1] - marginals[q2]).sum())
                if tv > bound + 5e-13:
                    raise AssertionError(
                        f"{name} n={n} b={b} q={q1},{q2}: TV {tv:.17g} > bound {bound:.17g}"
                    )
                checks += 1
            print(
                f"slabs {name:12s} n={n} b={b} q={qs}: "
                f"max-TV={max(0.5*float(np.abs(marginals[a]-marginals[c]).sum()) for a,c in combinations(qs,2)):.6g}, "
                f"bound={bound:.6g}, Y={y:.6g} PASS"
            )
    return checks


def run_brute_crosscheck(k):
    n, w, b = 6, 1, 2
    qs = (1, 3)
    endpoint = {q: slab_marginal(k, n, w, q) for q in qs}
    brute = {q: brute_marginal(k, n, w, q) for q in qs}
    errors = {q: float(np.max(np.abs(endpoint[q] - brute[q]))) for q in qs}
    tv_endpoint = 0.5 * float(np.abs(endpoint[1] - endpoint[3]).sum())
    tv_brute = 0.5 * float(np.abs(brute[1] - brute[3]).sum())
    if max(errors.values()) > 5e-14 or abs(tv_endpoint - tv_brute) > 5e-14:
        raise AssertionError(f"brute marginal mismatch: {errors}, TV={tv_endpoint},{tv_brute}")
    y = y_from_eigenvalues(np.linalg.eigvalsh(k), n, b)
    bound = fidelity_bound(y)
    if tv_brute > bound + 5e-13:
        raise AssertionError(f"brute TV {tv_brute} exceeds bound {bound}")
    print(
        "brute n=6 w=1 b=2 q=1,3: "
        f"max-entry-errors={errors}, TV(endpoint)={tv_endpoint:.12g}, "
        f"TV(brute)={tv_brute:.12g}, bound={bound:.12g} PASS"
    )


def run_scale_check(k):
    n, w, q = 8, 2, 1
    scalar = 37.0
    y0 = y_from_eigenvalues(np.linalg.eigvalsh(k), n, 2)
    y1 = y_from_eigenvalues(np.linalg.eigvalsh(scalar * k), n, 2)
    p0 = slab_marginal(k, n, w, q)
    p1 = slab_marginal(scalar * k, n, w, q)
    y_err = abs(y0 - y1)
    p_err = float(np.max(np.abs(p0 - p1)))
    if y_err > 3e-14 or p_err > 3e-14:
        raise AssertionError(f"scale invariance failed: dY={y_err}, dP={p_err}")
    print(f"scale K -> {scalar:g}K: |dY|={y_err:.3g}, max|dP|={p_err:.3g} PASS")


def run_tensor_checks(base):
    n, w, b, q1, q2 = 6, 1, 2, 1, 3
    ybase = y_from_eigenvalues(np.linalg.eigvalsh(base), n, b)
    pbase1 = slab_marginal(base, n, w, q1)
    pbase2 = slab_marginal(base, n, w, q2)
    for eps in (1e-4, 1e-8):
        almost_static = np.array([[1.0, eps], [eps, 1.0]])
        almost_static = check_transfer(f"static-eps-{eps:g}", almost_static)
        yfactor = y_from_eigenvalues(np.linalg.eigvalsh(almost_static), n, b)
        for copies in (1, 2, 3):
            ltot = np.array([[1.0]])
            for _ in range(copies):
                ltot = np.kron(ltot, almost_static)
            f1 = slab_marginal(ltot, n, w, q1)
            f2 = slab_marginal(ltot, n, w, q2)
            factor_tv = 0.5 * float(np.abs(f1 - f2).sum())
            factor_y = y_from_eigenvalues(np.linalg.eigvalsh(ltot), n, b)
            factor_bound = fidelity_bound(factor_y)
            if factor_tv > factor_bound + 5e-13:
                raise AssertionError(f"near-static TV {factor_tv} exceeds bound {factor_bound}")
            print(
                f"near-static eps={eps:g} copies={copies}: Y={factor_y:.9g}, "
                f"TV={factor_tv:.9g}, bound={factor_bound:.9g} PASS"
            )
            p1 = interleaved_product_marginal(pbase1, f1, base.shape[0], ltot.shape[0], w)
            p2 = interleaved_product_marginal(pbase2, f2, base.shape[0], ltot.shape[0], w)
            ktot = np.kron(base, ltot)
            yadd = ybase + copies * yfactor
            ydirect = y_from_eigenvalues(np.linalg.eigvalsh(ktot), n, b)
            tv = 0.5 * float(np.abs(p1 - p2).sum())
            bound = fidelity_bound(ydirect)
            additivity_error = abs(ydirect - yadd)
            if additivity_error > 2e-11:
                raise AssertionError(f"tensor Y additivity failed: {additivity_error}")
            if tv > bound + 5e-13:
                raise AssertionError(f"tensor TV {tv} exceeds bound {bound}")
            # Direct slab construction must equal the tensor product law.
            direct1 = slab_marginal(ktot, n, w, q1)
            direct2 = slab_marginal(ktot, n, w, q2)
            product_error = max(float(np.max(np.abs(direct1 - p1))), float(np.max(np.abs(direct2 - p2))))
            if product_error > 2e-12:
                raise AssertionError(f"tensor marginal factorization failed: {product_error}")
            print(
                f"tensor eps={eps:g} copies={copies}: Y={ydirect:.6g}, TV={tv:.6g}, "
                f"bound={bound:.6g}, |dY_add|={additivity_error:.3g}, "
                f"dTV_from_base={tv - 0.5*float(np.abs(pbase1-pbase2).sum()):.3g}, "
                f"max|dP_factor|={product_error:.3g} PASS"
            )


def main():
    models = [("Z3-U1-potential", check_transfer("Z3-U1-potential", z3_u1_with_potential()))]
    for m in (3, 4, 5):
        models.append((f"Gram-{m}", check_transfer(f"Gram-{m}", deterministic_positive_gram(m))))

    print("transfer matrices: entrywise positive, symmetric, positive definite")
    print(f"models={[(name, k.shape[0]) for name, k in models]}")
    checks = run_slab_regressions(models)
    if checks != 40:
        raise AssertionError(f"unexpected number of slab comparisons: {checks}")
    # A nearly degenerate and a widely separated spectrum both exercise
    # the scalar pair formula in Eq. (7), independent of path enumeration.
    for ratio in (1.0, 1.0 - 2.0**-30, 0.5, 1.0e-40):
        actual = y_from_eigenvalues([1.0, ratio], 1000, 2)
        expected = math.log1p((ratio * (1.0 - ratio**998) / (1.0 + ratio**1000)) ** 2)
        if not math.isclose(actual, expected, rel_tol=2.0e-9):
            raise AssertionError((ratio, actual, expected))
    print(f"slab inequality cases: {checks} PASS (even n=8; odd n=9)")
    run_brute_crosscheck(models[0][1])
    run_scale_check(models[0][1])
    run_tensor_checks(models[0][1])
    print("ALL REGRESSIONS PASS")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise
