"""Upper bounds for the stipulated finite cell covariance channel."""
from math import exp, pi, sqrt

RATIO = 2.435e27 / 1.44e-33
FLOOR = (pi * .98**2)**.25


def limits(x, filling):
    count = (x * sqrt(RATIO) / FLOOR)**3
    delta = x**4 * filling
    # Avoid subtracting nearly equal exponentials at tiny logarithmic shifts.
    return count, sqrt(count / 8) * delta * exp(delta)


if __name__ == '__main__':
    print('minimum width coefficient', FLOOR)
    for size in (1e-16, 1e-12):
        for fraction in (1., size**3):
            cells, excess = limits(size, fraction)
            print(size, fraction, cells, excess)
            assert excess < .49
