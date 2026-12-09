#!/usr/bin/env python3
"""Offline finite-graph replay of the strain-dependent RK dimer algebra.

The box is the 2 x 2 x 2 periodic cubic cell complex.  For period two, the
positive and negative nearest-neighbor bonds have the same endpoint pair but
are distinct periodic bonds; this script keeps both as parallel edges.  Its
four-edge plaquettes therefore retain their distinct periodic bonds too.

Only perfect matchings, plaquette flips, and sparse row sums are enumerated.
The equal-amplitude state is checked on one nontrivial flip component for
independent positive plaquette weights and their strain derivatives.  A
separate, matched-at-zero but differently strained diagonal term gives a
finite graph witness that lifts that same state's zero.
"""

from __future__ import annotations

from collections import Counter, deque
from fractions import Fraction
from itertools import product
from math import exp


L = 2
AXES = (0, 1, 2)
COORDS = tuple(product(range(L), repeat=3))
SITES = {coord: i for i, coord in enumerate(COORDS)}


def shifted(coord: tuple[int, int, int], axis: int) -> tuple[int, int, int]:
    result = list(coord)
    result[axis] = (result[axis] + 1) % L
    return tuple(result)


# A bond is identified by its positive-direction base site and axis, not only
# by its endpoint pair.  This is what preserves the two distinct periodic bonds
# between a pair of sites when L=2.
EDGES: list[tuple[int, int, tuple[int, int, int], int]] = []
EDGE_ID: dict[tuple[tuple[int, int, int], int], int] = {}
INCIDENT: list[list[int]] = [[] for _ in COORDS]
for coord in COORDS:
    for axis in AXES:
        other = shifted(coord, axis)
        edge_id = len(EDGES)
        EDGE_ID[(coord, axis)] = edge_id
        u, v = SITES[coord], SITES[other]
        EDGES.append((u, v, coord, axis))
        INCIDENT[u].append(edge_id)
        INCIDENT[v].append(edge_id)


# Each square is keyed by its anchor and its two positive coordinate axes.
# The two alternating pairs are opposite edges around the four-site loop.
PLAQUETTES: list[tuple[tuple[int, int, int], int, int, tuple[int, ...], tuple[int, ...]]] = []
for anchor in COORDS:
    for axis_a in AXES:
        for axis_b in range(axis_a + 1, 3):
            a = shifted(anchor, axis_a)
            b = shifted(anchor, axis_b)
            ab = shifted(a, axis_b)
            boundary = (
                EDGE_ID[(anchor, axis_a)],
                EDGE_ID[(a, axis_b)],
                EDGE_ID[(b, axis_a)],
                EDGE_ID[(anchor, axis_b)],
            )
            vertices = {SITES[anchor], SITES[a], SITES[b], SITES[ab]}
            assert len(vertices) == 4
            assert len(set(boundary)) == 4
            pair_0 = (boundary[0], boundary[2])
            pair_1 = (boundary[1], boundary[3])
            PLAQUETTES.append((anchor, axis_a, axis_b, pair_0, pair_1))


def perfect_matchings() -> list[tuple[int, ...]]:
    """Enumerate exact covers; the smallest uncovered vertex fixes ordering."""
    all_sites = (1 << len(COORDS)) - 1
    found: list[tuple[int, ...]] = []

    def visit(uncovered: int, chosen: list[int]) -> None:
        if uncovered == 0:
            found.append(tuple(sorted(chosen)))
            return
        low_bit = uncovered & -uncovered
        site = low_bit.bit_length() - 1
        for edge_id in INCIDENT[site]:
            u, v, _, _ = EDGES[edge_id]
            other = v if u == site else u
            other_bit = 1 << other
            if uncovered & other_bit:
                visit(uncovered & ~low_bit & ~other_bit, chosen + [edge_id])

    visit(all_sites, [])
    return sorted(set(found))


STATES = perfect_matchings()
STATE_ID = {frozenset(matching): i for i, matching in enumerate(STATES)}


