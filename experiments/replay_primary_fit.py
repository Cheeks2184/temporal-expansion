"""Re-evaluate saved fitted coordinates through the actual Boltzmann and data likelihoods."""
import argparse
import json
from pathlib import Path

import numpy as np

from experiments.mixed_bao import DATA
from experiments.primary_joint import JointLikelihood


def replay(binary, planck, supernova, name, archive=DATA/"primary-fits.json"):
    snapshot = json.loads(archive.read_text())
    group = snapshot["sets"][name]
    fit = JointLikelihood(binary,planck,supernova,**group["options"])
    totals = {}
    for model, record in group["models"].items():
        *params, gain = record["params"]
        theory, _ = fit.theory(model,params)
        blocks = fit.scores(theory,gain)
        np.testing.assert_allclose(blocks,record["blocks"],atol=1e-5,rtol=0.)
        totals[model] = blocks.sum()
        print(name,model,blocks,totals[model],flush=True)
    if "induced" in totals:
        print("vacuum minus induced", totals["vacuum"]-totals["induced"])
    else:
        print("vacuum minus lapse and CPL",*(totals["vacuum"]-totals[m] for m in ("lapse","cpl")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary",type=Path)
    parser.add_argument("planck",type=Path)
    parser.add_argument("supernova",type=Path)
    parser.add_argument("--set",default="nominal")
    parser.add_argument("--archive",type=Path,default=DATA/"primary-fits.json")
    args = parser.parse_args()
    replay(args.binary,args.planck,args.supernova,args.set,args.archive)
