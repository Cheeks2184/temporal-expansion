"""Incremental PR4 lensing auto-power residual, conditioned on TT and PT."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import chi2
from planckpr4lensing import ISWLensingTT
from experiments.planck_isw_conditional import spectra


def score(like, raw, gain):
    cls = {key: x/gain**2 if key in ('tt','te','ee') else x for key,x in raw.items()}
    assert (like.Ntt,like.Npt,like.Npp) == (83,7,9)
    pred = np.r_[like._bpredtt(cls), like._bpredpt(cls), like._bpredpp(cls)]
    residual = like.meas - pred
    # Lower triangular whitening uses preceding blocks only. The last nine
    # coordinates equal Schur complement whitening in the native band order.
    cov = like.cov
    print("max asymmetry",np.max(abs(cov-cov.T)),flush=True)
    np.testing.assert_allclose(cov,cov.T,rtol=0,atol=1e-11)
    cov = (cov+cov.T)/2
    chol = np.linalg.cholesky(cov)
    w = np.linalg.solve(chol,residual)[-9:]
    native = like.get_chi2_tt_pt_pp(cls)-like.get_chi2_tt_pt(cls)
    marginal = like.get_chi2_pp(cls)
    check = like.get_chi2_PRXpp(cls)
    print('PP prediction',pred[-9:],'marginal residual',residual[-9:],
          'conditional',chol[-9:,-9:]@w,'whitened',w,'score',w@w,'tail',chi2.sf(w@w,9),
          'native',native,'marginal',marginal,'standalone',check,flush=True)
    return w, max(abs(w@w-native),abs(marginal-check))


def main(binary):
    data = (Path(__file__).resolve().parents[1]/'data/induced-primary-fits.json').read_bytes()
    assert hashlib.sha256(data).hexdigest()=='7ae8ed8ad8eb5ea3c0c4bf51be48c2296ab97185c49b539f477a675f0082c7f7'
    fits = json.loads(data)['sets']['nominal']['models']
    like = ISWLensingTT().mylik
    np.set_printoptions(precision=12)
    passed = True
    for model in ('induced','vacuum'):
        p = fits[model]['params']
        out = []
        for fine in (False,True):
            print(model,fine,flush=True)
            w,err = score(like,spectra(binary,model,p,fine,potential=True),p[-1])
            passed &= err < 1e-6
            out.append(w)
        a,b = out
        movement = np.linalg.norm(b-a)
        change = abs(b@b-a@a)
        print('movement',movement,change,flush=True)
        passed &= movement < .05 and change < .2
    assert passed


if __name__ == '__main__':
    main(Path(sys.argv[1]).resolve())
