"""Replay two DES width objectives on measured epochs and finite reference windows."""
import argparse
from bisect import bisect_left, bisect_right
import csv
import gzip
import hashlib
import json
from math import inf
from pathlib import Path
from statistics import median
from pickletools import genops
from struct import iter_unpack

DATA = Path(__file__).resolve().parents[1] / "data"
BANDS = {"g":473, "r":642, "i":784, "z":926}


def rebuild(directory, manifest, target_id, target_band):
    metadata = directory / "DES-SN5YR_HD+MetaData.csv"
    photometry = directory / "DES5YR_SALT3_LCFIT.LCPLOT.gz"
    roster = directory / "reference_pops_gband"
    for path in (metadata, photometry, roster):
        if hashlib.sha256(path.read_bytes()).hexdigest() != manifest["inputs"][path.name]:
            raise ValueError(f"Unexpected bytes for {path.name}")
    with metadata.open() as f:
        catalog = {int(row["CID"]): (float(row["zHEL"]), float(row["PKMJD"]))
                   for row in csv.DictReader(f) if row["IDSURVEY"] == "10" and float(row["PROBCC_BEAMS"]) < .5}
    # White's population file preserves the actual candidate IDs and
    # heliocentric redshifts. Check all of them against the survey release.
    ids, redshifts, _ = [v for op,v,_ in genops(roster.read_bytes()) if op.name == "BINBYTES"]
    selected = {}
    for (cid,), (zr,) in zip(iter_unpack("<q", ids), iter_unpack("<d", redshifts), strict=True):
        if catalog[cid][0] != zr:
            raise ValueError("Reference roster and survey redshifts differ")
        selected[cid] = catalog[cid]
    catalog = selected
    z, _ = catalog[target_id]
    keys = {(target_id, target_band)}
    width = {"i":147,"g":150}[target_band]
    for cid, (zr, _) in catalog.items():
        if cid != target_id:
            for band, center in BANDS.items():
                if abs(BANDS[target_band]*(1+zr)-center*(1+z)) <= width/16:
                    keys.add((cid, band))
    # DATA_MODEL distinguishes measured flux, model samples and excluded
    # observations. Only model samples set the normalization of each band.
    peak, measurements = {}, {}
    with gzip.open(photometry, "rt") as f:
        for line in f:
            if not line[:1].isdigit():
                continue
            cid, mjd, _, flux, error, flag, band, *_ = line.split()
            key = (int(cid), band)
            if key not in keys:
                continue
            if flag == "0":
                peak[key] = max(peak.get(key,-inf),float(flux))
            elif flag == "1" and float(error) <= 20:
                phase = float(mjd)-catalog[key[0]][1]
                measurements.setdefault(key, []).append((phase, float(flux), float(error)))
    target, reference = [], []
    for key in sorted(measurements):
        if key not in peak:
            continue
        for t, flux, error in measurements[key]:
            if key == (target_id, target_band):
                target.append([t, flux/peak[key], error/peak[key]])
            else:
                reference.append([t/(1+catalog[key[0]][0]), flux/peak[key], key[0], key[1], catalog[key[0]][0], t])
    reference.sort()
    target = sorted(row for row in target if reference[0][0] <= row[0] <= reference[-1][0])
    return {"target":target, "reference":[row[:2] for row in reference],
            "origins":[row[2:] for row in reference]}


class WidthScore:
    def __init__(self, data):
        self.target = data["target"]
        self.times, self.fluxes = zip(*data["reference"])

    def __call__(self, width):
        squared = []
        for t, y, error in self.target:
            lo = bisect_left(self.times, t/width-2)
            hi = bisect_right(self.times, t/width+2)
            if hi > lo:
                predicted = median(self.fluxes[lo:hi])
                if predicted > 0:
                    squared.append(((y-predicted)/error)**2)
        return (sum(squared)/(len(squared)-1) if len(squared)>1 else inf, len(squared))

    def best_full_plateau(self, low, high):
        # On an open interval between consecutive breakpoints every target
        # has the same median. Isolated inclusive-boundary scores are outside
        # this diagnostic. Count only trials retaining every target epoch.
        cuts = {low, high}
        for t, _, _ in self.target:
            for r in self.times:
                for edge in (r-2,r+2):
                    if edge and low < t/edge < high:
                        cuts.add(t/edge)
        cuts = sorted(cuts)
        best = (inf, None, None)
        for left, right in zip(cuts, cuts[1:]):
            score, count = self((left+right)/2)
            if count == len(self.target) and score < best[0]:
                best = (score, left, right)
        return len(cuts)-1, best


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-dir", type=Path)
    parser.add_argument("--optimizer", action="store_true", help="repeat local fits using SciPy 1.16.3")
    args = parser.parse_args()
    manifest = json.loads((DATA / "des-epoch-width.json").read_text())
    for case in manifest["cases"]:
        with gzip.open(DATA / case["subset"], "rt") as f:
            sample = json.load(f)
        if args.verify_dir and sample != rebuild(args.verify_dir, manifest, case["cid"], case["band"]):
            raise ValueError("Epoch reconstruction disagrees with the stored sample")
        score = WidthScore(sample)
        print(f"{case['cid']} {case['band']}: {len(score.target)} target epochs, {len(score.times)} reference epochs")
        for width in case["trial_widths"]:
            print(f"w={width:.12f}: {score(width)}")
        print("Open cells and best full-coverage score and cell:", score.best_full_plateau(.6, 2.2))
        if args.optimizer:
            import scipy
            from scipy.optimize import minimize
            if scipy.__version__ != "1.16.3":
                raise ValueError("The archived replay uses SciPy 1.16.3")
            for start, expected in zip((case["trial_widths"][0], 1., 1.6), case["trial_widths"][-3:]):
                fit = minimize(lambda x: score(float(x[0]))[0], [start], method="Nelder-Mead")
                if not fit.success or abs(float(fit.x[0])-expected) > 1e-9:
                    raise ValueError(f"Optimizer replay changed at start {start}")
                print(f"start {start}: width {float(fit.x[0]):.10f}, score {fit.fun:.8f}")


if __name__ == "__main__":
    main()