def flip_transitions() -> list[tuple[int, int, int]]:
    """Return each undirected (state, state, plaquette) flip once."""
    transitions: set[tuple[int, int, int]] = set()
    for state_id, matching_tuple in enumerate(STATES):
        matching = frozenset(matching_tuple)
        for plaquette_id, (_, _, _, pair_0, pair_1) in enumerate(PLAQUETTES):
            first, second = frozenset(pair_0), frozenset(pair_1)
            if first <= matching:
                neighbor = frozenset((matching - first) | second)
            elif second <= matching:
                neighbor = frozenset((matching - second) | first)
            else:
                continue
            other_id = STATE_ID[neighbor]
            if state_id != other_id:
                transitions.add((min(state_id, other_id), max(state_id, other_id), plaquette_id))
    return sorted(transitions)


TRANSITIONS = flip_transitions()
NEIGHBORS: list[set[int]] = [set() for _ in STATES]
for left, right, _ in TRANSITIONS:
    NEIGHBORS[left].add(right)
    NEIGHBORS[right].add(left)


def flip_components() -> list[list[int]]:
    remaining = set(range(len(STATES)))
    components: list[list[int]] = []
    while remaining:
        seed = min(remaining)
        queue = deque([seed])
        remaining.remove(seed)
        component = []
        while queue:
            state = queue.popleft()
            component.append(state)
            for neighbor in NEIGHBORS[state]:
                if neighbor in remaining:
                    remaining.remove(neighbor)
                    queue.append(neighbor)
        components.append(sorted(component))
    return components


def flux(matching_id: int, axis: int) -> Fraction:
    """Staggered dimer flux through the periodic wrap cut for one axis."""
    matching = frozenset(STATES[matching_id])
    value = Fraction(0)
    for edge_id, (_, _, base, edge_axis) in enumerate(EDGES):
        if edge_axis != axis or base[axis] != L - 1:
            continue
        parity = sum(base) % 2
        orientation = 1 if parity == 0 else -1
        occupation = 1 if edge_id in matching else 0
        value += orientation * (Fraction(occupation) - Fraction(1, 6))
    return value


def positive_weight(plaquette_id: int) -> float:
    return 0.65 + 0.017 * (plaquette_id + 1)


def strain_rate(plaquette_id: int) -> float:
    return -0.31 + 0.047 * (plaquette_id % 13)


def row_sums(
    component: list[int],
    diagonal: callable,
    hopping: callable,
    strain: float,
    diagonal_rate: callable | None = None,
    hopping_rate: callable | None = None,
) -> tuple[dict[int, float], dict[int, float] | None]:
    """Apply H and optionally dH/ds to the unnormalized all-ones vector."""
    component_set = set(component)
    rows = {state: 0.0 for state in component}
    derivative_rows = {state: 0.0 for state in component} if diagonal_rate else None
    for left, right, p in TRANSITIONS:
        if left not in component_set:
            continue
        assert right in component_set
        v = diagonal(p, strain)
        t = hopping(p, strain)
        # Each unordered flip edge contributes [[v,-t],[-t,v]].  Acting on
        # (1,1) therefore adds v-t at both endpoint rows.
        rows[left] += v - t
        rows[right] += v - t
        if derivative_rows is not None:
            dv = diagonal_rate(p, strain)  # type: ignore[misc]
            dt = hopping_rate(p, strain)  # type: ignore[misc]
            derivative_rows[left] += dv - dt
            derivative_rows[right] += dv - dt
    return rows, derivative_rows


def max_abs(values: dict[int, float]) -> float:
    return max((abs(value) for value in values.values()), default=0.0)


