"""Pairwise comparisons with separately realized frequency standards."""
import json
from math import hypot

from experiments.boulder_ratios import DATA, fractional_error, log_change


def compare(reference, external):
    difference = log_change(reference[0], external[0])
    a, b = map(fractional_error, (reference, external))
    return difference, difference / hypot(a, b), abs(difference) / (a + b)


if __name__ == "__main__":
    campaigns = json.loads(DATA.read_text())
    outside = json.loads(DATA.with_name("external-clock-ratios.json").read_text())
    for ratio, entry in outside.items():
        for epoch in ("early", "late"):
            change, standardized, lower = compare(campaigns[epoch][ratio], entry["ratio"])
            print(f"{ratio} external minus {epoch}: {change:.4f} parts in 1e18, "
                  f"{standardized:.3f} independent SD, at least {lower:.3f} SD")
