"""Frozen-orbit action, stress and circular stability checks for notes 280–281.

The numbers use units T=v=1. Only the Python standard library is required.
"""

import math


def eccentric_orbit(energy, angular_action, panels):
    """Integrate from periapsis to apoapsis using a regular eccentric angle."""
    decay = math.sqrt(1 - energy**2)
    center = energy / decay**2
    width = math.sqrt(center**2 - angular_action**2 / decay**2)
    action = duration = integrated_pressure = 0.0
    for index in range(panels):
        angle = math.pi * (index + 0.5) / panels
        radius = center - width * math.cos(angle)
        radial_jacobian = width * math.sin(angle)
        momentum = decay * radial_jacobian / radius
        kinetic_energy = energy + 1 / radius
        time_jacobian = kinetic_energy * radius / decay
        lagrangian = (momentum**2 + (angular_action / radius)**2) / kinetic_energy - energy
        action += momentum * radial_jacobian
        duration += time_jacobian
        integrated_pressure += lagrangian * time_jacobian
    return action / panels, integrated_pressure / duration


def circular_mode(charge, wave_number_ratio):
    """Use fixed-frequency Lagrangian derivatives to reconstruct the mode matrix."""
    radius = charge * math.sqrt(1 + charge**2)
    omega = (1 + charge**2) ** -1.5
    k = wave_number_ratio * omega
    h = math.sqrt(1 - (radius * omega)**2)
    tension = math.sqrt(1 + radius**-2)
    first = -radius**-3 / tension
    second = 3 * radius**-4 / tension - radius**-6 / tension**3
    radial_kinetic = tension / h
    phase_kinetic = tension * radius**2 / h**3
    coupling = (first * radius**2 + 2 * tension * radius) * omega / h
    coupling += tension * (radius * omega / h)**3
    curvature = -second * h + 2 * first * radius * omega**2 / h
    curvature += tension * omega**2 / h**3 + 2 / radius**3
    gap_squared = (coupling**2 / phase_kinetic - curvature) / radial_kinetic
    threshold_squared = curvature / radial_kinetic
    trace = gap_squared + (1 + h**2) * k**2
    determinant = h**2 * k**2 * (k**2 - threshold_squared)
    # Rationalized lower root avoids cancellation near the gapless endpoint.
    lower = 2 * determinant / (trace + math.sqrt(trace**2 - 4 * determinant))
    return gap_squared / omega**2, threshold_squared / omega**2, lower / omega**2


def main():
    for energy, angular_action in [(0.6, 0.5), (0.8, 0.9)]:
        expected = energy / math.sqrt(1 - energy**2) - angular_action
        for panels in (16, 32, 64):
            action, pressure = eccentric_orbit(energy, angular_action, panels)
            print(f"E={energy} L={angular_action} panels={panels} "
                  f"action error={action - expected:.3g} pressure error={pressure + energy**3:.3g}")
    gap, threshold, lower = circular_mode(1.0, 0.5)
    print(f"s=1 k/omega=0.5: gap²/omega²={gap:.8f} K²/omega²={threshold:.8f} "
          f"growth/omega={math.sqrt(-lower):.8f}")


if __name__ == "__main__":
    main()
