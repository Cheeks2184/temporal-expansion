"""Reconstruct spatial coefficients from the separate site estimates."""
import json
from math import hypot, sqrt
from pathlib import Path
from statistics import NormalDist

SOURCE = Path(__file__).resolve().parents[1] / "data" / "rotating-cavities.json"


def site_weights(berlin_response, perth_response, electron, photon):
    """Weights on the two fitted site mixtures for electron*c + photon*kappa."""
    gap = perth_response - berlin_response
    if gap == 0:
        raise ValueError("The two materials have the same response")
    return ((photon * perth_response - electron) / gap,
            (electron - photon * berlin_response) / gap)


def reconstruct(data, component, *, electron, photon):
    berlin, perth = data["berlin"], data["perth"]
    b, p = site_weights(berlin["electron_response"], perth["electron_response"],
                        electron, photon)
    value_b, error_b = berlin[component]
    value_p, error_p = perth[component]
    return b * value_b + p * value_p, b * error_b, p * error_p


def standard_error(term_b, term_p, correlation):
    if not -1 <= correlation <= 1:
        raise ValueError("Correlation must lie in [-1,1]")
    # Resolve correlated and independent components, including rank-one endpoints.
    return hypot(term_b + correlation * term_p, sqrt(1 - correlation**2) * term_p)


if __name__ == "__main__":
    data = json.loads(SOURCE.read_text())
    for label, electron, photon in (("electron", 1, 0), ("photon", 0, 1)):
        estimate, err_b, err_p = reconstruct(data, "XY", electron=electron, photon=photon)
        diagonal = standard_error(err_b, err_p, 0)
        radius = NormalDist().inv_cdf(0.975) * (abs(err_b) + abs(err_p))
        print(f"{label} XY in 1e-16: {estimate:.4f} +/- {diagonal:.4f} at zero correlation; "
              f"95% envelope [{estimate-radius:.4f}, {estimate+radius:.4f}]")

    newer = data["later_sapphire"]
    prediction, err_b, err_p = reconstruct(data, "XY", electron=newer["electron_response"], photon=1)
    later, sigma = (x / 100 for x in newer["XY"])  # Convert 1e-18 to 1e-16.
    residual = later - prediction
    print(f"Later sapphire minus prediction: {residual:.3f} in 1e-16, "
          f"{residual / hypot(standard_error(err_b, err_p, 0), sigma):.3f} standard errors "
          "for independent campaigns")
