"""Equal-velocity carrier phases on the lower branch of a pinned chain."""
from math import asin, hypot, sqrt


def center_carrier(gap, beta, crossing_time):
    """Return F at the packet center; crossing_time is ell/c, in time units."""
    if gap <= 0 or crossing_time < 0 or not 0 <= beta < 1:
        raise ValueError("Require a positive gap, nonnegative spacing and subluminal speed")
    h2 = (1 - beta) * (1 + beta)
    scaled = beta * gap * crossing_time
    if scaled > h2:
        raise ValueError("No carrier of this gap reaches the requested group speed")
    if crossing_time == 0:
        return gap * sqrt(h2)
    # Rationalize the lower root before taking its square root for small spacing.
    denominator = sqrt(2 * (h2 + sqrt((h2 - scaled) * (h2 + scaled))))
    sine_over_time = beta * gap / denominator
    omega = hypot(gap, 2 * sine_over_time)
    vk = (2 * beta / crossing_time) * asin(crossing_time * sine_over_time)
    return omega - vk


def beat_ratio(lower, upper, beta, crossing_time):
    if upper <= lower:
        raise ValueError("Rest beat must be positive")
    return ((center_carrier(upper, beta, crossing_time) - center_carrier(lower, beta, crossing_time))
            / (upper - lower))


if __name__ == "__main__":
    beta = 0.6
    for crossing_time in (0.1, 0.05, 0.025):
        rates = [beat_ratio(m, m + 1, beta, crossing_time) for m in (1, 2)]
        print(f"ell/c={crossing_time:g}  clock(1,2)={rates[0]:.9f}  "
              f"clock(2,3)={rates[1]:.9f}  difference={rates[0]-rates[1]:.9g}")
