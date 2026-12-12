"""Reused DR16 quasar bases and minimum displacement to both thresholds."""
from pathlib import Path
import sys
import numpy as np

from experiments.eboss_qso_transfer import model, release


def threshold(p,obs,c):
    # Covariance-whiten only the two distances. The scalar conditional
    # residual depends on their projection along a single direction.
    chol = np.linalg.cholesky(c[:2,:2])
    x = np.linalg.solve(chol,p[:2]-obs[:2])
    b = np.linalg.solve(chol,c[:2,2])
    s = np.sqrt(c[2,2]-b@b)
    q = p[2]-obs[2]-b@x
    assert q<0 and x@x < 7.815-3.842
    pull = q/s
    shift = max(0.,-q-np.sqrt(3.842)*s)
    step = shift/np.linalg.norm(b)
    xnew = x-step*b/np.linalg.norm(b)
    after = (p[2]-obs[2]-b@xnew)/s
    assert after**2<=3.842+1e-10 and xnew@xnew+after**2<=7.815+1e-10
    return [x@x+pull**2,pull**2,pull,shift/p[2],step,xnew@xnew+after**2]


def run(binary,root):
    z,obs,c = release(root)
    # Hou et al. D15-D18. Use the whole rounded matrix in the new basis.
    alt = np.array([[.6227,.01424,.02235],[.01424,.2195,-.007246],
                    [.02235,-.007246,.001958]])
    bases = [(obs,c),(np.array([30.21,13.23,.458]),alt)]
    for fine in (False,True):
        pred = np.array([model(binary,name,z,fine,both=True) for name in ('induced','vacuum')])
        scores = np.array([[threshold(p,*bases[i//2]) for i,p in enumerate(pair)] for pair in pred])
        print('growth',pred[:,:,2],'scores',scores)
        print('separation',[np.linalg.norm(np.linalg.solve(np.linalg.cholesky(bases[i//2][1]),d))
                            for i,d in enumerate(pred[0]-pred[1])])
        if fine:
            change = abs(old/pred-1).max(),abs(previous-scores).max()
            print('refinement',change)
            assert change[0]<.0005 and change[1]<.01
        old,previous = pred,scores


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:]))
