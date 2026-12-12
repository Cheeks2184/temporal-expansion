"""Retrospective conditional PP sensitivity to inherited PT cross windows."""
import csv
from pathlib import Path
from unittest.mock import patch
import numpy as np
from numpy.linalg import cholesky, norm, solve
from scipy.stats import chi2, norm as gaussian
from scipy.optimize import brentq
from planckpr4lensing import ISWLensingTT
from planckpr4lensing.iswlens_jtliks.lik import cobaya_jtlik

PT = np.array([[-.01620,.34145,.07160,-.13761,-.91004,-.29695,-.20874],
               [-.00190,.36177,.09289,-.11710,-.89107,-.28010,-.19425]])
CUT = chi2.isf(.025,9)


def covariance(edge):
    # Intercept only the inherited rebinning step, preserving the release files.
    original = cobaya_jtlik.rebin
    seen = []
    def rebin(self,edges):
        assert list(edges['pp'])==[8,40,84]
        seen.append(edge)
        return original(self,dict(edges,pp=np.array([8,edge,84])))
    with patch.object(cobaya_jtlik,'rebin',rebin):
        c = ISWLensingTT().mylik.cov
    assert seen==[edge] and np.max(abs(c-c.T))<1e-11
    cholesky((c+c.T)/2)
    return (c+c.T)/2


def radius(x,y):
    return brentq(lambda r: (y+r*x)**2-CUT*(1-r*r),0,1)


def main():
    a,b = covariance(40),covariance(41)
    assert not np.any(a[90:,:83])
    i,j = np.nonzero(abs(a-b)>1e-12)
    assert len(i)>0 and all(83<=min(p,q)<90<=max(p,q)<92 for p,q in zip(i,j))
    l = cholesky(a[:90,:90])[83:,83:]
    m = cholesky(a[90:,90:])
    x = solve(l,PT.T)
    ex = norm(np.linalg.inv(l),2)*np.sqrt(7)*5.01e-6
    def block(c):
        return solve(m,solve(l,c[83:90,90:]).T)
    r,s = block(a),block(b)
    def noise(r):
        return cholesky(np.eye(9)-r@r.T)
    with (Path(__file__).resolve().parents[1]/'data/clock-planck-pp.csv').open() as f:
        rows = {row[0]:list(map(float,row[2:])) for row in csv.reader(f) if row[1]=='refined'}
    w = np.array([rows['induced'],rows['vacuum']]).T
    y = noise(r)@w+r@x
    ey = norm(r,2)*ex+2e-11
    new = solve(noise(s),y-s@x)
    err = norm(solve(noise(s),r-s),2)*ex+3e-11
    print('correlations, movement, errors',norm(r,2),norm(s,2),norm(r-s,2),ex,ey,err)
    assert np.max(abs((y*y).sum(axis=0)-[9.827737,9.075687]))<1e-4
    for v in (w,new):
        scores = (v*v).sum(axis=0)
        d = norm(v[:,0]-v[:,1])
        upper = (scores[0]-scores[1])/2+gaussian.ppf(.95)*d
        power = gaussian.cdf(.5/d-d/2-gaussian.ppf(.95))
        print(scores,chi2.sf(scores,9),norm(v-w,axis=0),d,upper,power)
        assert max(scores)<CUT and upper>.5 and power<.8
    assert max(norm(new-w,axis=0))<.05 and max(abs((new*new-w*w).sum(axis=0)))<.2
    for u,v in zip(norm(x,axis=0),norm(y,axis=0)):
        print('norms, worst score, radius',u,v,(v+.25*u)**2/.9375,
              radius(u+ex,v+ey),radius(u-ex,v-ey))
    dx,dy = norm(x[:,0]-x[:,1])+2*ex,norm(y[:,0]-y[:,1])-2*ey
    # The joint squared distance is at least the marginal PP distance squared.
    floor = np.sqrt(dy**2-dx**2)
    print('contrast',dx,dy,floor,gaussian.cdf(.5/floor-floor/2-gaussian.ppf(.95)))
    assert err<1e-6 and floor>.3


if __name__ == '__main__':
    main()
