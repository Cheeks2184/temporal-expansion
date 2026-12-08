"""Render the shared-data calibration comparison in research/17-beam-clock.md."""
import json

import matplotlib.pyplot as plt

from experiments.beam_clock import SOURCE, rows


def main():
    data = json.loads(SOURCE.read_text())
    cases = rows(data)
    labels = ["Published (2014)", "Riis + historical intervals", "Riis + 2025 intervals",
              "Rong + 2025 intervals", "Zhou + 2025 intervals"]
    points = [data["beam"]["published_epsilon_ppb"], *cases.values()]
    fig, ax = plt.subplots(figsize=(7.5, 3.5), layout="constrained")
    ax.axvline(0, color="#515b65", linestyle="--", linewidth=1)
    for i, (val, err) in enumerate(points):
        ax.errorbar(val, i, xerr=err, fmt="o", capsize=4,
                    color="#165a73" if i == 0 else "#9c481d")
    ax.set_yticks(range(len(labels)), labels)
    ax.set_ylim(len(labels)-0.5, -0.5)
    ax.set_xlabel("Geometric-mean frequency residual (parts per billion)")
    ax.set_title("Calibration of the stored lithium clock", loc="left")
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.grid(axis="x", alpha=0.16)
    fig.savefig(SOURCE.parents[1] / "research" / "lithium-calibration.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
