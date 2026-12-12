"""Discrete positive-window bounds on an ideal linear 6dFGSv velocity template."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

import numpy as np
from scipy.interpolate import PchipInterpolator

from experiments.boss_primary_growth import inputs
from experiments.class_columns import class_columns
from experiments.primordial_growth import run_class, rms


def response(binary, model, fine):
    pars = inputs("vacuum" if model == "reference" else model)
    if model == "reference":
        from experiments.primary_transfer import vacuum_inputs
        defaults = vacuum_inputs()
        pars.update(H0=67, omega_b=.0489*.67**2,
                    omega_cdm=(.3175-.0489)*.67**2-pars["omega_ncdm"],
                    n_s=.9624, A_s=defaults["A_s"], tau_reio=defaults["tau_reio"])
    with TemporaryDirectory(prefix="te-sixdf-") as tmp:
        pars.update({"gauge":"newtonian", "output":"mPk,vTk", "root":Path(tmp)/"pv_",
                     "z_pk":0, "P_k_max_h/Mpc": 10 if fine else 5,
                     "k_per_decade_for_pk": 90 if fine else 45,
                     "k_per_decade_for_bao": 120 if fine else 90,
                     "tol_perturbations_integration":1e-6})
        run_class(binary, tmp, pars)
        path, = Path(tmp).glob("*_tk.dat")
        kh, tb, tc = class_columns(path, ("k (h/Mpc)", "t_b", "t_cdm"))
        pk, = Path(tmp).glob("*_pk.dat")
        scale = .8344/rms(pk) if model == "reference" else 1.
        ob, oc = pars["omega_b"], pars["omega_cdm"]
        theta = (ob*tb+oc*tc)/(ob+oc)
        k = kh*pars["H0"]/100
        speed = scale*299792.458*theta/k*np.sqrt(pars["A_s"]*(k/.05)**(pars["n_s"]-1))
        if np.any(speed*speed[0] <= 0):
            raise ValueError("velocity transfer crosses zero")
        return PchipInterpolator(np.log(kh), speed, extrapolate=False)


def compare(binary, fine):
    ref = response(binary, "reference", fine)
    for name, proxy in (("induced", .41466569), ("vacuum", .41546345)):
        curve = response(binary, name, fine)
        for lo in (.0005, .005):
            grid = np.linspace(np.log(lo), np.log(.15), 4097 if fine else 2049)
            ratio = curve(grid)/ref(grid)
            if not np.isfinite(ratio).all() or ratio.min() <= 0:
                raise ValueError("invalid coverage or opposite sign")
            bounds = np.array([ratio.min(), ratio.max()])
            effective = .443*bounds
            print(name, lo, bounds, effective, "max width", max(abs(effective-proxy))/.068,
                  "at", np.exp(grid[[ratio.argmin(), ratio.argmax()]]), flush=True)
            yield bounds


if __name__ == "__main__":
    binary = Path(sys.argv[1]).resolve()
    coarse, fine = (np.array(list(compare(binary, f))) for f in (False, True))
    print("max movement", np.max(abs(fine-coarse)))
    np.testing.assert_allclose(coarse, fine, rtol=0, atol=.002)
