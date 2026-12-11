"""Independent analytic transfer fixture from the mixed-power review."""
import numpy as np
from unittest.mock import patch

from experiments import primordial_mixed_power as mixed


def fixture(binary, model, params, modes, hierarchy):
    return 1e7*modes**2


def check():
    with patch.object(mixed, "transfers", fixture):
        for model, signed, absolute in (("vacuum", 3.19755589e-6, 1.07505786e-5),
                                        ("lapse", 3.18676534e-6, 1.07162100e-5)):
            row = mixed.calculate(None, model)
            if row["original_pass"] or not row["converged"]:
                raise ArithmeticError("Expected only the split calculation to converge")
            np.testing.assert_allclose([row["positive"], row["absolute_integral"]],
                                       [signed, absolute], rtol=1e-8, atol=0)
            print(model, row["grid"], row["unsplit_grid"])


if __name__ == "__main__":
    check()
