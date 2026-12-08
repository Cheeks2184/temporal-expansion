"""Visualize uniform observation bounds and the acceleration discrepancy."""
from pathlib import Path

import matplotlib.pyplot as plt

from experiments.winding_stability import bounds, state


def main():
    modes = range(1, 1001)
    elapsed, redshift = zip(*(bounds(n) for n in modes))
    fig, ax = plt.subplots(figsize=(7.3, 3.9), layout="constrained")
    ax.loglog(modes, redshift, color="#215f85", label="Redshift log-error bound")
    ax.loglog(modes, elapsed, color="#157d72", linestyle="--", label="Elapsed-time log-error bound")
    ax.axhline(state(1, 0)[-1], color="#a04e25", label="Local acceleration gap (0.06)")
    ax.set(xlabel="Oscillations per interval of 2π in log time",
           ylabel="Dimensionless discrepancy", title="Clock data converge while acceleration stays different")
    ax.spines[["top","right"]].set_visible(False)
    ax.grid(which="major", alpha=0.18)
    ax.legend(loc="lower left", frameon=False)
    target = Path(__file__).resolve().parents[1] / "research" / "winding-stability.png"
    fig.savefig(target, dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
