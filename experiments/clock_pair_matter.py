"""Use fixed primary-fit matter densities in the ideal thermal calculation."""
from hashlib import sha256
from pathlib import Path
import json

import numpy as np

from experiments.clock_pair_band import replay
from experiments.lepton_weak_freezeout import GN, HBAR


def run():
    archive = (Path(__file__).resolve().parents[1]/'data/induced-primary-fits.json').read_bytes()
    assert sha256(archive).hexdigest() == '7ae8ed8ad8eb5ea3c0c4bf51be48c2296ab97185c49b539f477a675f0082c7f7'
    models = json.loads(archive)['sets']['refined']['models']
    h100 = 100*HBAR/3.0856775814913673e19
    critical = 3*h100**2/(8*np.pi*GN)
    grids = []
    for config in ((96,.04,6,12),(192,.02,10,14)):
        empty, radiation, pure, _ = replay(*config,raw=True)
        np.testing.assert_allclose(abs(empty-pure).max(axis=0),
                                   [2.33272e-9,2.33259e-9,2.33228e-9],atol=1e-14,rtol=0)
        results = []
        for name in ('induced','vacuum'):
            omega = np.array(models[name]['params'][1:3])
            reset, incoming, matched, residual = replay(*config,omega*critical,raw=True)
            diff = reset - np.array([incoming,matched,radiation])
            print(name,omega,'constraint',residual,'maxima',abs(diff).max(axis=1))
            print('matter omission by field',abs(diff[-1]).max(axis=1))
            results.append(diff)
        grids.append(results)
    a,b = np.array(grids)
    print('movement',abs(a-b).max(),'passes',abs(b).max(axis=2)<1e-8)
    assert abs(a-b).max()<1e-10 and np.array_equal(abs(a)<1e-8,abs(b)<1e-8)


if __name__ == '__main__':
    run()
