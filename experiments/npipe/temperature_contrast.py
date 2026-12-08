"""Project the released PR4 covariance into a single temperature frequency difference."""
import argparse
from hashlib import file_digest
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.linalg import cholesky, solve_triangular


class TemperatureContrast:
    def __init__(self, cache):
        folder = cache/"packages/data/planck_NPIPE_CamSpec/CamSpec_NPIPE"
        # Compare the extracted bytes to the same member of the pinned archive.
        # The large covariance is streamed for verification, then memory mapped.
        names = ["like_NPIPE_12.6_unified_" + suffix
                 for suffix in ("data_ranges.txt", "spectra.txt", "cov.bin")]
        archive = cache/"CamSpec_NPIPE.zip"
        with archive.open("rb") as stream:
            if file_digest(stream, "sha256").hexdigest() != "1978dd0c148a87678b4cf07340401814a3bc81b5cb87dbdccb76565a3a883e15":
                raise ValueError("Unexpected CamSpec release archive")
        with ZipFile(archive) as package:
            for name in names:
                member, = [path for path in package.namelist() if Path(path).name == name]
                with package.open(member) as upstream, (folder/name).open("rb") as local:
                    if file_digest(upstream, "sha256").digest() != file_digest(local, "sha256").digest():
                        raise ValueError(f"Extracted member differs from release: {name}")
        ranges = [line.split() for line in (folder/names[0]).read_text().splitlines() if line.strip()]
        selected = {"143x143": 1., "217x217": 1., "143x217": -2.}
        table = np.loadtxt(folder/names[1])
        self.ell = np.arange(500, 2001)
        self.measured = np.zeros(len(self.ell))
        blocks = []
        offset = 0
        for column, (label, start, end) in enumerate(ranges):
            start, end = int(start), int(end)
            if label in selected:
                if start > self.ell[0] or end < self.ell[-1]:
                    raise ValueError("Incomplete contrast coverage")
                first = offset + self.ell[0] - start
                blocks.append((slice(first, first+len(self.ell)), selected[label]))
                self.measured += selected[label]*table[self.ell, column]
            offset += end-start+1
        if len(blocks) != 3:
            raise ValueError("Expected three temperature frequency pairs")
        cov = np.memmap(folder/names[2], mode="r", dtype="<f4", shape=(offset, offset))
        projected = np.zeros((len(self.ell), len(self.ell)))
        for row, a in blocks:
            for col, b in blocks:
                # Accumulate in float64, including the cancellations between
                # frequencies, before factoring the symmetric marginal covariance.
                projected += (a*b)*cov[row, col].astype(float)
        self.asymmetry = np.abs(projected-projected.T).max()
        self.factor = cholesky((projected+projected.T)*.5, lower=True)

    def score(self, nuisance=None):
        prediction = 0.
        if nuisance is not None:
            amp, tilt = nuisance[:3], nuisance[3:6]
            templates = (self.ell[:, None]/1500.)**tilt
            prediction = templates @ (np.array([1., 1., -2.])*amp) / nuisance[-1]**2
        white = solve_triangular(self.factor, self.measured-prediction, lower=True)
        q = white@white
        return dict(Q=float(q), Z=float((q-len(white))/np.sqrt(2*len(white))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--params", nargs=9, type=float, help="joint.py nuisance coordinates")
    args = parser.parse_args()
    test = TemperatureContrast(args.cache)
    # Frozen reference from the independent conditional fit in note 145.
    reference = np.array([12.469113691321098, 7.49111018671151, 4.122296067665244,
                          .83715482, .94987418, 1.23385364, .98781552, 1.013345, .99818025])
    out = dict(asymmetry=test.asymmetry, zero=test.score(), reference=test.score(reference))
    if args.params:
        out["supplied"] = test.score(np.array(args.params))
    print(json.dumps(out))
