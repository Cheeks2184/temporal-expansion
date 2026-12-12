"""Velocity-only sensitivity, with fixed geometry and density template."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import simpson
from scipy.interpolate import CubicSpline

from experiments.boss_primary_growth import inputs, run_class
from experiments.class_columns import class_columns
from experiments.primordial_growth import rms
from experiments.eboss_qso_transfer import release


def response(binary, model, fine, lower):
    pars = inputs(model)
    count = 32 if fine else 16
    # Keep the last short panel separate from the uniform turn-on interval.
    z = np.r_[1.48, np.linspace(1.5, 2.5, count)]
    q = np.geomspace(.02, .2, 401 if fine else 101)
    with TemporaryDirectory() as tmp:
        pars.update({"gauge":"newtonian", "output":"mPk,dTk,vTk", "root":Path(tmp)/"pv_",
                     "z_pk": ",".join("%.10g"%v for v in z), "P_k_max_h/Mpc":10 if fine else 5,
                     "k_per_decade_for_pk":90 if fine else 45, "write background":"yes",
                     "k_per_decade_for_bao":120 if fine else 90,
                     "tol_perturbations_integration":1e-6})
        run_class(binary, tmp, pars)
        bg, = Path(tmp).glob("*background.dat")
        red, hubble = class_columns(bg, ("z", "H [1/Mpc]"))
        H = CubicSpline(red[::-1], hubble[::-1])(z)
        eta = CubicSpline(red[::-1], 1/hubble[::-1]).antiderivative()
        x = np.clip((eta(2.5)-eta(z))/(eta(2.5)-eta(1.5)),0,1)
        w = x*x*(3-2*x)
        rows = []
        for j, epoch in enumerate(z,1):
            tk, = Path(tmp).glob(f"*z{j}_tk.dat")
            pk, = Path(tmp).glob(f"*z{j}_pk_cb.dat")
            assert abs(float(pk.read_text().splitlines()[0].split("z=")[1].split()[0])-epoch)<1e-4
            if j == 1:
                sigma = rms(pk)
            kh, *fields = class_columns(tk, ("k (h/Mpc)", "d_b", "d_cdm", "t_b", "t_cdm", "psi"))
            rows.append(CubicSpline(np.log(kh),np.array(fields),axis=1,extrapolate=False)(np.log(q)))
    db, dc, tb, tc, psi = np.array(rows).transpose(1,0,2)
    a = 1/(1+z)
    force = (a/H)[:,None]*(q*pars["H0"]/100)**2*psi
    def integral(y):
        return .5*(z[1]-z[0])*(y[0]+y[1])+simpson(y[1:],x=z[1:],axis=0)
    jump = a[0]*tc[0]-a[-1]*tc[-1]
    err = np.max(abs(integral(force)/jump-1))
    ob, oc = pars["omega_b"], pars["omega_cdm"]
    speed = (ob*tb[0]+oc*tc[0])/(ob+oc)
    density = (ob*db[0]+oc*dc[0])/(ob+oc)
    base = -sigma*speed/(a[0]*H[0]*density)
    smooth = base*(1+.1*integral(w[:,None]*force)/(a[0]*speed))
    gain = base*integral(abs(force))/abs(a[0]*speed)
    assert np.all(base>0) and np.all(gain>0)
    envelope = base+.1*gain
    result = np.array([base.min(),base.max(),smooth.min(),smooth.max(),envelope.max(),
                       np.min((lower-base)/gain)])
    print(model, fine, "Euler", err, "bounds", result, flush=True)
    return err,result


if __name__ == '__main__':
    binary,folder=map(Path,sys.argv[1:])
    _,obs,cov=release(folder)
    chol=np.linalg.cholesky(cov)
    for model,geom in (("induced",[29.95936,12.89462]),("vacuum",[30.00300,12.90982])):
        x=np.linalg.solve(chol[:2,:2],geom-obs[:2])
        lower=obs[2]+chol[2,:2]@x-chol[2,2]*np.sqrt(min(3.842,7.815-x@x))
        print("required",lower,flush=True)
        runs=[response(binary.resolve(),model,f,lower) for f in (False,True)]
        assert max(a for a,b in runs)<.001
        assert max(abs(runs[0][1]-runs[1][1]))<.001
