"""Retrospective quadrature of the finite-slit rectangle's outer edge."""
import cmath
from math import cosh, exp, log, pi, sqrt

from experiments.continuation import harmonic_weight, symmetric_integral


def edge_samples(count, b=.5, length=1., delay=.4):
    # On w=-exp(pi*t/b) the derivative of V Im F is real up to its sign.
    u = exp(-pi * length / b)
    complementary = symmetric_integral(0., u, 1.)
    coefficient = pi**2 / (2 * b * complementary)
    stationary = -length / 2
    dt = 20. / count
    phase = old_speed = 0.
    samples = []
    for i in range(count + 1):
        t = -10. + i * dt
        r = exp(pi * t / b)
        speed = coefficient * sqrt(r / ((r + u) * (1 + r)))
        if i:
            phase += .5 * dt * (speed + old_speed)
        old_speed = speed
        z = complex(t, b)
        amp = cmath.exp(-z*z + t*t/2) / (z - delay)
        zero = (z - stationary)**2 + b*b
        weight = dt / 2 if i in (0, count) else dt
        samples.append((t, phase, amp * weight, zero))
    peak = coefficient / (1 + sqrt(u))
    return samples, peak


def sampled_edge(count, orders):
    samples, peak = edge_samples(count)
    values = []
    for n in orders:
        # At peak frequency the unweighted phase has a cubic saddle. Scan
        # a few nearby frequencies too. This finite maximum is diagnostic.
        bare = canceled = 0.
        for ratio in (.25, .5, .75, .9, .96, .99, 1., 1.01):
            plain = weighted = 0j
            for t, phase, amp, zero in samples:
                term = amp * cmath.exp(1j * n * (phase - ratio * peak * t))
                plain += term
                weighted += zero * term
            bare = max(bare, abs(plain))
            canceled = max(canceled, abs(weighted))
        values.append((n, n**(1/3) * bare, sqrt(n) * canceled))
    return samples[-1][1], values


def main():
    orders = (16, 64, 256)
    height, values = sampled_edge(16384, orders)
    refined_height, refined = sampled_edge(32768, orders)
    assert abs(height - pi) < 1e-10 and abs(refined_height - pi) < 1e-10
    for first, second in zip(values, refined):
        assert max(abs(x-y) for x, y in zip(first[1:], second[1:])) < .001
        print(f"n={second[0]}, sampled n^(1/3) bare {second[1]:.5f}, "
              f"sampled sqrt(n) canceled {second[2]:.5f}")
    eta = harmonic_weight(1., .4, 1.)
    print(f"Edge phase height {height:.10f}; eta {eta:.8f}; log power {(1-eta)/2:.8f}")
    # The hyperbolic ratio at the marked time should have exactly this
    # leading exponential slope. The n-independent normalization cancels.
    u = exp(-2*pi)
    v = pi*symmetric_integral(0., 1-u, 1.)/symmetric_integral(0., u, 1.)
    n = 64
    log_ratio = log(cosh(n*v*(1-eta))/cosh(n*v))
    assert abs(log_ratio / (-n*v) - eta) < 1e-10


if __name__ == "__main__":
    main()
