"""Evaluate the frozen year-five DESI predictions at any registered redshift."""
import argparse
import json
from pathlib import Path

import camb
import numpy as np

from experiments.mixed_cmb import C, background_params

PARAMETERS = Path(__file__).resolve().parents[1] / "predictions/desi-five-year-curves.json"


def distances(model, params, z):
    if np.any((z <= 0) | (z > 2.5)):
        raise ValueError("forecast covers 0 < z <= 2.5")
    a = np.r_[np.geomspace(1e-8, .2, 120, endpoint=False), np.linspace(.2, 1, 1601)]
    p = background_params(model, *params, a)
    background = camb.get_background(p)
    drag = background.get_derived_params()["rdrag"]
    dm = background.comoving_radial_distance(z) / drag
    dh = C / background.hubble_parameter(z) / drag
    return np.column_stack((dm, dh, np.cbrt(z * dm**2 * dh)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("redshift", type=float, nargs="*")
    args = parser.parse_args()
    frozen = json.loads(PARAMETERS.read_text())
    z = np.array(args.redshift or frozen["illustrative_redshifts"])
    print("model z DM/rd DH/rd DV/rd")
    for model in ("vacuum", "lapse", "cpl"):
        for redshift, row in zip(z, distances(model, frozen[model], z)):
            print(model, f"{redshift:.4f}", *(f"{x:.6f}" for x in row))
