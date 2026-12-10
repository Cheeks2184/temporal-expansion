"""Registered late-time E_G diagnostic at fixed distance-fit coordinates."""
from math import ceil, exp, log, sqrt

MEASUREMENT = 0.39
ERROR = 0.06
REDSHIFT = 0.32
# Published rounded coordinates from note 132, for a pressureless late universe.
CALIBRATIONS = {
    "shared": ((0.30605, 1.0), (0.30711, 0.80812)),
    "split": ((0.29809, 1.0), (0.30080, 0.92848)),
}


def growth_rate(matter, y, start, max_step):
    """Growing-mode logarithmic derivative at the effective lens redshift."""
    end = -log(1 + REDSHIFT)
    x = log(start)
    steps = ceil((end - x) / max_step)
    step = (end - x) / steps

    def derivative(time, rate):
        dust = matter * exp(-3 * time)
        rolling = (1 - y) * exp(6 * time)
        dark = (1 - matter) / sqrt(y + rolling)
        total = dust + dark
        dlog_h = -1.5 * (dust + dark * rolling / (y + rolling)) / total
        return 1.5 * dust / total - rate * (rate + 2 + dlog_h)

    rate = 1.0
    for _ in range(steps):
        first = derivative(x, rate)
        second = derivative(x + step / 2, rate + step * first / 2)
        third = derivative(x + step / 2, rate + step * second / 2)
        fourth = derivative(x + step, rate + step * third)
        rate += step * (first + 2 * second + 2 * third + fourth) / 6
        x += step
    return rate


def vacuum_integral_rate(matter):
    # Differentiate the vacuum growing solution H(a) integral da/(a H)^3.
    a = 1 / (1 + REDSHIFT)
    h = sqrt(matter / a**3 + 1 - matter)
    width = a / 8192
    integral = 0.0
    for i in range(8192):
        u = (i + 0.5) * width
        integral += width * (u / (matter + (1 - matter) * u**3)) ** 1.5
    return -1.5 * matter / (a**3 * h**2) + 1 / (a**2 * h**3 * integral)


def main():
    for name, pair in CALIBRATIONS.items():
        predictions = []
        for matter, y in pair:
            f = growth_rate(matter, y, 0.005, 0.002)
            coarse = growth_rate(matter, y, 0.01, 0.004)
            if abs(coarse / f - 1) >= 0.001:
                raise ValueError("Growth integration failed refinement")
            if y == 1 and abs(vacuum_integral_rate(matter) / f - 1) >= 0.001:
                raise ValueError("Vacuum solution failed integral control")
            prediction = matter / f
            predictions.append(prediction)
            print(name, "vacuum" if y == 1 else "restricted",
                  f"f={f:.8f} E_G={prediction:.8f}",
                  f"residual={(prediction - MEASUREMENT) / ERROR:+.5f}")
        print(name, f"separation={abs(predictions[1] - predictions[0]) / ERROR:.5f}")


if __name__ == "__main__":
    main()
