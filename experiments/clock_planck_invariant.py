"""Retrospective common residual spaces for the discrete optical-depth grid."""
import csv
from pathlib import Path
from itertools import product
import numpy as np
from numpy.linalg import norm
from scipy.stats import chi2, norm as normal


def grid():
    path = Path(__file__).resolve().parents[1]/'data/clock-planck-calibration.csv'
    with path.open() as stream:
        rows = {(m,int(round(float(t)*100)),int(f)): list(map(float,v[4:]))
                for m,t,f,*v in list(csv.reader(stream))[1:]}
    # Dimensions are solver setting, history, optical-depth step and band.
    return np.array([[[rows[m,t,f] for t in (-1,0,1)]
                      for m in ('induced','vacuum')] for f in (0,1)])


def project(values,full):
    # Each displacement difference cancels the common conditioning data.
    fine = values[1]
    columns = ((fine[:,[0,2]]-fine[:,1:2]).reshape(4,9) if full
               else (fine[:,2]-fine[:,0])/2)
    _,s,v = np.linalg.svd(columns,full_matrices=True)
    assert s[-1]>1e-7*s[0]
    keep = v[len(s):].T
    return values@keep,s


def audit(values,full):
    out,s = project(values,full)
    center = out[:,:,1,:]
    moved = norm(out-center[:,:,None,:],axis=-1)
    score = norm(out,axis=-1)**2
    tails = chi2.sf(score,out.shape[-1])
    shift = norm(center[1]-center[0],axis=-1)
    print('singular, movement, refinement',s,moved.max(),shift)
    print('center scores, min tail',score[:,:,1],tails.min())
    for f in (0,1):
        raw = values[f,:,1]
        retained = norm(center[f,0]-center[f,1])**2/norm(raw[0]-raw[1])**2
        print('retained',f,retained,score[f,:,1]/norm(raw,axis=-1)**2)
        comparisons = []
        for i,j in product(range(3),repeat=2):
            d = norm(out[f,0,i]-out[f,1,j])
            loss = (score[f,0,i]-score[f,1,j])/2
            upper = loss+normal.ppf(.95)*d
            power = normal.cdf(.5/d-d/2-normal.ppf(.95)) if d else 1.
            comparisons.append((d,upper,power))
        print('ranges',np.min(comparisons,axis=0),np.max(comparisons,axis=0))
    return moved.max(),tails.min(),shift.max()


if __name__=='__main__':
    for full in (False,True):
        audit(grid(),full)
