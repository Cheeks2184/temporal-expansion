#!/usr/bin/env python3
"""Exact finite regressions for the conditional-swap calculation.

This script uses only the Python standard library.  It checks the finite
conditional identity used in ``ym/proofs/coarse-shield.md`` using rational
probabilities and exact formal sums of logarithms.  It also contrasts exact
shielding before a spin is hidden with the dependence induced after hiding it,
and checks a weighted nilpotent log-ratio reassembly on signed cover weights.

These are finite algebra checks, not evidence for the proposition's infinite
volume or Wilson-law hypotheses.  Run with:

    python3 -B ym/experiments/conditional_swap.py
"""

from fractions import Fraction as Q
from itertools import product
from math import factorial, gcd, lcm

import defect_replica


def add_logs(*expressions):
    """Add exact linear combinations of logarithms, stored as prime powers."""
    result = {}
    for expression in expressions:
        for prime, exponent in expression.items():
            result[prime] = result.get(prime, Q(0)) + exponent
    return {prime: exponent for prime, exponent in result.items() if exponent}


def scale_log(expression, factor):
    return {prime: exponent * factor for prime, exponent in expression.items() if exponent * factor}


def prime_factors(value):
    """Return prime exponents of a positive integer (trial division is tiny here)."""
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


def log_fraction(value, coefficient=Q(1)):
    """Represent coefficient * log(value) exactly as rational prime exponents."""
    value = Q(value)
    if value <= 0:
        raise ValueError("logarithm argument must be positive")
    factors = {}
    for prime, power in prime_factors(value.numerator).items():
        factors[prime] = factors.get(prime, Q(0)) + coefficient * power
    for prime, power in prime_factors(value.denominator).items():
        factors[prime] = factors.get(prime, Q(0)) - coefficient * power
    return {prime: exponent for prime, exponent in factors.items() if exponent}


def log_text(expression):
    if not expression:
        return "0"
    terms = []
    for prime, exponent in sorted(expression.items()):
        terms.append(f"{prime}^{exponent}")
    return "ln(" + " * ".join(terms) + ")"


def product_witness(expression):
    """Return reduced integers n,d with expression == log(n/d)."""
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


def distribution_marginals(joint):
    left = {}
    right = {}
    for (a, b), probability in joint.items():
        left[a] = left.get(a, Q(0)) + probability
        right[b] = right.get(b, Q(0)) + probability
    return left, right


def conditional_swap_regression():
    """Check (4), including crossed marginals and both KL orientations."""
    # Both are full-support binary laws with uniform marginals, but their
    # correlation strengths differ.  The common context is part of the full
    # field density used in the four-copy log ratio.
    conditionals = {
        "c0": {
            (0, 0): Q(3, 8), (0, 1): Q(1, 8),
            (1, 0): Q(1, 8), (1, 1): Q(3, 8),
        },
        "c1": {
            (0, 0): Q(5, 16), (0, 1): Q(3, 16),
            (1, 0): Q(3, 16), (1, 1): Q(5, 16),
        },
    }
    context_probability = {"c0": Q(1, 3), "c1": Q(2, 3)}
    expected_by_context = {}
    forward_by_context = {}
    reverse_by_context = {}

    for context, joint in conditionals.items():
        assert sum(joint.values()) == 1
        left, right = distribution_marginals(joint)
        product_marginal = {
            (a, b): left[a] * right[b]
            for a, b in product(sorted(left), sorted(right))
        }
        full = {
            (context, a, b): context_probability[context] * probability
            for (a, b), probability in joint.items()
        }
        crossed_1 = {}
        crossed_2 = {}
        swap_expectation = {}

        for (a, b), first_probability in joint.items():
            for (a_prime, b_prime), second_probability in joint.items():
                draw_probability = first_probability * second_probability
                crossed_1[(a_prime, b)] = crossed_1.get((a_prime, b), Q(0)) + draw_probability
                crossed_2[(a, b_prime)] = crossed_2.get((a, b_prime), Q(0)) + draw_probability

                # These are exactly V1,V2,V3,V4 from the proof, with the same
                # exterior context in all four full-field densities.
                v1 = full[(context, a, b)]
                v2 = full[(context, a_prime, b_prime)]
                v3 = full[(context, a_prime, b)]
                v4 = full[(context, a, b_prime)]
                swap_expectation = add_logs(
                    swap_expectation,
                    log_fraction(v1 * v2 / (v3 * v4), draw_probability),
                )

        assert crossed_1 == product_marginal
        assert crossed_2 == product_marginal

        forward = {}
        reverse = {}
        for state, probability in joint.items():
            product_probability = product_marginal[state]
            forward = add_logs(forward, log_fraction(probability / product_probability, probability))
            reverse = add_logs(reverse, log_fraction(product_probability / probability, product_probability))

        rhs = scale_log(add_logs(forward, reverse), Q(2))
        assert swap_expectation == rhs, (context, swap_expectation, rhs)
        assert log_positive(forward) and log_positive(reverse)
        expected_by_context[context] = swap_expectation
        forward_by_context[context] = forward
        reverse_by_context[context] = reverse

    expected_average = {}
    forward_average = {}
    reverse_average = {}
    for context, probability in context_probability.items():
        expected_average = add_logs(
            expected_average, scale_log(expected_by_context[context], probability)
        )
        forward_average = add_logs(
            forward_average, scale_log(forward_by_context[context], probability)
        )
        reverse_average = add_logs(
            reverse_average, scale_log(reverse_by_context[context], probability)
        )
    assert expected_average == scale_log(
        add_logs(forward_average, reverse_average), Q(2)
    )
    assert log_positive(expected_average)

    print("conditional swap, binary A/B and common context C:")
    print("  both crossed pairs have the exact product-marginal law qA qB in each context")
    for context in conditionals:
        print(
            f"  {context}: E[D] = 2(KL(q||qAqB)+KL(qAqB||q)) = "
            f"{log_text(expected_by_context[context])}"
        )
        print(
            f"       forward={log_text(forward_by_context[context])}; "
            f"reverse={log_text(reverse_by_context[context])}"
        )
    average_num, average_den, average_root = product_witness(expected_average)
    print(
        "  context-averaged identity: exact prime-log vectors agree; "
        f"E[D]={log_text(expected_average)}"
    )
    print(
        f"  positivity witness: ({average_num}/{average_den})^(1/{average_root}) > 1"
    )


