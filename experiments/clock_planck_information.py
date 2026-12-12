"""Primal and dual geometric witnesses for common whitening of PP outputs."""
import numpy as np
from numpy.linalg import norm
from experiments.clock_planck_invariant import grid


def bounds(values):
    delta = values[0,1]-values[1,1]
    d = delta/norm(delta)
    a = (values[:,[0,2]]-values[:,1:2]).reshape(4,9)
    for i,row in enumerate(a):
        e = row/norm(row)
        if e@d<0:
            e = -e
        c = e@d
        r = d-c*e
        s = norm(r)
        f = r/s
        t = .05/norm(row)
        assert t<c and c>1/np.sqrt(2)
        u = t*e+np.sqrt(1-t*t)*f
        upper = d@u
        lower = upper * min(1,.05/max(abs(a@u)))
        v = (d - (s*e-c*f))/np.sqrt(2)
        print(i,norm(row),c,s,lower**2,upper**2,
              (c-s)*norm(row)/np.sqrt(2),max(abs(a@v)))


if __name__=='__main__':
    for values in grid():
        bounds(values)
