"""Bounds on the marginal-tail signal at a fixed, spatially local receiver."""
from math import exp, log, log1p

# Dimensionless units, a=pi and c_tail=1. A exceeds exp(3)*pi/2.
AMPLITUDE = 40.


def log_log_inverse_slope(distance, mass=1.):
    # Evaluate log(-log(mass*G'(-distance))) without forming exp(exp(s)).
    z = exp(distance)
    dominant = log(AMPLITUDE) + z
    log_multiplier = dominant + distance
    log_multiplier += log1p(2 * distance * exp(-log_multiplier))
    return dominant + log1p((distance**2 - log_multiplier - log(mass)) * exp(-dominant))


def interval(distance):
    # Density 4x on [0,1/2], then 4(1-x). Its integral over [0,h] is 2h².
    width = min(.5, exp(-distance / 2))
    return (log_log_inverse_slope(distance),
            log_log_inverse_slope(distance + width, 2 * width**2))


def main():
    delay = .7
    for distance in (3, 5, 8, 12):
        early_low, early_high = interval(distance)
        late_low, late_high = interval(distance - delay)
        low, high = late_low / early_high, late_high / early_low
        print(f"source distance {distance:2d}, local mean log-accuracy index "
              f"in [{low:.6f}, {high:.6f}]")
    print(f"limiting index {exp(-delay):.6f}")


if __name__ == "__main__":
    main()
