"""Bound fixed-endpoint ages including a thermal massive-neutrino species."""
import json
from math import exp, hypot, pi, sqrt

from .local_current import midpoint_integral
from .restricted_redshift_drift import FITS

HUBBLE_TIME_GYR = 3.08567758149e19 / (100 * 365.25 * 86400 * 1e9)
# Relativistic density of the one massive species, in physical critical-density units.
# primordial_growth.class_inputs sets T_ncdm/T_gamma, one mass and N_eff.
PHOTONS = 2.472979280861356e-5  # CLASS 3.3.4 constants at 2.7255 K
TEMP_RATIO = .71611
N_UR = 3.046 - (TEMP_RATIO / (4 / 11)**(1 / 3))**4
OMEGA_RAD = PHOTONS * (1 + (7 / 8) * (4 / 11)**(4 / 3) * N_UR)
REL_NU = PHOTONS * (7 / 8) * TEMP_RATIO**4
MASS_OVER_TEMP = .06 * 1.602176487e-19 / (1.3806504e-23 * 2.7255 * TEMP_RATIO)

# <p²>/<p>² for a zero-chemical-potential Fermi-Dirac momentum distribution.
MOMENT_RATIO = (22.5 * 1.03692775514337) * (1.5 * 1.20205690315959) / (7 * pi**4 / 120)**2


def massive_density_today():
    def integrand(q):
        return q*q * hypot(q, MASS_OVER_TEMP) / (exp(q) + 1)
    return REL_NU * midpoint_integral(integrand, 0., 48., 3072) / (7 * pi**4 / 120)


def age_bounds(params, y0, panels):
    h, baryons, cdm = params[:3]
    massive = massive_density_today()
    dark_today = h*h - baryons - cdm - massive - OMEGA_RAD
    squared_momentum = MOMENT_RATIO * REL_NU**2 / (massive - REL_NU)

    def inverse_expansion(a, upper_energy):
        # Bounds on a^4 rho_nu from the relativistic limit, convexity in
        # scale factor, and rationalizing E(a)-a E(1) for each momentum.
        neutrinos = max(REL_NU, a * massive)
        if upper_energy:
            neutrinos = a * massive + min(
                (1 - a) * REL_NU, (1 - a*a) * squared_momentum / (2*a)
            )
        dark = dark_today * a**4 / sqrt(y0 + (1 - y0) * a**6)
        return a / sqrt(OMEGA_RAD + (baryons + cdm) * a + neutrinos + dark)

    return tuple(
        HUBBLE_TIME_GYR * midpoint_integral(
            lambda a: inverse_expansion(a, upper_energy), 0, 1, panels
        )
        for upper_energy in (True, False)
    )


def main():
    models = json.loads(FITS.read_text())["sets"]["refined"]["models"]
    for name in ("vacuum", "induced"):
        params = models[name]["params"]
        y0 = 1.0 if name == "vacuum" else params[6]
        for panels in (32768, 65536):
            lo, hi = age_bounds(params, y0, panels)
            print(f"{name} n={panels}: {lo:.8f} to {hi:.8f} Gyr")
        # Approximate historical error budget, not a sampled stellar likelihood.
        loss = (max(0.0, 14.46 - (lo + hi) / 2) / .80)**2
        print(f"illustrative one-sided loss {loss:.6f}")


if __name__ == "__main__":
    main()
