#!/usr/bin/env python3
"""Exact finite check of the preliminary-sample sweep coupling identities.

This is a four-bit Gibbs toy, not a Wilson calculation.  Bits 1 and 3 are
disjoint updated tiles; bits 0 and 2 are their exterior.  Nearest-neighbour
factors make the field connected, and a positive pair factor directly joins
updated tiles 1 and 3.  For the *pair of fields*, that long factor is split
into a constant off term and a positive, copy-symmetric active remainder.
Every probability below is a Fraction and every check is finite enumeration.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product


BITS = tuple(product((0, 1), repeat=4))
EXTERIOR_SITES = (0, 2)
SHORT_EDGES = ((0, 1), (1, 2), (2, 3))
LONG_EDGE = (1, 3)

# W is a strictly positive ferromagnetic pair weight.  The long factor has
# W = OFF_ROOT + R with both terms positive; use W(x)W(y) as its paired weight.
OFF_ROOT = Q(1, 2)
OFF_PAIR = OFF_ROOT * OFF_ROOT


def edge_weight(a, b):
    return Q(2 if a == b else 1)


def short_weight(state):
    out = Q(1)
    for left, right in SHORT_EDGES:
        out *= edge_weight(state[left], state[right])
    return out


def long_weight(state):
    return edge_weight(state[LONG_EDGE[0]], state[LONG_EDGE[1]])


def field_weight(state):
    return short_weight(state) * long_weight(state)


RAW_MU = {state: field_weight(state) for state in BITS}
PARTITION = sum(RAW_MU.values(), Q(0))
MU = {state: weight / PARTITION for state, weight in RAW_MU.items()}


def exterior(state):
    return tuple(state[site] for site in EXTERIOR_SITES)


EXTERIORS = tuple(product((0, 1), repeat=len(EXTERIOR_SITES)))


def states_at(exterior_value):
    return tuple(state for state in BITS if exterior(state) == exterior_value)


def conditional(exterior_value):
    states = states_at(exterior_value)
    norm = sum((RAW_MU[state] for state in states), Q(0))
    return {state: RAW_MU[state] / norm for state in states}


CONDITIONALS = {e: conditional(e) for e in EXTERIORS}


def activation_probabilities(x, y):
    """Posterior off/on probabilities from W(x)W(y) = c^2 + remainder."""
    paired_long = long_weight(x) * long_weight(y)
    active_remainder = paired_long - OFF_PAIR
    assert OFF_PAIR > 0 and active_remainder > 0
    return {False: OFF_PAIR / paired_long, True: active_remainder / paired_long}


def joint_record_probability(e_x, e_y, x, y, active):
    """Pair of ordinary conditional samples plus its symmetric record coin."""
    return (
        CONDITIONALS[e_x][x]
        * CONDITIONALS[e_y][y]
        * activation_probabilities(x, y)[active]
    )


def components(active):
    # The long factor is a constant when off, so it does not join the tiles.
    return ((1, 3),) if active else ((1,), (3,))


EXTERIOR_SLOT = {site: slot for slot, site in enumerate(EXTERIOR_SITES)}
EXTERIOR_READS = {
    1: (0, 2),  # short factors (0,1) and (1,2)
    3: (2,),    # short factor (2,3)
}


def component_is_touched(component, e_x, e_y):
    return any(
        e_x[EXTERIOR_SLOT[site]] != e_y[EXTERIOR_SLOT[site]]
        for tile in component
        for site in EXTERIOR_READS[tile]
    )


def recouple(x, y, active, e_x, e_y):
    """Copy X's preliminary value onto Y on each untouched component."""
    out_x = list(x)
    out_y = list(y)
    for component in components(active):
        if not component_is_touched(component, e_x, e_y):
            for site in component:
                out_y[site] = out_x[site]
    result = tuple(out_x), tuple(out_y)
    assert exterior(result[0]) == e_x and exterior(result[1]) == e_y
    return result


def accumulated_marginals(e_x, e_y):
    out_x = defaultdict(Q)
    out_y = defaultdict(Q)
    total = Q(0)
    for x in CONDITIONALS[e_x]:
        for y in CONDITIONALS[e_y]:
            for active, coin_probability in activation_probabilities(x, y).items():
                probability = (
                    CONDITIONALS[e_x][x]
                    * CONDITIONALS[e_y][y]
                    * coin_probability
                )
                x_out, y_out = recouple(x, y, active, e_x, e_y)
                out_x[x_out] += probability
                out_y[y_out] += probability
                total += probability
    assert total == 1
    return dict(out_x), dict(out_y)


