"""Phase-signed annual response of published PTB clocks and external transfers."""
import json
from math import cos, hypot, pi, sin, sqrt

from experiments.clock_transfer import PTB_DELTA_K
from experiments.european_tide import dot, normalized, reject
from experiments.optical_microwave import SOURCE
from experiments.ptb_clock import DATA, MANIFEST, archive_lines, campaigns

CALIBRATION = json.loads((DATA/"annual-clocks.json").read_text())


def clock_rows():
    # Both fits use fractional offsets in 10⁻¹⁸. Work from reported ratio
    # offsets to preserve the small signal when converting absolute ratios.
    scale = 1e18/float(MANIFEST["ratio_reference"])
    optical = [(t, y*scale, err*scale, "optical") for t, y, _, _, err in campaigns()]
    mixed = []
    for line in archive_lines(SOURCE["microwave_member"])[1:]:
        time, value, err, fountain = line.split("\t")
        mixed.append((float(time), 1000*float(value), 1000*float(err), fountain))
    return optical, mixed


def amplitude(rows, trend=False, seasonal_control=False):
    times, values, errors, clocks = zip(*rows)
    periods = [(t-CALIBRATION["perihelion_mjd"])/CALIBRATION["period_days"] for t in times]
    nuisance = [[1/e for e in errors]]
    if trend:
        nuisance.append([t/e for t, e in zip(periods, errors)])
    if seasonal_control:
        nuisance.append([sin(2*pi*t)/e for t, e in zip(periods, errors)])
        if len(set(clocks)) > 1:
            nuisance.append([float(c == clocks[0])/e for c, e in zip(clocks, errors)])
    basis = []
    for column in nuisance:
        basis.append(normalized(reject(column, basis)))
    design = reject([cos(2*pi*t)/e for t, e in zip(periods, errors)], basis)
    info = dot(design, design)
    response = [y/e for y, e in zip(values, errors)]
    return dot(design, response)/info, 1/sqrt(info)


def contrasts(coupling, error):
    for row in CALIBRATION["external"]:
        # Positive potential amplitude at perihelion reverses Newtonian U.
        observed = -row["newtonian_coupling"]
        residual = observed-coupling
        print(row["clock"], "independent-error residual", residual/hypot(row["standard_error"], error),
              "zero residual", observed/row["standard_error"])


if __name__ == "__main__":
    optical, mixed = clock_rows()
    for group in (optical, mixed):
        for trend, control in ((False, False), (True, False), (True, True)):
            print(len(group), "trend", trend, "extra controls", control, amplitude(group, trend, control))
    signal, sigma = amplitude(optical)
    factor = 1e-18/(PTB_DELTA_K*CALIBRATION["fractional_potential_semiamplitude"])
    print("PTB k", signal*factor, sigma*abs(factor))
    contrasts(signal*factor, sigma*abs(factor))
    later = CALIBRATION["extended_PTB"]
    contrasts(later["perihelion_positive_coupling"], later["standard_error"])
