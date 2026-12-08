"""Illustrate the three-window certificate; optional Matplotlib dependency."""
from math import log2

import matplotlib.pyplot as plt

from experiments.joint_paths import PATHS, joint_example
from experiments.ptb_clock import DATA


if __name__ == "__main__":
    targets, _, _ = joint_example()
    fig, (timeline, compare) = plt.subplots(1, 2, figsize=(9, 2.9),
                                           gridspec_kw={"width_ratios": [1.65, 1]})
    for i, ((e, o), name) in enumerate(zip(PATHS, ("Outer", "Middle", "Inner"))):
        timeline.plot([log2(e), log2(o)], [2-i]*2, color="#254b60", lw=5,
                      marker="|", markersize=13)
    timeline.axvspan(-2, -1, color="#e7ac61", alpha=.32)
    timeline.axvspan(0, 1, color="#e7ac61", alpha=.32)
    timeline.set(yticks=[0, 1, 2], yticklabels=["Inner", "Middle", "Outer"],
                 ylim=(-0.6, 2.6), xlabel="Log₂ scale factor", title="Three paths share one clock history")
    values = [float(targets[0]-targets[1]), float(targets[2])]
    compare.barh([1, 0], values, color=["#477788", "#c4863e"], height=.46)
    for y, value in zip((1, 0), values):
        compare.text(value-.04, y, f"{value:.4f}", va="center", ha="right", color="white")
    compare.set(yticks=[0, 1], yticklabels=["Inner", "Outer − middle"], ylim=(-.6, 1.6),
                xlim=(0, 1.65), xlabel="Dimensionless tensor path", title="Tensor path lengths")
    for axis in (timeline, compare):
        axis.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(DATA.parent/"research"/"joint-paths.png", dpi=150)
