"""DESI DR1 quasar ShapeFit geometry only. Never read df or dm observations."""
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

from camb import bbn
import h5py
import numpy as np
from scipy.interpolate import CubicSpline

from experiments.boss_primary_growth import inputs, DATA, run_class
from experiments.class_columns import class_columns
from experiments.primary_joint import spectrum_inputs


def geometry(path):
    assert sha256(path.read_bytes()).hexdigest() == 'bb76db24aa1659eedbccb794ab48a73cef26239eace8147019c737ba18ec67d7'
    with h5py.File(path) as f:
        for prefix in ('observable', 'covariance/observable', 'window/observable', 'window/theory'):
            group = f[prefix + '/shapefit']
            assert list(group['labels_values'][:]) == [b'qiso', b'qap', b'df', b'dm']
            assert group.attrs['zeff'] == 1.4905017757527006
        np.testing.assert_array_equal(f['window/value'][:], np.eye(4))
        g = f['observable/shapefit']
        means = np.array([g[key+'/value'][0] for key in ('qiso','qap')])
        c = f['covariance/value'][:2,:2]
        np.testing.assert_allclose(c, c.T, atol=1e-14, rtol=0)
        return g.attrs['zeff'], g['qiso'].attrs['DV_over_rd_fid'], means, c


def distances(binary, name, z, fine):
    inputs(name)  # Check the calibration hash.
    pars = json.loads((DATA/'induced-primary-fits.json').read_text())['sets']['refined']['models'][name]['params'][:-1]
    tag = 'vacuum' if name == 'vacuum' else 'lapse'
    helium = bbn.get_predictor('PArthENoPE_880.2_standard.dat')
    p = spectrum_inputs(tag, pars + ([2.] if tag == 'lapse' else []), helium, linear=True)
    for key in ('format', 'lensing', 'l_max_scalars'):
        del p[key]
    with TemporaryDirectory() as tmp:
        p.update({'output':'', 'write background':'yes', 'root':Path(tmp)/'dr1_',
                  'background_Nloga':80000 if fine else 40000})
        log = run_class(binary, tmp, p).split('baryon drag stops at z = ')[1]
        rd = float(re.search(r'comoving sound horizon rs = ([0-9.]+) Mpc', log)[1])
        path, = Path(tmp).glob('*background.dat')
        red, hub, chi = class_columns(path, ('z','H [1/Mpc]','comov. dist.'))
        h, d = CubicSpline(red[::-1],np.column_stack([hub,chi])[::-1])(z)
        return np.array([(z*d*d/h)**(1/3)/rd, 1/(d*h), rd])


def run(binary, path):
    z, fid, obs, cov = geometry(path)
    print('geometry', z, fid, obs, cov)
    chol = np.linalg.cholesky(cov)
    for fine in (False, True):
        dist = np.array([distances(binary.resolve(), name, z, fine) for name in ('induced','vacuum')])
        predictions = np.array([dist[:,:2]/[dv,ap] for dv in (fid,26.0292)
                                for ap in (.4228,.4223,.4233)])
        w = (predictions-obs) @ np.linalg.inv(chol).T
        scores = (w*w).sum(axis=-1)
        print('fine', fine, dist, predictions[0], scores, 'separation',np.linalg.norm(w[0,0]-w[0,1]))
        assert np.all((scores <= 5.991) == (scores[0] <= 5.991))
        if fine:
            diff = abs(dist/old-1).max(), abs(scores-previous).max()
            print('refinement', diff)
            assert diff[0] < .001 and diff[1] < .02
            np.testing.assert_array_equal(scores <= 5.991, previous <= 5.991)
        old, previous = dist, scores


if __name__ == '__main__':
    run(*map(Path, sys.argv[1:]))
