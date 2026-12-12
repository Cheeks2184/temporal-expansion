"""Conditional diagnostic of the 6dFGSv-only Table 3 growth summary."""
from math import expm1
from pathlib import Path
import sys

import numpy as np

from experiments.boss_primary_growth import spectra


def diagnostic(binary, fine):
    step = .005 if fine else .01
    zs = [0., expm1(step), expm1(2*step)]
    samples = np.array([spectra(binary, name, fine, zs) for name in ("induced","vacuum")])
    # Backward difference at ln a = 0. Offsets are in log scale factor.
    growth = samples @ np.array([3., -4., 1.])/(2*step)
    residual = growth-.428
    print("growth", growth, "widths", residual/np.where(residual > 0, .079, .068),
          "separation", abs(growth[0]-growth[1])/.068)
    return growth


if __name__ == "__main__":
    binary = Path(sys.argv[1]).resolve()
    coarse, fine = (diagnostic(binary, level) for level in (False, True))
    print("maximum fractional refinement", abs(coarse/fine-1).max())
    np.testing.assert_allclose(coarse, fine, rtol=.002, atol=0)
