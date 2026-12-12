"""Minimax linear contrast with fixed signal and a variance budget."""
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq

from experiments.clock_distance_window import design, transfers, contrast, covariance


def minimax(d,templates,cov,matrices,target=None):
    w, signal = contrast(d,templates,cov)
    chol = np.linalg.cholesky(cov)
    # Rescale the matched solution when extra nulls consume information.
    if target is not None:
        w *= target/signal
        signal = target
    base = chol.T@w
    # Preserve the template nulls and the response itself.
    basis = np.column_stack([templates,d])
    q = np.linalg.qr(np.linalg.solve(chol,basis),mode='complete')[0]
    null = np.linalg.solve(chol.T,q[:,basis.shape[1]:])
    radius2 = 1/.9**2-base@base
    assert radius2 > 0

    def fixed(mix):
        a = mix*matrices[0]+(1-mix)*matrices[1]
        block = null.T@a@null
        linear = null.T@a@w
        eigen, vectors = np.linalg.eigh((block+block.T)/2)
        c = vectors.T@linear
        # A positive multiplier removes singular duplicate rows.
        def slack(lam):
            return np.sum((c/(eigen+lam))**2)-radius2
        if slack(1e-10) <= 0:
            lam = 1e-10
        else:
            lam = brentq(slack,1e-10,100,xtol=1e-14)
        assert min(eigen)+lam>0
        step = -vectors@(c/(eigen+lam))
        lower = w@a@w - (c*c)@(1/(eigen+lam)) - lam*radius2
        step *= min(1,np.sqrt(radius2)/(np.linalg.norm(step)+1e-16))*(1-1e-10)
        u = w+null@step
        vals = np.array([u@mat@u for mat in matrices])
        return vals[0]-vals[1],u,vals,lower,lam

    if fixed(1)[0]>=0:
        mix = 1.
    elif fixed(0)[0]<=0:
        mix = 0.
    else:
        mix = brentq(lambda m:fixed(m)[0],0,1)
    _,u,vals,lower,lam = fixed(mix)
    np.testing.assert_allclose(u@basis,np.r_[np.zeros(templates.shape[1]),signal],atol=1e-9,rtol=0)
    cost = u@cov@u
    assert cost<=1/.9**2 and base@base>=1-1e-10
    upper = np.sqrt(max(vals))
    assert 0 <= lower and -1e-10 <= upper-np.sqrt(lower) < .0001
    print('signal, variance, mix, multiplier, rms, lower',signal,cost,mix,lam,
          np.sqrt(vals),np.sqrt(lower),flush=True)
    return u,upper


def run(binary,root):
    z,sky,cov = design(root)
    results = []
    for fine in (False,True):
        vacuum,rolling = [transfers(binary,name,z,fine) for name in ('vacuum','induced')]
        templates = np.column_stack([np.ones(len(z)),sky*vacuum[1][:,None]])
        d = 5*np.log10(rolling[0]/vacuum[0])
        mats = [covariance(sky,*data) for data in (vacuum,rolling)]
        w,rms = minimax(d,templates,cov,mats)
        results.append(rms)
        if not fine:
            coarse = mats
        else:
            print('fine weights on coarse matrices',np.sqrt([w@mat@w for mat in coarse]))
    assert abs(results[0]-results[1])<.002


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:]))
