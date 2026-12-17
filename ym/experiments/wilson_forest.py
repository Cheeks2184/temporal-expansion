#!/usr/bin/env python3
"""Exact finite-cube regression for the Wilson link/plaquette ordering in §1.

This checks incidence and Haar-integration order combinatorially; it does not
check the analytic integral bounds or the later estimates in the proof.
"""

from collections import defaultdict
from itertools import product


DIM = 4
Coord = tuple[int, int, int, int]
Link = tuple[int, Coord]
Face = tuple[int, int, Coord]


def shifted(point: Coord, direction: int, amount: int = 1) -> Coord:
    """Return a lattice point shifted along one positive coordinate axis."""
    result = list(point)
    result[direction] += amount
    return tuple(result)


def interior(point: Coord, m: int) -> bool:
    return all(1 <= coordinate <= m - 1 for coordinate in point)


def edge_head(link: Link) -> Coord:
    direction, base = link
    return shifted(base, direction)


def cube_links(m: int) -> set[Link]:
    """Enumerate positively oriented links of the vertex cube [0,m]^4."""
    links: set[Link] = set()
    for direction in range(DIM):
        for base in product(range(m + 1), repeat=DIM):
            if base[direction] < m:
                links.add((direction, base))
    return links


def free_link_inventory(m: int) -> set[Link]:
    """Links with at least one strictly interior endpoint (fixed boundary otherwise)."""
    return {
        link
        for link in cube_links(m)
        if interior(link[1], m) or interior(edge_head(link), m)
    }


def forest_links(m: int) -> set[Link]:
    """First-direction paths from the lower wall to every interior vertex."""
    return {
        (0, (x0, x2, x3, x4))
        for x0 in range(m - 1)
        for x2, x3, x4 in product(range(1, m), repeat=3)
    }


def face_edges(face: Face) -> tuple[Link, Link, Link, Link]:
    """The four positive link bases around a coordinate plaquette."""
    first, second, base = face
    return (
        (first, base),
        (second, shifted(base, first)),
        (first, shifted(base, second)),
        (second, base),
    )


def selected_face(pivot: Link, m: int) -> Face:
    """Assign the proof's plaquette to each non-forest free link."""
    direction, base = pivot
    if direction == 0:
        # A residual first-direction link at x1=m-1 uses the 12 face below it
        # in coordinate two, so that the pivot is the upper first-direction edge.
        face_base = list(base)
        face_base[1] -= 1
        return (0, 1, tuple(face_base))

    # The j-link at x1=t is the upper j-edge of the 1j face based at t-1.
    face_base = list(base)
    face_base[0] -= 1
    return (0, direction, tuple(face_base))


def valid_face(face: Face, m: int) -> bool:
    first, second, base = face
    if not (0 <= first < second < DIM):
        return False
    if any(not 0 <= coordinate <= m for coordinate in base):
        return False
    return all(
        0 <= edge_base[direction] < m
        and all(0 <= coordinate <= m for coordinate in edge_base)
        for direction, edge_base in face_edges(face)
    )


def integration_order(m: int, forest: set[Link], free: set[Link]) -> list[Link]:
    """Residual links first (descending x2), then other links (descending x1)."""
    remaining = free - forest
    residual = {link for link in remaining if link[0] == 0}
    other = remaining - residual
    residual_order = sorted(
        residual,
        key=lambda link: (-link[1][1], link[1][2], link[1][3]),
    )
    other_order = sorted(
        other,
        key=lambda link: (-link[1][0], link[0], link[1]),
    )
    return residual_order + other_order


def check_order(order: list[Link], pivots: set[Link], faces: dict[Link, Face]) -> tuple[bool, str]:
    """Require each current link to occur in exactly one still-live selected face."""
    active = set(pivots)
    if len(order) != len(active) or set(order) != active:
        return False, "order is not a permutation of the non-forest free links"

    # Maintain the live incidence map incrementally, so the regression scales
    # with the number of links and plaquette edges rather than its square.
    live_by_link: defaultdict[Link, set[Link]] = defaultdict(set)
    for pivot in active:
        for link in face_edges(faces[pivot]):
            live_by_link[link].add(pivot)

    for step, link in enumerate(order, start=1):
        live_incidence = live_by_link[link]
        if live_incidence != {link}:
            return (
                False,
                f"step {step}: {link} occurs in {len(live_incidence)} live selected faces; "
                f"their pivots are {sorted(live_incidence)}",
            )
        if face_edges(faces[link]).count(link) != 1:
            return False, f"step {step}: pivot does not occur exactly once in its face"
        active.remove(link)
        for face_link in face_edges(faces[link]):
            live_by_link[face_link].remove(link)

    if active:
        return False, f"unintegrated pivots remain: {sorted(active)}"
    return True, "all pivots have one surviving face at integration"


