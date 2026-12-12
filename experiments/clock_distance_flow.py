"""Response to a common change in released logarithmic redshift corrections."""
from pathlib import Path
import json
import sys

import numpy as np

from experiments.clock_distance_window import design, transfers, contrast, covariance
from experiments.clock_distance_robust import minimax
from experiments.pantheon_membership import HOYT, projection, line_digest


def run(binary,root):
    z,sky,cov = design(root)
    path = Path(__file__).resolve().parents[1]/'data/pantheon-membership.json'
    rows = list(projection(root/HOYT,'zHD zCMB'))
    keep = [i for i in json.loads(path.read_text())['retain_rows']
            if .023 <= float(rows[i]['zHD']) <= .15]
    assert line_digest(keep) == '98debdf7a60bef87513cc7f08f9187e6ebc9b914c18227c8b445ed5340e66c38'
    shift = np.log1p([float(rows[i]['zCMB']) for i in keep])-np.log1p(z)
    results = []
    for fine in (False,True):
        pair = [transfers(binary,name,z,fine) for name in ('vacuum','induced')]
        templates = np.column_stack([np.ones(len(z)),sky*pair[0][1][:,None]])
        d = 5*np.log10(pair[1][0]/pair[0][0])
        original,L = contrast(d,templates,cov)
        flows = np.column_stack([5/np.log(10)*p[1]*shift for p in pair])
        extended = np.column_stack([templates,flows])
        white = np.linalg.solve(np.linalg.cholesky(cov),np.column_stack([extended,d]))
        cond = np.linalg.cond(white/np.linalg.norm(white,axis=0))
        assert cond < 1e8
        _,new = contrast(d,extended,cov)
        print('condition, sensitivities, L, retained',cond,original@flows,L,new/L,flush=True)
        if new > .9*L:
            mats = [covariance(sky,*p) for p in pair]
            base,_ = minimax(d,templates,cov,mats)
            print('571 sensitivities',base@flows)
            _,rms = minimax(d,extended,cov,mats,target=L)
            results.append((new,rms))
        else:
            assert new < .9*L
            results.append((new,))
    assert len(results[0]) == len(results[1])
    diff = abs(np.subtract(*results))
    print('change',diff)
    assert diff[0]<.0001 and all(diff[1:]<.002)


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:]))
