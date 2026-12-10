"""Regular growing mode with independent radiation continuity and Einstein momentum."""

import math

import numpy as np
from scipy.integrate import solve_ivp


def evolve(k_final, x_final, radiation_ratio, start):
    def background(log_a):
        a = math.exp(log_a)
        x = x_final * a**6
        rest_sound = 1 / (1 + x)
        ratio = radiation_ratio * a**4 * math.sqrt(rest_sound)
        fraction = ratio / (1 + ratio)
        enthalpy = 3 * fraction * x * rest_sound
        expansion = 2 * fraction - enthalpy / 2
        k2 = (1 - fraction) * (k_final * a)**2
        return rest_sound, fraction, enthalpy, expansion, k2

    def derivatives(log_a, state):
        density, velocity, photon, flow, potential = state
        sound, fraction, enthalpy, expansion, k2 = background(log_a)
        slope = -potential + 2 * (1 - fraction) * flow + enthalpy * velocity / 2
        dark_rest = density + 3 * velocity
        return [
            -k2 * velocity - 12 * sound * dark_rest + 3 * slope,
            (-2 + expansion) * velocity + sound * dark_rest + potential,
            -4 * k2 * flow / 3 + 4 * slope,
            (-1 + expansion) * flow + photon / 4 + potential,
            slope,
        ]

    # Normalize the asymptotic potential to one. Select the radiation density
    # from the Hamiltonian constraint at finite launch to check both constraints.
    log_start = math.log(start)
    _, fraction, enthalpy, _, k2 = background(log_start)
    density, velocity, flow, potential = -1.5, 0.5, 0.5, 1.0
    momentum = 2 * (1 - fraction) * flow + enthalpy * velocity / 2
    photon = (-2 * (k2 * potential + 3 * momentum) - enthalpy * density) / (3 * (1 - fraction))
    initial = [density, velocity, photon, flow, potential]
    times = np.linspace(log_start, 0, 201)
    sol = solve_ivp(derivatives, (log_start, 0), initial, t_eval=times,
                    method="DOP853", max_step=0.05, rtol=2e-12, atol=2e-14)
    if not sol.success:
        raise RuntimeError(sol.message)
    density, velocity, photon, flow, potential = sol.y
    rest = density + 3 * velocity
    a = np.exp(times)
    budget = 0.4 * ((k_final * a)**2 + 12 * radiation_ratio * a**4)
    if not np.all(np.abs(rest) <= budget + 1e-10):
        index = np.argmax(np.abs(rest) - budget)
        raise ArithmeticError((a[index], rest[index], budget[index]))
    residuals = []
    for index, time in enumerate(times):
        _, fraction, enthalpy, _, k2 = background(time)
        momentum = 2 * (1 - fraction) * flow[index] + enthalpy * velocity[index] / 2
        energy = 3 * (1 - fraction) * photon[index] + enthalpy * density[index]
        residuals.append(2 * k2 * potential[index] + 6 * momentum + energy)
    return rest[-1], max(abs(value) for value in residuals)


def main():
    for k_final, x_final, radiation_ratio in [(1, 1e-4, 1e-4), (0.01, 0, 0)]:
        coarse = evolve(k_final, x_final, radiation_ratio, 1e-4)
        fine = evolve(k_final, x_final, radiation_ratio, 1e-5)
        assert abs(fine[0] - coarse[0]) < 1e-8
        assert fine[1] < 1e-8
        if radiation_ratio == 0:
            assert abs(fine[0] / k_final**2 + 0.06) < 1e-5
        print(f"k_r={k_final:g}  rest/phi={fine[0]:.10g}  "
              f"constraint={fine[1]:.3g}  launch difference={abs(fine[0] - coarse[0]):.3g}")


if __name__ == "__main__":
    main()
