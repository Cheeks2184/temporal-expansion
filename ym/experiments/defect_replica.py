#!/usr/bin/env python3
"""Exact finite regression for defect-replica cancellation identities.

This uses only rational arithmetic.  It checks finite nilpotent-polynomial
algebra and a signed four-site hard-core monomer/dimer example; it makes no
continuum or Yang--Mills claim.  Run with:

    python3 ym/experiments/defect_replica.py
"""

from fractions import Fraction
from itertools import combinations


Q = Fraction


def add(*polys):
    out = {}
    for poly in polys:
        for mask, value in poly.items():
            out[mask] = out.get(mask, Q(0)) + value
    return {mask: value for mask, value in out.items() if value}


def scale(poly, factor):
    return {mask: value * factor for mask, value in poly.items() if value * factor}


def multiply(left, right):
    """Multiply in a commutative ring whose individual variables square to 0."""
    out = {}
    for lm, lv in left.items():
        for rm, rv in right.items():
            if lm & rm:
                continue
            mask = lm | rm
            out[mask] = out.get(mask, Q(0)) + lv * rv
    return {mask: value for mask, value in out.items() if value}


def log_unit(poly, nvars):
    """Finite log series for a polynomial with constant term exactly one."""
    if poly.get(0, Q(0)) != 1:
        raise ValueError("log_unit requires constant coefficient one")
    delta = add(poly, {0: Q(-1)})
    total = {}
    power = delta
    for degree in range(1, nvars + 1):
        total = add(total, scale(power, Q(1 if degree % 2 else -1, degree)))
        power = multiply(power, delta)
    return total


def subsets(n):
    return range(1 << n)


def submasks(mask):
    sub = mask
    while True:
        yield sub
        if sub == 0:
            break
        sub = (sub - 1) & mask


def mark_log_coefficient(poly, mark_mask, nmarks):
    """Return [z^mark_mask] log(poly), where mark variables are square-zero."""
    weight = poly.get(0, Q(0))
    if weight <= 0:
        raise AssertionError(f"nonpositive partition weight: {weight}")
    normalized = {mask: value / weight for mask, value in poly.items()}
    return log_unit(normalized, nmarks).get(mark_mask, Q(0))


def sign_flip(poly, nmarks):
    """Substitute -z_i for each of the first nmarks variables."""
    return {
        mask: value * (-1 if mask.bit_count() % 2 else 1)
        for mask, value in poly.items()
    }


def replica_polynomial(marked, ndefects, nmarks, opposite):
    """Build sum_S x^S H_S(z) H_S(-z) or H_S(z) H'_S(-z)."""
    result = {}
    x_shift = nmarks
    for defect_mask in subsets(ndefects):
        left = marked[defect_mask][0]
        right = marked[defect_mask][1] if opposite else left
        term = multiply(left, sign_flip(right, nmarks))
        x_factor = defect_mask << x_shift
        for mark_mask, value in term.items():
            full_mask = x_factor | mark_mask
            result[full_mask] = result.get(full_mask, Q(0)) + value
    return {mask: value for mask, value in result.items() if value}


def replica_coefficients(marked, ndefects, nmarks, mark_mask, opposite):
    """Return c_A=[x^A z^mark_mask] log(P) for every defect subset A."""
    p = replica_polynomial(marked, ndefects, nmarks, opposite)
    logged = log_unit(p, ndefects + nmarks)
    return {
        defects: logged.get((defects << nmarks) | mark_mask, Q(0))
        for defects in subsets(ndefects)
    }


NVERTICES = 4
NDEFECTS = 4
PATH_EDGES = tuple((i, i + 1) for i in range(NVERTICES - 1))
MONOMER_WEIGHT = Q(1)
DIMER_WEIGHT = Q(-1, 20)  # Signed activities make this a genuinely signed model.
MONOMER_DIMER_INTERACTION = Q(2)


