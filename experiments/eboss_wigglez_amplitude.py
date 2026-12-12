"""Separate acceptable normalized-growth intervals, with no joint covariance assumed."""
from pathlib import Path
import sys
import numpy as np

from experiments import eboss_qso_transfer as qso
from experiments import wigglez_growth_geometry as wz


def interval(pred,obs,cov,ng,full,conditional):
    # Cholesky whitening lists geometry first. Only the last ng entries
    # respond to growth amplitude. The geometry score remains fixed.
    chol = np.linalg.cholesky(cov)
    signal = np.linalg.solve(chol,np.r_[np.zeros(len(obs)-ng),pred[-ng:]])[-ng:]
    delta = np.linalg.solve(chol,pred-obs)
    geometry = delta[:-ng]@delta[:-ng]
    budget = min(conditional,full-geometry)
    center = 1-signal@delta[-ng:]/(signal@signal)
    best = delta[-ng:]+(center-1)*signal
    if best@best>budget:
        raise ValueError('no allowed amplitude')
    radius = np.sqrt((budget-best@best)/(signal@signal))
    bounds = np.array([max(0.,center-radius),center+radius])
    if bounds[1]<=0:
        raise ValueError("no positive amplitude")
    for amp in bounds:
        residual = pred.copy()
        residual[-ng:] *= amp
        residual -= obs
        score = residual@np.linalg.solve(cov,residual)
        if amp == 0:  # Physical boundary can lie inside the score ellipse.
            assert score <= geometry+budget+1e-10
            continue
        np.testing.assert_allclose(score,geometry+budget,rtol=0,atol=1e-10)
    return bounds


def run(binary,root):
    z,d,c = wz.release()
    t,e,m = qso.release(root)
    for fine in (False,True):
        result = []
        for name in ('induced','vacuum'):
            w = wz.prediction(binary,name,fine,z)
            q = qso.model(binary,name,t,fine)
            for a,b in zip(w,q):
                x = interval(a,d,c,3,16.919,7.815)
                y = interval(b,e,m,1,7.815,3.842)
                joint = [max(x[0],y[0]),min(x[1],y[1])]
                print(name,'WiggleZ',x,'QSO',y,'intersection',joint if joint[0]<=joint[1] else 'empty',flush=True)
                result.append(np.r_[x,y,joint])
        if fine:
            print('max movement',abs(old-result).max())
            np.testing.assert_allclose(old,result,atol=.001,rtol=0)
        old = np.array(result)


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:]))
