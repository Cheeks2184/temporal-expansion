"""Registered late-time canonical exponential versus restricted-volume distance fit."""
import argparse
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
from scipy.stats import chi2

from experiments.induced_distances import compare as restricted_controls
from experiments.lowz_calibration import TwoIntercepts
from experiments.mixed_bao import DistanceFit, MODELS
from experiments.mixed_supernova import SupernovaFit, fit_joint, verify_inputs


def scalar_distances(z, matter, slope, speed, tolerance):
    """Return inverse E and dimensionless transverse distance in flat dust + scalar."""
    u = np.log1p(z)
    log_potential = np.log(1 - matter - speed**2)

    def rhs(t, state):
        velocity, log_v, _ = state
        potential = np.exp(log_v)
        e = np.sqrt(matter * np.exp(3*t) + velocity**2 + potential)
        return (3*velocity - np.sqrt(1.5)*slope*potential/e,
                np.sqrt(6)*slope*velocity/e, np.exp(t)/e)

    trajectory = solve_ivp(rhs, (0, u.max()), (speed, log_potential, 0.),
                           method="DOP853", rtol=tolerance, atol=tolerance*0.001,
                           dense_output=True)
    if not trajectory.success:
        raise RuntimeError(trajectory.message)
    velocity, log_v, distance = trajectory.sol(u)
    return 1/np.sqrt(matter*(1+z)**3 + velocity**2 + np.exp(log_v)), distance


def check_zero_slope(z):
    matter, speed = 0.32, -0.24
    nodes, weights = np.polynomial.legendre.leggauss(64)

    def exact(redshift):
        return (matter*(1+redshift)**3 + speed**2*(1+redshift)**6
                + 1-matter-speed**2)**-0.5

    radial, distance = scalar_distances(z, matter, 0., speed, 1e-10)
    np.testing.assert_allclose(radial, exact(z), rtol=1e-9)
    reference = z * (exact(z[:, None]*(1+nodes)/2) @ weights)/2
    np.testing.assert_allclose(distance, reference, rtol=1e-9)


def compare(directory):
    verify_inputs(directory, False)
    sn, bao = SupernovaFit(directory, order=48), DistanceFit(order=96)
    split = TwoIntercepts(sn, (sn.z < .1).astype(float))
    z = np.r_[bao.z, sn.z]
    check_zero_slope(z)

    for extra in (0, 1):
        calibrated = split if extra else sn
        vacuum = fit_joint(calibrated, bao, "vacuum", True)
        _, restricted_score = restricted_controls(calibrated, bao, extra)
        cpl = fit_joint(calibrated, bao, "cpl", True)
        cpl_sn = calibrated.evaluate("cpl", cpl)
        cpl_bao, cpl_ruler = bao.evaluate("cpl", cpl)
        print(extra, "CPL", cpl, "SN", cpl_sn, "BAO", cpl_bao, "total", cpl_sn+cpl_bao,
              "ruler", cpl_ruler, flush=True)

        def components(point, tolerance):
            matter, slope, fraction = point
            # This chart covers both signs including the exact nondeceleration edges.
            speed = fraction*np.sqrt((2/3 - matter)/2)
            radial, distance = scalar_distances(z, matter, slope, speed, tolerance)
            n = len(bao.z)
            bao_score, ruler = bao.score_distances(radial[:n], distance[:n])
            shape = distance[n:]/sn.z
            sn_score = sn.distance_chi2(shape)
            if extra:
                residual = sn.constant + 5*np.log10(shape)
                residual -= sn.precision_sum@residual/sn.precision_sum.sum()
                sn_score -= (split.weight@residual)**2/split.information
            return sn_score, bao_score, ruler, speed

        endpoint = (vacuum[0], 0., 0.)
        sn0, bao0, _, _ = components(endpoint, 1e-10)
        np.testing.assert_allclose([sn0, bao0], [calibrated.evaluate("vacuum", vacuum),
                                                 bao.evaluate("vacuum", vacuum)[0]], atol=1e-6, rtol=0)
        starts = [endpoint, (.24, .45, -.5), (.36, 1.3, .7), (.30, 3.6, -.8),
                  (.42, 2.5, .28), (.29, .8, .4), (.22, .3, .25), (.38, 1., .58)]
        # The independent likelihood search found another shared-intercept basin.
        starts.extend([(.27, .92, .18/np.sqrt((2/3-.27)/2)),
                       (.25, .97, .59), (.275, .90, .56)])
        ceiling = 4.
        while True:
            best_previous = None
            for tol in (1e-8, 1e-10):
                def objective(point):
                    s, b, _, _ = components(point, tol)
                    return s+b

                solutions = []
                for start in starts:
                    result = minimize(objective, start, method="L-BFGS-B", jac="3-point",
                                      bounds=(MODELS["vacuum"][0], (0., ceiling), (-1., 1.)),
                                      options={"ftol": 3e-15, "gtol": 1e-5, "finite_diff_rel_step": 2e-5, "maxls": 40})
                    if result.success:
                        solutions.append((result.fun, result.x))
                    else:
                        print("unconverged start", start, result.message, flush=True)
                solutions.sort(key=lambda entry: entry[0])
                total, best = min([*solutions, (objective(endpoint), endpoint)], key=lambda x: x[0])
                if len(solutions) < 2 or solutions[1][0]-total > .01:
                    raise RuntimeError(f"Separated starts disagree at tolerance {tol}: {solutions}")
                if best_previous is not None and abs(best_previous-total) > .01:
                    raise RuntimeError("Unstable minimum at refined integration tolerance")
                best_previous = total
                s, b, ruler, speed = components(best, tol)
                dof = len(z)-5-extra
                print(extra, "ceiling", ceiling, "rtol", tol, "Om,lambda,fraction", best,
                      "s", speed, "SN", s, "BAO", b, "ruler", ruler, "total", total,
                      "exponential minus restricted", total-restricted_score,
                      "tails", chi2.cdf(total, dof), chi2.sf(total, dof),
                      "start totals", [round(x[0], 5) for x in solutions], flush=True)
            if ceiling == 8. or best[1] < ceiling-1e-5:
                break
            ceiling = 8.
            starts = [*starts, (.30, 6., .6), (.35, 7., -.6)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    compare(parser.parse_args().directory)
