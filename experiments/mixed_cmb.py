"""Matched compressed-CMB, DESI and supernova background comparison."""
import argparse
import json
from pathlib import Path

import camb
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import solve_triangular
from scipy.optimize import minimize

from experiments.mixed_bao import DATA, DistanceFit, MODELS
from experiments.mixed_supernova import SupernovaFit, verify_inputs

C = 299792.458
TEMPERATURE = 2.7255


def dark_density(a, model, shape):
    if model == "lapse":
        y, power = shape
        return (y + (1 - y) * a**(3 * power))**(-1 / power)
    if model == "cpl":
        w, wa = shape
        return a**(-3 * (1 + w + wa)) * np.exp(-3 * wa * (1 - a))
    return 1.0


def background_params(model, h, ob, oc, shape, a_nodes):
    p = camb.CAMBparams()
    p.set_cosmology(H0=100*h, ombh2=ob, omch2=oc, mnu=.06, nnu=3.046, TCMB=TEMPERATURE)
    if model == "lapse":
        y, power = shape
        w = -y / (y + (1-y)*a_nodes**(3*power))
        p.set_dark_energy_w_a(a_nodes, w, dark_energy_model="ppf")
    elif model == "cpl":
        p.set_dark_energy(w=shape[0], wa=shape[1], dark_energy_model="ppf")
    return p


