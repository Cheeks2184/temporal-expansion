"""Retrospective linear velocity envelope for the WiggleZ compression."""
from itertools import product
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.stats import chi2

from experiments.boss_primary_growth import inputs, run_class
from experiments.class_columns import class_columns
from experiments.primordial_growth import rms
from experiments.wigglez_growth_geometry import release, scores


def amplitudes(binary, model, fine, z):
    pars = inputs(model)
    with TemporaryDirectory() as tmp:
        pars.update({"gauge":"newtonian", "output":"mPk,dTk,vTk", "root":Path(tmp)/"pv_",
                     "z_pk": ",".join(map(str, z)), "P_k_max_h/Mpc": 10 if fine else 5,
                     "k_per_decade_for_pk": 90 if fine else 45, "write background":"yes",
                     "k_per_decade_for_bao": 120 if fine else 90,
                     "tol_perturbations_integration":1e-6})
        run_class(binary, tmp, pars)
        bg, = Path(tmp).glob("*background.dat")
        red, hubble = class_columns(bg, ("z", "H [1/Mpc]"))
        conformal = CubicSpline(red[::-1], hubble[::-1])(z)/(1+z)
        ob, oc = pars["omega_b"], pars["omega_cdm"]
        curves = []
        for i, epoch in enumerate(z):
            tk, = Path(tmp).glob(f"*z{i+1}_tk.dat")
            pk, = Path(tmp).glob(f"*z{i+1}_pk_cb.dat")
            with pk.open() as f:
                assert abs(float(f.readline().split("z=")[1].split()[0])-epoch) < 1e-5
            kh, db, dc, tb, tc = class_columns(tk, ("k (h/Mpc)", "d_b", "d_cdm", "t_b", "t_cdm"))
            ratio = -rms(pk)*(ob*tb+oc*tc)/(conformal[i]*(ob*db+oc*dc))
            curves.append(PchipInterpolator(np.log(kh), ratio, extrapolate=False))
        for upper in (.2, .1):
            grid = np.linspace(np.log(.02), np.log(upper), 401 if fine else 101)
            samples = np.array([curve(grid) for curve in curves])
            assert np.isfinite(samples).all() and samples.min() > 0
            yield np.column_stack((samples.min(axis=1), samples.max(axis=1)))


if __name__ == "__main__":
    z, obs, cov = release()
    # Frozen geometry from the refined 535 replay, rounded to eight decimals.
    for model, geom in (("induced", [.47138413,.44339058,.42189815,.50124830,.71909317,.91227112]),
                        ("vacuum", [.47227388,.44458619,.42312876,.49849004,.71616964,.90952044])):
        coarse, fine = (np.array(list(amplitudes(Path(sys.argv[1]).resolve(), model, f, z)))
                        for f in (False, True))
        print(model, "refinement", abs(fine-coarse).max(), flush=True)
        np.testing.assert_allclose(coarse, fine, rtol=0, atol=.001)
        for box in fine:
            values = np.array([scores(cov, np.r_[geom, vertex]-obs) for vertex in product(*box)])
            worst = values[:, [0, 3]].max(axis=0)
            print(box, worst, worst < chi2.ppf(.95, [9, 3]), flush=True)
