"""Optional figure for the published high-redshift spectral-aging sample."""

import json
from pathlib import Path

import matplotlib.pyplot as plt

from experiments.supernova_aging import DATA, compare


def draw():
    rows = json.loads(DATA.read_text())["measurements"]
    _, redshift, rate, error = zip(*rows)
    fig, ax = plt.subplots(figsize=(6.6, 3.5), layout="constrained")
    ax.errorbar(redshift, rate, yerr=error, fmt="o", color="#315e7b",
                capsize=2.5, label="Spectral ages (1 standard error)")
    grid = [0.26 + 0.4*i/100 for i in range(101)]
    ax.plot(grid, [1/(1+z) for z in grid], color="#a6442d", label="1 / (1 + z)")
    ax.axhline(1, linestyle=":", color="#343434", label="Calibrated unit rate")
    ax.axhline(compare(rows, 0)["common_scale"], linestyle="--",
               color="#54813b", label="Fitted constant rate")
    ax.set(xlabel="Redshift", ylabel="Spectral days per observed day",
           title="Spectral aging of 13 distant Type Ia supernovae")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=8, loc="lower left", frameon=False, ncols=2)
    ax.set_ylim(-0.08, 1.18)
    ax.set_xlim(0.25, 0.67)
    fig.savefig(Path(__file__).resolve().parents[1] / "research" / "spectral-aging.png",
                dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    draw()
