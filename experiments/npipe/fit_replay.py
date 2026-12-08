"""Replay archived PR4 search endpoints in their saved coordinate and precision settings."""
import argparse
import json
from pathlib import Path

import numpy as np

from experiments.npipe.joint import DATA, CamSpec, evaluate, precision_group, score, vectors, verify
from experiments.primary_joint import JointLikelihood
from experiments.primary_transfer import REFINED


def replay(binary, planck, supernova, npipe):
    archive = json.loads((DATA/"pr4-joint-fits.json").read_text())
    verify(binary, archive["binary_sha256"])
    instrument = CamSpec(npipe)
    joint = JointLikelihood(binary, planck, supernova)
    # Only the newer searches saved the precise acoustic shooting input.
    # A reported physical h is a separate control whenever shooting was used.
    settings = {"nominal": {}, "ell": precision_group("ell"), "refined": REFINED,
                "refined theta": REFINED, "refined h": REFINED,
                "denser ell h": {**REFINED, "l_linstep": 15, "l_logstep": 1.015}}
    families = {"nominal": archive["nominal"], "refined": archive["refined"]}
    if "independent" in archive:
        families["independent refined"] = archive["independent"]["refined"]
    for family, models in families.items():
        for model, run in models.items():
            endpoint = run.get("endpoint", run)
            for label, expected in run["replays"].items():
                point = np.array(endpoint["params"])
                joint.precision = settings[label]
                joint.acoustic = label == "refined theta"
                if joint.acoustic:
                    point[0] = endpoint["acoustic_input"]
                sky, _ = evaluate(joint, model, point[:-9])
                blocks = score(instrument, joint.cmb, vectors(instrument, sky, point[-9:]))
                np.testing.assert_allclose(blocks, expected["blocks"], atol=1e-5, rtol=0.)
                np.testing.assert_allclose(blocks.sum(), expected["total"], atol=1e-5, rtol=0.)
                print(f"{family} {model} {label} {blocks.sum():.8f}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("binary", "planck", "supernova", "npipe"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    replay(args.binary, args.planck, args.supernova, args.npipe)
