"""Survival probabilities for finite positive-energy Dolph–Chebyshev preparations."""
from cmath import exp
from math import acosh, cos, cosh, log, pi, sinh, sqrt


def weights(n, r):
    # Expand the trace as a sum over closed walks on two states. Each visit
    # to state 1 adds one energy quantum. All walk weights are positive.
    weights = [0.] * (n + 1)
    off_diagonal = sqrt(r*r - 1)
    for start in (0, 1):
        counts = {(start, 0): 1.}
        for _ in range(n):
            updated = {}
            for (state, energy), value in counts.items():
                for dest in (0, 1):
                    key = (dest, energy + dest)
                    factor = r if state == dest else off_diagonal
                    updated[key] = updated.get(key, 0.) + value*factor
            counts = updated
        for (dest, energy), value in counts.items():
            if dest == start:
                weights[energy] += value
    total = sum(weights)
    return [value / total for value in weights]


def strip_ceiling(d, end, h):
    # Combine the derivatives of strip harmonic measure at both boundaries.
    difference = 1/sinh(pi*d/h) - 1/sinh(pi*end/h)
    return h/difference


def main():
    d, end, h = 1., 2., pi/log(3)
    nu = 2*pi/(end+d)
    r = 1/cos(pi*d/(end+d))
    lower, upper = 4*acosh(r)/nu, strip_ceiling(d, end, h)
    for n in (2, 4, 8, 12):
        probs = weights(n, r)
        mean = sum(i*nu*p for i, p in enumerate(probs))
        assert abs(mean - n*nu/2) < 1e-13
        # Compare the direct survival sum to the analytic maximum, including endpoints.
        peak = max(abs(sum(p*exp(-1j*nu*i*s) for i, p in enumerate(probs)))**2
                   for s in (d + (end-d)*j/1024 for j in range(1025)))
        exact = 1/cosh(n*acosh(r))**2
        assert abs(peak/exact - 1) < 1e-7
        print(n, "levels above zero, mean, maximum, finite coefficient", mean, peak, -log(peak)/mean)
    assert lower < upper < pi*d*end/(end-d)
    print("Asymptotic rate bracket (seconds):", lower, upper)


if __name__ == "__main__":
    main()
