#!/usr/bin/env python3
"""Finite combinatorial regression for the Wilson filling skeleton.

This checks the dyadic padding and translated-boundary multiplicity in
``ym/proofs/wilson-filling.md``.  It is a finite integer-lattice check, not a
proof of the geometric filling lemma or of any continuum statement.
"""

from fractions import Fraction


def ceil_div(a: int, b: int) -> int:
    return (a + b - 1) // b


def dyadic_ceiling(length: int) -> int:
    result = 1
    while result < length:
        result *= 2
    return result


def padded_coordinate(index: int, length: int, padded: int) -> int:
    """The proof's floor(i L/m) map from padded to original coordinates."""
    return index * length // padded


def boundary_grid(length: int, padded: int, pitch: int) -> tuple[int, ...]:
    """Original coordinates of the pitch-padded nodes, retaining repeats."""
    return tuple(
        padded_coordinate(index, length, padded)
        for index in range(0, padded + 1, pitch)
    )


def axis_counts(radius: int, width: int, pitch: int, coordinate: int):
    """Mean total/interior node matches and endpoint-hit rate on one axis."""
    length = 2 * radius + width
    padded = dyadic_ceiling(length)
    nodes = boundary_grid(length, padded, pitch)
    lower_bounds = range(-radius - width, -radius + 1)
    total_matches = interior_matches = endpoint_hits = 0
    last = len(nodes) - 1

    for lower in lower_bounds:
        matches = [i for i, offset in enumerate(nodes) if lower + offset == coordinate]
        total_matches += len(matches)
        interior_matches += sum(i not in (0, last) for i in matches)
        endpoint_hits += int(coordinate in (lower, lower + length))

    denominator = width + 1
    return (
        Fraction(total_matches, denominator),
        Fraction(interior_matches, denominator),
        Fraction(endpoint_hits, denominator),
    )


def exact_expected_boundary_multiplicity(
    radius: int, width: int, pitch: int, normal_coordinates: tuple[int, int]
) -> Fraction:
    """Expected number of padded coarse squares containing a fixed face.

    The face's two tangent unit intervals are placed inside [-R,R], so they
    are covered once for every translate.  In the two normal coordinates,
    enumerate all matched coarse nodes and retain pairs for which at least
    one padded node is an endpoint.  Translation choices are independent.
    """
    first = axis_counts(radius, width, pitch, normal_coordinates[0])
    second = axis_counts(radius, width, pitch, normal_coordinates[1])
    total_a, interior_a, _ = first
    total_b, interior_b, _ = second
    return total_a * total_b - interior_a * interior_b


def brute_expected_boundary_multiplicity(
    radius: int, width: int, pitch: int, normal_coordinates: tuple[int, int]
) -> Fraction:
    """Independent two-axis enumeration, including boundary seams once."""
    length = 2 * radius + width
    padded = dyadic_ceiling(length)
    nodes = boundary_grid(length, padded, pitch)
    last = len(nodes) - 1
    lowers = range(-radius - width, -radius + 1)
    count = 0
    for lower_a in lowers:
        matches_a = [
            i for i, offset in enumerate(nodes)
            if lower_a + offset == normal_coordinates[0]
        ]
        for lower_b in lowers:
            matches_b = [
                i for i, offset in enumerate(nodes)
                if lower_b + offset == normal_coordinates[1]
            ]
            # A coarse square belongs to the box boundary iff at least one
            # of its two normal padded coordinates is an endpoint.  The OR
            # counts corner/seam squares once rather than once per facet.
            count += sum(
                i in (0, last) or j in (0, last)
                for i in matches_a
                for j in matches_b
            )
    return Fraction(count, (width + 1) ** 2)