def raw_cover_partition(forced_monomers, cut_edges=frozenset()):
    """Enumerate hard-core path covers with forced monomers and local interaction.

    Every site is covered by one monomer or by a unique adjacent dimer.  A
    forced defect site must be a monomer.  Each dimer has negative activity;
    each path bond between a dimer tile and a monomer tile contributes a
    positive monomer--dimer interaction factor.
    """
    active_edges = [i for i in range(len(PATH_EDGES)) if i not in cut_edges]
    total = Q(0)
    terms = []
    for count in range(len(active_edges) + 1):
        for chosen in combinations(active_edges, count):
            covered = set()
            valid = True
            for edge_index in chosen:
                left, right = PATH_EDGES[edge_index]
                if left in covered or right in covered:
                    valid = False
                    break
                if left in forced_monomers or right in forced_monomers:
                    valid = False
                    break
                covered.update((left, right))
            if not valid:
                continue

            monomers = set(range(NVERTICES)) - covered
            # A boundary interaction is counted once per actual path bond.
            mixed_boundaries = sum(
                (left in monomers) != (right in monomers)
                for edge_index, (left, right) in enumerate(PATH_EDGES)
                if edge_index not in cut_edges
            )
            weight = (MONOMER_WEIGHT ** len(monomers))
            weight *= DIMER_WEIGHT ** len(chosen)
            weight *= MONOMER_DIMER_INTERACTION ** mixed_boundaries
            total += weight
            terms.append((tuple(chosen), weight))
    return total, terms


def build_marked_system(cut_edges=frozenset()):
    """Return normalized H_S(z1,z2) for all forced-monomer subsets S."""
    vacuum, vacuum_terms = raw_cover_partition(frozenset(), cut_edges)
    if vacuum <= 0:
        raise AssertionError(f"vacuum partition must be positive, got {vacuum}")
    system = {}
    weights = {}
    for forced in subsets(NDEFECTS):
        forced_sites = frozenset(i for i in range(NVERTICES) if forced & (1 << i))
        partition, terms = raw_cover_partition(forced_sites, cut_edges)
        if partition <= 0:
            raise AssertionError(f"W_{forced} must be positive, got {partition}")
        weights[forced] = partition / vacuum
        # Bits 0 and 1 are z1,z2.  Mark the two endpoint monomer indicators.
        marked = {}
        for chosen, term_weight in terms:
            covered = {v for edge_index in chosen for v in PATH_EDGES[edge_index]}
            endpoints_are_monomers = (0 not in covered, NVERTICES - 1 not in covered)
            base = term_weight / vacuum
            marked[0] = marked.get(0, Q(0)) + base
            if endpoints_are_monomers[0]:
                marked[1] = marked.get(1, Q(0)) + base
            if endpoints_are_monomers[1]:
                marked[2] = marked.get(2, Q(0)) + base
            if all(endpoints_are_monomers):
                marked[3] = marked.get(3, Q(0)) + base
        system[forced] = ({m: v for m, v in marked.items() if v}, weights[forced])

    assert system[0][1] == 1
    assert any(weight < 0 for _, weight in vacuum_terms), "signed dimer terms must be present"
    return system, weights


def run_replica_checks(marked, weights, label):
    """Check both replica identities, including empty and full A terms.

    For two marks the linear terms cancel in each H_S(z)H_S(-z), so P=U+z1*z2*V,
    with U_S=W_S^2 and V_S=2 W_S^2 [z1*z2]log(H_S).  Thus [z1*z2]log(P)=V/U;
    coefficient extraction from V=U*[z1*z2]log(P) gives the vacuum ratios.
    The one-mark cross replica has the same form, with the log-coefficient
    difference [z]log(H_S)-[z]log(H'_S) in place of the two-mark cumulant.
    """
    # For the two-mark identity, P sums H_S(z1,z2)H_S(-z1,-z2).
    double_system = {s: (marked[s][0],) for s in subsets(NDEFECTS)}
    coeffs = replica_coefficients(
        double_system, NDEFECTS, nmarks=2, mark_mask=0b11, opposite=False
    )
    for defects in subsets(NDEFECTS):
        lhs = 2 * mark_log_coefficient(marked[defects][0], 0b11, 2)
        rhs = sum(
            coeffs[a] * weights[defects ^ a] ** 2 / weights[defects] ** 2
            for a in submasks(defects)
        )
        assert lhs == rhs, (label, "two-mark", defects, lhs, rhs)

    # Two compatible one-mark systems share W_S but mark opposite endpoints.
    # The opposite sign in H'_S(-z) must extract log H_S - log H'_S.
    one_marked = {}
    for defects in subsets(NDEFECTS):
        two_mark = marked[defects][0]
        left = {0: two_mark.get(0, Q(0)), 1: two_mark.get(1, Q(0))}
        right = {0: two_mark.get(0, Q(0)), 1: two_mark.get(2, Q(0))}
        one_marked[defects] = (left, right)
        assert left[0] == right[0] == weights[defects]
    difference_coeffs = replica_coefficients(
        one_marked, NDEFECTS, nmarks=1, mark_mask=1, opposite=True
    )
    for defects in subsets(NDEFECTS):
        left_log = mark_log_coefficient(one_marked[defects][0], 1, 1)
        right_log = mark_log_coefficient(one_marked[defects][1], 1, 1)
        lhs = left_log - right_log
        rhs = sum(
            difference_coeffs[a] * weights[defects ^ a] ** 2 / weights[defects] ** 2
            for a in submasks(defects)
        )
        assert lhs == rhs, (label, "one-mark-difference", defects, lhs, rhs)
    return coeffs, difference_coeffs, one_marked


