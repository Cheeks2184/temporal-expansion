"""Two independent ratio coordinates with the covariance of shared clocks."""
import json
from decimal import Decimal, localcontext
from math import hypot, sqrt
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "boulder-ratios.json"


def log_change(early, late):
    """Retain shifts below binary64 precision until the log ratio is formed."""
    with localcontext() as context:
        context.prec = 50
        return float((Decimal(late) / Decimal(early)).ln() * Decimal("1e18"))


def fractional_error(pair):
    value, error = map(Decimal, pair)
    return float(error / value * Decimal("1e18"))


def projection(data):
    early, late = data["early"], data["late"]
    k = data["alpha_sensitivity"]
    weight = (k["Yb"] - k["Sr"]) / (k["Yb"] - k["Al"])
    dx, dy = (log_change(early[key][0], late[key][0]) for key in ("Al/Yb", "Yb/Sr"))
    # Propagate each actual within-campaign covariance before coupling epochs.
    def projected_error(epoch):
        x = weight * fractional_error(epoch["Al/Yb"])
        y = fractional_error(epoch["Yb/Sr"])
        return sqrt(x*x + y*y + 2 * epoch["rho_AY_YS"] * x*y)

    old, new = map(projected_error, (early, late))
    return {"Al/Yb": dx, "Yb/Sr": dy, "weight": weight, "T": dy + weight * dx,
            "early_sd": old, "late_sd": new, "independent_sd": hypot(old, new),
            "min_sd": abs(old - new), "max_sd": old + new}


if __name__ == "__main__":
    for name, value in projection(json.loads(DATA.read_text())).items():
        print(f"{name} = {value:.9f}")
