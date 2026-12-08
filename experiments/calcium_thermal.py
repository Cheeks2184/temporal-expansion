"""Replay the signed Ca+ clock comparisons and the plotted Huang means."""
import json
from math import hypot
from pathlib import Path
from statistics import mean


def figure_means(figure, clock_thz):
    lo, hi = figure["y_ticks"]
    a, b = figure["tick_fractional_1e-15"]

    def mhz(y):
        return clock_thz * (a + (b - a) * (y - lo) / (hi - lo))

    points = [(mhz(mean(pair)), abs(mhz(pair[1]) - mhz(pair[0])) / 2)
              for pair in figure["caps"]]
    weight = sum(s ** -2 for _, s in points)
    line = (mean(figure["mean_rect_page_y"]) - figure["y_intercept"]) / figure["y_slope"]
    return len(points), mean(x for x, _ in points), sum(x / s**2 for x, s in points) / weight, mhz(line)


def main():
    data = json.loads((Path(__file__).resolve().parents[1] / "data/calcium-thermal.json").read_text())
    huang, zeng = data["huang"], data["zeng"]
    unit = data["clock_THz"] / 1000  # fractional 10^-18 to mHz
    alpha, s_alpha = huang["thermal_polarizability_1e-40"]
    q, s_q = data["rf_polarizability_1e-40"]
    k = alpha / q
    print(f"Thermal / RF scale {k:.6f} +/- {abs(k)*hypot(s_alpha/alpha,s_q/q):.6f} (diagonal)")
    print("Points, ordinary mean, inverse-variance mean, printed line (mHz):",
          figure_means(data["figure2"], data["clock_THz"]))

    # Use the measured radiation contrast once. Every table shift below is a
    # model prediction at K=1 and the RF reference value of polarizability.
    for record, order, reading, gravity in (
        (huang, "cold_warm", huang["cold_minus_warm_mHz"][0], huang["height_mHz"][0]),
        (zeng, "warm_cold", zeng["warm_minus_cold_mHz"][0], zeng["gravity_1e-18"][0] * unit),
    ):
        b1, b2 = record[f"bbr_{order}_1e-18"]
        s1, s2 = record[f"secular_{order}_1e-18"]
        field, motion = (b1 - b2) * unit, (s1 - s2) * unit
        print(f"{order}: predicted {field+motion+gravity:.3f} mHz, reference-corrected BBR "
              f"{reading-motion-gravity:.3f} mHz, common motion scale {(reading-gravity)/(field+motion):.6f}")
    # Static field diagnostic. The leakage estimate already includes the
    # warm aperture path, so do not add a second geometric warm contribution.
    field300 = 831.9430
    scale = -q * 1e-40 * field300**2 / (2 * 6.62607015e-34) * 1000
    warm, cold = (scale * (huang[key][0] / 300)**4 for key in ("warm_temperature_K","cold_temperature_K"))
    print(f"Static warm {warm:.3f}, cold {cold:.3f} mHz before aperture rise")
    error = hypot(zeng["warm_minus_cold_mHz"][1], zeng["predicted_mHz"][1])
    print(f"Zeng measured-minus-predicted / diagonal error: "
          f"{(zeng['warm_minus_cold_mHz'][0] - zeng['predicted_mHz'][0])/error:.3f}")


if __name__ == "__main__":
    main()
