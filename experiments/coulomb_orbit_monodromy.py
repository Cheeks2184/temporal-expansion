"""Cartesian return map on a regular Coulomb material ellipse, in units T=v=1."""

import math

import numpy as np


def growing_exponent(action, eccentricity, wave_ratio, steps):
    energy = action / math.sqrt(1 + action**2)
    decay = math.sqrt(1 - energy**2)
    omega = (1 + action**2) ** -1.5
    k = wave_ratio * omega
    semimajor = energy / decay**2
    semiminor = semimajor * math.sqrt(1 - eccentricity**2)
    identity = np.eye(2)

    def generator_at(angle):
        # The eccentric angle has a regular time Jacobian at both turning points.
        cosine, sine = math.cos(angle), math.sin(angle)
        position = np.array([semimajor * (cosine - eccentricity), semiminor * sine])
        radius = semimajor * (1 - eccentricity * cosine)
        momentum = decay / radius * np.array([-semimajor * sine, semiminor * cosine])
        kinetic_energy = energy + 1 / radius
        dt = (energy * radius + 1) / decay

        # Differentiate the Cartesian Hamiltonian. Only the position block
        # receives the spatial-gradient contribution on a homogeneous solution.
        mixed = np.outer(momentum, position) / (kinetic_energy**3 * radius**4)
        pp = identity / kinetic_energy - np.outer(momentum, momentum) / kinetic_energy**3
        isotropic = radius**-3 - radius**-4 / kinetic_energy
        tidal = -3 * radius**-5 + 4 * radius**-6 / kinetic_energy - radius**-8 / kinetic_energy**3
        qq = (isotropic + k**2 * kinetic_energy) * identity + tidal * np.outer(position, position)
        generator = np.block([[mixed, pp], [-qq, -mixed.T]])
        return dt * generator

    # Advance all four independent Cartesian variations by classical RK4.
    matrix = np.eye(4)
    step = 2 * math.pi / steps
    initial = generator_at(0.0)
    for index in range(steps):
        middle = generator_at((index + 0.5) * step)
        end = generator_at((index + 1) * step)
        k1 = initial @ matrix
        k2 = middle @ (matrix + 0.5 * step * k1)
        k3 = middle @ (matrix + 0.5 * step * k2)
        k4 = end @ (matrix + step * k3)
        matrix += step * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        initial = end
    multiplier = max(abs(np.linalg.eigvals(matrix)))
    return math.log(multiplier) / (2 * math.pi * wave_ratio)


if __name__ == "__main__":
    for ratio in (0.05, 0.025, 0.0125):
        for steps in (3500, 7000):
            slope = growing_exponent(1.0, 0.85, ratio, steps)
            print(f"k/omega={ratio:g} steps={steps} growth/k={slope:.8f}")
    print(f"limit={math.sqrt(1.5):.8f}")
