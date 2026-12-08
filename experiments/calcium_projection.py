"""Test the selected calcium row with site-level cavity estimates and their errors."""
import json
from math import hypot, sqrt
from pathlib import Path

from experiments.rotating_cavities import SOURCE, reconstruct

CALCIUM = Path(__file__).resolve().parents[1] / "data" / "calcium-anisotropy.json"


def projected_error_range(terms):
    """Sharp norm bounds for a sum of vectors of given lengths."""
    lengths = [abs(term) for term in terms]
    largest = max(lengths)
    total = sum(lengths)
    return max(0, 2 * largest - total), total


def compare(cavities, calcium):
    row = calcium["selected_row"]
    prediction = 0.0
    berlin, perth = [], []
    for component, weight in zip(calcium["component_order"], row["weights"], strict=True):
        mean, b, p = reconstruct(cavities, component, electron=1, photon=0.5)
        prediction += weight * mean
        berlin.append(weight * b)
        perth.append(weight * p)

    matrix = calcium["berlin_correlation"]["matrix"]
    berlin_error = sqrt(sum(x * y * matrix[i][j] for i, x in enumerate(berlin)
                            for j, y in enumerate(berlin)))
    perth_min, perth_max = projected_error_range(perth)
    # The two input manifests use different decimal units for these dimensionless tensors.
    observed = row["estimate_times_1e18"] / 100
    calcium_error = row["standard_error_times_1e18"] / 100
    base_error = hypot(berlin_error, calcium_error)
    return {
        "prediction": prediction, "observed": observed, "residual": observed - prediction,
        "berlin_error": berlin_error, "perth_error": (perth_min, perth_max),
        "independent_residual_error": (hypot(base_error, perth_min), hypot(base_error, perth_max)),
        "arbitrary_site_prediction_error": (
            max(0, berlin_error - perth_max, perth_min - berlin_error), berlin_error + perth_max
        )
    }


if __name__ == "__main__":
    for name, value in compare(json.loads(SOURCE.read_text()), json.loads(CALCIUM.read_text())).items():
        print(f"{name} (1e-16): {value}")
