"""Registered weak shear from one evolved, compensated periodic dust packet."""

from math import comb, cos, pi

import numpy as np

from experiments.conserved_local_tide import background, conformal_rhs
from experiments.restricted_eg import CALIBRATIONS


def packet(k0, potential_depth):
    # Group the finite real Fourier sum by transfer eigenvalue and axial phase.
    orders = np.arange(1, 49)
    screen = np.zeros((5, len(orders)))
    factors = {i: comb(8, i + 4) / 256 for i in range(-4, 5)}
    for i, fx in factors.items():
        for j, fy in factors.items():
            for l, fz in factors.items():
                norm = i*i + j*j + l*l
                if i*i == j*j:
                    continue
                screen[abs(l), norm-1] += (potential_depth * k0**2 * (i*i - j*j)
                                           * fx * fy * fz * cos(2*pi*i/12))
    return k0 * np.sqrt(orders), screen


def run(matter, y, k0, intervals):
    initial = 0.95
    dust_i, _, _, _ = background(initial, matter, y)
    # At the center, Laplacian(-U F)=6 k0² U for F=product of cos^8.
    # Hold the absolute overdensity, box and a_i fixed across cosmologies.
    central_excess = 1e-4 * CALIBRATIONS["shared"][1][0] / initial**3
    depth = 1.5 * initial**2 * central_excess / (6 * k0**2)
    k, screen = packet(k0, depth)
    zeros = np.zeros_like(k)
    state = (initial, np.ones_like(k), -k**2 / (1.5 * initial**2 * dust_i),
             zeros, zeros, zeros)
    path = pi / k0
    step = path / intervals
    integrals = np.zeros(3)

    def shift(values, rate, interval):
        return tuple(x + interval * dx for x, dx in zip(values, rate))

    for index in range(intervals + 1):
        distance = index * step
        a, potential, delta_m, u_m, d, u = state
        dust, enthalpy, _, hubble = background(a, matter, y)
        factor = -1.5 * a**2 / k**2
        ordinary = factor * dust * (delta_m + 3 * hubble * u_m)
        dark = factor * enthalpy * (d + 3 * hubble * u)
        # Cartesian screen basis on the unperturbed ray; scalar slip is zero.
        phase = k0 * (distance - path / 2)
        window = np.cos(np.arange(5) * phase) @ screen
        jacobi_weight = distance * (path - distance) / path
        simpson = 4 if index % 2 else 2
        if index in (0, intervals):
            simpson = 1
        integrals += (simpson * step / 3 * jacobi_weight
                      * (np.array([potential, ordinary, dark]) @ window))
        if index == intervals:
            break
        r1 = conformal_rhs(state, matter, y, k)
        r2 = conformal_rhs(shift(state, r1, step/2), matter, y, k)
        r3 = conformal_rhs(shift(state, r2, step/2), matter, y, k)
        r4 = conformal_rhs(shift(state, r3, step), matter, y, k)
        state = tuple(x + step * (i + 2*j + 2*l + m)/6
                      for x, i, j, l, m in zip(state, r1, r2, r3, r4))
    total, ordinary, dark = integrals
    if abs(ordinary) <= 1e-14:
        raise ArithmeticError("Dust reference shear too small")
    excess = (total - ordinary) / ordinary
    mismatch = abs(excess - dark / ordinary)
    if mismatch >= 1e-8:
        raise ArithmeticError("Line-of-sight Einstein constraint failed")
    return total, ordinary, excess, mismatch, state[0]


def main():
    for k0 in (100, 200):
        for name, pair in zip(("vacuum", "rolling"), CALIBRATIONS["shared"]):
            coarse = run(*pair, k0, 256)
            fine = run(*pair, k0, 512)
            correction = abs(coarse[2] - fine[2])
            print(f"{name} k0={k0} total={fine[0]:+.11e} dust={fine[1]:+.11e} "
                  f"excess={fine[2]:+.9e} refinement={correction:.3e} "
                  f"constraint={max(coarse[3], fine[3]):.3e} final a={fine[4]:.8f}")
            if correction >= 1e-8:
                raise ArithmeticError("Time and path resolution failed")
            if name == "vacuum":
                if max(abs(coarse[2]), abs(fine[2])) >= 1e-9:
                    raise ArithmeticError("Vacuum residual failed")
            elif abs(fine[2]) <= 10 * max(1e-9, correction, coarse[3], fine[3]):
                raise ArithmeticError("Rolling response numerically unresolved")


if __name__ == "__main__":
    main()
