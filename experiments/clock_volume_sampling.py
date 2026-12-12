"""Resolve the signed clock expansion on a narrow acoustic window."""
from pathlib import Path
import sys

import numpy as np
from scipy.interpolate import CubicSpline

from experiments.clock_volume_scatter import transfers


def compare(binary):
    x = -.4 + .0005*np.arange(-40,41)
    rows = []
    errors = []
    for sampling in (.1,.001,.0005):
        weights,g,u,phi,geom,hc,k = transfers(binary,'newtonian',False,x,sampling)
        phase = .0005 * k.max() * (np.sqrt(g[:,0])/hc).max()
        assert phase < .4

        def vectors(ids):
            def deriv(y):
                return CubicSpline(x[ids],y[ids],axis=0)(x[ids],1)
            return np.stack([-deriv(u)-12*(g*u)[ids],geom[ids]-3*deriv(phi)])

        def error(test,ref):
            return np.sqrt(np.sum((test-ref)**2 @ weights)/np.sum(ref**2 @ weights))

        full = vectors(np.arange(len(x)))
        a,b = full[:,4:-4]
        rows.append((a,b))
        errors.append(error(a,b))
        print('source, phase, route',sampling,phase,errors[-1],flush=True)
    for row in rows[:-1]:
        errors.extend(error(v,w) for v,w in zip(row,rows[-1]))
        print('versus fine',errors[-2:])
    # Keep the parity-specific spline endpoints outside the comparison.
    for parity in (0,1):
        ids = np.arange(parity,len(x),2)
        keep = (ids>=4)&(ids<len(x)-4)
        small = vectors(ids)[:,keep]
        errors.extend(error(v,w) for v,w in zip(small,full[:,ids[keep]]))
        print('parity',parity,errors[-2:])
    assert max(errors) < .01


if __name__ == '__main__':
    compare(Path(sys.argv[1]).resolve())
