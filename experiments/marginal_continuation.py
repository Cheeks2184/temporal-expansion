"""Guaranteed late decimal digits under a marginal logarithmic energy budget."""
from math import e, exp, log, log1p, pi, sqrt
from .continuation import harmonic_weight


def cutoff(target, tail):
    """Choose X/log(e+X) >= target/tail; keep the upper bracketing value."""
    low, high = 0., max(1., target / tail)
    while high / log(e + high) < target / tail:
        high *= 2
    for _ in range(58):
        mid = (high + low) / 2
        if mid / log(e + mid) < target / tail:
            low = mid
        else:
            high = mid
    return high


def step(log_accuracy, length, delay, tail, budget):
    # Start with epsilon=exp(-log_accuracy); control both removed state
    # vectors so their combined real-time contribution never exceeds epsilon.
    radius = cutoff(2 * (log_accuracy + log(2 * sqrt(budget))), tail)
    weight = harmonic_weight(length, delay, tail / log(e + radius))
    log_bound = log(budget) / 2
    log_kept = log_bound + weight * (min(log_bound, log(2.) - log_accuracy) - log_bound)
    # Stable log(epsilon + retained ceiling), then impose the probability cap.
    larger = max(-log_accuracy, log_kept)
    result = larger + log1p(exp(-abs(log_accuracy + log_kept)))
    return max(0., -result)


def guaranteed_digits(early_digits, length, delay, steps, tail=1., budget=4.):
    accuracy = early_digits * log(10.)
    for j in range(steps):
        accuracy = step(accuracy, length + j * delay / steps, delay / steps, tail, budget)
    return accuracy / log(10.)


def main():
    for digits in (6, 30, 100, 1000, 10000):
        candidates = [(guaranteed_digits(digits, 1., .2, n), n) for n in range(1, 17)]
        best, n = max(candidates)
        print(f"{digits:5d} early digits, best certified {best:.6f} later digits "
              f"over 1..16 subdivisions (n={n})")
    print(f"asymptotic exponent threshold exp(-pi*T/a) = {exp(-pi*.2):.7f}")


if __name__ == "__main__":
    main()
