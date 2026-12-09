"""Radiation-era local scalar diagnostics, in natural units; no validation data."""
from math import pi, sqrt


def diagnostic(density_plateau, transition_ratio, radiation_hubble):
    """Inputs are early dark density in eV^4, (1-y0)/y0, and H_r in eV."""
    if min(density_plateau, transition_ratio, radiation_hubble) <= 0:
        raise ValueError("The diagnostic assumes positive density and a rolling branch.")
    derivative_energy = (30 * pi * density_plateau) ** 0.25
    # The canonical fourth potential derivative scales as a^-14.
    quartic_amplitude = 216 * radiation_hubble**4 / (density_plateau * transition_ratio)
    return derivative_energy, (quartic_amplitude / (8 * pi)) ** (1 / 14)


if __name__ == "__main__":
    # Rounded reference scales, deliberately independent of a thermal likelihood.
    energy, scale_factor = diagnostic(2.72e-11, 0.178, 1.38e-35)
    print(f"Derivative quadrupole plateau: {energy:.6g} eV")
    print(f"Leading |fourth potential derivative| = 8 pi at a = {scale_factor:.6g}")
