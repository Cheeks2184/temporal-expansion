"""Forward distance witness with a frozen initial scalar and common ideal radiation."""
import argparse
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize, minimize_scalar

from experiments.lowz_calibration import TwoIntercepts
from experiments.mixed_bao import DistanceFit
from experiments.mixed_supernova import SupernovaFit, verify_inputs

RATIO = .0003


def background_solution(slope, amplitude, initial, tol, initial_speed=0.):
    # In units of today's matter density, closure follows from the integration.
    def rhs(t, state):
        p, log_v, _ = state
        v = np.exp(log_v)
        e = np.sqrt(np.exp(-3*t) + RATIO*np.exp(-4*t) + p*p + v)
        return -3*p + np.sqrt(1.5)*slope*v/e, -np.sqrt(6)*slope*p/e, np.exp(-t)/e

    sol = solve_ivp(rhs, (np.log(initial), 0.), (initial_speed, np.log(amplitude), 0.),
                    method="DOP853", dense_output=True, rtol=tol, atol=tol*1e-3)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol


def forward(z, slope, amplitude, initial, tol, initial_speed=0.):
    sol = background_solution(slope, amplitude, initial, tol, initial_speed)
    p0, lv0, path0 = sol.y[:, -1]
    om = 1/(1+RATIO+p0*p0+np.exp(lv0))
    q = -1 + om*(1.5 + 2*RATIO + 3*p0*p0)
    p, lv, path = sol.sol(-np.log1p(z))
    h = np.sqrt(om*((1+z)**3 + RATIO*(1+z)**4 + p**2 + np.exp(lv)))
    return 1/h, (path0-path)/np.sqrt(om), om, q


def distance_scores(sn, bao, split, radial, distance):
    n = len(bao.z)
    b, ruler = bao.score_distances(radial[:n], distance[:n])
    shape = distance[n:]/sn.z
    common = sn.distance_chi2(shape)
    residual = sn.constant + 5*np.log10(shape)
    residual -= sn.precision_sum@residual/sn.precision_sum.sum()
    separate = common-(split.weight@residual)**2/split.information
    return np.array([common, separate]), b, ruler


def run(directory):
    verify_inputs(directory, False)
    summary = []
    for order, tol in ((24, 2e-9), (48, 1e-11)):
        sn, bao = SupernovaFit(directory, order=order), DistanceFit(order=2*order)
        split = TwoIntercepts(sn, (sn.z < .1).astype(float))
        z = np.r_[bao.z, sn.z]
        nodes, weights = np.polynomial.legendre.leggauss(order)
        quadrature_z = z[:, None]*(1+nodes)/2

        def restricted(point):
            om, y = point
            ox = 1-om*(1+RATIO)

            def inverse(zz):
                scale = 1+zz
                return (om*scale**3 + RATIO*om*scale**4 +
                        ox/np.sqrt(y+(1-y)/scale**6))**-.5

            return distance_scores(sn, bao, split, inverse(z), z*(inverse(quadrature_z)@(weights/2)))

        def acceleration(point):
            om, y = point
            return 3*(1-om*(1+RATIO))*y - 1 - RATIO*om

        @lru_cache(maxsize=512)
        def trial(slope, amplitude, initial):
            radial, dist, om, q = forward(z, slope, amplitude, initial, tol)
            sn_scores, b, ruler = distance_scores(sn, bao, split, radial, dist)
            return sn_scores, b, ruler, om, q

        stage = []
        for extra in (0, 1):
            def reference(point):
                s, b, _ = restricted(point)
                return s[extra]+b

            fits = []
            for start in ((.28, .65), (.32, .95), (.25, 1.), (.4, .85)):
                fit = minimize(reference, start, method="SLSQP", bounds=((.05, .6), (.35, 1.)),
                               constraints=[{"type": "ineq", "fun": acceleration}],
                               options={"ftol": 1e-10, "maxiter": 160})
                if fit.success and acceleration(fit.x) >= -1e-8:
                    fits.append((fit.fun, fit.x))
            vac = minimize_scalar(lambda om: reference((om, 1.)), bounds=(.05, .6), method="bounded")
            best, coords = min([*fits, (vac.fun, (vac.x, 1.))], key=lambda x: x[0])
            if sum(abs(value-best)<.01 for value, _ in fits) < 2:
                raise RuntimeError("Restricted starting points disagree")
            print("order, extra", order, extra, "restricted", best, coords, restricted(coords),
                  "vacuum", vac.fun, flush=True)

            witnesses = []
            for slope in (0., .25, .5, .75, 1., 1.25, 1.5):
                def score(log_amp):
                    s, b, _, om, q = trial(slope, np.exp(log_amp), 1e-9)
                    # Feasible interior candidates alone enter the reported comparison.
                    penalty = max(q, 0.) + max(.05-om, 0.) + max(om-.6, 0.)
                    return s[extra]+b+1e5*penalty

                fit = minimize_scalar(score, bounds=np.log((.25, 30.)), method="bounded",
                                      options={"xatol": 2e-7})
                amp = np.exp(fit.x)
                s, b, ruler, om, q = trial(slope, amp, 1e-9)
                if not fit.success or q>0 or not .05<=om<=.6 or amp*1e-36/RATIO>=.01:
                    continue
                total = s[extra]+b
                if slope == 0:
                    np.testing.assert_allclose(total, vac.fun, rtol=0, atol=.01)
                witnesses.append((total, slope, amp))
                print("witness", extra, slope, amp, "matter,q", om, q, "SN,BAO,ruler",
                      s[extra], b, ruler, "delta", total-best, flush=True)
            score0, slope, amp = min(witnesses)
            s, b, _, om, q = trial(slope, amp, 1e-8)
            if abs(s[extra]+b-score0)>.01 or q>0 or not .05<=om<=.6 or amp*1e-32/RATIO>=.01:
                raise RuntimeError("Later initial epoch changes the witness")
            stage.append([score0, best, s[extra]+b])
            print("best", extra, slope, amp, "score", score0, "delta", score0-best,
                  "later initial score", s[extra]+b, flush=True)
        summary.append(stage)
    np.testing.assert_allclose(*summary, rtol=0, atol=.01)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    run(parser.parse_args().directory)
