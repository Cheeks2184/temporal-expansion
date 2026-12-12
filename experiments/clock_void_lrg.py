"""DR16 void-only marginal screen and reported-correlation sensitivity."""
from math import hypot
from pathlib import Path
import sys
import numpy as np

from experiments.eboss_qso_transfer import model


def score(p, r):
    x,y = p.T
    return (x*x-2*r*x*y+y*y)/(1-r*r)


def analyze(binary):
    # The statistical coefficient need not describe correlated mock biases.
    lo,hi = [(-.154*.077*.018+s*.0162*.0091) /
             (hypot(.077,.0162)*hypot(.018,.0091)) for s in (-1,1)]
    print('systematic correlation envelope',lo,hi)
    for name in ('induced','vacuum'):
        results = []
        for fine in (False,True):
            p = model(binary,name,.69,fine)
            pred = np.column_stack([p[:,0]/p[:,1],p[:,2]])
            pull = (pred-[.868,.356])/[.017,.079]
            x,y = pull.T
            score0 = score(pull,-.154)
            # Invert the joint Gaussian ellipse for the unknown correlation.
            cut = 5.9915
            span = np.sqrt((cut-x*x)*(cut-y*y))
            print(name,fine,'pred',pred,'pull',pull,'joint',score0,
                  'endpoints',score(pull,lo),score(pull,hi),
                  'admissible',(x*y-span)/cut,(x*y+span)/cut,flush=True)
            results.append((pull,score0))
        movement = [np.max(abs(a-b)) for a,b in zip(*results)]
        print('movement',movement)
        assert movement[0]<.01 and movement[1]<.05


if __name__ == '__main__':
    analyze(Path(sys.argv[1]).resolve())
