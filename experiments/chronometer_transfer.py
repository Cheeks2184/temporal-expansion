"""Compare frozen PR3 cosmologies with the two local galaxy-age slope estimates."""

import argparse
import json
from math import hypot
from pathlib import Path

from camb import bbn

from experiments.pantheon_transfer import DATA, MODELS, background_at, digest


def compare(binary):
    inputs = DATA / "chronometer-local.json"
    training_path = DATA / "primary-fits.json"
    rows = json.loads(inputs.read_text())["rows"]
    training = json.loads(training_path.read_text())
    if digest(binary) != training["nominal_binary_sha256"]:
        raise ValueError("CLASS binary differs from the archived PR3 fit")
    redshifts = [row["z_eff"] for row in rows]
    helium = bbn.get_predictor("PArthENoPE_880.2_standard.dat")
    results = {}
    for model in MODELS:
        point = training["sets"]["nominal"]["models"][model]["params"][:-1]
        model_rows = []
        for refined in (False, True):
            rates = background_at(binary, model, point, helium, redshifts, refined, "H [1/Mpc]")
            # CLASS uses c=1. The local estimators report km/s/Mpc.
            rates = rates * 299792.458
            if not refined:
                nominal = rates
                continue
            for row, rate, coarse in zip(rows, rates, nominal, strict=True):
                residual = rate - row["mode"]
                statistical = row["stat_plus"] if residual >= 0 else row["stat_minus"]
                width = hypot(statistical, row["all_systematics"])
                model_rows.append(dict(z=row["z_eff"], H=float(rate), refined_minus_nominal=float(rate-coarse),
                                       prediction_minus_mode=float(residual), marginal_width=width,
                                       residual_over_width=float(residual/width)))
        results[model] = model_rows
    return dict(inputs_sha256=digest(inputs), training_sha256=digest(training_path),
                class_sha256=digest(binary), units="km/s/Mpc", models=results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    args = parser.parse_args()
    print(json.dumps(compare(args.binary.resolve()), indent=2, allow_nan=False))
