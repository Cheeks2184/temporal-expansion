"""DESI galaxy screening. Compute all grid controls before accessing sky coordinates."""
from hashlib import sha256
from pathlib import Path
import sys

import h5py
import numpy as np
from scipy.stats import chi2
from cosmoprimo.fiducial import DESI

from experiments.desi_dr1_qso import distances
from experiments.desi_dr1_shapefit import physics, transfer_grid


def metadata(root):
    manifest = Path(__file__).resolve().parents[1]/'data/desi-dr1-galaxy.sha256'
    rows = []
    for line in manifest.read_text().splitlines():
        digest, name = line.split()
        path = root/name
        assert sha256(path.read_bytes()).hexdigest() == digest
        with h5py.File(path) as f:
            z = f['observable/shapefit'].attrs['zeff']
            for group in ('observable','covariance/observable','window/observable','window/theory'):
                g = f[group+'/shapefit']
                assert g.attrs['zeff'] == z
                assert list(g['labels_values'][:]) == [b'qiso',b'qap',b'df',b'dm']
            np.testing.assert_array_equal(f['window/value'][:],np.eye(4))
            rows.append((z,path))
    assert len(rows) == 5
    return sorted(rows)


def theory(binary, zs):
    c = DESI(engine='camb')
    fo = c.get_fourier()
    dd, tt = [fo.pk_interpolator(of=key) for key in ('delta_cb','theta_cb')]
    ref = []
    for z in zs:
        d, t = dd.to_1d(z=z), tt.to_1d(z=z)
        dm, dh = c.comoving_angular_distance(z), 2997.92458/c.efunc(z)
        ref.append([(z*dm**2*dh)**(1/3)/c.rs_drag,dh/dm,t.sigma8()/d.sigma8()*np.sqrt(d(.03))])
    print('reference',np.array(ref),flush=True)
    results = []
    for fine in (False,True):
        models = []
        for name in ('fid','induced','vacuum'):
            predictions = []
            transfers = transfer_grid(binary,physics(name),fine,zs)
            for z,(rd,sig,vel,pk),(dv,ap,amp) in zip(zs,transfers,ref,strict=True):
                scale = rd/c.rs_drag
                df = vel/sig*np.sqrt(pk(.03/scale)/scale**3)/amp
                if name == 'fid':
                    print('fiducial',fine,z,df,flush=True)
                    assert abs(df-1) < .005
                else:
                    vol, ratio, _ = distances(binary,name,z,fine)
                    predictions.append([vol/dv,ratio/ap,df])
            if predictions:
                models.append(predictions)
        results.append(models)
    out = np.array(results)
    movement = abs(out[0]/out[1]-1).max()
    print('predictions',out,'movement',movement,flush=True)
    assert movement < .001
    return out


def score(rows, values):
    stats = []
    for i,(z,path) in enumerate(rows):
        with h5py.File(path) as f:
            obs = np.array([f['observable/shapefit/'+k+'/value'][0] for k in ('qiso','qap','df')])
            cov = f['covariance/value'][:3,:3]
        np.testing.assert_allclose(cov,cov.T,rtol=0,atol=1e-14)
        w = (values[:,:,i,:]-obs) @ np.linalg.inv(np.linalg.cholesky(cov)).T
        q = np.stack([(w*w).sum(-1),w[...,2]**2],axis=-1)
        print(path.name,z,obs,cov,'full and conditional',q,'signed',w[1,:,2],
              'separation',np.linalg.norm(w[1,0]-w[1,1]))
        stats.append(q)
    stats = np.array(stats)
    limits = chi2.isf(.005,[3,1])
    movement = abs(stats[:,0]-stats[:,1]).max()
    print('maxima',stats[:,1].max(0),'limits',limits,'score movement',movement)
    assert movement < .02
    for cuts in (limits,[7.815,3.842]):
        np.testing.assert_array_equal(stats[:,0]<=cuts,stats[:,1]<=cuts)


if __name__ == '__main__':
    rows = metadata(Path(sys.argv[2]))
    np.set_printoptions(precision=12)
    predictions = theory(Path(sys.argv[1]).resolve(),[z for z,_ in rows])
    if sys.argv[3:] == ['--score']:
        score(rows,predictions)
