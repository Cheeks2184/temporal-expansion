"""One DR16 contrast against a six-tracer DR1 growth average."""
from pathlib import Path
import sys

import numpy as np
from scipy.stats import norm

from experiments.growth_common_null import DR16, estimate, inputs


def minimax(s, e):
    # The least noisy active tracers form a prefix, by the KKT conditions.
    if e == 1:
        return (s == s.min()) / (s == s.min()).sum()
    cov = (1-e)*np.diag(s*s) + e*np.outer(s,s)
    for k in range(len(s),0,-1):
        ix = np.argsort(s)[:k]
        w = np.zeros_like(s)
        w[ix] = np.linalg.solve(cov[np.ix_(ix,ix)], np.ones(k))
        if min(w) >= 0:
            w /= w.sum()
            assert min(cov @ w) >= w @ cov @ w - 1e-13
            return w
    raise ValueError("No feasible positive weights")


def score(b, s, w, e):
    t = w*s[:-1]
    var = (1-e)*(t@t) + e*t.sum()**2
    gap = abs(b[-1]-w@b[:-1])
    return np.array([gap/(s[-1]+np.sqrt(var)), gap/np.sqrt(s[-1]**2+var)])


def run(*paths):
    _, blocks, grid, obs, cov = inputs(*paths)
    cutoff = norm.isf(.05/8)
    print('cutoff', cutoff)
    for m in range(2):
        old = estimate(np.array(DR16[m]), obs, cov, [0,1,2])
        for order in ([0,1,3,2],[0,1,2]):
            results = []
            for i, predictions in enumerate(grid[:,m]):
                b,s = np.array([estimate(p,*block,order) for p,block in
                                zip(predictions,blocks,strict=True)]+[old]).T
                w = s[:-1]**-2
                w /= w.sum()
                t = w*s[:-1]
                limit = abs(b[-1]-w@b[:-1])/cutoff
                critical = (np.array([max(0,limit-s[-1])**2, limit**2-s[-1]**2])
                            - t@t)/(t.sum()**2-t@t)
                if i == 1:
                    print(m,len(order),w@b[:-1],b[-1],[float(x) if x >= 0 else None for x in critical])
                values = []
                for e in (0,.1,.25,1):
                    opt = minimax(s[:-1],e)
                    pair = np.r_[score(b,s,w,e),score(b,s,opt,e),score(b,s,np.full(6,1/6),e)]
                    if i == 1:
                        print(e,pair,'active',sum(opt>0))
                    values.append(pair)
                results.append(values)
            movement = np.ptp(results,axis=0).max()
            print('movement',movement)
            assert movement < .001
            assert np.all(
                (np.array(results)>cutoff)==(np.array(results[1])>cutoff))


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:]))
