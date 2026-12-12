"""Smooth late transport versus full CLASS cb and Weyl, frozen points only."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

from experiments.boss_primary_growth import inputs, run_class
from experiments.class_columns import class_columns

Z = np.array([1., .73, .60, .44, 0.])
K = np.geomspace(150, 600, 9)


def linear_inputs(binary, model, fine, sample_k):
    pars = inputs(model)
    with TemporaryDirectory() as tmp:
        pars.update({"gauge":"newtonian", "output":"mPk,dTk,vTk", "root":Path(tmp)/"full_",
                     "z_pk": ",".join(map(str, Z)), "P_k_max_h/Mpc": 10 if fine else 5,
                     "k_per_decade_for_pk": 90 if fine else 45, "write background":"yes",
                     "k_per_decade_for_bao": 120 if fine else 90,
                     "background_Nloga": 80000 if fine else 40000,
                     "tol_perturbations_integration":1e-6})
        run_class(binary, tmp, pars)
        bg, = Path(tmp).glob("*background.dat")
        red, hubble = class_columns(bg, ("z", "H [1/Mpc]"))
        logh = CubicSpline(-np.log1p(red), np.log(hubble))
        ob, oc = pars["omega_b"], pars["omega_cdm"]
        a = 1/(1+Z)
        full = []
        for i, epoch in enumerate(Z):
            tk, = Path(tmp).glob(f"*z{i+1}_tk.dat")
            with tk.open() as f:
                first = f.readline()
                if "z=" not in first or abs(float(first.split("z=")[1].split()[0])-epoch)>1e-5:
                    raise ValueError(first)
            kh, db, dc, tb, tc, phi, psi = class_columns(
                tk, ("k (h/Mpc)", "d_b", "d_cdm", "t_b", "t_cdm", "phi", "psi"))
            hconf = a[i]*np.exp(logh(np.log(a[i])))
            theta = (ob*tb+oc*tc)/(ob+oc)
            density = (ob*db+oc*dc)/(ob+oc)+3*hconf*theta/(kh*pars["H0"]/100)**2
            values = np.array([density, -theta/hconf, (phi+psi)/2])
            full.append(CubicSpline(np.log(kh), values, axis=1, extrapolate=False)(
                np.log(sample_k)))
    full = np.array(full)
    assert np.isfinite(full).all() and (full != 0).all()

    return full, logh, ob+oc, pars


def compare(binary, model, fine):
    full, logh, matter, _ = linear_inputs(binary, model, fine, K*100/299792.458)
    a = 1/(1+Z)

    def rhs(n, state):
        density, rate = state.reshape(2, -1)
        fraction = matter*(100/299792.458)**2*np.exp(-3*n-2*logh(n))
        return np.r_[rate, 1.5*fraction*density-(2+logh(n, 1))*rate]

    sol = solve_ivp(rhs, (np.log(.5), 0), full[0,:2].flatten(), t_eval=np.log(a),
                    method="DOP853", rtol=1e-11, atol=1e-12)
    assert sol.success
    smooth = np.empty_like(full)
    smooth[:,:2] = sol.y.T.reshape(len(a), 2, len(K))
    smooth[:,2] = full[0,2]*smooth[:,0]/full[0,0]*(.5/a[:,None])
    return smooth/full-1


if __name__ == "__main__":
    for model in ("induced", "vacuum"):
        coarse, fine = [compare(Path(sys.argv[1]).resolve(), model, f) for f in (False, True)]
        print(model, "refinement", abs(coarse-fine).max(), flush=True)
        for component in fine.transpose(1, 0, 2):
            i, j = np.unravel_index(abs(component).argmax(), component.shape)
            print(Z[i], K[j], component[i,j], abs(component[i,j]) < .01, flush=True)
        np.testing.assert_allclose(coarse, fine, atol=.0001, rtol=0)
