#!/usr/bin/env python3
"""Exact finite regressions for the area-exchange identities.

Uses only the Python standard library and rational arithmetic.  The main
example is a positive, nearest-neighbour Ising-type law on a 2-by-3 grid.  It
checks the finite swap/KL identity, strict order-2 Renyi data processing after
two different positive exterior tilts, and the empty/full cut controls.  A
separate inhomogeneous product example checks the weighted quadratic
optimization used in (9).

These are finite algebra regressions only; they do not establish the bounds or
limits in ``ym/proofs/phase-area.md``.  Reproduce with:

    python3 -B ym/experiments/area_exchange.py
"""

from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm


def prime_factors(value):
    """Factor a small positive integer into prime powers."""
    if value < 1:
        raise ValueError("factorization requires a positive integer")
    factors = {}
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            value //= divisor
        divisor += 1 if divisor == 2 else 2
    if value > 1:
        factors[value] = factors.get(value, 0) + 1
    return factors


def add_logs(*expressions):
    """Add exact rational linear combinations of logarithms."""
    result = {}
    for expression in expressions:
        for prime, exponent in expression.items():
            result[prime] = result.get(prime, Q(0)) + exponent
    return {prime: exponent for prime, exponent in result.items() if exponent}


def scale_log(expression, factor):
    return {
        prime: exponent * factor
        for prime, exponent in expression.items()
        if exponent * factor
    }


def log_fraction(value, coefficient=Q(1)):
    """Represent coefficient*log(value) by exact prime exponents."""
    value = Q(value)
    if value <= 0:
        raise ValueError("logarithm argument must be positive")
    result = {}
    for prime, power in prime_factors(value.numerator).items():
        result[prime] = result.get(prime, Q(0)) + coefficient * power
    for prime, power in prime_factors(value.denominator).items():
        result[prime] = result.get(prime, Q(0)) - coefficient * power
    return {prime: exponent for prime, exponent in result.items() if exponent}


