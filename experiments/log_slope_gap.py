"""Necessary and sufficient example brackets for the speed gap, in M = |D| = 1 units."""
from math import isclose, sqrt

from experiments.potential_cones import evaluate


def ceiling(gap, margin, slope):
    x = 1 + gap
    fraction = 1 - 2 * (1 + margin) / (3 * (1 + x))
    return gap * (3 + slope * x * sqrt(4.5 * (1 + x) / (1 + margin)) * fraction)


def stiff_change(gap, margin, slope):
    # A density proportional to gap allows this evaluation also at gap = 0.
    rho_per_gap = 0.75 * (4 + gap) / (1 + margin)
    force_per_gap = 2 * sqrt(3 * rho_per_gap) * (1 - 1 / rho_per_gap) / (2 + gap)
    return gap * (3 + slope * force_per_gap)


def crossing(function, margin, slope):
    lo, hi = 0.0, margin / 3
    assert function(lo, margin, slope) < margin <= function(hi, margin, slope)
    for _ in range(60):
        mid = (lo + hi) / 2
        if function(mid, margin, slope) < margin:
            lo = mid
        else:
            hi = mid
    return hi


def main():
    margin = 0.4
    limit = margin * sqrt(1 + margin) / (2 - margin)
    for slope in (10, 100, 1000, 10000):
        lower = crossing(ceiling, margin, slope)
        upper = crossing(stiff_change, margin, slope)
        assert lower <= upper
        print(f"slope={slope:5d}, scaled gap bracket [{slope*lower:.8f}, "
              f"{slope*upper:.8f}], limit={limit:.8f}")
        if slope <= 100:
            # An interior accelerating state directly in the background equations.
            gap = 1.01 * upper
            b = sqrt(1 + gap)
            rho = 0.75 * gap * (4 + gap) / (1 + margin)
            v = rho - gap
            qe, qm, spread = evaluate(-1, sqrt(gap), b * gap / 2, 1, v, slope * v, check_derivative=True)
            assert isclose(qe, margin) and qm < 0 and isclose(spread, b)
            assert isclose(qe - qm, stiff_change(gap, margin, slope))

    # For either coupling sign, a fixed coefficient just above the limit suffices.
    for coupling in (-1, 1):
        slope = 1e5
        gap = 1.05 * limit / slope
        b_squared = 1 + gap if coupling < 0 else 1 / (1 + gap)
        t = abs(1 - b_squared)
        rho = 0.75 * t * (3 + b_squared) / (1 + margin)
        potential = rho - t
        qe, qm, spread = evaluate(coupling, sqrt(t), sqrt(b_squared) * t / 2, 1,
                                   potential, -coupling * slope * potential)
        assert isclose(qe, margin) and qm < 0 and isclose(spread**2, 1 + gap)
        print(f"D={coupling:+}, slope={slope:g}, q_m={qm:.8f}")


if __name__ == "__main__":
    main()
