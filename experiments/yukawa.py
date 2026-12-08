"""One-loop, linearized speed flow for diagonal scalar–fermion couplings."""
from math import exp, log, log1p


def split_transfer(y_uv, log_scale_ratio):
    if y_uv < 0 or log_scale_ratio < 0:
        raise ValueError("Expected a nonnegative squared coupling and infrared interval")
    return exp((-7 / 15) * log1p(10 * y_uv * log_scale_ratio))


def speed_derivative(fermions, scalar, rates):
    """Return infrared derivatives; rates are g_i²/(24π² c³)."""
    if any(rate < 0 for rate in rates):
        raise ValueError("Speed relaxation rates must be nonnegative")
    exchange = [k * (x - scalar) for x, k in zip(fermions, rates, strict=True)]
    return [-term for term in exchange], 6 * sum(exchange)


if __name__ == "__main__":
    for decades in (8, 16):
        print(f"{decades} active decades: remaining split {split_transfer(0.01, decades * log(10)):.6f}")
    print("Opposite fermion perturbations, unit instantaneous rate:",
          speed_derivative([1, -1], 0, [1, 1]))
