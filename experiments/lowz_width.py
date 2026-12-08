"""Refit the D39 models as a function of an extra Gaussian low-redshift offset."""
import argparse
from functools import lru_cache
from pathlib import Path

import numpy as np

from experiments.lowz_calibration import TwoIntercepts
from experiments.mixed_bao import DistanceFit, MODELS
from experiments.mixed_supernova import SupernovaFit, fit_joint, verify_inputs


def run(directory):
    verify_inputs(directory,False)
    sn, bao = SupernovaFit(directory), DistanceFit()
    low = (sn.z < .1).astype(float)

    @lru_cache
    def evaluate(width):
        sample = TwoIntercepts(sn, low, width)
        scores = {}
        for model in MODELS:
            point = fit_joint(sample,bao,model,True)
            sn_score, offset = sample.values(model,point)
            scores[model] = sn_score + bao.evaluate(model,point)[0]
            print("fit",width,model,point,"offset",offset,"total",scores[model],flush=True)
        gains = [scores["vacuum"]-scores[m] for m in ("lapse","cpl")]
        print("gain",width,*gains,flush=True)
        return gains[0]

    grid = [0.,.0025,.005,.01,.02,np.inf]
    values = [evaluate(width) for width in grid]
    for a,b,left,right in zip(grid,grid[1:],values,values[1:]):
        if (left-6)*(right-6) > 0:
            continue
        # The compact coordinate also permits a bracket ending in a free nuisance.
        scale = .01
        compact = lambda w: 1. if np.isinf(w) else w/(w+scale)
        while b-a > .0001:
            middle = .5*(compact(a)+compact(b))
            width = scale*middle/(1-middle)
            value = evaluate(width)
            if (value-6)*(left-6) > 0:
                a,left = width,value
            else:
                b,right = width,value
        print("crossing bracket (mag)",a,b,"endpoint gains",left,right,flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    run(parser.parse_args().directory)
