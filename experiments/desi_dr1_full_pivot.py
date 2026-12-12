"""DR1 QSO leading three coordinates. Marginalize shape without reading its value."""
from pathlib import Path
import sys

import h5py
import numpy as np
from cosmoprimo.fiducial import DESI

from experiments.desi_dr1_qso import geometry, distances
from experiments.desi_dr1_shapefit import Z, physics, transfer


def reference():
    cosmo = DESI(engine='camb')
    fo = cosmo.get_fourier()
    dd, tt = [fo.pk_interpolator(of=field).to_1d(z=Z) for field in ('delta_cb','theta_cb')]
    dm = cosmo.comoving_angular_distance(Z)
    dh = 2997.92458/cosmo.efunc(Z)
    r = cosmo.rs_drag
    return r, (Z*dm**2*dh)**(1/3)/r, dh/dm, tt.sigma8()/dd.sigma8()*np.sqrt(dd(.03))


def theory(binary):
    ruler, dv, ap, amp = reference()
    print('reference', ruler, dv, ap, amp, flush=True)
    predictions = []
    for fine in (False, True):
        rows = []
        for name in ('fid','induced','vacuum'):
            rd, sig, vel, _, pk = transfer(binary,physics(name),fine)
            s = rd/ruler
            df = vel/sig*np.sqrt(pk(.03/s)/s**3)/amp
            if name == 'fid':
                print('reference control',df)
                assert abs(df-1) < .005
            else:
                vol, ratio, _ = distances(binary,name,Z,fine)
                rows.append([[vol/dv,ratio/ap,df],[vol/26.02780038908044,ratio/.4228,df]])
        predictions.append(rows)
    coarse, fine = np.array(predictions)
    print('theory',fine,'movement',abs(coarse/fine-1).max(),flush=True)
    assert abs(coarse/fine-1).max() < .001
    return coarse, fine


def score(path, predictions):
    z, fid, pair, _ = geometry(path)
    assert z == Z and fid == 26.02780038908044
    with h5py.File(path) as f:
        obs = np.r_[pair, f['observable/shapefit/df/value'][0]]
        cov = f['covariance/value'][:3,:3]
    print('measurement',obs,cov)
    np.testing.assert_allclose(cov,cov.T,rtol=0,atol=1e-14)
    white = (np.array(predictions)-obs) @ np.linalg.inv(np.linalg.cholesky(cov)).T
    q = np.stack([(white**2).sum(-1),white[...,2]**2],axis=-1)
    print('scores',q,'signed last',white[...,2], 'separation',np.linalg.norm(white[1,0,0]-white[1,1,0]))
    print('score movement',abs(q[1]-q[0]).max())
    assert abs(q[1]-q[0]).max() < .02
    passed = q <= [7.815,3.842]
    assert np.all(passed == passed[1,:,0:1,:])


if __name__ == '__main__':
    values = theory(Path(sys.argv[1]).resolve())
    if len(sys.argv) == 3:
        score(Path(sys.argv[2]),values)
