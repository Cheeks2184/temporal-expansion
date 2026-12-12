"""Serial primary calibration only, without any PR4 likelihood access."""
import csv
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from camb import bbn
from experiments.primary_joint import spectrum_inputs
from experiments.primary_planck import PrimaryPlanck, archives
from experiments.primary_transfer import read_spectra
from experiments.primordial_growth import run_class


def run(binary, root, output):
    raw = (Path(__file__).resolve().parents[1]/'data/induced-primary-fits.json').read_bytes()
    assert sha256(raw).hexdigest() == '7ae8ed8ad8eb5ea3c0c4bf51be48c2296ab97185c49b539f477a675f0082c7f7'
    fits = json.loads(raw)['sets']['refined']['models']
    helium = bbn.get_predictor('PArthENoPE_880.2_standard.dat')
    primary = PrimaryPlanck(archives(root))
    with output.open('x') as stream:
        writer = csv.writer(stream,lineterminator='\n')
        writer.writerow(['model','delta_tau','plik','lowT','lowE'])
        for model in ('induced','vacuum'):
            for shift in (-.01,0.,.01):
                p = fits[model]['params'].copy()
                p[5] += shift
                p[3] += 2*shift
                args = ('lapse',p[:-1]+[2.]) if model=='induced' else (model,p[:-1])
                pars = spectrum_inputs(*args,helium)
                pars.update(accurate_lensing=1,delta_l_max=1200,l_linstep=20,
                            l_logstep=1.02,k_max_tau0_over_l_max=3.5,k_step_sub=.020,
                            q_linstep=.20,tol_perturbations_integration=5e-7)
                with TemporaryDirectory(prefix='te-growth-') as tmp:
                    folder = Path(tmp)
                    print(model,shift,flush=True)
                    run_class(binary,folder,dict(pars,root=folder/'sky_'))
                    blocks = primary.components(*read_spectra(folder),p[-1])
                writer.writerow([model,shift,*blocks])
                stream.flush()


if __name__ == '__main__':
    run(*(Path(p).resolve() for p in sys.argv[1:]))
