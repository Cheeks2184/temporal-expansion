"""Synthetic replay of the compensated two-fluid comparison in note 409."""

from math import exp, log, sqrt


def derivative(log_a, state, exact):
    # Normalize a_final=1 and k/(a_final H_r,final)=2. Rescale both metric
    # variables by the instantaneous alpha_0 to resolve the earliest forcing.
    a = exp(log_a)
    x = 1e-4 * a**6
    plateau_ratio = 1e-4 * a**4
    alpha_zero = 3 * plateau_ratio * x
    speed = 1 / (1 + x) if exact else 1
    density_ratio = plateau_ratio * sqrt(speed) if exact else 0
    fraction = density_ratio / (1 + density_ratio)
    horizon_squared = (2 * a)**2 * (1 - fraction)
    excess = fraction * (2 - 1.5 * x * speed)
    source_ratio = (1 - fraction) * speed**1.5
    d, v, potential, rate = state
    pressure = speed * (d + 12 * v)

    # Use the separate conservation equations before changing d to y=d+4v.
    density_rate = -9 * speed * d - 3 * pressure - horizon_squared * v
    velocity_rate = (-2 + excess + 3 * speed) * v + speed * d
    if exact:
        density_rate += 3 * alpha_zero * rate
        velocity_rate += alpha_zero * potential
    metric_source = 0.5 * source_ratio * (pressure - d / 3)
    return (density_rate, velocity_rate, rate - 10 * potential,
            metric_source - (horizon_squared / 3 + 2 * excess) * potential
            - (13 + excess) * rate)


def rk_step(rhs, time, step, state, argument):
    def offset(slope, factor):
        return tuple(y + step * factor * dy for y, dy in zip(state, slope))

    first = rhs(time, state, argument)
    second = rhs(time + step / 2, offset(first, 0.5), argument)
    third = rhs(time + step / 2, offset(second, 0.5), argument)
    fourth = rhs(time + step, offset(third, 1), argument)
    return tuple(y + step * (a + 2*b + 2*c + d) / 6
                 for y, a, b, c, d in zip(state, first, second, third, fourth))


def compare(v_initial, y_initial, steps):
    initial = (y_initial - 4 * v_initial, v_initial, 0, 0)
    full = leading = initial
    step = log(4) / steps
    largest = 0.0
    for index in range(steps):
        time = -log(4) + index * step
        full = rk_step(derivative, time, step, full, True)
        leading = rk_step(derivative, time, step, leading, False)
        d, v, potential, rate = (a-b for a, b in zip(full, leading))
        errors = (v, d + 4 * v, potential, rate)
        largest = max(largest, *(abs(error) for error in errors))
    return errors, largest


if __name__ == "__main__":
    for column in ((1, 0), (0, 1)):
        coarse_errors, _ = compare(*column, 512)
        fine_errors, largest = compare(*column, 1024)
        refinement = max(abs(a-b) for a, b in zip(coarse_errors, fine_errors))
        if refinement > 1e-12 or largest > 0.001403:
            raise ArithmeticError("Refinement or uniform error check failed")
        print(f"launch {column}: endpoint {fine_errors}, grid max {largest:.9g}, "
              f"endpoint refinement {refinement:.3g}")
