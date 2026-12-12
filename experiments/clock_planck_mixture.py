"""Discrete optical-depth marginalization using only the 719 archive."""
import csv
from pathlib import Path
from math import sqrt, pi
import numpy as np
from scipy.special import logsumexp, ndtr

from experiments.clock_planck_invariant import grid


def calibration():
    path = Path(__file__).resolve().parents[1]/'data/clock-planck-calibration.csv'
    with path.open() as stream:
        scores = {(r['model'], int(r['fine']), float(r['delta_tau'])):
                  sum(float(r[key]) for key in ('plik','lowT','lowE'))
                  for r in csv.DictReader(stream)}
    return np.array([[[scores[m,f,t] for t in (-.01,0,.01)]
                     for m in ('induced','vacuum')] for f in (0,1)])


def bins(n):
    # Include both unbounded tail cells. Reflect probabilities to avoid
    # cancellation in the positive tail and use the exact conditional mean.
    edges = np.r_[-np.inf, np.linspace(-9,9,n+1), np.inf]
    cdf = ndtr(edges)
    p = np.diff(cdf)
    p[len(p)//2:] = p[:len(p)//2][::-1]
    z = -np.diff(np.exp(-edges**2/2)/sqrt(2*pi))/p
    assert abs(p.sum()-1)<1e-13 and abs(p@z)<1e-13
    return p,z


def correction(shifts, log_weights, center, n):
    # Replacing the single central model by a mixture adds a log-sum term
    # to log probability. Only the span of the two shifts is needed.
    basis,_ = np.linalg.qr(shifts[[0,2]].T)
    a = shifts @ basis
    assert np.linalg.norm(a@basis.T-shifts)<1e-12
    assert np.linalg.norm(a,axis=1).max()<.82
    constants = log_weights - shifts@center - (shifts**2).sum(axis=1)/2
    p,z = bins(n)
    value = 0.
    for i in range(0,len(z),32):
        logits = (constants - z[i:i+32,None,None]*a[:,0]
                  - z[None,:,None]*a[:,1])
        value += p[i:i+32] @ (logsumexp(logits,axis=2) @ p)
    return logsumexp(constants), value


def replay(block, primary, prior, n=360):
    logw = np.log(prior) - (primary-primary[:,1:2])/2
    logw -= logsumexp(logw,axis=1,keepdims=True)
    r,v = block[:,1]
    diff = r-v
    witness = 2.45*diff/np.linalg.norm(diff)
    losses = []
    for i,shift in enumerate((v, np.zeros(9), witness)):
        # Use coordinates relative to the observed data, then to vacuum.
        centers = block[:,1] + shift-v
        terms = [c@c/2-correction(b-b[1],lw,c,n)[int(i!=0)]
                 for b,lw,c in zip(block,logw,centers)]
        losses.append(terms[0]-terms[1])
    return np.exp(logw),np.array(losses)


if __name__=='__main__':
    for prior in ([1,4,1],[1,1,1]):
        results = []
        for block, primary in zip(grid(),calibration()):
            w,loss = replay(block,primary,prior)
            print(prior, w, loss)
            results.append(loss)
        print('movement',abs(results[0]-results[1]))
        assert max(abs(results[0]-results[1]))+.001 < .03
        assert all(loss[1]+.0005<.5<loss[2]-.0005 for loss in results)
