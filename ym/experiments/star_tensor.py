#!/usr/bin/env python3
"""Exact finite regression for rare centered products through cell channels.

This is a probability toy only.  It uses rational arithmetic throughout and
makes no claim about Yang--Mills measures or physical spectra.
"""

from fractions import Fraction as Q
from itertools import product


ALPHA = Q(1, 5)       # weak per-center rare-state readout
GAMMA = Q(1, 3)       # joint noisy-parity readout
R = Q(1, 64)
L = Q(2)
B = 2
OUTPUTS = tuple(product((0, 1), repeat=4))  # parity pair, then two signals


def make_center(name, p, q, v_value, g_value):
    """Three disjoint v/g/zero states, each augmented by an independent bit."""
    assert p * v_value == q * g_value
    masses = (("v", p), ("g", q), ("0", 1 - p - q))
    states = tuple(
        ((label, z), mass / 2)
        for label, mass in masses
        for z in (0, 1)
        if mass
    )
    def v(state):
        return Q(v_value if state[0] == "v" else 0)
    def g(state):
        return Q(g_value if state[0] == "g" else 0)
    return {
        "name": name,
        "p": p,
        "states": states,
        "v": v,
        "g": g,
        "d": lambda state: v(state) - g(state),
    }


CENTERS = (
    make_center("A", Q(1, 64), Q(1, 32), 2, 1),
    make_center("B", Q(1, 80), Q(1, 40), 2, 1),
    make_center("C", Q(1, 64), Q(1, 16), 4, 1),
    make_center("D", Q(1, 96), Q(1, 32), 3, 1),
)
CELLS = ((0, 1), (2, 3))


def mean(center, fn):
    return sum((prob * fn(state) for state, prob in center["states"]), Q(0))


def channel_probability(c1, x1, c2, x2, y):
    """Joint cell channel: noisy parity plus weak, separate rare-state bits.

    The likelihood-ratio convention checked below is q(y|x1,x2)/P_Y(y) <= L.
    """
    parity_sign = (-1) ** (y[0] + y[1])
    z_sign = (-1) ** (x1[1] + x2[1])
    rare1 = Q(1 if x1[0] == "v" else 0) - c1["p"]
    rare2 = Q(1 if x2[0] == "v" else 0) - c2["p"]
    signal1 = (-1) ** y[2]
    signal2 = (-1) ** y[3]
    parity_factor = 1 + GAMMA * z_sign * parity_sign
    signal_factor1 = 1 + ALPHA * rare1 * signal1
    signal_factor2 = 1 + ALPHA * rare2 * signal2
    return parity_factor * signal_factor1 * signal_factor2 / 16


def cell_data(indices):
    """Return exact input diagonal and output Gram for a two-center cell."""
    c1, c2 = (CENTERS[i] for i in indices)
    state_pairs = tuple(product(c1["states"], c2["states"]))
    input_prob = {
        (x1, x2): p1 * p2
        for ((x1, p1), (x2, p2)) in state_pairs
    }
    output_prob = {y: Q(1, 16) for y in OUTPUTS}
    assert all(
        sum(
            (input_prob[(x1, x2)] * channel_probability(c1, x1, c2, x2, y)
             for x1, x2 in input_prob),
            Q(0),
        ) == output_prob[y]
        for y in OUTPUTS
    )

    # Four local squarefree monomials, including 1 for tensor bookkeeping.
    numerators = []
    input_norms = []
    for mask in range(4):
        numerator = {}
        norm = Q(1)
        for pos, center in enumerate((c1, c2)):
            if mask & (1 << pos):
                norm *= mean(center, lambda x: center["d"](x) ** 2)
        input_norms.append(norm)
        for y in OUTPUTS:
            value = Q(0)
            for (x1, x2), mass in input_prob.items():
                monomial = Q(1)
                if mask & 1:
                    monomial *= c1["d"](x1)
                if mask & 2:
                    monomial *= c2["d"](x2)
                value += mass * monomial * channel_probability(c1, x1, c2, x2, y)
            numerator[y] = value
        numerators.append(numerator)

    gram = [
        [
            sum(
                (numerators[i][y] * numerators[j][y] / output_prob[y]
                 for y in OUTPUTS),
                Q(0),
            )
            for j in range(4)
        ]
        for i in range(4)
    ]
    # A centered input monomial remains centered after conditional expectation.
    assert all(sum(numerators[m].values(), Q(0)) == 0 for m in range(1, 4))
    return input_norms, gram, numerators


