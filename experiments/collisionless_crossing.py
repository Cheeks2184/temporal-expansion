"""Einstein–Boltzmann monopole at the rolling speed crossing (note 303).

Run with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. The massless hierarchy
uses the (-i)^l (2l+1) convention. Its first moment is theta_r / k.
"""

import cmath
import math

import numpy as np

from experiments.rolling_sound_crossing import advance, background


def susceptibility(speed):
    """Retarded monopole per Weyl drive for an interior streaming speed."""
    return -1 + speed * math.atanh(speed) - 0.5j * math.pi * speed


def integrate(k, steps, last_moment):
    width = k**(-2/5)
    timestep = 2 * width / steps

    def expansion(state):
        scale, = state
        return (scale * background(scale)[1],)

    initial = (1.0,)
    for _ in range(steps // 2):
        initial = advance(expansion, initial, -timestep)
    scale, = initial
    # Scalar background, dark comoving density and velocity, then Y_0 ... Y_L.
    state = np.zeros(last_moment + 4, dtype=complex)
    state[:3] = (scale, 1, 1j * math.sqrt(background(scale)[0]))
    ell = np.arange(2, last_moment)
    lower = k * ell / (2*ell + 1)
    upper = k * (ell + 1) / (2*ell + 1)

    def constraints(state):
        scale = state[0].real
        c2, hubble, dark, radiation = background(scale)
        density, velocity = state[3:5]
        phi = -(dark*state[1] + radiation*(density + 3*hubble*velocity/k)) / (k*k + 3*radiation)
        slip = 2*radiation*state[5] / (k*k)
        return c2, hubble, radiation, phi, slip

    def rhs(state):
        c2, hubble, radiation, phi, slip = constraints(state)
        psi = phi - slip
        scale, density, velocity = state[:3]
        y = state[3:]
        rate = np.empty_like(state)
        rate[0] = scale * hubble
        rate[1] = -k*velocity - 9*hubble*c2*density + 3*radiation*(y[1] - velocity)/k
        rate[2] = k*c2*density - hubble*velocity + k*psi
        dy = rate[3:]
        dy[0] = -k*y[1]
        dy[1] = k*((y[0] - 2*y[2])/3 + phi + psi)
        dy[2:-1] = lower*y[1:-2] - upper*y[3:]
        # Zero the next moment beyond the light-travel range; test by doubling L.
        dy[-1] = k * last_moment / (2*last_moment + 1) * y[-2]
        return rate

    for _ in range(steps):
        first = rhs(state)
        second = rhs(state + timestep*first/2)
        third = rhs(state + timestep*second/2)
        fourth = rhs(state + timestep*third)
        state += timestep*(first + 2*second + 2*third + fourth)/6

    c2, _, _, phi, slip = constraints(state)
    drive = 2*phi - slip
    return state[3]/(3*drive), slip/phi, math.sqrt(c2), state[3]/3


def main():
    for k in (512, 2048, 8192):
        width = k**(-2/5)
        steps = 2 * math.ceil(20*k*width)
        last_moment = math.ceil(2*k*width) + 16
        coarse = integrate(k, steps, last_moment)[0]
        time_refined = integrate(k, 2*steps, last_moment)[0]
        ratio, slip, speed, curvature = integrate(k, 2*steps, 2*last_moment)
        expected = susceptibility(speed)
        print(f"k={k} steps={2*steps} L={2*last_moment} c_exit={speed:.9f} "
              f"ratio={ratio:.9g} phase={cmath.phase(ratio):.9f} "
              f"chi={expected:.9g} error={abs(ratio-expected)/abs(ratio):.5g} "
              f"time_change={abs(time_refined-coarse)/abs(time_refined):.3g} "
              f"angular_change={abs(ratio-time_refined)/abs(ratio):.3g} "
              f"slip/phi={slip:.8g} abs_zeta={abs(curvature):.9g}")


if __name__ == "__main__":
    main()
