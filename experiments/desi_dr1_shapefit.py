"""Blind DR1 theory transfer. No likelihood or observed amplitudes are read."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import re
import sys

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import spherical_jn
from camb import bbn
from cosmoprimo import PowerSpectrumInterpolator1D
from cosmoprimo.bao_filter import PeakAveragePowerSpectrumBAOFilter
from cosmoprimo.fiducial import DESI

from experiments.boss_primary_growth import inputs, DATA, run_class
from experiments.class_columns import class_columns
from experiments.primary_joint import spectrum_inputs
from experiments.primordial_growth import class_inputs, rms

Z = 1.4905017757527006


def physics(name):
    if name == 'fid':
        pars = class_inputs('vacuum')
        del pars['m_ncdm']
        pars.update(h=.6736, omega_b=.02237, omega_cdm=.1200, A_s=2.083e-9,
                    n_s=.9649, N_ur=2.0328, omega_ncdm=.00064420)
        return pars
    inputs(name)
    p = json.loads((DATA/'induced-primary-fits.json').read_text())['sets']['refined']['models'][name]['params'][:-1]
    tag = 'lapse' if name == 'induced' else 'vacuum'
    helium = bbn.get_predictor('PArthENoPE_880.2_standard.dat')
    pars = spectrum_inputs(tag, p + ([2.] if tag == 'lapse' else []), helium, linear=True)
    for key in ('format', 'lensing', 'l_max_scalars'):
        del pars[key]
    return pars


def transfer(binary, pars, fine):
    step = .005 if fine else .01
    zs = (1+Z)*np.exp(np.array([-step,0.,step]))-1
    results = transfer_grid(binary, pars, fine, zs)
    rd, sig, vel, pk = results[1]
    return rd, sig, vel, (results[0][1]-results[2][1])/(2*step), pk


def transfer_grid(binary, pars, fine, zs, *, with_density=False):
    """Reuse one CLASS evolution for multiple effective redshifts."""
    with TemporaryDirectory() as tmp:
        p = dict(pars)
        p.update({'output':'mPk,dTk,vTk','gauge':'newtonian','write background':'yes',
                  'root':Path(tmp)/'qso_', 'thermodynamics_verbose':1,
                  'z_pk':','.join(map(str,zs)), 'P_k_max_h/Mpc':10 if fine else 5,
                  'k_per_decade_for_pk':90 if fine else 45,
                  'k_per_decade_for_bao':120 if fine else 90,
                  'tol_perturbations_integration':1e-6})
        log = run_class(binary,tmp,p).split('baryon drag stops at z = ')[1]
        rd = float(re.search(r'comoving sound horizon rs = ([0-9.]+) Mpc', log)[1])*p['h']
        def file(suffix):
            path, = Path(tmp).glob('*'+suffix+'.dat')
            return path
        red, hub = class_columns(file('background'), ('z','H [1/Mpc]'))
        expansion = CubicSpline(red[::-1],hub[::-1])
        rows = []
        for i,z in enumerate(zs,1):
            calh = expansion(z)/(1+z)
            k, tb, tc = class_columns(file(f'z{i}_tk'), ('k (h/Mpc)','t_b','t_cdm'))
            theta = (p['omega_b']*tb+p['omega_cdm']*tc)/(p['omega_b']+p['omega_cdm'])/calh
            win = 3*spherical_jn(1,8*k)/(8*k)
            sigv = np.sqrt(np.trapezoid(p['A_s']*(k*p['h']/.05)**(p['n_s']-1)*(theta*win)**2,np.log(k)))
            power = file(f'z{i}_pk_cb')
            pk = PowerSpectrumInterpolator1D(*np.loadtxt(power,unpack=True),
                                             extrap_kmin=1e-7,extrap_kmax=1e2)
            rows.append((rd,rms(power),sigv,pk))
        if with_density:
            nu = class_columns(file('background'), ('(.)rho_ncdm[0]',))
            assert red[-1] == 0.
            return rows, nu[-1]/hub[-1]**2
        return rows


class DragFilter(PeakAveragePowerSpectrumBAOFilter):
    # Match the CLASS ruler used in the AP and pivot calculation.
    name = 'dr1_class_drag'
    def rs_drag_ratio(self):
        return self.ratio


def run(binary):
    fid = DESI(engine='camb')
    for fine in (False,True):
        rows = []
        for name in ('fid','induced','vacuum'):
            p = physics(name)
            rd, sig, vel, derivative, pk = transfer(binary,p,fine)
            if name == 'fid':
                ruler = rd
                check = np.array([rd,sig,vel])/[99.0792,.4042,.3750]-1
            s = rd/ruler
            cosmo = fid.clone(**{key:p[key] for key in ('h','omega_b','omega_cdm','n_s','A_s')})
            filt = DragFilter.__new__(DragFilter)
            filt.ratio = s
            filt.__init__(pk,cosmo=cosmo,cosmo_fid=fid,nk=2048 if fine else 1024)
            smooth = filt.smooth_pk_interpolator()
            k = .03/s
            slope = np.log(smooth(k*1.01)/smooth(k*.99))/np.log(1.01/.99)
            amp = vel/sig*np.sqrt(smooth(k)/s**3)
            if name == 'fid':
                reference, tilt = amp, slope
            raw = amp/reference
            m = slope-tilt
            corrected = raw*np.exp(m/1.2*np.tanh(.6*np.log(ruler/8)))
            rows.append([raw,corrected])
            print(name, fine, rd,sig,vel,derivative,m,raw,corrected,flush=True)
        print('fiducial deviations',check)
        if fine:
            move = abs(np.array(rows)/old-1).max()
            print('maximum movement',move)
            assert move < .001 and max(abs(check)) < .005 and prior < .005
        old, prior = np.array(rows), max(abs(check))


if __name__ == '__main__':
    run(Path(sys.argv[1]).resolve())