def check_all_transition_marginals():
    # Check complete field configurations, for every pair of incoming exteriors.
    for e_x in EXTERIORS:
        for e_y in EXTERIORS:
            got_x, got_y = accumulated_marginals(e_x, e_y)
            assert got_x == CONDITIONALS[e_x], (e_x, e_y, got_x)
            assert got_y == CONDITIONALS[e_y], (e_x, e_y, got_y)


def swap_component(x, y, active, pivot=1):
    """Swap both fields on the updated component containing pivot."""
    component = next(c for c in components(active) if pivot in c)
    out_x, out_y = list(x), list(y)
    for site in component:
        out_x[site], out_y[site] = y[site], x[site]
    return tuple(out_x), tuple(out_y)


def check_same_exterior_record_symmetry():
    # The insertion uses one exterior drawn from mu and independent interiors.
    # Conditional on each invariant activation record, swapping one component
    # preserves its finite joint density pointwise.
    for e in EXTERIORS:
        for x in CONDITIONALS[e]:
            for y in CONDITIONALS[e]:
                for active in (False, True):
                    before = joint_record_probability(e, e, x, y, active)
                    x_swapped, y_swapped = swap_component(x, y, active)
                    after = joint_record_probability(
                        e, e, x_swapped, y_swapped, active
                    )
                    assert before == after, (e, x, y, active, before, after)


def insertion_exterior_probability(e):
    return sum((MU[x] for x in MU if exterior(x) == e), Q(0))


def f(state):
    return Q(state[3])


def g(state):
    return Q(state[1])


def conditional_f_mean(e):
    return sum((p * f(state) for state, p in CONDITIONALS[e].items()), Q(0))


def check_equation_9():
    # LHS: <(1-K)f,g> for K conditioning on the two exterior bits.
    lhs = sum(
        (
            MU[state]
            * (f(state) - conditional_f_mean(exterior(state)))
            * g(state)
            for state in BITS
        ),
        Q(0),
    )

    # RHS: use the same-exterior initial insertion, then swap the component
    # meeting g's support (tile 1) in the record-conditioned pair.
    rhs = Q(0)
    for e in EXTERIORS:
        p_e = insertion_exterior_probability(e)
        for x, p_x in CONDITIONALS[e].items():
            for y, p_y in CONDITIONALS[e].items():
                for active, coin_probability in activation_probabilities(x, y).items():
                    x_swapped, _ = swap_component(x, y, active, pivot=1)
                    pair_probability = p_e * p_x * p_y * coin_probability
                    rhs += (
                        pair_probability
                        * Q(1, 2)
                        * (f(x) - f(x_swapped))
                        * (g(x) - g(y))
                    )

    assert lhs == rhs, (lhs, rhs)
    assert lhs != 0, "the chosen insertion should exercise a nonzero covariance"
    return lhs


def check_preliminary_vs_recoupled_statistic():
    # Different exteriors at site 0 touch tile 1.  Site 2 agrees, so with the
    # long factor off, tile 3 is untouched and is copied together at recoupling.
    e_x, e_y = (0, 0), (1, 0)
    provisional_joint_stat = Q(0)
    final_joint_stat = Q(0)
    for x, p_x in CONDITIONALS[e_x].items():
        for y, p_y in CONDITIONALS[e_y].items():
            for active, coin_probability in activation_probabilities(x, y).items():
                probability = p_x * p_y * coin_probability
                x_out, y_out = recouple(x, y, active, e_x, e_y)
                provisional = (not active) and (x[3] != y[3])
                final = (not active) and (x_out[3] != y_out[3])
                provisional_joint_stat += probability * int(provisional)
                final_joint_stat += probability * int(final)

    assert provisional_joint_stat > 0
    assert final_joint_stat == 0
    return provisional_joint_stat, final_joint_stat


def main():
    check_all_transition_marginals()
    check_same_exterior_record_symmetry()
    eq9_value = check_equation_9()
    provisional, final = check_preliminary_vs_recoupled_statistic()

    print("PASS: recoupled full-field marginals match all 16 exterior pairs")
    print("PASS: same-exterior component swap preserves each record density")
    print(f"PASS: finite identity (9), both sides = {eq9_value}")
    print(
        "PASS: 1[long off and provisional X3!=Y3] changes after recoupling: "
        f"{provisional} -> {final}"
    )


if __name__ == "__main__":
    main()
