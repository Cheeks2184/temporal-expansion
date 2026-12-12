"""Kac-Rice conditional jet sampling on the exact cubic shell of note 596."""
from itertools import combinations_with_replacement
from math import comb, exp, factorial, log, pi, sqrt
import numpy as np

Z = 6.664


def jets():
    # Coordinates measured in units where trace(C)=5 for every direction.
    n = np.mgrid[-32:33,-32:33,-32:33].reshape(3,-1).T
    k = 2*pi*n
    norm = np.linalg.norm(k,axis=1)
    keep = (norm>=50)&(norm<=200)
    k, norm = k[keep], norm[keep]
    assert len(k)==132940
    scale = sqrt(np.sum(norm)/np.sum(1/norm)/5)
    q = k/scale
    weights = norm**-3
    weights /= weights@(q[:,0]**2)
    pairs, triples = [list(combinations_with_replacement(range(3),i)) for i in (2,3)]
    def design(indices):
        return np.array([np.prod(q[:,row],axis=1) for row in indices])
    def lookup(indices):
        return np.array([indices.index(tuple(sorted(t))) for t in
                         np.ndindex(*(3,)*len(indices[0]))]).reshape((3,)*len(indices[0]))
    p,t = design(pairs),design(triples)
    cov2 = (p*weights)@p.T
    regression = -(t*weights)@q
    cov3 = (t*weights)@t.T-regression@regression.T
    idx, it = lookup(pairs),lookup(triples)
    fourth = cov2[idx[:,:,None,None],idx[None,None,:,:]]
    a,b = fourth[0,0,0,0],fourth[0,0,1,1]
    # C=bI+2b ee^T+(a-3b)diag(e^2); trace of the random Hessian is isotropic.
    det_lower = (b+min(0.,a-3*b))**2*(3*b+min(0.,a-3*b))
    trace_var = weights@((np.sum(q*q,axis=1)*q[:,0])**2)-25
    print("scale, a, b, det lower, trace variance",scale,a,b,det_lower,trace_var,flush=True)
    return scale,det_lower,trace_var,idx,it,fourth,np.linalg.cholesky(cov2),np.linalg.cholesky(cov3)


def second_moment(det_lower, trace_var):
    # r²=Z²+2 Exp(1). Odd Gaussian terms vanish in the sixth power.
    def radial(n):
        return sum(comb(n,i)*Z**(2*(n-i))*2**i*factorial(i) for i in range(n+1))
    return sum(comb(6,2*i)*5**(6-2*i)*radial(4-i)*trace_var**i*double
               for i,double in enumerate((1,1,3,15)))/(3**6*det_lower)


def estimate(setup, seed, total):
    scale,lower,var,idx,it,fourth,l2,l3 = setup
    rng = np.random.Generator(np.random.PCG64(seed))
    accumulated = 0.
    batch = 4096
    assert total%batch == 0
    for _ in range(total//batch):
        r = np.sqrt(Z**2+2*rng.exponential(size=batch))
        e = rng.standard_normal((batch,3))
        e /= np.linalg.norm(e,axis=1)[:,None]
        cov = np.einsum('ijkl,nj,nl->nik',fourth,e,e)
        # Orthogonal Gaussian regression onto the event G e=0.
        g = (rng.standard_normal((batch,6))@l2.T)[:,idx]
        y = np.linalg.solve(cov,g@e[:,:,None])[:,:,0]
        g -= np.einsum('ijkl,nk,nl->nij',fourth,y,e)
        h = (rng.standard_normal((batch,10))@l3.T)[:,it]
        negative = (r[:,None,None]*cov-np.einsum('nijk,nk->nij',h,e)
                    -g@g/r[:,None,None])
        det = np.linalg.det(negative)
        peak = (negative[:,0,0]>0)&(negative[:,0,0]*negative[:,1,1]>negative[:,0,1]**2)&(det>0)
        accumulated += np.sum(r*det*peak/np.sqrt(np.linalg.det(cov)))
    factor = scale**3*exp(-Z*Z/2)/(2*pi*pi)
    value = factor*accumulated/total
    error = factor*sqrt(2*second_moment(lower,var)*log(1e8)/total)
    metric = 2*4000**3*exp(-.5*(.0004*(1-3*32*pi/4000)/4e-5)**2)
    print(seed, value, error, metric, value+error+metric, flush=True)
    return value,value+error+metric


if __name__ == '__main__':
    setup = jets()
    runs = [estimate(setup,59601,2**18),estimate(setup,59602,2**20)]
    assert abs(runs[0][0]-runs[1][0])<.0001
    assert max(x[1] for x in runs)<.01
