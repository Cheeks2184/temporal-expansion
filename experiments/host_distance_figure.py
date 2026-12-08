"""Reproduce the angular-distance comparison at the host follow-up epoch."""
import json
from pathlib import Path

import matplotlib.pyplot as plt

from experiments.disformal import JULIAN_YEAR_S, SOURCE, acceleration_ceiling_light_seconds
from experiments.disformal_dust import sustained_ceiling_light_seconds
from experiments.propagation import LIGHT_M_S, MPC_M


def draw():
    data = json.loads(SOURCE.read_text())["inputs"]
    redshift = data["host_flow_corrected_redshift"]
    max_lag = JULIAN_YEAR_S + data["assumed_max_source_lag_s"]
    limits = [acceleration_ceiling_light_seconds(max_lag) / JULIAN_YEAR_S,
              sustained_ceiling_light_seconds(redshift, max_lag) / JULIAN_YEAR_S]
    ly_per_mpc = MPC_M / LIGHT_M_S / JULIAN_YEAR_S / (1 + redshift)**2
    host = data["sbf_luminosity_distance_mpc"] * ly_per_mpc
    fig, ax = plt.subplots(figsize=(7.4, 3.3), layout="constrained")
    ax.set_xscale("log")
    ax.set_xlim(0.3, 4e8)
    ax.set_ylim(-0.55, 2.55)
    ax.set_yticks([2, 1, 0], ["Scalar only", "Scalar and dust", "Host photometry"])
    for y, ceiling in zip((2, 1), limits):
        ax.annotate("", (0.4, y), (ceiling, y),
                    arrowprops=dict(arrowstyle="->", color="#11615b", lw=2))
        ax.plot(ceiling, y, "|", color="#11615b", ms=13, mew=2)
        ax.annotate(f"≤ {ceiling:,.3g} ly", (ceiling, y), xytext=(5, 6),
                    textcoords="offset points", color="#11615b")
    ax.errorbar(host, 0, xerr=data["sbf_systematic_error_mpc"]*ly_per_mpc,
                fmt="o", color="#963e28", capsize=4)
    ax.annotate("130 million ly", (host, 0), xytext=(1, 10), ha="right",
                textcoords="offset points", color="#963e28")
    ax.set_title("NGC 4993 and the acceleration distance ceilings", loc="left")
    ax.set_xlabel("Material angular-diameter distance (light-years, logarithmic scale)")
    ax.grid(axis="x", alpha=0.2)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0, pad=7)
    fig.savefig(Path(__file__).resolve().parents[1] / "research" / "host-distance.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    draw()
