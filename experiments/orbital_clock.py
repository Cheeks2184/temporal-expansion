"""How much of a solar-potential waveform survives annual laboratory nuisances?"""
import json
from math import cos, pi, sin, sqrt

from experiments.annual_clocks import CALIBRATION, clock_rows
from experiments.clock_transfer import PTB_DELTA_K
from experiments.european_tide import dot, normalized, reject
from experiments.ptb_clock import DATA

ECCENTRICITY = 0.0167


def kepler(mean_anomaly):
    eccentric = mean_anomaly
    for _ in range(5):
        eccentric -= ((eccentric-ECCENTRICITY*sin(eccentric)-mean_anomaly)
                      / (1-ECCENTRICITY*cos(eccentric)))
    # (a/r−1)/e = cos(E)/(1−e cos(E)). Normalize to the same leading
    # annual amplitude as the original clock experiment.
    return cos(eccentric)/(1-ECCENTRICITY*cos(eccentric))


def regression(rows, template, harmonics):
    times, values, errors, _ = zip(*rows)
    x = [(t-CALIBRATION["perihelion_mjd"])/CALIBRATION["period_days"] for t in times]
    columns = [[1.]*len(x), x]
    for harmonic in range(1, harmonics+1):
        for wave in (cos, sin):
            columns.append([wave(2*pi*harmonic*t) for t in x])
    basis = []
    for col in columns:
        white = [g/e for g, e in zip(col, errors, strict=True)]
        basis.append(normalized(reject(white, basis)))
    residual = reject([g/e for g, e in zip(template, errors, strict=True)], basis)
    y = reject([v/e for v, e in zip(values, errors, strict=True)], basis)
    information = dot(residual, residual)
    amplitude = dot(residual, y)/information
    gain = amplitude*amplitude*information
    conversion = 1e-18/(PTB_DELTA_K*CALIBRATION["fractional_potential_semiamplitude"])
    return (amplitude*conversion, abs(conversion)/sqrt(information), information,
            gain, dot(y, y)-gain)


def summarize(rows, template):
    base = regression(rows, template, 0)
    for harmonics in (0, 1, 2):
        k, sigma, info, gain, chi2 = regression(rows, template, harmonics)
        print("nuisance harmonics", harmonics, "k, σ", k, sigma,
              "information fraction", info/base[2], "Δχ², χ²", gain, chi2)
    deleted = [regression(rows[:i]+rows[i+1:], template[:i]+template[i+1:], 1)[0]
               for i in range(len(rows))]
    print("delete-one range", min(deleted), max(deleted))


if __name__ == "__main__":
    optical, _ = clock_rows()
    phases = [2*pi*(t-CALIBRATION["perihelion_mjd"])/CALIBRATION["period_days"]
              for t, *_ in optical]
    print("fixed Kepler ellipse")
    summarize(optical, [kepler(phase) for phase in phases])

    # Use geometric Sun-to-geocenter distances at the same nominal UTC dates.
    ranges = json.loads((DATA/"ptb-solar-ranges.json").read_text())["rows"]
    if [row[0] for row in optical] != [date for date, _ in ranges]:
        raise ValueError("Horizons epochs differ from the optical clock epochs")
    print("JPL DE441 geometric geocentric potential")
    summarize(optical, [(1/float(distance)-1)/ECCENTRICITY for _, distance in ranges])
