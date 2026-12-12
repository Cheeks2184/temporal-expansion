"""Joint within-tracer DR1 ShapeFit test with a mandatory blinded transfer gate."""
from pathlib import Path
import sys

import h5py
import numpy as np
from scipy.stats import chi2
from cosmoprimo import Cosmology, PowerSpectrumBAOFilter
from cosmoprimo.fiducial import DESI

from experiments.desi_dr1_galaxy import metadata
from experiments.desi_dr1_qso import distances, geometry
from experiments.desi_dr1_shapefit import physics, transfer_grid


def slope(filt, pk, cosmo, scale):
    smooth = filt(pk,cosmo=cosmo).smooth_pk_interpolator()
    low, high = smooth(.03*np.array([.99,1.01])/scale)
    return np.log(high/low)/np.log(1.01/.99)


def theory(binary, zs):
    c = DESI(engine='camb')
    fo = c.get_fourier()
    dd, tt = [fo.pk_interpolator(of=k) for k in ('delta_cb','theta_cb')]
    # Initialize peaks on the CAMB fiducial, then reuse them for each CLASS trial.
    filters = [PowerSpectrumBAOFilter(dd.to_1d(z=zs[0]),engine='peakaverage',
                                      cosmo=c,cosmo_fid=c,nk=n) for n in (1024,2048)]
    refs = []
    for z in zs:
        d,t = dd.to_1d(z=z),tt.to_1d(z=z)
        dm,dh = c.comoving_angular_distance(z),2997.92458/c.efunc(z)
        refs.append(((z*dm**2*dh)**(1/3)/c.rs_drag,dh/dm,t.sigma8()/d.sigma8()*np.sqrt(d(.03)),
                     np.array([slope(f,d,c,1.) for f in filters])))
    grids = []
    for fine in (False,True):
        models = []
        for name in ('fid','induced','vacuum'):
            p = physics(name)
            rows, omega = transfer_grid(binary,p,fine,zs,with_density=True)
            trial = Cosmology(H0=p['h']*100,Omega_b=p['omega_b']/p['h']**2,
                              Omega_cdm=p['omega_cdm']/p['h']**2,Omega_ncdm=omega,n_s=p['n_s'])
            trial.rs_drag = rows[0][0]
            scale = trial.rs_drag/c.rs_drag
            result = []
            for z,(_,sig,vel,pk),(dv,ap,amp,tilt) in zip(zs,rows,refs,strict=True):
                df = vel/sig*np.sqrt(pk(.03/scale)/scale**3)/amp
                dm = np.array([slope(f,pk,trial,scale) for f in filters])-tilt
                print(name, fine, z, omega, df, dm, flush=True)
                if name == 'fid':
                    assert abs(df-1)<.005 and max(abs(dm))<.005
                else:
                    vol,ratio,_ = distances(binary,name,z,fine)
                    result.append([vol/dv,ratio/ap,df,*dm])
            if result:
                models.append(result)
        grids.append(models)
    coarse,fine = np.array(grids)
    moves = [abs(coarse[...,:3]/fine[...,:3]-1).max(),abs(coarse[...,3]-fine[...,3]).max(),
             abs(fine[...,4]-fine[...,3]).max()]
    print('movements',moves,flush=True)
    assert np.all(np.array(moves)<[.001,.002,.002])
    return np.stack([coarse[...,:4],fine[...,:4],fine[...,[0,1,2,4]]])


def score(rows, theory):
    stats = []
    for i,(z,path) in enumerate(rows):
        with h5py.File(path) as f:
            obs = np.array([f['observable/shapefit/'+k+'/value'][0] for k in ('qiso','qap','df','dm')])
            cov = f['covariance/value'][:]
        np.testing.assert_allclose(cov,cov.T,rtol=0,atol=1e-14)
        w = (theory[:,:,i]-obs) @ np.linalg.inv(np.linalg.cholesky(cov)).T
        q = np.stack([(w*w).sum(-1),w[...,3]**2],axis=-1)
        print(path.name,'dm',obs[3], 'full and conditional',q[1], 'signed',w[1,:,3],
              'distance',np.linalg.norm(w[1,0]-w[1,1]))
        stats.append(q)
    stats = np.array(stats)
    cuts = chi2.isf(.05/12,[4,1])
    moves = abs(stats-stats[:,1:2]).max(axis=(0,2,3))
    print('thresholds',cuts,'movement',moves,'maxima',stats[:,1].max(0))
    assert moves.max()<.1
    assert np.all((stats<=cuts)==(stats[:,1:2]<=cuts))


if __name__ == '__main__':
    qso = Path(sys.argv[3])
    rows = metadata(Path(sys.argv[2]))+[(geometry(qso)[0],qso)]
    np.set_printoptions(precision=12)
    predictions = theory(Path(sys.argv[1]).resolve(),[z for z,_ in rows])
    if sys.argv[4:] == ['--score']:
        score(rows,predictions)
