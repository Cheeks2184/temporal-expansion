"""Optional publication figure. See README for the pinned plotting command."""

from pathlib import Path

import matplotlib.pyplot as plt

from experiments.ptb_clock import report


def draw():
    data = report()
    series = [data[k] for k in ("baseline_per_julian_year", "shared_reproducibility_per_year",
                                "two_epoch_stress_per_year")]
    labels = ["Published error model", "One shared offset", "Two epoch offsets"]
    fig, ax = plt.subplots(figsize=(7.2, 2.75), layout="constrained")
    for y, (label, fit) in enumerate(zip(labels, series)):
        ax.errorbar(fit["rate"] * 1e18, y, xerr=fit["uncertainty"] * 1e18,
                    fmt="o", capsize=4, color="#17547b")
    ax.axvline(0, color="#805338", linestyle="--", linewidth=1)
    ax.set_yticks(range(len(labels)), labels)
    ax.set_ylim(2.55, -0.55)
    ax.set_xlim(-18, 12)
    ax.set_xlabel("E3/E2 fractional drift  ($10^{-18}$ per year)")
    ax.set_title("The same 11 clock comparisons under three error models", loc="left",
                 fontsize=12)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    fig.text(0.01, -0.01, "Bars show one standard error. Source: Lange et al., PTB (2021).",
             fontsize=9)
    path = Path(__file__).resolve().parents[1] / "research" / "clock-drift.png"
    fig.savefig(path, dpi=160, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


if __name__ == "__main__":
    draw()
