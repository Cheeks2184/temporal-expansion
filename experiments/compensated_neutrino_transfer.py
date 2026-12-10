"""Reproduce the registered finite-start perfect-photon and neutrino columns.

All ordinary radiation and metric components are divided by the instantaneous
alpha_zero. Dark density and velocity use the normalization of note 409.
"""
from math import exp, log, sqrt

from experiments import finite_abundance_matching as ideal


def background(time):
    a = exp(time)
    x = 1e-4 * a**6
    plateau = 1e-4 * a**4
    speed = 1 / (1 + x)
    radiation_fraction = 1 / (1 + plateau * sqrt(speed))
    ratio = radiation_fraction * speed**1.5
    alpha_zero = 3 * plateau * x
    excess = plateau * sqrt(speed) * radiation_fraction * (2 - 1.5 * x * speed)
    return speed, radiation_fraction, ratio, alpha_zero, excess, 2 * a


def evolution(time, state, fraction, readout=False):
    dark_d, dark_v, photon_d, photon_v, nu_d, nu_v, phi, shear, *higher = state
    speed, radiation, ratio, alpha_zero, excess, rad_horizon = background(time)
    horizon_sq = rad_horizon**2 * radiation
    horizon = sqrt(horizon_sq)
    # The shear constraint coefficient simplifies exactly when k is expressed
    # in units of the radiation-only Hubble rate. Its logarithmic rate is -2.
    shear_weight = 6 * fraction / rad_horizon**2
    psi = phi - shear_weight * shear
    rad_v = (1 - fraction) * photon_v + fraction * nu_v
    phi_rate = -psi + 2 * radiation * rad_v + ratio * dark_v / 2
    shear_rate = 4 * horizon_sq * nu_v / 15 - 3 * horizon * higher[0] / 10

    if readout:
        rad_d = (1 - fraction) * photon_d + fraction * nu_d
        comoving_density = radiation * (rad_d + 4 * rad_v) + ratio * (dark_d / 3 + dark_v)
        constraint_phi = -1.5 * comoving_density / horizon_sq
        weyl = (phi + psi) / 2
        weyl_rate = phi_rate - shear_weight * (shear_rate - 2 * shear) / 2
        return weyl, weyl_rate, phi - constraint_phi

    # Low moments use fluid velocity and shear; the higher hierarchy uses
    # brightness F_l with F_2=2 sigma. The omitted last moment is zero.
    moments = [2 * shear, *higher, 0.0]
    derivatives = []
    for index, moment in enumerate(higher):
        ell = index + 3
        streaming = (ell * moments[index] - (ell + 1) * moments[index + 2]) / (2 * ell + 1)
        derivatives.append(horizon * streaming - 10 * moment)
    return (
        -12 * speed * dark_d - (36 * speed + horizon_sq) * dark_v + 3 * alpha_zero * phi_rate,
        (-2 + excess + 3 * speed) * dark_v + speed * dark_d + alpha_zero * psi,
        -4 * horizon_sq * photon_v / 3 + 4 * phi_rate - 10 * photon_d,
        (-11 + excess) * photon_v + photon_d / 4 + psi,
        -4 * horizon_sq * nu_v / 3 + 4 * phi_rate - 10 * nu_d,
        (-11 + excess) * nu_v + nu_d / 4 - shear + psi,
        phi_rate - 10 * phi,
        shear_rate - 10 * shear, *derivatives,
    )


def trajectory(column, fraction, ell_max, steps):
    time_start = -log(4)
    step = -time_start / steps
    _, radiation, ratio, _, _, _ = background(time_start)
    dark_v, y = column
    dark_d = y - 4 * dark_v
    rad_d = -ratio * dark_d / (3 * radiation)
    rad_v = -ratio * dark_v / (4 * radiation)
    state = (dark_d, dark_v, rad_d, rad_v, rad_d, rad_v, 0, 0, *(0 for _ in range(ell_max - 2)))
    sample = []
    for index in range(steps + 1):
        time = time_start + step * index
        if index % (steps // 256) == 0:
            sample.append(evolution(time, state, fraction, readout=True))
        if index == steps:
            break
        state = ideal.rk_step(evolution, time, step, state, fraction)
    if abs(sample[0][1] - fraction * ratio * dark_v / 5) > 1e-12:
        raise ArithmeticError("Initial Weyl rate differs from the shear constraint")
    return sample


def ideal_trajectory(column, steps):
    v, y = column
    state = (y - 4*v, v, 0, 0)
    step = log(4) / steps
    sample = []
    for index in range(steps + 1):
        if index % (steps // 256) == 0:
            sample.append(state[2:])
        if index < steps:
            state = ideal.rk_step(ideal.derivative, -log(4) + index * step, step, state, True)
    return sample


def differences(first, second):
    return tuple(max(abs(a[i] - b[i]) for a, b in zip(first, second)) for i in (0, 1))


if __name__ == "__main__":
    for launch in ((1, 0), (0, 1)):
        fine = trajectory(launch, 0.4, 12, 2048)
        coarse = trajectory(launch, 0.4, 12, 1024)
        lower = trajectory(launch, 0.4, 8, 2048)
        photons = trajectory(launch, 0, 12, 2048)
        reference = ideal_trajectory(launch, 2048)
        residual = max(abs(point[2]) for run in (fine, coarse, lower, photons) for point in run)
        controls = (residual, *differences(fine, lower), *differences(fine, coarse),
                    *differences(photons, reference))
        print(f"{launch} max differences {differences(fine, reference)}, endpoint {fine[-1][:2]}")
        print(f"constraint, hierarchy, step and photon checks: {controls}")
        if max(controls) > 1e-8:
            raise ArithmeticError("Registered numerical control failed")