def check_padding(radius: int, width: int, pitch: int) -> None:
    length = 2 * radius + width
    padded = dyadic_ceiling(length)
    assert padded % pitch == 0
    nodes = boundary_grid(length, padded, pitch)
    assert nodes[0] == 0 and nodes[-1] == length
    assert all(0 <= b - a <= pitch for a, b in zip(nodes, nodes[1:]))

    # The right inverse in the proof recovers every original boundary node.
    sampled_back = [ceil_div(i * padded, length) for i in range(length + 1)]
    assert all(
        padded_coordinate(sampled_back[i], length, padded) == i
        for i in range(length + 1)
    )
    assert all(
        1 <= b - a <= 2 for a, b in zip(sampled_back, sampled_back[1:])
    )

    # Nondegenerate coarse intervals partition all original unit intervals,
    # including the repeated-node case at pitch one on non-dyadic sides.
    coverage = [0] * length
    for a, b in zip(nodes, nodes[1:]):
        for unit in range(a, b):
            coverage[unit] += 1
    assert coverage == [1] * length


def run_regression() -> None:
    cases = coordinates_checked = direct_checks = 0
    non_dyadic_lengths = set()
    worst_ratio = Fraction(0)
    worst_case = None

    # Small and moderate side lengths cover exact dyadic and padded cases,
    # widths from one through R, all dyadic pitches, shell locations, and
    # seam intersections.  The tangential unit face is fixed at the origin,
    # safely inside every translated box.
    for radius in range(2, 11):
        for width in range(1, radius + 1):
            length = 2 * radius + width
            padded = dyadic_ceiling(length)
            if padded != length:
                non_dyadic_lengths.add(length)
            pitch = 1
            while pitch <= padded:
                check_padding(radius, width, pitch)
                cases += 1

                outer = radius + width
                normal_values = range(-outer, outer + 1)
                for c0 in normal_values:
                    for c1 in normal_values:
                        if max(abs(c0), abs(c1)) < radius:
                            continue
                        coordinates_checked += 1
                        exact = exact_expected_boundary_multiplicity(
                            radius, width, pitch, (c0, c1)
                        )

                        # This is the finite counterpart of choosing either
                        # normal coordinate as the endpoint and testing the
                        # other against the shifted coarse-node list.
                        a = axis_counts(radius, width, pitch, c0)
                        b = axis_counts(radius, width, pitch, c1)
                        endpoint_list_bound = a[2] * b[0] + b[2] * a[0]
                        assert exact <= endpoint_list_bound

                        scale = Fraction(1, width + 1) * (
                            Fraction(1, pitch) + Fraction(1, width)
                        )
                        ratio = exact / scale
                        if ratio > worst_ratio:
                            worst_ratio = ratio
                            worst_case = (radius, width, pitch, c0, c1)

                        # Check direct seam-aware enumeration on representative
                        # combinations, including all smallest lengths and
                        # selected non-dyadic and larger cases.
                        selector = (radius * 31 + width * 17 + pitch * 7 + c0 + 3 * c1)
                        if radius <= 4 or selector % 97 == 0:
                            direct = brute_expected_boundary_multiplicity(
                                radius, width, pitch, (c0, c1)
                            )
                            assert direct == exact, (
                                radius, width, pitch, c0, c1, direct, exact
                            )
                            direct_checks += 1

                        # The source claim is an absolute-constant bound.
                        # This deliberately generous finite threshold catches
                        # wrong dimension powers or unbounded seam counts.
                        assert ratio <= 64, (
                            radius, width, pitch, c0, c1, ratio
                        )
                pitch *= 2

    print(
        "PASS: padded-side regression; "
        f"{cases} (R,w,pitch) cases, {coordinates_checked} shell normal pairs, "
        f"{direct_checks} direct seam enumerations; "
        f"{len(non_dyadic_lengths)} distinct non-dyadic side lengths; "
        f"max normalized multiplicity={float(worst_ratio):.4f} "
        f"at {worst_case}; finite bound checked against 64."
    )
    print(
        "Scope: exact lattice combinatorics for 2<=R<=10 and 1<=w<=R; "
        "does not verify connection fillings, Lipschitz pullback paths, "
        "continuum limits, or the theorem's analytic action estimates."
    )


if __name__ == "__main__":
    run_regression()
