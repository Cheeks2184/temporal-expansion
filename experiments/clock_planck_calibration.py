"""Propagate refined joint fits through PR3 and conditional PR4, serially."""
import csv
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from planckpr4lensing import ISWLensingTT
from experiments.clock_planck_pp import score
from experiments.planck_isw_conditional import spectra
from experiments.primary_planck import PrimaryPlanck, archives


def endpoints():
    data = Path(__file__).resolve().parents[1]/'data'
    result = {}
    for filename,digest in [
        ('primary-fits.json','181ac1e47bf1715c6cc6090159bd224a25b02304fe1eb20123373ae60c0dd3ec'),
        ('induced-primary-fits.json','7ae8ed8ad8eb5ea3c0c4bf51be48c2296ab97185c49b539f477a675f0082c7f7')]:
        raw = (data/filename).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==digest
        models = json.loads(raw)['sets']['refined']['models']
        if result:
            assert models['vacuum']['params']==result['vacuum']['params']
        result.update(models)
    return result


def main(binary,root,path):
    fits = endpoints()
    like = ISWLensingTT().mylik
    primary = PrimaryPlanck(archives(root))
    ell = np.arange(2509)
    weight = ell*(ell+1)/(2*np.pi)
    with path.open('x') as stream:
        out = csv.writer(stream,lineterminator='\n')
        out.writerow(['model','delta_tau','fine','native_error','plik','lowT','lowE',
                      *[f'w{i+1}' for i in range(9)]])
        for model in ('induced','vacuum','cpl','lapse'):
            for shift in ((0,-.01,.01) if model in ('induced','vacuum') else (0,)):
                p = fits[model]['params'].copy()
                p[5] += shift
                p[3] += 2*shift
                for fine in (False,True):
                    print('case',model,shift,fine,flush=True)
                    raw = spectra(binary,model,p,fine,potential=True)
                    w,err = score(like,raw,p[-1])
                    # Return raw primary spectra to PR3 D_ell units before gain.
                    blocks = primary.components(*(weight*raw[s][:2509] for s in ('tt','te','ee')),p[-1])
                    out.writerow([model,shift,int(fine),err,*blocks,*w])
                    stream.flush()


if __name__=='__main__':
    main(*(Path(p).resolve() for p in sys.argv[1:]))
