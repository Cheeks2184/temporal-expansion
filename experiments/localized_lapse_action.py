"""Exact four-source Taylor coefficients of the prescribed-foliation dark action."""
from fractions import Fraction
from itertools import combinations
from math import factorial


def square_root(coefficients):
    """Series about the positive root 1; entry k multiplies amplitude**k."""
    assert coefficients[0] == 1
    root = [Fraction(1)]
    for k in range(1, len(coefficients)):
        cross_terms = sum(root[j] * root[k-j] for j in range(1, k))
        root.append((coefficients[k] - cross_terms) / 2)
    return root


def fourth_coefficient(volume, cell_sources):
    # The homogeneous winding root is x=1. At each order set its unknown
    # coefficient to zero, then cancel the residual using F_x = -2*volume.
    x = [Fraction(1)]
    for order in range(1, 5):
        x.append(Fraction(0))
        exterior = [Fraction(1)] + [
            -sum(x[j] * x[k-j] for j in range(k+1)) for k in range(1, order+1)
        ]
        residual = (volume-len(cell_sources)) * square_root(exterior)[order]
        for strength in cell_sources:
            radicand = exterior.copy()
            radicand[1] += strength
            residual += square_root(radicand)[order]
        x[order] = residual / (2*volume)
    return -volume*x[4]


def two_cell_mixed(volume):
    # Polarization extracts one derivative in each of four distinct sources.
    # The first two act on one cell and the last two on a disjoint cell.
    result = Fraction(0)
    for size in range(5):
        for subset in combinations(range(4), size):
            first = sum(index < 2 for index in subset)
            result += (-1)**(4-size) * fourth_coefficient(volume, (first, size-first))
    return result


def main():
    for volume in (16, 256, 4096):
        local = factorial(4)*fourth_coefficient(volume, (1,))
        mixed = two_cell_mixed(volume)
        print(f"V={volume:4d} same-cell fourth={float(local):.9f} "
              f"V times two-cell mixed={float(volume*mixed):.9f}")
        assert abs(local - Fraction(15, 32)) < Fraction(2, volume)
        assert abs(volume*mixed + Fraction(5, 64)) < Fraction(2, volume)

    # A lapse well with n_min=3/4 cannot carry the exterior root x=1.
    # At x=3/4 the untouched exterior alone already exceeds the winding.
    volume = 16
    assert (volume-1)**2 * (2-Fraction(9, 16)) > volume**2 * Fraction(9, 16)


if __name__ == "__main__":
    main()
