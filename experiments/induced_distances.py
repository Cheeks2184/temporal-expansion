"""Restricted κ=2 replay of the induced-volume distance protocol."""
import argparse
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.stats import chi2

from experiments.lowz_calibration import TwoIntercepts
from experiments.mixed_bao import DistanceFit, MODELS
from experiments.mixed_supernova import SupernovaFit, fit_joint, nondeceleration, verify_inputs


def compare(sample, bao, extra_intercept):
    vacuum = fit_joint(sample, bao, "vacuum", True)

    def components(point):
        params = [*point, 2.0]
        bao_score, scale = bao.evaluate("lapse", params)
        return sample.evaluate("lapse", params), bao_score, scale

    def objective(point):
        sn_score, bao_score, _ = components(point)
        return sn_score + bao_score

    # The vacuum lies on the closure of the rolling family. Carry its exact
    # optimum as a candidate even if a constrained optimizer leaves that face.
    endpoint = [vacuum[0], 1.0]
    points = [endpoint]
    for seed in [endpoint, [0.30, 0.56], [0.34, 0.85]]:
        result = minimize(objective, seed, bounds=MODELS["lapse"][:2],
                          constraints=[{"type": "ineq", "fun": lambda p: nondeceleration(p, "lapse")}],
                          method="SLSQP", options={"ftol": 1e-10, "maxiter": 160})
        if not result.success or nondeceleration(result.x, "lapse") < -1e-7:
            raise RuntimeError(f"unverified optimizer start {seed}: {result.message}")
        points.append(result.x)
    best = min(points, key=objective)
    results = []
    for name, point in [("vacuum", endpoint), ("induced", best)]:
        sn_score, bao_score, ruler = components(point)
        total = sn_score + bao_score
        # 13 BAO + 1820 SN. Each side profiles a ruler and common magnitude;
        # the rolling branch fits one additional shape coordinate y0.
        dof = 1833 - 3 - extra_intercept - int(name == "induced")
        print(name, f"Ωm={point[0]:.8f} y0={point[1]:.8f} ruler={ruler:.8f}",
              f"SN={sn_score:.8f} BAO={bao_score:.8f} total={total:.8f}",
              f"dof={dof} lower={chi2.cdf(total, dof):.8g} upper={chi2.sf(total, dof):.8g}")
        results.append(total)
    print(f"gain={results[0]-results[1]:.8f}", flush=True)
    return results


def main(directory):
    verify_inputs(directory, False)
    previous = None
    for order in (24, 48):
        sn, bao = SupernovaFit(directory, order=order), DistanceFit(order=2 * order)
        relaxed = TwoIntercepts(sn, (sn.z < 0.1).astype(float))
        scores = []
        for name, sample, extra in [("common", sn, 0), ("two intercepts", relaxed, 1)]:
            print(name, "SN quadrature", order)
            scores.append(compare(sample, bao, extra))
        if previous is not None:
            np.testing.assert_allclose(scores, previous, atol=0.01, rtol=0)
        previous = scores


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    main(parser.parse_args().directory)