def verify_side(m: int) -> tuple[int, int, int, str]:
    free = free_link_inventory(m)
    expected_free = 4 * m * (m - 1) ** 3
    assert len(free) == expected_free, (m, len(free), expected_free)

    # Independently check the inventory's equivalent transverse-coordinate rule.
    for direction, base in free:
        assert all(1 <= base[axis] <= m - 1 for axis in range(DIM) if axis != direction)
    for link in cube_links(m) - free:
        direction, base = link
        assert any(not 1 <= base[axis] <= m - 1 for axis in range(DIM) if axis != direction)

    forest = forest_links(m)
    assert forest <= free
    expected_forest = (m - 1) ** 4
    assert len(forest) == expected_forest, (m, len(forest), expected_forest)

    # Each interior vertex has exactly one incoming forest link; roots lie on
    # x1=0. Strict increase in x1 excludes cycles, and each path is attached there.
    incoming: defaultdict[Coord, int] = defaultdict(int)
    roots: set[Coord] = set()
    for link in forest:
        head = edge_head(link)
        incoming[head] += 1
        if link[1][0] == 0:
            roots.add(link[1])
    interior_vertices = set(product(range(1, m), repeat=DIM))
    assert set(incoming) == interior_vertices
    assert all(incoming[vertex] == 1 for vertex in interior_vertices)
    assert len(roots) == (m - 1) ** 3
    assert len(forest) == len(interior_vertices)

    remaining = free - forest
    h = 4 * m * (m - 1) ** 3 - (m - 1) ** 4
    assert len(remaining) == h
    assert all(
        direction == 0 and base[0] == m - 1
        for direction, base in remaining
        if direction == 0
    )
    assert all(
        base[0] in range(1, m)
        for direction, base in remaining
        if direction != 0
    )

    faces = {pivot: selected_face(pivot, m) for pivot in remaining}
    face_set = set(faces.values())
    assert len(faces) == h
    assert len(face_set) == h, "two pivots selected the same plaquette"
    all_links = cube_links(m)
    for pivot, face in faces.items():
        assert valid_face(face, m), (m, pivot, face)
        assert face_edges(face).count(pivot) == 1, (m, pivot, face)
        assert set(face_edges(face)) <= all_links

    # The residual family occupies the slab x1=m-1. All first-family faces use
    # x1<=m-2, so the two selected face families are disjoint.
    residual = {pivot for pivot in remaining if pivot[0] == 0}
    first_family = remaining - residual
    residual_faces = {faces[pivot] for pivot in residual}
    first_faces = {faces[pivot] for pivot in first_family}
    assert not residual_faces & first_faces
    assert all(faces[pivot][2][0] == m - 1 for pivot in residual)
    assert all(faces[pivot][2][0] <= m - 2 for pivot in first_family)

    order = integration_order(m, forest, free)
    passed, detail = check_order(order, remaining, faces)
    assert passed, (m, detail)

    # Negative control: integrate the other free links before the residual
    # first-direction links. The first 1-link then belongs to both its own face
    # and a still-live residual face, so the triangular step fails.
    bad_order = order[len(residual) :] + order[: len(residual)]
    bad_passed, bad_detail = check_order(bad_order, remaining, faces)
    assert not bad_passed, (m, "negative control unexpectedly passed")
    assert "occurs in 2 live selected faces" in bad_detail, (m, bad_detail)

    return len(free), len(forest), len(face_set), bad_detail


def main() -> None:
    print("m free_links forest_links remaining_links=selected_faces correct_order negative_control")
    for m in range(2, 9):
        free_count, forest_count, selected_count, bad_detail = verify_side(m)
        print(
            f"{m:1d} {free_count:11d} {forest_count:12d} "
            f"{free_count - forest_count:22d}={selected_count:<4d} PASS "
            f"REJECTED_AS_EXPECTED ({bad_detail})"
        )


if __name__ == "__main__":
    main()
