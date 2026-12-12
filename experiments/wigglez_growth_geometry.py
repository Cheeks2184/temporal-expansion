"""Frozen primary cosmologies against the WiggleZ v2 covariance, note 535."""
import json
import re
import sys
from math import exp
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.stats import chi2

from experiments.boss_primary_growth import DATA, inputs, run_class, spectra


def release():
    info = json.loads((DATA/"wigglez-growth-geometry.json").read_text())
    c = np.zeros((9, 9))
    for i, row in enumerate(info["upper_1000C"]):
        c[i, i:] = row
        c[i:, i] = row
    c /= 1000
    np.linalg.cholesky(c)
    np.testing.assert_allclose(np.sqrt(c.diagonal()), info["widths"])
    return np.array(info["redshifts"]), np.array(info["observed"]), c


def prediction(binary, name, fine, z):
    pars = inputs(name)
    with TemporaryDirectory() as tmp:
        pars.update({"root": Path(tmp)/"probe_", "write background": "yes",
                     "output": "", "background_Nloga": 80000 if fine else 40000})
        run_class(binary, tmp, pars)
        path, = Path(tmp).glob("*background.dat")
        header = path.read_text().splitlines()[3]
        assert "4:H [1/Mpc]" in header and "5:comov. dist." in header
        im = int(re.search(r"(\d+):Omega_m\(z\)", header).group(1))-1
        background = np.loadtxt(path, usecols=[0, 3, 4, im])[::-1]
    h, distance = CubicSpline(background[:, 0], background[:, 1:3])(z).T
    acoustic = np.sqrt(background[0, 3])*background[0, 1]*(distance**2*z/h)**(1/3)/z
    step = .005 if fine else .01
    zs = [(1+zi)*exp(sign*step)-1 for zi in z for sign in (-1, 1)]
    samples = spectra(binary, name, fine, zs)
    rates = (samples[:, ::2]-samples[:, 1::2])/(2*step)
    return np.array([np.r_[acoustic, distance*h, rates[i]] for i in (1, 0)])


def scores(c, delta):
    def quad(a, v):
        return v @ np.linalg.solve(a, v)
    # Orthogonalize growth against the geometry residual, preserving its sign.
    b = np.linalg.solve(c[:6, :6], c[:6, 6:]).T
    conditional = quad(c[6:, 6:]-b@c[:6, 6:], delta[6:]-b@delta[:6])
    geometry = quad(c[:6, :6], delta[:6])
    full = quad(c, delta)
    np.testing.assert_allclose(full, geometry+conditional, atol=1e-12)
    return np.array([full, geometry, quad(c[6:, 6:], delta[6:]), conditional])


if __name__ == "__main__":
    z, obs, cov = release()
    print("conditioning", np.linalg.cond(cov), "screens", chi2.ppf(.95, [9, 3]))
    for fine in (False, True):
        predictions = np.array([prediction(Path(sys.argv[1]).resolve(), name, fine, z)
                                for name in ("induced", "vacuum")])
        results = np.array([[scores(cov, v-obs) for v in pair] for pair in predictions])
        if fine:
            print("predictions", predictions, "signed", (predictions-obs)/np.sqrt(cov.diagonal()))
            print("scores", results, "separation", [scores(cov, d)[0]**.5
                                                    for d in predictions[0]-predictions[1]])
            print("refinement", abs(old/predictions-1).max(), abs(previous-results).max())
            np.testing.assert_allclose(old, predictions, rtol=.001, atol=0)
            np.testing.assert_allclose(previous, results, atol=.05, rtol=0)
        old, previous = predictions, results
