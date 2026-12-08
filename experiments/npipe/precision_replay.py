"""Replay the PR4 physical-h sensitivity controls from saved physical coordinates."""
import argparse
import json
from pathlib import Path

import numpy as np

from experiments.npipe.joint import DATA, CamSpec, evaluate, precision_group, score, vectors, verify
from experiments.primary_joint import JointLikelihood


def replay(binary, planck, supernova, npipe):
    saved = json.loads((DATA/"pr4-precision.json").read_text())
    binary_hash = json.loads((DATA/"primary-fits.json").read_text())["nominal_binary_sha256"]
    verify(binary, binary_hash)
    instrument = CamSpec(npipe)
    joint = JointLikelihood(binary, planck, supernova)
    for case in saved["controls"]:
        point = np.array(saved["params"])
        point[0] = case["h"]
        joint.refined = case["refined"]
        joint.linear = case["linear"]
        sky, _ = evaluate(joint, saved["model"], point[:-9])
        blocks = score(instrument, joint.cmb, vectors(instrument, sky, point[-9:]))
        np.testing.assert_allclose(blocks, case["blocks"], atol=1e-5, rtol=0.)
        print(case["refined"], case["linear"], point[0], blocks[0], blocks.sum(), flush=True)

    joint.linear = joint.refined = False
    for case in saved["group_controls"]:
        point = np.array(saved["params"])
        point[0] = case["h"]
        joint.precision = precision_group(case["group"])
        sky, _ = evaluate(joint, saved["model"], point[:-9])
        blocks = score(instrument, joint.cmb, vectors(instrument, sky, point[-9:]))
        np.testing.assert_allclose((blocks[0], blocks.sum()), (case["high"], case["total"]),
                                   atol=1e-5, rtol=0.)
        print(case["group"], point[0], blocks[0], blocks.sum(), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("binary", "planck", "supernova", "npipe"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    replay(args.binary, args.planck, args.supernova, args.npipe)
