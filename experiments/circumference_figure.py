"""Sharp barotropic interval relative to the coasting circumference."""
from math import log1p
from pathlib import Path

import matplotlib.pyplot as plt

from experiments.calibrated_circumference import matched_circumference


def main():
    z_values = [i / 50 for i in range(1, 101)]
    curves = [[100 * (matched_circumference(1 + z, stiffness)[1] / log1p(z) - 1)
               for z in z_values] for stiffness in (0, 1)]
    fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
    ax.fill_between(z_values, *curves, color="#c4dfea", label="Attainable fluid histories")
    ax.plot(z_values, curves[1], color="#214e68", label="Luminal sound")
    ax.plot(z_values, curves[0], color="#137669", label="Constant pressure")
    ax.axhline(0, color="#444444", linestyle=":", label="Coasting circumference")
    ax.set(xlabel="Return redshift z", ylabel="Excess emission circumference (%)",
           title="A calibrated light return with the coasting duration")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    fig.savefig(Path(__file__).resolve().parents[1] / "research" / "circumference-band.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