class GeometryFit:
    def __init__(self, directory, refined=False, native_summary=None):
        self.bao = DistanceFit()
        self.sn = SupernovaFit(directory)
        self.native_summary = native_summary
        self.table = json.loads((DATA / "planck-distance.json").read_text())
        errors = np.array(self.table["sigma"])
        self.precision = np.linalg.inv(np.outer(errors, errors) * self.table["correlation"])
        self.redshifts = np.linspace(0, max(self.sn.z) + .001, 401 if refined else 201)
        # Resolve the late transition and the endpoint of the CAMB spline.
        self.a = np.r_[np.geomspace(1e-8, .2, 120, endpoint=False),
                       np.linspace(.2, 1, 1601 if refined else 801)]
        nodes, weights = np.polynomial.legendre.leggauss(128 if refined else 64)
        self.unit_nodes, self.unit_weights = (1 + nodes) / 2, weights / 2

    def matched(self, zstar, h, ob, matter, model, shape):
        equality = 25000 * matter * h**2 * (TEMPERATURE / 2.7)**(-4)
        rad = matter / (1 + equality)
        def scaled_hubble(a):
            return np.sqrt(rad + matter*a + (1 - matter - rad)*a**4*dark_density(a, model, shape))

        # The log(a) substitution resolves both ends of the distance integral.
        duration = np.log1p(zstar)
        a = np.exp(-duration * self.unit_nodes)
        distance = duration * np.dot(self.unit_weights, a / scaled_hubble(a))
        a_star = 1 / (1 + zstar)
        a = a_star * self.unit_nodes
        loading = 31500 * ob * (TEMPERATURE / 2.7)**(-4)
        sound = a_star * np.dot(self.unit_weights, 1 / (scaled_hubble(a) * np.sqrt(3 * (1 + loading*a))))
        return np.array([np.sqrt(matter) * distance, np.pi * distance / sound, ob])

    def evaluate(self, model, scaled, appendix=False):
        # Similar parameter magnitudes improve finite-difference optimization.
        h, baryon_scaled, cold_scaled, *shape = scaled
        ob, oc = baryon_scaled/100, cold_scaled/10
        if model == "cpl" and sum(shape) >= 0:
            return None
        p = background_params(model, h, ob, oc, shape, self.a)
        if not .05 <= p.omegam <= .6:
            return None
        background = camb.get_background(p)
        derived = background.get_derived_params()
        zstar, rstar, drag = [derived[k] for k in ("zstar", "rstar", "rdrag")]
        early = background.get_background_densities(np.geomspace(1/(1+zstar), 1/101, 33), ["tot","de"])
        if np.max(early["de"] / early["tot"]) >= .001:
            return None
        # The dark fluid endpoint pressure is specified exactly. Differentiate
        # only the non-dark-energy a^4 rho term to retain the neutrino pressure
        # without taking a one-sided derivative of the dark-energy spline.
        da = 1e-5
        dens = background.get_background_densities([1, 1-da, 1-2*da], ["tot","de"])
        other = dens["tot"] - dens["de"]
        derivative = (3*other[0]-4*other[1]+other[2])/(2*da)
        w0 = -1 if model == "vacuum" else (-shape[0] if model == "lapse" else shape[0])
        q0 = 1 - (derivative + (1-3*w0)*dens["de"][0])/(2*dens["tot"][0])
        if q0 > 1e-7:
            return None
        exact_dm = background.comoving_radial_distance(zstar)
        exact_la = np.pi * exact_dm/rstar
        assert drag > rstar and abs(exact_la / (100*np.pi/derived["thetastar"]) - 1) < 1e-5
        if self.native_summary is None:
            target = self.matched(zstar, h, ob, p.omegam, model, shape)
            mean = self.table["appendix_mean"] if appendix else self.table["mean"]
            precision = self.table["appendix_precision"] if appendix else self.precision
        else:
            if appendix:
                raise ValueError("Appendix precision only applies to the Chen compression")
            target = np.array([np.sqrt(p.omegam)*100*h*exact_dm/C, exact_la, ob])
            mean, precision = self.native_summary
        diff = target - mean
        cmb = diff @ precision @ diff
        z = self.bao.z
        dm = background.comoving_radial_distance(z)/drag
        dh = C/background.hubble_parameter(z)/drag
        dv = np.cbrt(z * dm**2 * dh)
        distance = np.select([self.bao.kind=="DM_over_rs", self.bao.kind=="DH_over_rs"], [dm,dh], default=dv)
        residual = self.bao.measured - solve_triangular(self.bao.chol, distance, lower=True)
        bao = residual @ residual
        dm_grid = background.comoving_radial_distance(self.redshifts)
        dm_sn = CubicSpline(self.redshifts,dm_grid)(self.sn.z)
        sn = self.sn.distance_chi2(dm_sn/self.sn.z)
        return np.array([cmb,bao,sn]), (p.omegam,q0,drag,zstar,target,exact_la)

    def fit(self, model, appendix=False, seed=None):
        bounds = [(.50,.90),(1.8,2.6),(.6,1.8)] + MODELS[model][1:]
        extras = {"vacuum":[[],[]], "lapse":[[.6,3],[.8,6],[.6,2]],
                  "cpl":[[-.8,-.6],[-.6,-1.2],[-1,0]]}[model]
        starts = [[.67+.012*i,2.236,1.20]+s for i,s in enumerate(extras)]
        if seed is not None:
            starts = [seed]
        def objective(x):
            result = self.evaluate(model, x, appendix)
            return 1e7 if result is None else sum(result[0])
        fits = [minimize(objective, start, bounds=bounds, method="SLSQP",
                         options={"ftol": 2e-7, "eps": 1e-6, "maxiter": 160}) for start in starts]
        best = min(fits, key=lambda fit: fit.fun)
        if not best.success or best.fun >= 1e7:
            raise RuntimeError(best.message)
        return best.x


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    verify_inputs(args.directory, False)
    fit, refined = GeometryFit(args.directory), GeometryFit(args.directory, refined=True)
    _, fid = fit.evaluate("vacuum", [.6736,2.236,1.20])
    assert abs(fid[4][1]-301.42485)<.01 and abs(fid[4][0]-1.749558)<.0001
    print("fiducial matched and exact acoustic multipoles:",fid[4][1],fid[-1],flush=True)
    for model in MODELS:
        params = fit.fit(model)
        blocks, info = fit.evaluate(model,params)
        precise = refined.evaluate(model,params)[0]
        assert abs(sum(blocks)-sum(precise)) < .02
        rounded_check = fit.fit(model,appendix=True,seed=params)
        other = fit.evaluate(model,rounded_check,appendix=True)[0]
        print(model, params, "CMB BAO SN",blocks, "total",sum(blocks),
              "matter, q0, rdrag, zstar, CMB vector, exact l_A", info,
              "Appendix total",sum(other),flush=True)