def check_vacuum_ratio_omission():
    """Keep a small nonzero control against dropping the scalar ratios."""
    w = Q(2)
    a0, a1 = Q(1, 3), Q(2, 5)
    # H_0=1+a0*z1*z2 and H_1=w*(1+a1*z1*z2): both are exact unit-compatible
    # marked systems, with a nontrivial forced-defect vacuum weight w.
    marked = {
        0: ({0: Q(1), 0b11: a0},),
        1: ({0: w, 0b11: w * a1},),
    }
    weights = {0: Q(1), 1: w}
    coeffs = replica_coefficients(
        marked, ndefects=1, nmarks=2, mark_mask=0b11, opposite=False
    )
    lhs = 2 * mark_log_coefficient(marked[1][0], 0b11, 2)
    # For S={1}, A=empty contributes c_empty; A=S contributes c_S / w^2.
    corrected = coeffs[0] + coeffs[1] / (w * w)
    shortcut = coeffs[0] + coeffs[1]
    assert lhs == corrected == Q(4, 5)
    assert shortcut == Q(6, 5) and shortcut != lhs
    return lhs, corrected, shortcut, coeffs


def check():
    connected, weights = build_marked_system()
    assert len(weights) == 1 << NDEFECTS
    assert min(weights.values()) > 0

    # A negative dimer activity survives in individual cover summands while
    # every forced-cover partition weight remains positive.
    negative_terms = [
        weight
        for _, weight in raw_cover_partition(frozenset())[1]
        if weight < 0
    ]
    assert negative_terms

    coeffs, difference_coeffs, one_marked = run_replica_checks(
        connected, weights, "connected path"
    )

    connected_cumulant = mark_log_coefficient(connected[0][0], 0b11, 2)
    assert connected_cumulant != 0
    assert any(
        mark_log_coefficient(one_marked[s][0], 1, 1)
        != mark_log_coefficient(one_marked[s][1], 1, 1)
        for s in subsets(NDEFECTS)
    ), "the two compatible systems must be genuinely different"

    # Cutting the middle path bond separates both endpoint probes into distinct
    # components, so the mixed log coefficient must vanish exactly.
    disconnected, disconnected_weights = build_marked_system(cut_edges=frozenset({1}))
    run_replica_checks(disconnected, disconnected_weights, "cut path")
    cut_cumulant = mark_log_coefficient(disconnected[0][0], 0b11, 2)
    assert cut_cumulant == 0

    ratio_lhs, ratio_corrected, ratio_shortcut, ratio_coeffs = check_vacuum_ratio_omission()
    print(
        "signed forced-cover path: 4 vertices, 3 bonds, negative dimer activity "
        f"{DIMER_WEIGHT}, monomer-dimer factor {MONOMER_DIMER_INTERACTION}"
    )
    print(
        f"positive normalized defect weights: {len(weights)}/{1 << NDEFECTS}; "
        f"negative vacuum cover terms: {len(negative_terms)}"
    )
    print(
        f"two-mark replica identity: {1 << NDEFECTS}/{1 << NDEFECTS} subsets pass "
        "(A=empty and A=S included)"
    )
    print(
        f"opposite-sign one-mark identity: {1 << NDEFECTS}/{1 << NDEFECTS} subsets pass"
    )
    print(f"connected endpoint [z1 z2] log H_empty = {connected_cumulant}")
    print(f"middle-bond cut endpoint [z1 z2] log H_empty = {cut_cumulant}")
    print(
        "vacuum-ratio control at S={1}: "
        f"lhs={ratio_lhs}, c_empty={ratio_coeffs[0]}, "
        f"c_S/w^2={ratio_corrected - ratio_coeffs[0]}, "
        f"unweighted sum={ratio_shortcut} (fails)"
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this exact regression")
    check()
