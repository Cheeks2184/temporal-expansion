"""Independent LV2/P3 replay. Uses numpy only, with no project imports."""

from math import pi

import numpy as np


def sources(a, matter, y):
    dust = matter / a**3
    den = y + (1 - y) * a**6
    rho = (1 - matter) / np.sqrt(den)
    sound = y / den
    return dust, rho * (1 - sound), sound, a * np.sqrt(dust + rho)


def rate(a, contrasts, ksq, matter, y):
    # Eliminate the potential with the constraint on each slice. Follow
    # both species in their own comoving densities, and their two velocities.
    dm, dd, um, ud = contrasts
    dust, h, sound, hubble = sources(a, matter, y)
    gravity = 1.5 * a**2
    phi = -gravity * (dust * dm + h * dd) / ksq
    slip = ud - um
    return np.array([
        -ksq * um + 3 * gravity * h * slip,
        -9 * hubble * sound * dd - ksq * ud - 3 * gravity * dust * slip,
        phi - hubble * um,
        phi - hubble * ud + sound * dd,
    ]), a * hubble


def march(rhs, state, span, steps):
    step = span / steps
    for index in range(steps):
        x = index * step
        p = rhs(x, state)
        q = rhs(x + step / 2, state + step * p / 2)
        r = rhs(x + step / 2, state + step * q / 2)
        s = rhs(x + step, state + step * r)
        state = state + step * (p + 2 * q + 2 * r + s) / 6
    return state


def tide():
    ksq = np.array([10, 50, 100])**2
    matter, y = 0.30711, 0.80812
    state = np.zeros(13)
    state[:3] = 1
    state[-1] = 1

    def rhs(_, values):
        a = values[-1]
        fluid, a_prime = rate(a, values[:-1].reshape(4, 3), ksq, matter, y)
        return np.append(fluid.ravel(), a_prime) / a

    dt = 5e-5
    values = march(rhs, state, dt, 24)
    dust, h, _, _ = sources(values[-1], matter, y)
    return h * values[3:6] / (dust * values[:3] * dt**2)


def path(k0, matter, y, steps):
    a0 = 0.95
    length = pi / k0
    # Resolve cos^8 on a full period and retain each signed 3D harmonic.
    # The coefficient of the constant does not contribute to a Hessian.
    grid = 2 * pi * np.arange(32) / 32
    coeff = np.fft.fft(np.cos(grid / 2)**8).real / len(grid)
    nx, ny, nz = np.indices((9, 9, 9)).reshape(3, -1) - 4
    select = (nx != 0) | (ny != 0) | (nz != 0)
    nx, ny, nz = nx[select], ny[select], nz[select]
    nsq, groups = np.unique(nx**2 + ny**2 + nz**2, return_inverse=True)
    ksq = k0**2 * nsq
    n = len(nsq)
    # Normalize via the spectral central Laplacian, without inserting its
    # known value 6 by hand. The same physical dust excess fixes both depths.
    product = coeff[nx] * coeff[ny] * coeff[nz]
    lap = np.dot(ksq[groups], product)
    depth = 1.5 * a0**2 * (1e-4 * 0.30711 / a0**3) / lap
    phi0 = -depth * product
    dust0, _, _, _ = sources(a0, matter, y)
    values = np.zeros(4*n + 3)
    values[:n] = -ksq / (1.5 * a0**2 * dust0)
    values[-3] = a0

    def rhs(chi, state):
        a = state[-3]
        dm, dd, _, _ = fluids = state[:-3].reshape(4, n)
        fluid_rate, a_prime = rate(a, fluids, ksq, matter, y)
        dust, h, _, _ = sources(a, matter, y)
        # The observer sits at the end: impact coordinate varies by R times
        # the observed angle. Angular derivatives bring R^2 into the kernel.
        R = length - chi
        phase = nx * pi / 6 + nz * k0 * (chi - length/2)
        angular = -((R*k0*nx)**2 - (R*k0*ny)**2)
        lens = (chi / (length*R) if R else 0) * angular * np.cos(phase) * phi0
        poisson = -1.5 * a**2 / ksq
        g_m = np.dot(lens, (poisson * dust * dm)[groups])
        g_d = np.dot(lens, (poisson * h * dd)[groups])
        return np.r_[fluid_rate.ravel(), a_prime, g_m, g_d]

    final = march(rhs, values, length, steps)
    gm, gd = final[-2:]
    return gm + gd, gm, gd / gm


if __name__ == "__main__":
    print("Proper-time coefficients", tide())
    for size in (100, 200):
        for name, pair in [("rolling", (0.30711, 0.80812)), ("vacuum", (0.30605, 1))]:
            for steps in (128, 256):
                print(size, name, steps, *path(size, *pair, steps))
