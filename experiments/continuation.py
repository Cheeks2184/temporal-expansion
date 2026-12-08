"""Harmonic weight of a finite measured interval inside an energy strip."""
from math import asin, cos, e, exp, expm1, log, log1p, pi, sqrt


def symmetric_integral(x, y, z):
    # Carlson's duplication preserves RF. Near equal arguments the linear
    # corrections about the arithmetic mean sum to zero by symmetry.
    while True:
        mean = (x + y + z) / 3
        if max(abs(x - mean), abs(y - mean), abs(z - mean)) < 1e-9 * mean:
            return 1 / sqrt(mean)
        shift = sqrt(x) * sqrt(y) + sqrt(y) * sqrt(z) + sqrt(z) * sqrt(x)
        x, y, z = (x + shift) / 4, (y + shift) / 4, (z + shift) / 4


def harmonic_weight(length, delay, tail):
    """Lengths in units of hbar/E*. tail is the exponential moment coefficient."""
    if length <= 0 or tail <= 0 or delay < 0:
        raise ValueError("Positive length and tail, nonnegative delay required")
    if delay == 0:
        return 1.
    exponent = 2 * pi / tail
    complete = symmetric_integral(0., -expm1(-exponent * length), 1.)
    incomplete = exp(-exponent * delay / 2) * symmetric_integral(
        -expm1(-exponent * delay), -expm1(-exponent * (delay + length)), 1.)
    return incomplete / complete


def ceiling(weight, budget, early):
    if budget < 1 or not 0 <= early <= 1:
        raise ValueError("Moment budget >=1 and earlier contrast in [0,1] required")
    if early == 0:
        return 0.
    return min(1., exp((1 - weight) * log(budget) / 2 + weight * log(early)))


def main():
    for length, delay in [(1, 0), (1, .1), (1, .5), (1, 1), (.01, .5), (10, .5)]:
        weight = harmonic_weight(length, delay, 1.)
        print(f"L={length:g}, T={delay:g}, weight={weight:.8f}, "
              f"contrast ceiling={ceiling(weight, 4., 1e-6):.8g}")
    # Critical budget a=1, M=2, kappa=1 and T=L=1. Work in log units
    # so a vanishingly small nonzero contrast can still be distinguished.
    for n in (100, 10_000, 1_000_000):
        phi = n / log(e + n)
        log_late = -phi - log1p(-exp(-phi))
        log_early = log_late + 2 * n * log(cos(.5))
        print(f"critical n={n}, log(late)/log(early)={log_late/log_early:.6f}")
    # The infinite-segment limit is elementary and catches a factor-of-two
    # error in the width of the complex-time strip.
    for delay in (.01, .5, 2.):
        assert abs(harmonic_weight(20., delay, 1.) -
                   2 * asin(exp(-pi * delay)) / pi) < 1e-13


if __name__ == "__main__":
    main()
