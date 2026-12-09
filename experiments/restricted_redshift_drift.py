"""Twenty-year fixed-endpoint redshift drift under the published five-bin design."""
import json
from math import sqrt
from pathlib import Path

FITS = Path(__file__).resolve().parents[1] / "data/induced-primary-fits.json"
# c in cm/s, 100 km/s/Mpc in s^-1, and twenty Julian years.
VELOCITY_SCALE = 2.99792458e10 * (100 / 3.08567758149e19) * (20 * 365.25 * 86400)
OMEGA_NU = 0.000644866570625114
OMEGA_RAD = 2.47298e-5 * (1 + 7 / 8 * (4 / 11) ** (4 / 3) * (2 * 3.044 / 3))


def expansion_rate(params, y0, z):
    """Late-time H(z) in km/s/Mpc under the archived dust-limit neutrino convention."""
    h, baryons, cdm = params[:3]
    matter = baryons + cdm + OMEGA_NU
    dark = h**2 - matter - OMEGA_RAD
    ratio = 1 + z
    dark_growth = 1 / sqrt(y0 + (1 - y0) / ratio**6)
    return 100 * sqrt(matter * ratio**3 + OMEGA_RAD * ratio**4 + dark * dark_growth)


def velocity(params, y0, z):
    return VELOCITY_SCALE * (params[0] - expansion_rate(params, y0, z) / (100 * (1 + z)))


def forecast():
    models = json.loads(FITS.read_text())["sets"]["refined"]["models"]
    vacuum, induced = (models[name]["params"] for name in ("vacuum", "induced"))
    rows = []
    for z in (2.0, 2.5, 3.0, 3.5, 4.5):
        exponent = 1.7 if z <= 4 else 0.9
        sigma = 1.35 * (2370 / 3000) * sqrt(30 / 6) * ((1 + z) / 5) ** -exponent
        baseline = velocity(vacuum, 1.0, z)
        candidate = velocity(induced, induced[6], z)
        rows.append((z, baseline, candidate, candidate - baseline, sigma))
    weighted_mean = sum(d / s**2 for _, _, _, d, s in rows) / sum(1 / s**2 for *_, s in rows)
    fixed = sqrt(sum((d / s) ** 2 for _, _, _, d, s in rows))
    profiled = sqrt(sum(((d - weighted_mean) / s) ** 2 for _, _, _, d, s in rows))
    return rows, weighted_mean, fixed, profiled


if __name__ == "__main__":
    bins, offset, absolute, relative = forecast()
    print("z       vacuum     induced    difference  sigma (cm/s)")
    for row in bins:
        print(" ".join(f"{x:10.5f}" for x in row))
    print(f"Common offset {offset:.6f} cm/s; separation {absolute:.6f}, profiled {relative:.6f}")