def product_witness(expression):
    """Return n,d,r with expression equal to log(n/d)/r exactly."""
    common_denominator = 1
    for exponent in expression.values():
        common_denominator = lcm(common_denominator, exponent.denominator)
    numerator = 1
    denominator = 1
    for prime, exponent in expression.items():
        integer_power = exponent.numerator * (common_denominator // exponent.denominator)
        if integer_power > 0:
            numerator *= prime**integer_power
        elif integer_power < 0:
            denominator *= prime ** (-integer_power)
    common = gcd(numerator, denominator)
    return numerator // common, denominator // common, common_denominator


def log_positive(expression):
    numerator, denominator, _ = product_witness(expression)
    return numerator > denominator


def log_text(expression):
    if not expression:
        return "0"
    return "ln(" + " * ".join(
        f"{prime}^{exponent}" for prime, exponent in sorted(expression.items())
    ) + ")"


# Sites are row-major on a 2-by-3 rectangular grid.  Every edge interaction
# favors agreement by an exact factor of two, so all states retain positive
# weight and the finite law has genuine nearest-neighbour dependence.
SITES = tuple((row, col) for row in range(2) for col in range(3))
SITE_INDEX = {site: index for index, site in enumerate(SITES)}
EDGES = tuple(
    (SITE_INDEX[(row, col)], SITE_INDEX[(row + 1, col)])
    for row in range(1)
    for col in range(3)
) + tuple(
    (SITE_INDEX[(row, col)], SITE_INDEX[(row, col + 1)])
    for row in range(2)
    for col in range(2)
)
CONFIGS = tuple(product((0, 1), repeat=len(SITES)))


def spin_weight(config):
    weight = Q(1)
    for left, right in EDGES:
        if config[left] == config[right]:
            weight *= 2
    return weight


def product_bernoulli(probabilities):
    """Build the exact product law with the supplied sitewise means."""
    law = {}
    for config in CONFIGS:
        probability = Q(1)
        for spin, mean in zip(config, probabilities):
            probability *= mean if spin else 1 - mean
        law[config] = probability
    return law


RAW_WEIGHTS = {config: spin_weight(config) for config in CONFIGS}
PARTITION = sum(RAW_WEIGHTS.values(), Q(0))
MU = {config: weight / PARTITION for config, weight in RAW_WEIGHTS.items()}


def split_config(config, interior):
    return (
        tuple(config[index] for index in interior),
        tuple(config[index] for index in range(len(SITES)) if index not in interior),
    )


def exchange(left, right, interior):
    """Exchange only the listed sites; this is an involution."""
    left_out = list(left)
    right_out = list(right)
    for index in interior:
        left_out[index], right_out[index] = right_out[index], left_out[index]
    return tuple(left_out), tuple(right_out)


def marginal(joint, projection):
    result = {}
    for state, probability in joint.items():
        reduced = projection(state)
        result[reduced] = result.get(reduced, Q(0)) + probability
    return result


def relative_entropy_log(left, right):
    """Return the exact prime-log vector for KL(left||right)."""
    if set(left) != set(right) or any(value <= 0 for value in right.values()):
        raise AssertionError("KL inputs need the same positive finite support")
    result = {}
    for state, probability in left.items():
        result = add_logs(
            result,
            log_fraction(probability / right[state], probability),
        )
    return result


def swap_identity(interior, label):
    """Check E[D]=2(J_KL(mu,mu_A mu_B)) by exact logarithm algebra."""
    crossed_expectation = {}
    for first, p_first in MU.items():
        for second, p_second in MU.items():
            exchanged_first, exchanged_second = exchange(first, second, interior)
            ratio = (
                p_first * p_second
                / (MU[exchanged_first] * MU[exchanged_second])
            )
            crossed_expectation = add_logs(
                crossed_expectation,
                log_fraction(ratio, p_first * p_second),
            )

    mu_a = marginal(MU, lambda config: split_config(config, interior)[0])
    mu_b = marginal(MU, lambda config: split_config(config, interior)[1])
    product_law = {
        config: mu_a[split_config(config, interior)[0]]
        * mu_b[split_config(config, interior)[1]]
        for config in CONFIGS
    }
    forward = relative_entropy_log(MU, product_law)
    reverse = relative_entropy_log(product_law, MU)
    rhs = scale_log(add_logs(forward, reverse), Q(2))
    assert crossed_expectation == rhs, (label, crossed_expectation, rhs)

    # For the disconnected control, edge couplings cross the cut, so the
    # symmetrized information is strictly positive.  Empty/full cuts below
    # are the intended degenerate exact-zero cases.
    if interior and len(interior) < len(SITES):
        assert log_positive(forward) and log_positive(reverse)
    return crossed_expectation, forward, reverse


def normalized_exterior_tilt(interior, tilt):
    """Reweight mu by a positive function of the exterior only."""
    raw = {
        config: MU[config] * tilt(split_config(config, interior)[1])
        for config in CONFIGS
    }
    normalization = sum(raw.values(), Q(0))
    return {config: probability / normalization for config, probability in raw.items()}


def renyi2_moment(left, right):
    """Return exp(D_2(left||right)) exactly, without evaluating a logarithm."""
    assert set(left) == set(right)
    assert all(probability > 0 for probability in right.values())
    return sum((probability * probability / right[state]
                for state, probability in left.items()), Q(0))


def swap_distribution(law_1, law_2, interior):
    """Push law_1 tensor law_2 forward by the interior exchange."""
    original = {
        (first, second): p_first * p_second
        for first, p_first in law_1.items()
        for second, p_second in law_2.items()
    }
    swapped = {}
    for (first, second), probability in original.items():
        target = exchange(first, second, interior)
        swapped[target] = swapped.get(target, Q(0)) + probability
    return original, swapped


def weighted_swap_regression(interior):
    """Check strict Renyi contraction with two distinct exterior tilts."""
    exterior = tuple(index for index in range(len(SITES)) if index not in interior)

    def first_tilt(values):
        return Q(1 + sum(values))

    def second_tilt(values):
        return Q(2 + sum((index + 1) * value for index, value in enumerate(values)))

    law_1 = normalized_exterior_tilt(interior, first_tilt)
    law_2 = normalized_exterior_tilt(interior, second_tilt)
    assert all(first_tilt(b) > 0 and second_tilt(b) > 0
               for b in product((0, 1), repeat=len(exterior)))
    assert law_1 != law_2, "the exterior tilts must induce distinct laws"

    original, swapped = swap_distribution(law_1, law_2, interior)

    # Exterior factors cancel pointwise from the swap likelihood because the
    # exchange leaves each copy's exterior in place.
    for first, second in product(CONFIGS, repeat=2):
        swapped_first, swapped_second = exchange(first, second, interior)
        p_ratio = original[(first, second)] / swapped[(first, second)]
        unweighted_ratio = (
            MU[first] * MU[second] / (MU[swapped_first] * MU[swapped_second])
        )
        assert p_ratio == unweighted_ratio

    projections = {
        "first interior": lambda pair: split_config(pair[0], interior)[0],
        "first swapped marginal": lambda pair: pair[0],
        "second swapped marginal": lambda pair: pair[1],
    }
    full_forward = renyi2_moment(original, swapped)
    full_reverse = renyi2_moment(swapped, original)
    marginal_moments = {}
    for name, projection in projections.items():
        p_marginal = marginal(original, projection)
        q_marginal = marginal(swapped, projection)
        forward = renyi2_moment(p_marginal, q_marginal)
        reverse = renyi2_moment(q_marginal, p_marginal)
        assert Q(1) <= forward < full_forward, (name, forward, full_forward)
        assert Q(1) <= reverse < full_reverse, (name, reverse, full_reverse)
        marginal_moments[name] = (forward, reverse)

    return full_forward, full_reverse, marginal_moments


def degenerate_cuts():
    """The empty and full interior leave D_A identically zero."""
    results = {}
    for label, interior in (("empty", ()), ("full", tuple(range(len(SITES))))):
        expectation, forward, reverse = swap_identity(interior, label)
        assert not expectation and not forward and not reverse
        for first, second in product(CONFIGS, repeat=2):
            swapped_first, swapped_second = exchange(first, second, interior)
            assert MU[first] * MU[second] == MU[swapped_first] * MU[swapped_second]
        results[label] = "D_A=0; both KL terms=0"
    return results


def weighted_sum_optimization():
    """Exact weighted-vector optimization for an inhomogeneous example.

    Two inhomogeneous product Bernoulli laws supply position-dependent local
    means.  For the reference law, Hoeffding's lemma gives a Gaussian bound;
    use the looser coefficient K=1 in log E exp(f-Ef) <= K||w||^2/2.
    The exact order-2 moment gives KL <= log(M2) <= M2-1, a rational upper
    bound H.  The optimization over t and w has maximum ||delta||^2/(2K),
    attained at w=delta and t=1/K.
    """
    reference = (Q(1, 4), Q(1, 3), Q(2, 5), Q(1, 2), Q(3, 5), Q(3, 4))
    comparison = (Q(3, 10), Q(2, 5), Q(1, 3), Q(2, 3), Q(1, 2), Q(7, 10))
    assert len(reference) == len(comparison) == len(SITES)

    reference_law = product_bernoulli(reference)
    comparison_law = product_bernoulli(comparison)
    assert sum(reference_law.values()) == sum(comparison_law.values()) == 1

    m2 = renyi2_moment(comparison_law, reference_law)
    entropy_upper_bound = m2 - 1
    delta = tuple(q - p for p, q in zip(reference, comparison))
    delta_norm2 = sum((entry * entry for entry in delta), Q(0))
    assert len(set(delta)) > 1, "the example must be spatially inhomogeneous"
    assert entropy_upper_bound >= 0

    gaussian_coefficient = Q(1)

    def optimized_for(weights):
        norm2 = sum((weight * weight for weight in weights), Q(0))
        dot = sum((d * weight for d, weight in zip(delta, weights)), Q(0))
        if norm2 == 0:
            return Q(0), Q(0)
        maximizing_scale = dot / (gaussian_coefficient * norm2)
        maximum = dot * dot / (2 * gaussian_coefficient * norm2)
        return maximum, maximizing_scale

    weights = delta
    maximum, maximizing_scale = optimized_for(weights)
    assert maximizing_scale == Q(1, 1) / gaussian_coefficient
    assert maximum == delta_norm2 / (2 * gaussian_coefficient)
    assert maximum <= entropy_upper_bound

    # Coordinate and constant weights are deliberately nonoptimal controls.
    controls = (
        tuple(Q(1) if index == 0 else Q(0) for index in range(len(SITES))),
        tuple(Q(1) for _ in SITES),
    )
    for control in controls:
        control_maximum, _ = optimized_for(control)
        assert control_maximum <= maximum

    return delta, delta_norm2, m2, entropy_upper_bound, maximum


def main():
    assert len(CONFIGS) == 64
    assert PARTITION > 0 and sum(MU.values()) == 1
    interior = (SITE_INDEX[(0, 0)], SITE_INDEX[(1, 2)])
    assert len(interior) == 2 and not any(
        (left in interior and right in interior) for left, right in EDGES
    ), "the main interior must have two disconnected sites"

    identity, forward, reverse = swap_identity(interior, "disconnected A")
    full_forward, full_reverse, contractions = weighted_swap_regression(interior)
    degenerates = degenerate_cuts()
    delta, delta_norm2, m2, entropy_bound, optimized = weighted_sum_optimization()

    print("finite area-exchange regression (exact rationals; regression only):")
    print(
        f"  dependent 2x3 spin law: {len(CONFIGS)} states, {len(EDGES)} edges, "
        f"partition={PARTITION}; disconnected A={interior}"
    )
    print(
        "  swap identity (6): E[D_A] = 2(KL(mu||mu_A mu_B)+KL(mu_A mu_B||mu))"
    )
    print(f"    E[D_A]={log_text(identity)}")
    print(f"    forward KL={log_text(forward)}; reverse KL={log_text(reverse)}")
    print("  exterior tilts: w1(b)=1+sum(b_i), w2(b)=2+sum((i+1)b_i), both positive and distinct")
    print(f"    exp(D2(P||S_*P))={full_forward}; exp(D2(S_*P||P))={full_reverse}")
    for name, (forward_moment, reverse_moment) in contractions.items():
        print(
            f"    {name}: forward={forward_moment} < {full_forward}; "
            f"reverse={reverse_moment} < {full_reverse}"
        )
    for label, result in degenerates.items():
        print(f"  degenerate {label} A: {result}")
    print(f"  inhomogeneous weighted-sum delta={delta}")
    print(
        f"    sum(delta^2)={delta_norm2}; M2={m2}; rational H<=M2-1={entropy_bound}; "
        f"optimized quadratic={optimized} <= H"
    )
    print("  all exact-rational assertions passed")


if __name__ == "__main__":
    main()