def hidden_spin_regression():
    """A retained middle spin shields exactly; marginalizing it creates MI."""
    # Z is fair.  Given Z, X and Y are independent noisy copies, each matching
    # Z with probability 3/4.  The common cause is precisely the hidden spin.
    noise = Q(3, 4)
    full = {}
    conditional_mi = {}
    for z, x, y in product((0, 1), repeat=3):
        px = noise if x == z else 1 - noise
        py = noise if y == z else 1 - noise
        full[(x, z, y)] = Q(1, 2) * px * py
    assert sum(full.values()) == 1

    for z in (0, 1):
        pz = sum(probability for (x, zz, y), probability in full.items() if zz == z)
        px_given_z = {}
        py_given_z = {}
        pxy_given_z = {}
        for (x, zz, y), probability in full.items():
            if zz != z:
                continue
            pxy_given_z[(x, y)] = probability / pz
            px_given_z[x] = px_given_z.get(x, Q(0)) + probability / pz
            py_given_z[y] = py_given_z.get(y, Q(0)) + probability / pz
        assert all(
            pxy_given_z[(x, y)] == px_given_z[x] * py_given_z[y]
            for x, y in product((0, 1), repeat=2)
        )
        conditional_mi[z] = {}
        for (x, y), probability in pxy_given_z.items():
            ratio = probability / (px_given_z[x] * py_given_z[y])
            conditional_mi[z] = add_logs(
                conditional_mi[z], log_fraction(ratio, pz * probability)
            )
        assert not conditional_mi[z]

    marginal_xy = {}
    for (x, z, y), probability in full.items():
        marginal_xy[(x, y)] = marginal_xy.get((x, y), Q(0)) + probability
    px, py = distribution_marginals(marginal_xy)
    mutual_information = {}
    for (x, y), probability in marginal_xy.items():
        mutual_information = add_logs(
            mutual_information,
            log_fraction(probability / (px[x] * py[y]), probability),
        )
    assert marginal_xy == {
        (0, 0): Q(5, 16), (0, 1): Q(3, 16),
        (1, 0): Q(3, 16), (1, 1): Q(5, 16),
    }
    assert log_positive(mutual_information)
    numerator, denominator, root = product_witness(mutual_information)
    print("hidden-spin shielding, fair Z with two independent 3/4 noisy copies:")
    print("  I(X:Y|Z=z)=0 exactly for each z; all conditional joint cells factor")
    print(
        "  after hiding Z: I(X:Y) = "
        f"{log_text(mutual_information)} > 0, witnessed by "
        f"{numerator}>{denominator} at root {root}"
    )


def add_polynomials(*polynomials):
    result = {}
    for polynomial in polynomials:
        for mask, coefficient in polynomial.items():
            result[mask] = result.get(mask, Q(0)) + coefficient
    return {mask: coefficient for mask, coefficient in result.items() if coefficient}


def scale_polynomial(polynomial, factor):
    return {
        mask: coefficient * factor
        for mask, coefficient in polynomial.items()
        if coefficient * factor
    }


def multiply_polynomials(left, right):
    """Multiply in the commutative square-zero ring for defect variables."""
    result = {}
    for left_mask, left_coefficient in left.items():
        for right_mask, right_coefficient in right.items():
            if left_mask & right_mask:
                continue
            mask = left_mask | right_mask
            result[mask] = result.get(mask, Q(0)) + left_coefficient * right_coefficient
    return {mask: coefficient for mask, coefficient in result.items() if coefficient}