def psd_exact(matrix):
    """Exact semidefinite check by rational Schur complements with pivoting."""
    a = [list(row) for row in matrix]
    while a:
        n = len(a)
        if any(a[i][i] < 0 for i in range(n)):
            return False
        pivots = [i for i in range(n) if a[i][i] > 0]
        if not pivots:
            return all(a[i][j] == 0 for i in range(n) for j in range(i + 1, n))
        k = max(pivots, key=lambda i: a[i][i])
        a[0], a[k] = a[k], a[0]
        for row in a:
            row[0], row[k] = row[k], row[0]
        pivot = a[0][0]
        a = [
            [a[i][j] - a[i][0] * a[0][j] / pivot for j in range(1, n)]
            for i in range(1, n)
        ]
    return True


def exact_likelihood_ratio(indices):
    c1, c2 = (CENTERS[i] for i in indices)
    max_ratio = Q(0)
    for (x1, _), (x2, _) in product(c1["states"], c2["states"]):
        for y in OUTPUTS:
            ratio = channel_probability(c1, x1, c2, x2, y) / Q(1, 16)
            max_ratio = max(max_ratio, ratio)
    return max_ratio


def check_center_assumptions():
    for center in CENTERS:
        assert center["p"] <= R
        assert mean(center, center["v"]) == mean(center, center["g"])
        assert mean(center, center["d"]) == 0
        # Disjoint nonnegative parts yield the rare-event L1/L2 estimate.
        l1 = mean(center, lambda x: abs(center["d"](x)))
        l2 = mean(center, lambda x: center["d"](x) ** 2)
        assert l1 * l1 / l2 <= 4 * R
        assert all(center["v"](x) * center["g"](x) == 0
                   for x, _ in center["states"])
        assert all(center["v"](x) >= 0 and center["g"](x) >= 0
                   for x, _ in center["states"])


def check_parity_control(indices):
    """The joint parity output is informative while either bit alone is not."""
    c1, c2 = (CENTERS[i] for i in indices)
    # Marginalize the two rare-state signals. For either fixed individual bit,
    # the parity-output pair stays exactly uniform because the other bit is fair.
    for fixed_z in (0, 1):
        for yp0, yp1 in product((0, 1), repeat=2):
            probability = Q(0)
            for (x1, p1), (x2, p2) in product(c1["states"], c2["states"]):
                if x1[1] != fixed_z:
                    continue
                conditional_fixed = p1 * 2  # condition on z1, whose mass is 1/2
                # Summing signal outcomes gives one; retain only parity factor.
                p_parity = (1 + GAMMA * (-1) ** (x1[1] + x2[1] + yp0 + yp1)) / 4
                probability += conditional_fixed * p2 * p_parity
            assert probability == Q(1, 4)

    agreement = Q(0)
    for (x1, p1), (x2, p2) in product(c1["states"], c2["states"]):
        for yp0, yp1 in product((0, 1), repeat=2):
            if (yp0 ^ yp1) == (x1[1] ^ x2[1]):
                agreement += p1 * p2 * (
                    1 + GAMMA * (-1) ** (x1[1] + x2[1] + yp0 + yp1)
                ) / 4
    assert agreement == (1 + GAMMA) / 2 == Q(2, 3)
    return agreement


