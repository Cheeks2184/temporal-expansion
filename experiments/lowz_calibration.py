"""D39 dependence on a relative magnitude offset for zHD below 0.1."""
import argparse
from copy import copy
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve

from experiments.mixed_bao import DistanceFit, MODELS, hubble_distance
from experiments.mixed_supernova import SupernovaFit, fit_joint, verify_inputs


class TwoIntercepts:
    def __init__(self, sn, low, width=np.inf):
        self.sn = sn
        if np.isnan(width) or width < 0:
            raise ValueError("Magnitude prior width must be nonnegative")
        self.width = width
        # Project the indicator away from the same global intercept used in note 104.
        centered = low - sn.precision_sum@low/sn.precision_sum.sum()
        self.weight = sn.precision@centered
        self.information = centered@self.weight

    def values(self, model, params):
        distance = hubble_distance(self.sn.nodes,model,params)@self.sn.weights
        residual = self.sn.constant+5*np.log10(distance)
        residual -= self.sn.precision_sum@residual/self.sn.precision_sum.sum()
        # Offset is added to the low-z MODEL modulus. Positive means a fainter prediction.
        shrink = 0. if self.width == 0 else 1/(1+(1/self.width)**2/self.information)
        contrast = self.weight@residual
        offset = -shrink*contrast/self.information
        one = residual@(self.sn.precision@residual)
        return one+contrast*offset, offset

    def evaluate(self, model, params):
        return self.values(model,params)[0]


def high_sample(sn, low):
    high = ~low
    result = copy(sn)
    # The supplied matrix is a precision. Eliminate the missing observations
    # before profiling the magnitude offset of the retained sample.
    cross = sn.precision[np.ix_(low,high)]
    pdd = cho_factor(sn.precision[np.ix_(low,low)],lower=True)
    result.precision = sn.precision[np.ix_(high,high)]-cross.T@cho_solve(pdd,cross)
    result.precision_sum = result.precision.sum(axis=0)
    result.nodes = sn.nodes[high]
    result.constant = sn.constant[high]
    result.z = sn.z[high]
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    args = parser.parse_args()
    verify_inputs(args.directory, False)
    sn, bao = SupernovaFit(args.directory), DistanceFit()
    low = sn.z < .1
    relaxed = TwoIntercepts(sn,low.astype(float))
    print("low, high counts",low.sum(),(~low).sum(),"conditional offset error (mag)",
          relaxed.information**-.5,flush=True)
    for name, sample in (("original",sn),("offset",relaxed),("cut",high_sample(sn,low))):
        totals = {}
        for model in MODELS:
            point = fit_joint(sample,bao,model,True)
            sn_chi = sample.evaluate(model,point)
            bao_chi,ruler = bao.evaluate(model,point)
            totals[model] = sn_chi+bao_chi
            step_chi,offset = relaxed.values(model,point)
            np.testing.assert_allclose(sn.evaluate(model,point)-step_chi,
                                       offset**2*relaxed.information,atol=1e-8)
            print(name,model,"parameters",point,"bao,sn,total",bao_chi,sn_chi,totals[model],
                  "ruler scale",ruler,"model offset (mag) at these parameters",offset,flush=True)
        print(name,"vacuum minus lapse,CPL",*(totals["vacuum"]-totals[m] for m in ("lapse","cpl")),
              flush=True)
        if name == "original":
            np.testing.assert_allclose([totals["vacuum"]-totals[m] for m in ("lapse","cpl")],
                                       [7.604,7.158],atol=.02)
