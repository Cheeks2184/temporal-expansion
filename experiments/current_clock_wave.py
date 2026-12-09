"""Floquet test of a mobile carrier coupled to a coherent soft clock. Requires NumPy."""
from math import cos, log, pi, sin, sqrt
import numpy as np

from experiments.microscopic_volume_clocks import oscillator_roots


def monodromy(fraction, wave_ratio, steps, phase):
    # Units and orbit are fixed by predictions/current-clock-wave.md.
    pin, field, enthalpy, sound_sq = 0.25, 1., 1., 1/3
    soft, _, _ = oscillator_roots(field, pin)
    ellipticity = field*soft/(1-soft**2)
    amplitude = sqrt(4*fraction*enthalpy /
                     (soft**2+pin**2+ellipticity**2*(1+soft**2)))
    p = wave_ratio*soft
    dt = 2*pi/(soft*steps)

    # Use cosine fields and a sine longitudinal displacement. The constant
    # three-momentum here is a perturbation wave vector, not a background mode.
    base = np.zeros((6, 6))
    base[:3, 3:] = np.eye(3)
    base[3, 0], base[4, 1], base[5, 2] = -(pin**2+p*p), -(1+p*p), -sound_sq*p*p
    base[3, 4], base[4, 3] = -field, field

    def generator(angle):
        udot = -amplitude*soft*sin(angle)
        vdot = -ellipticity*amplitude*soft*cos(angle)
        matrix = base.copy()
        matrix[3, 2], matrix[4, 2] = field*p*vdot, -field*p*udot
        matrix[5, 0], matrix[5, 1] = matrix[3, 2]/enthalpy, matrix[4, 2]/enthalpy
        return matrix

    flow = np.eye(6)
    start = generator(phase)
    for i in range(steps):
        middle = generator(phase + (i+0.5)*2*pi/steps)
        end = generator(phase + (i+1)*2*pi/steps)
        k1 = start @ flow
        k2 = middle @ (flow + dt*k1/2)
        k3 = middle @ (flow + dt*k2/2)
        k4 = end @ (flow + dt*k3)
        flow += dt*(k1 + 2*k2 + 2*k3 + k4)/6
        start = end

    # P_U = Udot+B W, P_W=Wdot, P_xi=h xidot. The canonical two-form
    # provides a check independent of the determinant and spectral radius.
    momentum = np.eye(6)
    momentum[3, 1], momentum[5, 5] = field, enthalpy
    canonical = momentum @ flow @ np.linalg.inv(momentum)
    form = np.zeros((6, 6))
    form[:3, 3:], form[3:, :3] = np.eye(3), -np.eye(3)
    multipliers = np.linalg.eigvals(canonical)
    pairing = max(min(abs(value*multipliers-1)) for value in multipliers)
    return (log(max(abs(multipliers))), abs(np.linalg.det(canonical)-1),
            np.max(abs(canonical.T @ form @ canonical-form)), pairing)


def main():
    print("energy/h  p/soft   log radius   refinement   phase change  determinant   symplectic   pairing")
    for fraction in (0., 0.02, 0.20):
        for ratio in (0., 0.05, 0.10, 0.20):
            coarse = monodromy(fraction, ratio, 1024, 0.)
            fine = monodromy(fraction, ratio, 2048, 0.)
            shifted = monodromy(fraction, ratio, 2048, pi/2)
            change = abs(fine[0]-coarse[0])
            phase_change = abs(shifted[0]-fine[0])
            print(f"{fraction:8.2f} {ratio:7.2f} {fine[0]:12.8f} {change:12.3g} "
                  f"{phase_change:12.3g} {fine[1]:12.3g} {fine[2]:12.3g} {fine[3]:9.3g}")
            assert max(change, phase_change, *coarse[1:], *fine[1:], *shifted[1:]) < 1e-5
            if fraction == 0 or ratio == 0:
                assert abs(fine[0]) < 1e-5
            else:
                # Preserve the accepted decision for these exact registered cases.
                assert fine[0] > 0.001


if __name__ == "__main__":
    main()
