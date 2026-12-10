"""Smooth plane-symmetric Einstein, radiation and fixed-winding clock evolution."""

from math import ceil, pi, sqrt

import numpy as np

H0 = sqrt((3 + sqrt(2)) / 3)
END = 1 / (H0 * sqrt(2))


def gradient(field, dx):
    return (np.roll(field, 2) - 8 * np.roll(field, 1)
            + 8 * np.roll(field, -1) - np.roll(field, -2)) / (12 * dx)


def material(state):
    longitudinal, transverse, u, v, log_s, energy, flux = state
    s = np.exp(log_s)
    volume = np.exp(longitudinal + 2 * transverse)
    lapse = np.hypot(1, s)
    multiplier = -2 / np.mean(volume * lapse**2 / s)
    rho = -multiplier * lapse / s
    pressure = multiplier * s / lapse
    if np.any(energy <= abs(flux)) or not np.isfinite(state).all():
        raise ArithmeticError("Radiation outside its timelike domain or nonfinite state")
    p_rad = (np.sqrt(4 * energy**2 - 3 * flux**2) - energy) / 3
    stress_x = p_rad + flux**2 / (energy + p_rad)
    return s, volume, lapse, rho, pressure, p_rad, stress_x


def fields(state, dx, *, observe=False):
    longitudinal, transverse, u, v, _, energy, flux = state
    s, volume, lapse, rho, pressure, p_rad, stress_x = material(state)
    theta = u + 2 * v
    def proper_gradient(field):
        return np.exp(-longitudinal) * gradient(field, dx)
    q = proper_gradient(transverse)
    dq = proper_gradient(q)
    if observe:
        hamiltonian = -2*dq - 3*q*q + 2*u*v + v*v - energy - rho
        momentum = 2 * (proper_gradient(v) + q * (v - u)) - flux
        tide = (-dq + v*(u - v) - (stress_x - p_rad)/2) / H0**2
        jac = 1 / s
        return np.array([jac.min(), jac.max(), volume.min(), volume.max(),
                         np.max(abs(flux) / energy), tide.min(), tide.max(),
                         np.max(abs(hamiltonian))/H0**2, np.max(abs(momentum))/H0**2,
                         abs(np.mean(volume*s) - 1), lapse.min(), lapse.max()])

    dn = proper_gradient(lapse)
    # Integrated winding fixes the logarithmic multiplier rate at each clock time.
    rate = -2 * np.mean(s*volume*lapse*theta) / np.mean(s*volume*lapse**2)
    # Radiation is trace-free. The other stress term is common to the two axes.
    common = (rho - pressure) / 2
    du = proper_gradient(dn) + lapse * (2*(dq + q*q) - theta*u + common + stress_x)
    dv = q*dn + lapse * (dq + 2*q*q - theta*v + common + p_rad)
    de = -lapse * (proper_gradient(flux) + 2*q*flux + u*stress_x
                   + 2*v*p_rad + theta*energy) - 2*dn*flux
    dj = (-lapse * (proper_gradient(stress_x) + 2*q*(stress_x - p_rad)
                    + (theta + u)*flux) - (energy + stress_x)*dn)
    return np.array([lapse*u, lapse*v, du, dv, lapse**2*rate + lapse*theta, de, dj])


def initial(n, packet):
    x = np.arange(n) * (2*pi/n)
    c, sn = np.cos(x), np.sin(x)
    h = (1 + c) / 2
    profile = c*h**4 - 2*sn**2*h**3
    slope = -sn*h**4 - 6*sn*c*h**3 + 3*sn**3*h**2
    s = 1 + packet*0.08*profile
    v = H0 * (1 + packet*0.02*profile)
    u = (3*H0**2 - v**2) / (2*v)
    lapse = np.hypot(1, s)
    rho = (2 / np.mean(lapse**2/s)) * lapse/s
    return np.array([np.zeros(n), np.zeros(n), u, v, np.log(s),
                     3*H0**2 - rho, packet*0.04*H0*slope])


def evolve(n, packet):
    dx = 2*pi/n
    substeps = ceil(END / (64 * 0.1 * dx))
    step = END / (64 * substeps)
    state = initial(n, packet)
    rows, homogeneous_error = [], 0
    for i in range(65):
        rows.append(fields(state, dx, observe=True))
        if not packet:
            volume = np.exp(state[0] + 2*state[1])
            rho_exact = 2 / np.sqrt(1 + volume**2)
            rad_exact = 3 * volume**(-4/3)
            friedmann = np.sqrt((rad_exact + rho_exact)/3)
            homogeneous_error = max(homogeneous_error,
                                     np.max(abs(state[2]/friedmann - 1)),
                                     np.max(abs(state[3]/friedmann - 1)),
                                     np.max(abs(state[5]/rad_exact - 1)))
        if i < 64:
            for _ in range(substeps):
                k1 = fields(state, dx)
                k2 = fields(state + step*k1/2, dx)
                k3 = fields(state + step*k2/2, dx)
                k4 = fields(state + step*k3, dx)
                state += step * (k1 + 2*k2 + 2*k3 + k4) / 6
    return np.array(rows), homogeneous_error


def replay():
    runs = []
    for n in (64, 128, 256):
        _, control = evolve(n, False)
        rows, _ = evolve(n, True)
        runs.append(rows)
        print(n, "homogeneous error", control, "constraints H, M, W", rows[:, 7:10].max(axis=0))
        print("last jacobian, volume, tilt, tides, constraints, lapse", rows[-1])
        print("first H,M,W failures at sample indices",
              [np.flatnonzero(rows[:, col] >= tol)[:1].tolist()
               for col, tol in ((7, 1e-4), (8, 1e-4), (9, 1e-7))])
        if control >= 1e-6:
            print("Homogeneous control failed")
    for low, high in zip(runs, runs[1:]):
        print("sampled extrema refinement", np.max(abs(low[:, :7] - high[:, :7]), axis=0))
    return runs


if __name__ == "__main__":
    np.set_printoptions(precision=10)
    replay()
