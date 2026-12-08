"""Compare primary spectra with and without the reconstruction theory request."""
import argparse
import hashlib
import ast
from pathlib import Path

import numpy as np
from cobaya.cosmo_input import cmb_precision, create_input, planck_base_model
from cobaya.model import get_model
from cobaya.tools import recursive_update

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("cache", type=Path, help="directory containing packages/ and the pinned Cobaya fixture")
root = parser.parse_args().cache
fixture_path = root / "test_cosmo_planck_NPIPE.py"
if hashlib.sha256(fixture_path.read_bytes()).hexdigest() != "c4c009b490c3c914890bc9374a3f1c54c24d745df06cbf0d36a61ff6ecd21dc1":
    raise ValueError("unexpected Cobaya v3.6.2 NPIPE fixture")
tree = ast.parse(fixture_path.read_text())
params = next(ast.literal_eval(stmt.value) for stmt in tree.body
              if isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name)
              and stmt.targets[0].id == 'cosmo_params')
params.pop('H0')
def spectrum_only(_self=None):
    return 0.
precision = dict(cmb_precision['camb'],halofit_version='mead2020',
                 bbn_predictor='PArthENoPE_880.2_standard.dat')
info = recursive_update(create_input(planck_names=True,theory='camb',**planck_base_model),
    {'theory': {'camb': {'extra_args': precision}},
     'likelihood': {'spectrum_only': {'external':spectrum_only,
                    'requires': {'Cl':{'tt':2500,'te':2000,'ee':2000}}}},
     'stop_at_error': True})
with get_model(info) as model:
    model.loglikes(params)
    current = model.provider.get_Cl(ell_factor=True)
    with np.load(root/'reference_cls.npz') as canonical:
        for key in ('tt','te','ee'):
            end=min(len(current[key]), len(canonical[key]),2501)
            d=np.max(np.abs(current[key][:end]-canonical[key][:end]))
            print(key,end,d,np.array_equal(current[key][:end],canonical[key][:end]),flush=True)
