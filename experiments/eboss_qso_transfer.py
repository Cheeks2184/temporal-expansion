"""Registered joint DR16 quasar compression, preserving geometry-growth correlations."""
import hashlib
from math import exp
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.interpolate import CubicSpline

from experiments.boss_primary_growth import inputs, run_class, spectra
from experiments.class_columns import class_columns


def release(root):
    prefix = 'sdss_DR16_BAOplus_QSO_FSBAO_DMDHfs8'
    mean, matrix = [root/(prefix+s) for s in ('.dat','_covtot.txt')]
    assert hashlib.sha256(mean.read_bytes()).hexdigest() == 'cddd6cbbca7dadc910a5e8742f1f2144c066cb347b8ba03ae0bd4876fa06d8ed'
    assert hashlib.sha256(matrix.read_bytes()).hexdigest() == '88f844447fb546792769cdf09b4df7b7a7f77a948f02ef371f54a6f7dddb3d41'
    rows = np.loadtxt(mean,dtype=str)
    assert list(rows[:,2]) == ['DM_over_rs','DH_over_rs','f_sigma8']
    assert set(rows[:,0]) == {'1.48'}
    cov = np.loadtxt(matrix)
    np.testing.assert_array_equal(cov,cov.T)
    np.linalg.cholesky(cov)
    return 1.48,rows[:,1].astype(float),cov


def model(binary,name,z,fine,*,both=False):
    pars = inputs(name)
    with TemporaryDirectory() as tmp:
        pars.update({'root':Path(tmp)/'qso_', 'write background':'yes',
                     'output':'', 'thermodynamics_verbose':1,
                     'background_Nloga':80000 if fine else 40000})
        output = run_class(binary,tmp,pars)
        drag = output.split('baryon drag stops at z = ')[1]
        rd = float(re.search(r'comoving sound horizon rs = ([0-9.]+) Mpc',drag)[1])
        path, = Path(tmp).glob('*background.dat')
        red,h,d = class_columns(path,('z','H [1/Mpc]','comov. dist.'))
        hub,chi = CubicSpline(red[::-1],np.column_stack([h,d])[::-1])(z)
    step = .005 if fine else .01
    # CLASS tabulates k in h/Mpc. Multiply a fixed Mpc radius by h.
    radii = [(s,r) for r in (8,12*pars['H0']/100) for s in ('','_cb')]
    p = spectra(binary,name,fine,[(1+z)*exp(sign*step)-1 for sign in (-1,1)],radii=radii)
    rates = (p[:,0]-p[:,1])/(2*step)
    print(name,'drag Mpc',rd,flush=True)
    return np.array([[chi/rd,1/(hub*rd),rates[i]] for i in range(4 if both else 2)])


def run(binary,root):
    z,obs,c = release(root)
    for fine in (False,True):
        pred = np.array([model(binary,name,z,fine) for name in ('induced','vacuum')])
        delta = pred-obs
        # With distances first, the last whitened entry conditions on both.
        white = delta@np.linalg.inv(np.linalg.cholesky(c)).T
        scores = np.stack([(white**2).sum(-1),(white[:,:,:2]**2).sum(-1),white[:,:,2]**2],-1)
        np.testing.assert_allclose(scores[:,:,0],(delta@np.linalg.inv(c)*delta).sum(-1))
        print('predictions',pred,'pulls',delta/np.sqrt(c.diagonal()),'scores',scores,
              'conditional pulls',white[:,:,2],'separation',np.linalg.norm(white[0]-white[1],axis=1))
        if fine:
            changes = abs(old/pred-1).max(),abs(previous-scores).max()
            print('changes',changes)
            assert changes[0]<.0005 and changes[1]<.01
        old,previous = pred,scores


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:]))