def log_unit(polynomial, nvars):
    if polynomial.get(0, Q(0)) != 1:
        raise ValueError("log_unit requires constant coefficient one")
    delta = add_polynomials(polynomial, {0: Q(-1)})
    total = {}
    power = delta
    for degree in range(1, nvars + 1):
        total = add_polynomials(
            total,
            scale_polynomial(power, Q(1 if degree % 2 else -1, degree)),
        )
        power = multiply_polynomials(power, delta)
    return total


def exp_nilpotent(polynomial, nvars):
    if polynomial.get(0, Q(0)):
        raise ValueError("exp_nilpotent requires zero constant coefficient")
    total = {0: Q(1)}
    power = {0: Q(1)}
    for degree in range(1, nvars + 1):
        power = multiply_polynomials(power, polynomial)
        total = add_polynomials(total, scale_polynomial(power, Q(1, factorial(degree))))
    return total


def deletion_ratio_bound(polynomial, nvars):
    ratios = [
        polynomial[mask ^ (1 << bit)] / polynomial[mask]
        for mask in range(1, 1 << nvars)
        for bit in range(nvars)
        if mask & (1 << bit)
    ]
    if min(polynomial.values()) <= 0:
        raise AssertionError("the coefficient comparison needs positive partition weights")
    return max(ratios)


def weighted_log_norm(log_ratio, deletion_bound):
    return sum(
        abs(coefficient) * deletion_bound ** mask.bit_count()
        for mask, coefficient in log_ratio.items()
        if mask
    )


def reassembly_direction(base, target, log_ratio, nvars):
    full_mask = (1 << nvars) - 1
    reconstructed = multiply_polynomials(exp_nilpotent(log_ratio, nvars), base)
    assert reconstructed == target

    deletion_bound = deletion_ratio_bound(base, nvars)
    norm = weighted_log_norm(log_ratio, deletion_bound)
    assert norm < 1
    # For 0 <= s < 1, exp(s)=sum s^k/k! <= sum s^k=1/(1-s),
    # so this is a fully rational upper enclosure for the norm argument.
    rational_exp_upper = 1 / (1 - norm)
    ratio = target[full_mask] / base[full_mask]
    assert ratio <= rational_exp_upper
    return ratio, deletion_bound, norm, rational_exp_upper


def signed_nilpotent_regression():
    """Check weighted reassembly on positive sums of signed cover terms."""
    nvars = defect_replica.NDEFECTS
    _marked, cover_weights = defect_replica.build_marked_system()
    negative_cover_terms = [
        weight
        for _, weight in defect_replica.raw_cover_partition(frozenset())[1]
        if weight < 0
    ]
    assert negative_cover_terms

    # Each coefficient is W_S^2 from the existing four-site monomer/dimer
    # cover, whose individual cover terms include negative dimer weights.
    # Perturb several coefficients in both signs to get a nontrivial signed
    # log ratio while keeping every partition coefficient strictly positive.
    base = {mask: cover_weights[mask] ** 2 for mask in range(1 << nvars)}
    epsilon = Q(1, 1000)
    perturbation = {
        1: Q(1), 2: Q(-1), 4: Q(1), 3: Q(-1),
        8: Q(-1), 5: Q(1), 10: Q(1), 15: Q(-1),
    }
    target = {
        mask: base[mask] + epsilon * perturbation.get(mask, Q(0))
        for mask in base
    }
    assert min(base.values()) > 0 and min(target.values()) > 0

    log_base = log_unit(base, nvars)
    log_target = log_unit(target, nvars)
    log_ratio = add_polynomials(log_target, scale_polynomial(log_base, Q(-1)))
    assert any(coefficient > 0 for mask, coefficient in log_ratio.items() if mask)
    assert any(coefficient < 0 for mask, coefficient in log_ratio.items() if mask)

    forward = reassembly_direction(base, target, log_ratio, nvars)
    reverse = reassembly_direction(
        target,
        base,
        scale_polynomial(log_ratio, Q(-1)),
        nvars,
    )
    ratio, bound, norm, upper = forward
    reverse_ratio, reverse_bound, reverse_norm, reverse_upper = reverse
    assert ratio * reverse_ratio == 1
    print("weighted nilpotent reassembly, 4 defect variables:")
    print(
        "  signed 4-site cover: "
        f"{len(cover_weights)}/{1 << nvars} positive forced-cover sums; "
        f"{len(negative_cover_terms)} negative vacuum terms"
    )
    print(
        f"  exact exp(log Q-log P)*P=Q; forward full-coefficient ratio={ratio}, "
        f"deletion weight base={bound}, log norm={norm}, "
        f"rational exp upper={upper}"
    )
    print(
        f"  reverse full-coefficient ratio={reverse_ratio}, "
        f"deletion weight base={reverse_bound}, log norm={reverse_norm}, "
        f"rational exp upper={reverse_upper}"
    )


def main():
    conditional_swap_regression()
    hidden_spin_regression()
    signed_nilpotent_regression()
    print("all exact rational conditional-swap regressions passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this exact regression")
    main()
