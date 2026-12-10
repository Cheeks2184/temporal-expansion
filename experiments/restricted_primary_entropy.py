"""Registered finite-start low-multipole transfer at the geometrically fixed fit."""

import argparse
import hashlib
import json
from math import exp
from pathlib import Path

import numpy as np

from experiments.primary_entropy import angular_power
from experiments.primordial_growth import class_inputs


def restricted_inputs():
    path = Path(__file__).resolve().parents[1] / "data/induced-primary-fits.json"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != "7ae8ed8ad8eb5ea3c0c4bf51be48c2296ab97185c49b539f477a675f0082c7f7":
        raise ValueError("Registered cosmological point changed")
    fit = json.loads(raw)["sets"]["nominal"]["models"]["induced"]
    h, ob, oc, loga, tilt, tau, y, _ = fit["params"]
    params = class_inputs("lapse")
    params.update(h=h, omega_b=ob, omega_cdm=oc, A_s=exp(loga)*1e-10,
                  n_s=tilt, tau_reio=tau, lapse_y0=y, lapse_kappa=2.0)
    return params


def run(binary):
    params = restricted_inputs()
    for name, fine, infrared in (("nominal", False, 0.1), ("fine", True, 0.1),
                                 ("extended infrared", True, 0.01)):
        def power(offsets, pure):
            return angular_power(binary, offsets, pure, fine, params, 128, infrared)

        ordinary = power((0, 0), False)
        if np.any(ordinary <= 0) or np.any(power((0, 0), True) != 0):
            raise ArithmeticError(f"{name}: ordinary or pure-null angular source failed")
        envelope = np.zeros_like(ordinary)
        for coord in ((1, 0), (0, 1)):
            unit = np.sqrt(power(coord, True) / ordinary)
            large = np.sqrt(power(tuple(100*x for x in coord), True) / ordinary) / 100
            spread = abs(unit - large).max(axis=1)
            print(name, "basis", coord, "max normalized rescaling differences", spread,
                  flush=True)
            if max(spread) >= 1e-6:
                raise ArithmeticError("Injection failed the linear rescaling criterion")
            envelope += np.maximum(unit, large)
        t, e, _ = envelope
        bounds = np.vstack((2*envelope + envelope**2, t + e + t*e))
        print(name, "TT EE phi TE maxima", bounds.max(axis=1), "multipoles",
              2 + bounds.argmax(axis=1), flush=True)
        if not np.all(np.isfinite(bounds) & (bounds < 1e-4)):
            raise ArithmeticError("Restricted entropy power budget exceeded")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_binary", type=Path)
    run(parser.parse_args().class_binary.resolve())
