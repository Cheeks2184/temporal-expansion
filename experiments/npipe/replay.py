"""Replay the published PR4 CamSpec vacuum fixture with native Cobaya."""
import argparse
import hashlib
import ast
from pathlib import Path
import resource

import camb
import cobaya
import numpy as np
from cobaya.cosmo_input import cmb_precision, create_input, planck_base_model
from cobaya.input import update_info
from cobaya.model import get_model
from cobaya.tools import recursive_update

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("cache", type=Path, help="directory containing packages/ and the pinned Cobaya fixture")
root = parser.parse_args().cache
fixture_path = root / "test_cosmo_planck_NPIPE.py"
if hashlib.sha256(fixture_path.read_bytes()).hexdigest() != "c4c009b490c3c914890bc9374a3f1c54c24d745df06cbf0d36a61ff6ecd21dc1":
    raise ValueError("unexpected Cobaya v3.6.2 NPIPE fixture")
physical_headroom = int(next(
    row.split()[1] for row in Path('/proc/meminfo').read_text().splitlines()
    if row.startswith('MemAvailable:')
)) * 1024
bound = min(int(3.25*2**30), physical_headroom-int(2.05*2**30))
assert bound >= 2.7*2**30, physical_headroom
resource.setrlimit(resource.RLIMIT_AS, (bound, bound))
print('environment', camb.__version__, cobaya.__version__, np.__version__,
      'initial MemAvailable', physical_headroom, 'worker address space cap', bound, flush=True)

wanted = {'cosmo_params', 'nuisance_params', 'chi2_planck_NPIPE'}
source = ast.parse(fixture_path.read_text())
fixture = {line.targets[0].id: ast.literal_eval(line.value)
           for line in source.body
           if isinstance(line, ast.Assign) and isinstance(line.targets[0], ast.Name)
           and line.targets[0].id in wanted}

likes = ['planck_NPIPE_highl_CamSpec.TTTEEE', 'planck_2018_lowl.TT', 'planck_2018_lowl.EE']
precision = dict(cmb_precision['camb'], halofit_version='mead2020',
                 bbn_predictor='PArthENoPE_880.2_standard.dat')
info = update_info(recursive_update(
    create_input(planck_names=True, theory='camb', **planck_base_model),
    {'theory': {'camb': {'extra_args': precision}},
     'likelihood': dict.fromkeys(likes)},
))
for lik in info['likelihood'].values():
    lik.pop('params', None)
info.update(packages_path=str(root/'packages'), stop_at_error=True)
point = {**fixture['cosmo_params'], **fixture['nuisance_params']}
point.pop('H0')
with get_model(info) as model:
    # Match the CAMB spectrum requests from the fixture lensing dataset.
    # Including the PP prediction makes no lens-reconstruction data enter.
    model.add_requirements({'Cl': {c: 2500 for c in ('tt','te','ee','pp')},
                            'CAMBdata': None})
    blocks, derived = model.loglikes(point)
    expected = fixture['chi2_planck_NPIPE']
    for key, value in zip(model.likelihood, -2*blocks):
        print(key, value, expected[key], value-expected[key], flush=True)
    derived = dict(zip(model.parameterization.derived_params(), derived))
    cambdata = model.provider.get_CAMBdata()
    print('selected covariance shape', model.likelihood[likes[0]].cov.shape, flush=True)
    print('H0',derived['H0'],'YHe',derived['yheused'],
          'lens theory max_eta_k', cambdata.Params.max_eta_k,
          'max_l', cambdata.Params.max_l, flush=True)
    np.savez(root/'reference_cls.npz',
             **{k: v for k,v in model.provider.get_Cl(ell_factor=True).items()
                if k in ('ell','tt','te','ee')})
    calibration = np.array([point[k] for k in ('A_planck','calTE','calEE')])
    print('Gaussian gain penalties', ((calibration-1.)/np.array([.0025,.01,.01]))**2, flush=True)
    assert np.all(np.abs(-2*blocks-[expected[k] for k in model.likelihood]) < 0.10)
