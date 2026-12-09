"""Fixed-coordinate exponential witnesses on the asymptotic radiation branch."""
import argparse
from pathlib import Path

import numpy as np

from experiments.lowz_calibration import TwoIntercepts
from experiments.mixed_bao import DistanceFit
from experiments.mixed_supernova import SupernovaFit, verify_inputs
from experiments.radiation_distance_witness import RATIO, distance_scores, forward


def starting_state(initial, slope, amplitude):
    """Upper estimates for the regular velocity and potential, with relative enclosures."""
    coefficient = np.sqrt(1.5)*slope*amplitude/(5*np.sqrt(RATIO))
    speed = coefficient*initial**2
    log_drop = 3*slope**2*amplitude*initial**4/(20*RATIO)
    # a²H in matter units is bounded above on the entire omitted interval.
    extra = initial + initial**4*amplitude + coefficient**2*initial**8
    lower_fraction = np.exp(-log_drop)/np.sqrt(1+extra/RATIO)
    return speed, 1-lower_fraction, log_drop


def compare(directory):
    verify_inputs(directory, False)
    sn, bao = SupernovaFit(directory, order=48), DistanceFit(order=96)
    split = TwoIntercepts(sn, (sn.z < .1).astype(float))
    z = np.r_[bao.z, sn.z]
    for extra, slope, amplitude, restricted in (
        (0, .75, 2.618530, 1638.10566672),
        (1, .50, 2.485924, 1636.97575407),
    ):
        totals = []
        for initial, tolerance in ((1e-5, 2e-9), (1e-6, 1e-11)):
            speed, speed_error, log_error = starting_state(initial, slope, amplitude)
            radial, distance, matter, q = forward(z, slope, amplitude, initial, tolerance, speed)
            sn_scores, bao_score, ruler = distance_scores(sn, bao, split, radial, distance)
            total = sn_scores[extra]+bao_score
            early_ratio_bound = amplitude*1e-16/RATIO
            assert .05 <= matter <= .60 and q <= 0 and early_ratio_bound < .01
            totals.append(total)
            print("calibration", extra, "initial", initial, "p", speed,
                  "p fractional enclosure width", speed_error, "log V width", log_error,
                  "matter", matter, "q", q, "SN", sn_scores[extra], "BAO", bao_score,
                  "ruler", ruler, "total", total, "minus restricted", total-restricted,
                  "early ratio upper bound", early_ratio_bound)
        np.testing.assert_allclose(totals[0], totals[1], atol=.01, rtol=0)

    # Free-field control on the regular branch. The decaying momentum is absent.
    amplitude = 2.
    initial = 1e-6
    speed, _, _ = starting_state(initial, 0., amplitude)
    assert speed == 0.
    radial, distance, matter, _ = forward(z, 0., amplitude, initial, 1e-11, speed)
    vacuum_matter = 1/(1+RATIO+amplitude)
    np.testing.assert_allclose(matter, vacuum_matter, atol=1e-13, rtol=0)

    def inverse(redshift):
        scale = 1+redshift
        return (vacuum_matter*(scale**3+RATIO*scale**4+amplitude))**-.5

    nodes, weights = np.polynomial.legendre.leggauss(48)
    exact_distance = z*(inverse(z[:, None]*(1+nodes)/2) @ (weights/2))
    np.testing.assert_allclose(radial, inverse(z), rtol=1e-10)
    np.testing.assert_allclose(distance, exact_distance, rtol=1e-8)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    compare(parser.parse_args().directory)
