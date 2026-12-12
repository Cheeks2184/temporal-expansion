"""Fixed-total-volume quadratic charge response for a finite CLASS band."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.interpolate import CubicSpline

from experiments.boss_primary_growth import inputs, run_class
from experiments.class_columns import class_columns
from experiments.cold_crossing_risk import L, lattice


def evaluate(binary, gauge, fine):
    kh, count = lattice()
    pars = inputs("induced")
    k = kh*pars["H0"]/100
    weights = 2*np.pi**2/(L*kh)**3*pars["A_s"]*(k/.05)**(pars["n_s"]-1)
    with TemporaryDirectory() as tmp:
        pars.update({"gauge":gauge, "output":"mPk,dTk,vTk", "root":Path(tmp)/"volume_",
                     "z_pk":"1,0", "P_k_max_h/Mpc": 10 if fine else 5,
                     "k_per_decade_for_pk": 90 if fine else 45,
                     "k_per_decade_for_bao": 120 if fine else 90,
                     "background_Nloga": 80000 if fine else 40000,
                     "tol_perturbations_integration":1e-6,"write background":"yes"})
        run_class(binary,tmp,pars)
        bg, = Path(tmp).glob("*background.dat")
        red, hubble = class_columns(bg, ("z","H [1/Mpc]"))
        logh = CubicSpline(-np.log1p(red),np.log(hubble))
        for i,z in enumerate((1,0),1):
            path, = Path(tmp).glob(f"*z{i}_tk.dat")
            with path.open() as stream:
                assert float(stream.readline().split("z=")[1].split()[0]) == z
            grid, d, t = class_columns(path, ("k (h/Mpc)","d_fld","t_fld"))
            a = 1/(1+z)
            y = pars['lapse_y0']
            enthalpy = (1-y)*a**6/(y+(1-y)*a**6)
            hconf = a*np.exp(logh(np.log(a)))
            # Form the comoving quantity before interpolation so that
            # gauge-dependent density and velocity shifts cancel together.
            transfer = d/enthalpy + 3*hconf*t/(grid*pars['H0']/100)**2
            volume = CubicSpline(np.log(grid),transfer,extrapolate=False)(np.log(kh))
            power = weights*volume**2
            variance = count@power
            mean = enthalpy*variance
            scatter = enthalpy*np.sqrt(2*(count@power**2))
            print(gauge,fine,z,enthalpy,np.sqrt(variance),mean,scatter,flush=True)
            yield mean


if __name__ == '__main__':
    results = np.array([[list(evaluate(Path(sys.argv[1]).resolve(),g,f))
                         for f in (False,True)] for g in ('newtonian','synchronous')])
    print('grid',abs(results[:,0]/results[:,1]-1))
    print('gauge',abs(results[1]/results[0]-1))
    assert abs(results[:,0]/results[:,1]-1).max() < .01
    assert abs(results[1]/results[0]-1).max() < .01
    assert np.all((results>0)&(results<1e-6))
