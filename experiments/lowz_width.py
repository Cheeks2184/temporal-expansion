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

    points = []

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
        points.append((width,*gains))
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
    return sorted(points)


def draw(points, path):
    import matplotlib.pyplot as plt

    finite = [point for point in points if np.isfinite(point[0])]
    width, lapse, cpl = np.array(finite).T
    fig, ax = plt.subplots(figsize=(7.2,3.7),layout="constrained")
    ax.axhline(6.,color="#555555",linestyle="--",linewidth=1.)
    ax.text(19.8,6.12,"Registered threshold",ha="right",color="#555555")
    for gains, label, color, marker in ((lapse,"Lapse fluid","#145b73","o"),
                                        (cpl,"CPL","#ab5534","s")):
        ax.plot(1000*width,gains,marker=marker,markersize=4.,linewidth=1.6,
                color=color,label=label)
    ax.set(xlim=(-.3,20.3),ylim=(0,8.3),xticks=[0,5,10,15,20],
           xlabel="Additional relative magnitude uncertainty (mmag)",
           ylabel="χ² improvement over flat ΛCDM")
    ax.set_title("Distance fits depend on the nearby supernova calibration",loc="left")
    ax.legend(frameon=False)
    ax.spines[["top","right"]].set_visible(False)
    ax.grid(axis="y",alpha=.15)
    fig.savefig(path,dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    parser.add_argument("--figure",type=Path,help="write a plot of the finite-width refits")
    args = parser.parse_args()
    points = run(args.directory)
    if args.figure:
        draw(points,args.figure)
