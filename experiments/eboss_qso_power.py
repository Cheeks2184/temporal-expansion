"""Two fixed transfer-amplitude paths through the existing PR3 likelihood."""
import json
from math import log
from pathlib import Path
import sys

from camb import bbn
import numpy as np

from experiments.boss_primary_growth import DATA, inputs
from experiments.primary_joint import spectrum_inputs
from experiments.primary_planck import PrimaryPlanck, archives
from experiments.primary_transfer import lensed_spectra, REFINED


def run(binary,root,names):
    like = PrimaryPlanck(archives(root))
    helium = bbn.get_predictor("PArthENoPE_880.2_standard.dat")
    records = json.loads((DATA/'induced-primary-fits.json').read_text())['sets']['refined']['models']
    failures = []
    for name in names:
        inputs(name)  # Validate the fitted archive digest.
        entry = records[name]
        *p,gain = entry['params']
        for fine in (False,True):
            results = []
            for amp,move in [(1.,False),(1.08,False),(1.08,True),(1.10,False),(1.10,True)]:
                q = p.copy()
                q[3] += 2*log(amp)
                q[5] += move*log(amp)
                if name=='induced':
                    pars = spectrum_inputs('lapse',q+[2.],helium)
                else:
                    pars = spectrum_inputs(name,q,helium)
                if fine:
                    pars.update(REFINED)
                sky = lensed_spectra(binary,pars)
                blocks = like.components(*sky,gain)
                if amp==1:
                    base = blocks
                    print('baseline',name,fine,base,'archive delta',base-entry['blocks'][:3],flush=True)
                diff = blocks-base
                print(name,fine,amp,q[5],q[5]<=.15,diff,diff.sum(),flush=True)
                results.append(diff.sum())
            if fine:
                np.testing.assert_allclose(base,entry['blocks'][:3],atol=.1,rtol=0)
                movement = abs(np.subtract(results,old))
                print('absolute movement',movement,flush=True)
                if not np.all(movement<5.):
                    failures.append(name)
                assert np.array_equal(np.array(results)<=6,np.array(old)<=6)
            old = results


    if failures:
        raise AssertionError(f'absolute penalty movement failed for {failures}')


if __name__ == '__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3:] or ('induced','vacuum'))
