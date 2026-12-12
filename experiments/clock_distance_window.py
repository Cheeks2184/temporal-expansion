"""Retrospective finite radial and angular velocity response. No magnitude inputs."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sys

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import spherical_jn
from scipy.integrate import simpson

from experiments.boss_primary_growth import inputs, run_class
from experiments.class_columns import class_columns
from experiments.pantheon_membership import COVARIANCE, HOYT, digest, line_digest, projection


def design(root):
    path = Path(__file__).resolve().parents[1]/'data/pantheon-membership.json'
    assert digest(path) == '48998f6eea2e9a13f24be1ebd510ef9cf74a76c8e5e7a44fc01c10fc66200571'
    mask = json.loads(path.read_text())
    for name in (HOYT,COVARIANCE):
        assert digest(root/name) == mask['source_files'][name]['sha256']
    rows = list(projection(root/HOYT,'CID RA DEC zHD'))
    assert line_digest(mask['retain_rows']) == mask['retained_row_indices_sha256']
    keep = [i for i in mask['retain_rows'] if .023 <= float(rows[i]['zHD']) <= .15]
    with (root/COVARIANCE).open() as stream:
        n = int(next(stream))
        assert n == len(rows)
        matrix = np.fromiter(map(float,stream),dtype=float).reshape(n,n)[np.ix_(keep,keep)]
    assert np.max(abs(matrix-matrix.T))<1e-7
    ra,dec,z = np.array([[float(rows[i][key]) for i in keep] for key in ('RA','DEC','zHD')])
    ra,dec = np.deg2rad(ra),np.deg2rad(dec)
    sky = np.array([np.cos(ra)*np.cos(dec),np.sin(ra)*np.cos(dec),np.sin(dec)]).T
    print(len(z),len({rows[i]['CID'] for i in keep}),line_digest(keep))
    return z,sky,(matrix+matrix.T)/2


def transfers(binary,name,z,fine):
    pars = inputs(name)
    grid = np.linspace(0,.15,13 if fine else 7)
    kh = np.geomspace(.05,.2,513 if fine else 257)
    k = kh*pars['H0']/100
    with TemporaryDirectory() as tmp:
        pars.update({"gauge":"newtonian","output":"mPk,dTk,vTk","root":Path(tmp)/"win_",
                     "z_pk":','.join(f'{x:.6f}' for x in grid),"P_k_max_h/Mpc":10 if fine else 5,
                     "k_per_decade_for_pk":90 if fine else 45,"k_per_decade_for_bao":120 if fine else 90,
                     "background_Nloga":80000 if fine else 40000,
                     "tol_perturbations_integration":1e-6,"write background":"yes"})
        run_class(binary,tmp,pars)
        bg, = Path(tmp).glob('*background.dat')
        red, hub, dist = class_columns(bg,('z','H [1/Mpc]','comov. dist.'))
        chi = CubicSpline(red[::-1],dist[::-1])(z)
        inv = (1+z)/(chi*CubicSpline(red[::-1],hub[::-1])(z))
        vel = []
        for i,epoch in enumerate(grid,1):
            tk, = Path(tmp).glob(f'*z{i}_tk.dat')
            with tk.open() as stream:
                assert abs(float(next(stream).split('z=')[1].split()[0])-epoch)<1e-6
            q,tb,tc = class_columns(tk,('k (h/Mpc)','t_b','t_cdm'))
            b,c = pars['omega_b'],pars['omega_cdm']
            theta = (b*tb+c*tc)/(b+c)
            vel.append(CubicSpline(np.log(q),theta,extrapolate=False)(np.log(kh))/k)
        v = CubicSpline(grid,vel,axis=0)(z)
    mag = (5/np.log(10))*(1-inv[:,None])*v*np.sqrt(pars['A_s']*(k/.05)**(pars['n_s']-1))
    return chi, inv, k, mag


def contrast(delta,templates,cov):
    chol = np.linalg.cholesky(cov)
    x = np.linalg.solve(chol,templates)
    y = np.linalg.solve(chol,delta)
    resid = y-x@np.linalg.lstsq(x,y,rcond=None)[0]
    norm = np.linalg.norm(resid)
    w = np.linalg.solve(chol.T,resid/norm)
    np.testing.assert_allclose(w@templates,0,atol=1e-9)
    np.testing.assert_allclose(w@cov@w,1,atol=1e-10)
    return w,norm


def covariance(sky,chi,inv,k,mag):
    pos = chi[:,None]*sky
    delta = pos[:,None,:]-pos[None,:,:]
    radius = np.linalg.norm(delta,axis=-1)
    unit = delta/np.where(radius==0,1,radius)[:,:,None]
    a = sky@sky.T
    b = np.einsum('ijc,ic->ij',unit,sky)*np.einsum('ijc,jc->ij',unit,sky)
    # With polar axis along each separation, integrate the azimuth
    # analytically and check the remaining polar integral on selected pairs.
    mu, weight = np.polynomial.legendre.leggauss(160)
    for i,j in [(0,0),(0,-1),(15,60),(100,200)]:
        phase = k[-1]*radius[i,j]
        direct = weight@((b[i,j]*mu**2+(a[i,j]-b[i,j])*(1-mu**2)/2)*np.cos(phase*mu))/2
        theory = a[i,j]*spherical_jn(0,phase)/3+(a[i,j]/3-b[i,j])*spherical_jn(2,phase)
        np.testing.assert_allclose(direct,theory,rtol=0,atol=1e-12)
    cov = np.zeros_like(radius)
    # Simpson with uniform spacing in log k. Coincident points use j2(0)=0.
    weights = np.full(len(k),2.)
    weights[1::2] = 4
    weights[[0,-1]] = 1
    weights *= np.log(k[-1]/k[0])/(3*(len(k)-1))
    for wave,wt,v in zip(k,weights,mag.T):
        arg = wave*radius
        kernel = a*spherical_jn(0,arg)/3+(a/3-b)*spherical_jn(2,arg)
        cov += wt*kernel*np.outer(v,v)
    eig = np.linalg.eigvalsh(cov)
    assert eig[0] >= -1e-10*eig[-1]
    np.testing.assert_allclose(cov[radius==0],np.broadcast_to(np.diag(cov),cov.shape)[radius==0],
                               atol=1e-14,rtol=1e-10)
    return cov


def noise(sky,w,chi,inv,k,mag):
    cov = covariance(sky,chi,inv,k,mag)
    mono = np.sum(w[:,None]*mag*spherical_jn(1,chi[:,None]*k),axis=0)
    smooth = simpson(mono**2,x=np.log(k))
    actual = w@cov@w
    assert 0 <= smooth <= actual
    return np.sqrt([actual,smooth])


def run(binary,root):
    z,sky,cov = design(root)
    results = []
    for fine in (False,True):
        vacuum,rolling = [transfers(binary,name,z,fine) for name in ('vacuum','induced')]
        templates = np.column_stack([np.ones(len(z)),sky*vacuum[1][:,None]])
        w,norm = contrast(5*np.log10(rolling[0]/vacuum[0]),templates,cov)
        result = np.r_[norm,noise(sky,w,*vacuum),noise(sky,w,*rolling)]
        print(fine,result,flush=True)
        results.append(result)
    change = abs(results[0]-results[1])
    print('change',change)
    assert change[0]<.0001 and max(change[1:])<.002


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:]))
