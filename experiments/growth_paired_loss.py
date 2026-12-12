"""Block scores without requiring estimated off-block covariances."""
from pathlib import Path
import sys

import numpy as np
from scipy.stats import norm

from experiments.growth_common_null import inputs, DR16


def component(pred, obs, cov, ix):
    lower = np.linalg.cholesky(cov[np.ix_(ix,ix)])
    r,v = np.linalg.solve(lower,(pred-obs)[:,ix].T).T
    return (r-v) @ (r+v)/2, np.linalg.norm(r-v)


def score(parts, margin):
    loss, d = np.array(parts).T
    t, v = loss.sum(), d@d
    worst = d.sum()
    sigma = np.array([np.sqrt(v),worst])
    upper = t+norm.ppf(.95)*sigma
    power = norm.cdf((margin-v/2)/sigma-norm.ppf(.95))
    # A single robust upper limit uses worst for its cutoff even when
    # the actual score variance is smaller. A closed polygon gives zero noise.
    # Align the largest projection against the rest when a polygon
    # cannot close. The weakest power is then at the minimum variance
    # if the decision threshold is at or below the expected loss.
    gap = margin-v/2-norm.ppf(.95)*worst
    if gap <= 0:
        minimum = max(0., 2*d.max()-worst)
        power[1] = norm.cdf(gap/minimum) if minimum else 0.
    limit = min((margin-t)/norm.ppf(.95),
                (margin-v/2)/(norm.ppf(.95)+norm.ppf(.80)))
    cap = None
    # Report the supremum only if independence itself is admissible.
    # The observed upper limit is strict, so the endpoint can be excluded.
    if upper[0] < margin and limit > 0 and limit**2 >= v and len(parts)>1 and worst**2>v:
        cap = min(1.,(limit**2-v)/(worst**2-v))
    return np.r_[t,v/2,sigma,upper,power],cap


def run(*paths):
    _, blocks, grid, obs, cov = inputs(*paths)
    old = component(np.array(DR16),obs,cov,[0,1,2])
    for margin in (.5,.125):
        print('DR16',margin,score([old],margin))
        for ix in ([0,1,2,3],[0,1,2]):
            results = []
            for i,pred in enumerate(grid):
                parts = [component(p,*block,ix) for p,block in
                         zip(pred.transpose(1,0,2),blocks,strict=True)]
                lengths = [d for _, d in parts+[old]]
                assert 2*max(lengths) < sum(lengths)
                row,cap = score(parts+[old],margin)
                results.append(row)
                if i==1:
                    print(len(ix),margin,row,'cap supremum',cap)
            checks = np.array(results)[:,4:]
            passed = np.c_[checks[:,:2]<margin,checks[:,2:]>=.8]
            print('range',np.ptp(checks,axis=0),'same',np.all(passed==passed[1]))
            assert np.all(passed==passed[1]) and np.ptp(checks,axis=0).max()<.002


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:]))
