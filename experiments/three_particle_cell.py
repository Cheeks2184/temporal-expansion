"""Direct periodic-box spectrum for note 245, in units b = sigma = 1."""

from math import ceil, exp, fsum, pi, sqrt


def shell_counts(max_norm):
    """Count triples of hexagonal-lattice shells at total momentum zero."""
    radius = ceil(sqrt(4 * max_norm / 3))
    block = [0] * (max_norm + 1)
    for i in range(-radius, radius + 1):
        for j in range(-radius, radius + 1):
            norm = i * i + i * j + j * j
            if norm <= max_norm:
                block[norm] += 1

    nonempty = [(i, count) for i, count in enumerate(block) if count]
    counts = block
    for _ in range(2):
        combined = [0] * (max_norm + 1)
        for i, count in enumerate(counts):
            if count:
                for j, other in nonempty:
                    if i + j > max_norm:
                        break
                    combined[i + j] += count * other
        counts = combined
    return counts


def shape_coefficient():
    """Integrate the folded theta series term by term above t = 1."""
    counts = shell_counts(20)
    terms = []
    for j, copies in enumerate(counts[1:], 1):
        exponent = 2 * pi * j / sqrt(3)
        terms.append(copies * exp(-exponent) * (2 / exponent + 1 / exponent**2))
    return (-1.5 + fsum(terms)) / (4 * pi)


def shift_coefficient(length, cutoff, amplitude=-1.0):
    """Solve for L^6 E directly, excluding the isolated zero orbital."""
    unit_energy = (2 * pi / length) ** 2 * 2 / sqrt(3)
    counts = shell_counts(ceil(cutoff / unit_energy))
    modes = [(unit_energy * j, n * exp(-unit_energy * j) / length**6)
             for j, n in enumerate(counts) if j and n]
    inverse_coupling = 1 / amplitude - 1 / (128 * pi**3)
    scaled = amplitude
    for _ in range(30):
        level = scaled / length**6
        resolvent = fsum(weight / (energy - level) for energy, weight in modes)
        new_scaled = 1 / (inverse_coupling + resolvent)
        if abs(new_scaled - scaled) <= 4e-16 * abs(scaled):
            return new_scaled
        scaled = new_scaled
    raise ArithmeticError("finite-volume secular equation did not converge")


if __name__ == "__main__":
    amplitude = -1.0
    expected = -amplitude**2 * shape_coefficient()
    print(f"Predicted L^10 coefficient {expected:.9f}")
    print("L   scaled residual    cutoff change")
    for length in (8, 12, 16, 24, 32, 48):
        # The subtraction isolates the first term beyond the threshold amplitude.
        lower = shift_coefficient(length, 36, amplitude)
        upper = shift_coefficient(length, 46, amplitude)
        residual = length**4 * (upper - amplitude)
        sensitivity = length**4 * abs(upper - lower)
        print(f"{length:2d}  {residual:15.9f}  {sensitivity:.2e}")
