"""Thermal-response leverage from measured Sr clock comparisons at PTB and VTT."""
import json
from math import isclose, sqrt
from pathlib import Path
from statistics import fmean

DATA = Path(__file__).resolve().parents[1] / "data" / "sr-thermal-contrast.json"


def weighted_mean(values, errors):
    weights = [s**-2 for s in errors]
    return fmean(values, weights), sum(weights)**-.5


def ptb(record):
    settings = (1., 10**.3, 10**.6)
    groups = []
    for db in (0, 3, 6):
        selected = [r for r in record["rows"] if r["power_db"] == db]
        groups.append(weighted_mean([r["ordinate_fraction_1e18"] for r in selected],
                                    [r["printed_statistical_half_bar_1e18"] for r in selected]))
    w = (settings[1]-1)/(settings[2]-1)
    contrasts = (w-1, 1, -w)
    center = sum(c*y for c, (y, _) in zip(contrasts, groups, strict=True))
    error = sqrt(sum((c*s)**2 for c, (_, s) in zip(contrasts, groups, strict=True)))
    nominal = record["nominal"]
    ambient, rise = nominal["background_K"], nominal["low_power_rise_K"]
    k = nominal["alternative_fraction"]
    fraction = nominal["coefficient_Hz_per_K4"] / nominal["Sr_frequency_Hz"]

    def signal(p, heat):
        # Factor the fourth-power difference for small heating relative to ambient.
        a, b = ambient+heat*p, ambient+heat
        return fraction * heat*(p-1)*(a+b)*(a*a+b*b)

    target = signal(settings[2], rise)
    lo, hi = 0., 2*rise
    assert k*signal(settings[2], hi) > target
    for _ in range(60):
        mid = (lo + hi)/2
        if k*signal(settings[2], mid) < target:
            lo = mid
        else:
            hi = mid
    gap = k*signal(settings[1], hi) - signal(settings[1], rise)
    assert isclose(k*signal(settings[2], hi), target, rel_tol=1e-13)
    print("PTB middle contrast, diagonal statistical scale (1e-18):", center, error)
    print("Matched alternate rise (K), fractional middle displacement:", hi, gap)


def vtt(rows):
    _, _, corrected, total, thermal, readout = zip(*rows, strict=True)
    y = [a+b for a, b in zip(corrected, thermal)]
    for label, errors in (("full marginal errors as diagonal", total), ("Sr readout alone", readout)):
        xbar, _ = weighted_mean(thermal, errors)
        ybar, _ = weighted_mean(y, errors)
        information = sum(((x-xbar)/s)**2 for x, s in zip(thermal, errors))
        if errors is total:
            scale = sum((x-xbar)*(v-ybar)/s**2 for x, v, s in zip(thermal, y, errors))/information
            print("VTT add-back diagonal scale:", scale)
        print(label, "scale uncertainty:", information**-.5)
    print("Nominal monthly E1 span:", max(thermal)-min(thermal))


if __name__ == "__main__":
    data = json.loads(DATA.read_text())
    ptb(data["ptb"])
    vtt(data["vtt"]["rows"])