def main():
    check_center_assumptions()
    cell_results = [cell_data(cell) for cell in CELLS]
    cell_ratios = [exact_likelihood_ratio(cell) for cell in CELLS]
    assert max(cell_ratios) <= L
    assert max(cell_ratios) <= Q(48, 25)  # analytic channel envelope

    bound = L * L * ((1 + 4 * R) ** B - 1)
    assert bound == Q(33, 64) and bound < 1

    # The one-cell Hilbert--Schmidt trace bounds the squared operator norm:
    # |E[d_F|Y]| <= L E|d_F|, while (E|d|)^2/E[d^2] <= 4r.
    for input_norms, gram, _ in cell_results:
        hs2 = sum((gram[m][m] / input_norms[m] for m in range(1, 4)), Q(0))
        term_bound = sum((L * L * (4 * R) ** m.bit_count()
                          for m in range(1, 4)), Q(0))
        assert hs2 <= term_bound == bound
        residual = [
            [
                bound * (input_norms[i] if i == j else 0) - gram[i][j]
                for j in range(1, 4)
            ]
            for i in range(1, 4)
        ]
        assert psd_exact(residual)

    # Across cells the conditional-expectation maps tensor. Constants and
    # centered outputs are orthogonal, so a nonconstant tensor uses at least
    # one local centered map; every other factor is a contraction. Check the
    # resulting full 15-dimensional arbitrary-combination inequality exactly.
    norms_by_cell = [result[0] for result in cell_results]
    grams_by_cell = [result[1] for result in cell_results]
    all_masks = tuple(range(1, 16))
    global_norms = {}
    global_gram = []
    for mask in all_masks:
        local_masks = (mask & 3, (mask >> 2) & 3)
        global_norms[mask] = norms_by_cell[0][local_masks[0]] * norms_by_cell[1][local_masks[1]]
    for left in all_masks:
        row = []
        for right in all_masks:
            m0_left, m1_left = left & 3, (left >> 2) & 3
            m0_right, m1_right = right & 3, (right >> 2) & 3
            row.append(
                grams_by_cell[0][m0_left][m0_right]
                * grams_by_cell[1][m1_left][m1_right]
            )
        global_gram.append(row)

    # Exact input orthogonality and exact zero mean for every nonempty product.
    center_means = [mean(center, center["d"]) for center in CENTERS]
    center_second = [
        mean(center, lambda x: center["d"](x) ** 2) for center in CENTERS
    ]
    for i, left in enumerate(all_masks):
        for j, right in enumerate(all_masks):
            raw_inner = Q(1)
            for center_index in range(len(CENTERS)):
                left_has = bool(left & (1 << center_index))
                right_has = bool(right & (1 << center_index))
                if left_has and right_has:
                    raw_inner *= center_second[center_index]
                elif left_has or right_has:
                    raw_inner *= center_means[center_index]
            expected = global_norms[left] if left == right else Q(0)
            assert raw_inner == expected
            assert global_gram[i][j] == global_gram[j][i]
    assert center_means == [Q(0)] * len(CENTERS)
    for mask in all_masks:
        local0, local1 = mask & 3, (mask >> 2) & 3
        assert local0 or local1
        assert global_gram[all_masks.index(mask)][all_masks.index(mask)] >= 0

    global_residual = [
        [
            bound * (global_norms[left] if left == right else 0)
            - global_gram[i][j]
            for j, right in enumerate(all_masks)
        ]
        for i, left in enumerate(all_masks)
    ]
    assert psd_exact(global_residual)

    parity_agreement = check_parity_control(CELLS[0])
    print("exact rational star-tensor regression: PASS")
    print(f"cells=2, centers=4, max centers/cell={B}; degrees=1..4")
    print(f"center rare-event cap r={R}; channel L={L}; max exact ratio={max(cell_ratios)}")
    print("non-identical center rare probabilities: " + ", ".join(
        f"{center['name']}={center['p']}" for center in CENTERS
    ))
    print(f"arbitrary-combination bound L^2*((1+4r)^B-1)={bound} (<1)")
    print("input products: exact diagonal Gram; all nonempty outputs remain centered")
    print("one-cell HS and two-cell 15x15 rational PSD checks: PASS")
    print(f"parity control: agreement={parity_agreement}; either individual bit gives uniform parity output")


if __name__ == "__main__":
    main()
