"""Linear expansion scatter of the clock normal in the finite 560 cube."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import simpson
from scipy.interpolate import CubicSpline

from experiments.boss_primary_growth import inputs, run_class
from experiments.class_columns import class_columns
from experiments.cold_crossing_risk import L, lattice


def transfers(binary, gauge, fine, x, sampling=None):
    kh, count = lattice()
    pars = inputs('induced')
    k = kh * pars['H0']/100
    weights = count*2*np.pi**2/(L*kh)**3 * pars['A_s']*(k/.05)**(pars['n_s']-1)
    redshifts = np.expm1(-x)
    if len(redshifts) > 100:
        raise ValueError('CLASS output.h supports at most 100 redshifts')
    y = pars['lapse_y0']
    g = y/(y+(1-y)*np.exp(6*x[:,None]))
    # The input line and FileArg each have 1024 bytes including NUL. Keep the
    # original 65-point inputs byte-identical, compact the 81-point window.
    zs = ','.join(f'{z:.12f}' for z in redshifts)
    if len(f'z_pk = {zs}\n'.encode('ascii')) >= 1024:
        zs = ','.join(f'{z:.10f}'.removeprefix('0') for z in redshifts)
    if len(f'z_pk = {zs}\n'.encode('ascii')) >= 1024:
        raise ValueError('CLASS redshift list exceeds FileArg capacity')
    with TemporaryDirectory() as tmp:
        pars.update({'gauge':gauge, 'output':'mPk,dTk,vTk', 'root':Path(tmp)/'work_',
                     'z_pk':zs,
                     'P_k_max_h/Mpc':10 if fine else 5,
                     'k_per_decade_for_pk':90 if fine else 45,
                     'k_per_decade_for_bao':120 if fine else 90,
                     'background_Nloga':80000 if fine else 40000,
                     'tol_perturbations_integration':1e-6, 'write background':'yes'})
        if sampling is not None:
            pars.update(z_max_pk=1, perturbations_sampling_stepsize=sampling)
        run_class(binary,tmp,pars)
        bg, = Path(tmp).glob('*background.dat')
        red, hubble = class_columns(bg, ('z','H [1/Mpc]'))
        logh = CubicSpline(-np.log1p(red),np.log(hubble))
        hc = np.exp(x+logh(x))
        rows = []
        for i,z in enumerate(redshifts):
            path, = Path(tmp).glob(f'*z{i+1}_tk.dat')
            with path.open() as stream:
                assert abs(float(stream.readline().split('z=')[1].split()[0])-z)<1e-6
            grid,d,t,phi,psi = class_columns(path, ('k (h/Mpc)','d_fld','t_fld','phi','psi'))
            shift = hc[i]*t/(grid*pars['H0']/100)**2
            u = d/(1-g[i])+3*shift
            # Form the non-derivative part of the geometric expansion at knots.
            geom = t/hc[i]-3*psi-3*logh(x[i],1)*shift-3*g[i]*u
            rows.append(CubicSpline(np.log(grid),np.stack([u,phi,geom]),axis=1,
                                    extrapolate=False)(np.log(kh)))
    u,phi,geom = np.stack(rows,axis=1)

    return weights, g, u, phi, geom, hc, k


def evaluate(binary, gauge, fine):
    x = np.linspace(-np.log(2), 0, 65)
    weights, g, u, phi, geom, _, _ = transfers(binary, gauge, fine, x)

    def rms(v):
        return np.sqrt((v*v)@weights)

    initial, final = (rms(np.sqrt(g*(1-g))*u)[i] for i in (0,-1))
    for step in (2,1):
        take = slice(None,None,step)
        times = x[take]

        def derivative(field):
            return CubicSpline(times,field[take],axis=0)(times,1)

        continuity = -derivative(u)-12*(g*u)[take]
        scatter = simpson(rms(continuity),x=times)
        geometric = simpson(rms(geom[take]-3*derivative(phi)),x=times) if gauge=='newtonian' else None
        print(gauge, fine, len(times)-1, scatter, geometric,
              initial**2/2, final**2/2, (initial+scatter)**2/2, flush=True)
        yield scatter, geometric, initial, final


if __name__ == '__main__':
    results = [row for gauge in ('newtonian','synchronous') for fine in (False,True)
               for row in evaluate(Path(sys.argv[1]).resolve(),gauge,fine)]
    values = [v for row in results for v in row[:2] if v is not None]
    print('spread',max(values)/min(values)-1)
    assert max(values)/min(values)-1 < .01
    assert all(0 < s < .01 and 0 < end**2/2 <= (start+s)**2/2 < 1e-4
               for s,_,start,end in results)
