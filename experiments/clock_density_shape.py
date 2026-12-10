"""Winding admissibility for a three-harmonic rest-density profile on a flat torus."""

import math

import numpy as np
from numpy.polynomial.legendre import leggauss


class TorusAverage:
    def __init__(self, order):
        nodes, weights = leggauss(order)
        t = (nodes + 1.0) / 2.0
        w = weights / 2.0
        # In the positive octant any coordinate can be the largest. In that
        # pyramid use (x,y,z) = pi*(t,t*u,t*v) to resolve the endpoint 1/r.
        x = math.pi * t[:, None, None]
        y = x * t[None, :, None]
        z = x * t[None, None, :]
        self.g = 2 * (np.sin(x / 2)**2 + np.sin(y / 2)**2 + np.sin(z / 2)**2)
        self.weights = 3 * t[:, None, None]**2 * (
            w[:, None, None] * w[None, :, None] * w[None, None, :]
        )

    def mean(self, values):
        return float(np.sum(self.weights * values))

    def winding(self, amplitude, ratio=1.0):
        offset = amplitude * self.g
        # Factor the difference of squares before evaluating at ratio=1.
        gap = (1 - ratio + offset) * (1 + ratio + offset)
        return self.mean(ratio / np.sqrt(gap))

    def critical_amplitude(self, winding):
        lower, upper = 0.0, 1.0
        while self.winding(upper) > winding:
            upper *= 2
        for _ in range(80):
            middle = (lower + upper) / 2
            if self.winding(middle) > winding:
                lower = middle
            else:
                upper = middle
        return (lower + upper) / 2


def main():
    previous = None
    for order in (16, 32, 64):
        torus = TorusAverage(order)
        assert abs(torus.mean(1) - 1) < 2e-14
        assert abs(torus.mean(torus.g) - 3) < 2e-13
        assert abs(torus.winding(0, 0.6) - 0.75) < 1e-14
        early_limit = torus.mean(1 / np.sqrt(2 * torus.g))**2
        amplitudes = [torus.critical_amplitude(v) for v in (1, 10, 100)]
        for winding, amplitude in zip((1, 10, 100), amplitudes):
            assert torus.winding(amplitude * 0.99) > winding
            assert torus.winding(amplitude * 1.01) < winding
        current = np.array([early_limit, *amplitudes])
        if previous is not None:
            assert np.max(np.abs(current / previous - 1)) < 1e-9
        previous = current
        print(order, *(f"{v:.12g}" for v in current))


if __name__ == "__main__":
    main()