def main() -> None:
    components = flip_components()
    nontrivial = [component for component in components if len(component) > 1]
    assert nontrivial, "the periodic cubic box must contain a plaquette-flip component"
    component = max(nontrivial, key=lambda items: (len(items), -items[0]))
    component_fluxes = {
        tuple(flux(state, axis) for axis in AXES) for state in component
    }
    assert len(component_fluxes) == 1, "plaquette flips must preserve winding flux"
    flux_label = next(iter(component_fluxes))
    component_set = set(component)
    component_edges = [
        edge for edge in TRANSITIONS if edge[0] in component_set
    ]
    assert component_edges
    assert all(NEIGHBORS[state] for state in component)

    # Independent positive plaquette amplitudes, independently changing with
    # strain.  At every strain each RK edge is a positive weighted Laplacian.
    def rk_weight(p: int, s: float) -> float:
        return positive_weight(p) * exp(strain_rate(p) * s)

    def rk_slope(p: int, s: float) -> float:
        return strain_rate(p) * rk_weight(p, s)

    for s in (-0.37, 0.0, 0.61):
        assert all(rk_weight(p, s) > 0 for p in range(len(PLAQUETTES)))
        rows, derivative_rows = row_sums(
            component,
            rk_weight,
            rk_weight,
            s,
            diagonal_rate=rk_slope,
            hopping_rate=rk_slope,
        )
        assert max_abs(rows) < 1e-12
        assert derivative_rows is not None and max_abs(derivative_rows) < 1e-12

    # At s=0 the two terms agree.  Distinct positive diagonal and flip slopes
    # then separate under strain, leaving v_p(s)-t_p(s)>0 for s>0.
    def flip_weight(p: int, s: float) -> float:
        return positive_weight(p) * exp(strain_rate(p) * s)

    def diagonal_weight(p: int, s: float) -> float:
        detuning_rate = 0.08 + 0.011 * (p % 7)
        return positive_weight(p) * exp((strain_rate(p) + detuning_rate) * s)

    def flip_slope(p: int, s: float) -> float:
        return strain_rate(p) * flip_weight(p, s)

    def diagonal_slope(p: int, s: float) -> float:
        detuning_rate = 0.08 + 0.011 * (p % 7)
        return (strain_rate(p) + detuning_rate) * diagonal_weight(p, s)

    at_zero, derivative_at_zero = row_sums(
        component,
        diagonal_weight,
        flip_weight,
        0.0,
        diagonal_rate=diagonal_slope,
        hopping_rate=flip_slope,
    )
    assert max_abs(at_zero) < 1e-12
    assert derivative_at_zero is not None
    mismatch_strain = 0.4
    mismatched_rows, _ = row_sums(
        component, diagonal_weight, flip_weight, mismatch_strain
    )
    assert min(mismatched_rows.values()) > 0
    # For normalized Ω, each undirected flip edge contributes two endpoint
    # diagonal terms, so this is its exact first-order expectation derivative.
    expected_energy_slope = sum(
        2.0
        * positive_weight(p)
        * (0.08 + 0.011 * (p % 7))
        for _, _, p in component_edges
    ) / len(component)
    measured_energy_slope = sum(derivative_at_zero.values()) / len(component)
    assert abs(measured_energy_slope - expected_energy_slope) < 1e-12
    assert measured_energy_slope > 0

    degrees = Counter()
    for left, right, _ in component_edges:
        degrees[left] += 1
        degrees[right] += 1

    print(f"periodic box: {L}x{L}x{L}; vertices={len(COORDS)}; periodic bonds={len(EDGES)}; plaquettes={len(PLAQUETTES)}")
    print("multiedge convention: opposite period-2 bonds are distinct links; plaquettes use those links")
    print(f"perfect matchings={len(STATES)}; flip components={len(components)}; selected component={len(component)} states, {len(component_edges)} flip edges")
    print(f"selected winding flux (x,y,z)={flux_label}; state degree range={min(degrees.values())}..{max(degrees.values())}")
    print("independent positive RK plaquette weights: H(s)Ω=0 and dH/ds Ω=0 at s=-0.37, 0, 0.61: PASS")
    print(f"unequal strain witness: H(0)Ω=0; min row(H(0.4)Ω)*sqrt(M)={min(mismatched_rows.values()):.12g}")
    print(f"unequal strain witness: ΩᵀH'(0)Ω={measured_energy_slope:.12g} > 0")
    print("scope: finite dimer Hamiltonian on a prescribed material graph; no support stress, absolute scale, cosmological fit, or continuum stress inferred")


if __name__ == "__main__":
    main()
