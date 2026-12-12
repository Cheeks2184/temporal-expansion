"""Blinded ACT lensing geometry, restricted primary calibration and linear stress test."""
import json
from pathlib import Path
import sys

from camb import bbn
import numpy as np

from experiments.act_resolution import load_geometry
from experiments.boss_primary_growth import inputs, DATA
from experiments.lensing_transfer import convergence
from experiments.primary_joint import spectrum_inputs


def project(binary, geometry, fine, *, source_amplitude=None):
    window, ell, chol = geometry
    helium = bbn.get_predictor("PArthENoPE_880.2_standard.dat")
    models = json.loads((DATA/"induced-primary-fits.json").read_text())["sets"]["refined"]["models"]
    columns = []
    for linear in (True, False):
        for name in ("vacuum", "induced"):
            inputs(name)  # Verify training digest, then retain the training physics.
            p = models[name]["params"][:-1]
            tag = "lapse" if name == "induced" else name
            if tag == "lapse":
                p = p+[2.]
            pars = spectrum_inputs(tag, p, helium, linear=linear)
            for key in ("lensing", "format"):
                del pars[key]
            if source_amplitude is not None:
                pars["lcmb_rescale"] = source_amplitude
            power = convergence(binary, tag, fine, calibrated=pars)
            columns.append(window @ np.array([power[l] for l in ell]))
    # Leading Cholesky subblocks are the factors of each marginal covariance.
    return np.array(columns).T, chol


def scores(bands, chol):
    white = np.linalg.solve(chol, bands)
    norm = np.linalg.norm
    rows = []
    for n in range(1, 11):
        v, r, vh, rh = white[:n].T*np.sqrt((790-n)/791)
        def profiled(base, model):
            return norm(base-max(0., base@model/(model@model))*model)
        rows.append([norm(r-v), norm(rh-vh), norm(vh-v), norm(rh-r),
                     profiled(v, r), profiled(vh, rh)])
    return np.array(rows)


def decisions(rows):
    return np.c_[rows[:, :2] >= .5, rows[:, 2:4] <= .25]


if __name__ == "__main__":
    binary, folder = map(Path, sys.argv[1:])
    geometry = load_geometry(folder)
    for fine in (False, True):
        bands, chol = project(binary.resolve(), geometry, fine)
        rows = scores(bands, chol)
        print("fine", fine, flush=True)
        np.savetxt(sys.stdout, np.c_[bands, rows], fmt="%.14g", delimiter=",")
        if fine:
            print("maximum movement", np.max(abs(old-rows)))
            assert np.max(abs(old-rows)) < .05
            assert np.array_equal(decisions(old), decisions(rows))
        old = rows
