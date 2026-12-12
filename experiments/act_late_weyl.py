"""Blinded ACT growth-amplitude forecast with the dedicated late-source patch."""
from pathlib import Path
import sys
import numpy as np

from experiments.act_restricted_resolution import project, load_geometry, DATA


def metrics(baseline, late, chol, n):
    # Recompute the change in band power, not the power of the change in source.
    def white(sky):
        return np.linalg.solve(chol[:n, :n], sky[:n])*np.sqrt((790-n)/791)
    rows = []
    for shifted in (late, 1.1**2*baseline):
        delta = white(shifted-baseline)
        for m in (0, 1):
            v, h = delta[:, m], delta[:, m+2]
            rows.append([np.linalg.norm(v), np.linalg.norm(h), np.linalg.norm(v-h)])
    return np.array(rows)


def run(binary, folder):
    geometry = load_geometry(folder)
    base = np.loadtxt(DATA/"act-restricted-resolution.csv", delimiter=",", skiprows=1)
    for fine in (False, True):
        bands = base[base[:,0] == int(fine), 2:6]
        if fine:
            control, chol = project(binary, geometry, fine, source_amplitude=1.)
            error = np.linalg.norm(np.linalg.solve(chol, control-bands),axis=0)
            print("unit error", error, flush=True)
            assert max(error) < .001
        late, chol = project(binary, geometry, fine, source_amplitude=1.10)
        print("fine", fine, flush=True)
        np.savetxt(sys.stdout, late, fmt="%.14g", delimiter=",")
        rows = np.vstack([metrics(bands, late, chol, n) for n in (4, 10)])
        print(rows, flush=True)
        # An unpatched solver would give a constant power factor everywhere.
        assert np.max(abs(late/bands-1.21)) > .01
        verdicts = np.c_[rows[:,:2]>=2, rows[:,2]<=.25]
        if fine:
            print("max movement", np.max(abs(rows-old)))
            assert np.max(abs(rows-old)) < .05
            assert np.array_equal(verdicts, first)
        old, first = rows, verdicts


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
