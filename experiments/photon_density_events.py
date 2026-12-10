"""Registered finite-start transfer to hypersurfaces of fixed photon density."""

from math import exp, hypot, log

from experiments import compensated_neutrino_transfer as neutrinos
from experiments.finite_abundance_matching import rk_step

START = -log(4)
COLUMNS = ((1, 0), (0, 1))


def derivative(time, state, fraction):
    fluid = state[:-2]
    curvature, clock_integral = state[-2:]
    _, radiation, _, _, excess, kr = neutrinos.background(time)
    psi = fluid[6] - 6 * fraction * fluid[7] / kr**2
    # Both readouts are scaled by alpha_zero. The clock accumulator also
    # carries H and the negative initial event displacement.
    curvature_rate = -radiation * kr**2 * fluid[3] / 3 - 10 * curvature
    clock_rate = psi + (excess - 12) * clock_integral
    return (*neutrinos.evolution(time, fluid, fraction), curvature_rate, clock_rate)


def trajectory(column, fraction, ell_max, steps):
    _, radiation, ratio, _, _, _ = neutrinos.background(START)
    dark_v, y = column
    dark_d = y - 4 * dark_v
    density = -ratio * dark_d / (3 * radiation)
    velocity = -ratio * dark_v / (4 * radiation)
    state = (dark_d, dark_v, density, velocity, density, velocity, 0, 0,
             *(0 for _ in range(ell_max - 2)), density / 4, -density / 4)
    sample = []
    step = -START / steps
    for i in range(steps + 1):
        time = START + step * i
        if i % (steps // 256) == 0:
            curvature = state[2] / 4 - state[6]
            elapsed = state[2] / 4 + state[-1]
            _, _, residual = neutrinos.evolution(time, state[:-2], fraction, readout=True)
            if max(abs(state[-2] - curvature), abs(residual)) >= 1e-8:
                raise ArithmeticError("Photon continuity or Einstein constraint failed")
            sample.append((curvature, elapsed))
        if i < steps:
            state = rk_step(derivative, time, step, state, fraction)
    if sample[0][1] != 0:
        raise ArithmeticError("Initial clock reading differs from zero")
    return sample


def compare(column):
    trajectories = []
    for fraction in (0.4, 0):
        fine = trajectory(column, fraction, 12, 2048)
        for ell, steps in ((12, 1024), (8, 2048)):
            alternate = trajectory(column, fraction, ell, steps)
            errors = neutrinos.differences(fine, alternate)
            print(f"fraction {fraction}, lmax {ell}, steps {steps}, refinement {errors}")
            if max(errors) >= 1e-8:
                raise ArithmeticError("Registered event refinement failed")
        trajectories.append(fine)
    return [tuple(a - b for a, b in zip(first, second))
            for first, second in zip(*trajectories)]


def report(samples):
    for output, label in enumerate(("curvature", "elapsed time")):
        i = max(range(len(samples)), key=lambda j: abs(samples[j][output]))
        scale = exp(START * (1 - i / 256))
        print(f"{label}: max {abs(samples[i][output]):.12g} at a={scale:.12g}, "
              f"final {samples[-1][output]:.12g}")


if __name__ == "__main__":
    basis = []
    for column in COLUMNS:
        print(f"Launch {column}")
        basis.append(compare(column))
        report(basis[-1])
    print("Euclidean unit ball (unsigned endpoints)")
    report([tuple(hypot(a, b) for a, b in zip(first, second))
            for first, second in zip(*basis)])
