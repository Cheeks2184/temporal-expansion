"""Check the joint PR4 implementation against the native Cobaya validation points."""
import argparse
import ast
from pathlib import Path

import numpy as np

from experiments.npipe.joint import CamSpec, low, verify
from experiments.primary_planck import PrimaryPlanck, archives


def check(cache, planck):
    path = cache / "test_cosmo_planck_NPIPE.py"
    verify(path, "c4c009b490c3c914890bc9374a3f1c54c24d745df06cbf0d36a61ff6ecd21dc1")
    tree = ast.parse(path.read_text())
    fixture = next(ast.literal_eval(stmt.value) for stmt in tree.body
                   if isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name)
                   and stmt.targets[0].id == "nuisance_params")
    keys = ("amp_143", "amp_217", "amp_143x217", "n_143", "n_217", "n_143x217",
            "calTE", "calEE", "A_planck")
    reference = np.array([fixture[key] for key in keys])
    displaced = np.array([5., 26., 12., .30, 1.65, 2.40, 1.024, .982, .965])
    instrument = CamSpec(cache)
    with np.load(cache/"reference_cls.npz") as data:
        sky = [data[key] for key in ("tt", "te", "ee")]
    # Recorded native-Cobaya scores before and after profiling the three
    # TT amplitudes. The second point checks a solution on the lower bound.
    for point, expected in ((reference, (11341.17043120, 10792.19474499)),
                            (displaced, (21815.82743946, 17142.13907558))):
        profiled = point.copy()
        profiled[:3] = instrument.profile_amplitudes(sky, point)
        scores = []
        for nuisance in (point, profiled):
            residual = instrument.residual(sky, nuisance)
            scores.append(instrument.gram(residual[:, None])[0, 0])
        print("CamSpec", scores, "amplitudes", profiled[:3])
        np.testing.assert_allclose(scores, expected, atol=1e-5, rtol=0.)
        if point is displaced:
            np.testing.assert_allclose(profiled[2], 0., atol=1e-10)
    pair = np.r_[sky[0][2:30], sky[2][2:30]] / reference[-1]**2
    scores = low(PrimaryPlanck(archives(planck)), pair)
    print("Commander and SimAll", scores)
    np.testing.assert_allclose(scores, (24.80991467, 395.72014394), atol=1e-5, rtol=0.)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("npipe", type=Path)
    parser.add_argument("planck", type=Path)
    args = parser.parse_args()
    check(args.npipe, args.planck)
