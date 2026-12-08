"""Run from the root with python3 -m experiments.ptb_clock."""

import argparse
import hashlib
import io
import json
import math
from dataclasses import asdict
from pathlib import Path
from statistics import NormalDist, median
from urllib.request import urlopen
from zipfile import ZipFile

from models.clock import fit_drift

DATA = Path(__file__).resolve().parents[1] / "data"
MANIFEST = json.loads((DATA / "ptb-2021.json").read_text())


def check_archive(raw):
    if hashlib.sha256(raw).hexdigest() != MANIFEST["sha256"]:
        raise ValueError("archive differs from the PTB release")


def archive_lines(member):
    raw = (DATA / MANIFEST["local_file"]).read_bytes()
    check_archive(raw)
    with ZipFile(io.BytesIO(raw)) as archive:
        return archive.read(member).decode("ascii").splitlines()


def campaigns():
    lines = archive_lines(MANIFEST["member"])
    return [tuple(map(float, line.split())) for line in lines[1:]]


def analyze(rows, shared_fraction=0.0):
    """Allocate a fraction of the reproducibility variance to a common offset."""
    if not 0 <= shared_fraction <= 1:
        raise ValueError("shared variance fraction must be in [0,1]")
    day, offset, statistical, reproducibility, combined = zip(*rows, strict=True)
    if len(set(reproducibility)) != 1:
        raise ValueError("common-offset sensitivity assumes a constant amplitude")
    # The rank-one common covariance term drops from the profiled slope exactly.
    errors = combined if shared_fraction == 0 else [
        math.hypot(s, math.sqrt(1 - shared_fraction) * r)
        for s, r in zip(statistical, reproducibility)
    ]
    reference = float(MANIFEST["ratio_reference"])
    return fit_drift([(t - day[0]) / 365.25 for t in day],
                     [y / reference for y in offset], [e / reference for e in errors])


def two_epoch_stress(rows):
    """GLS with one independent reproducibility offset per side of median MJD."""
    split = median(row[0] for row in rows)
    reference = float(MANIFEST["ratio_reference"])
    origin = min(row[0] for row in rows)
    means = []
    within_tt = within_ty = 0.0
    for earlier in (True, False):
        group = [r for r in rows if (r[0] < split) == earlier]
        if not group or len({r[3] for r in group}) != 1:
            raise ValueError("each epoch needs a constant reproducibility uncertainty")
        t = [(r[0] - origin) / 365.25 for r in group]
        y = [r[1] / reference for r in group]
        w = [(reference / r[2]) ** 2 for r in group]
        total = sum(w)
        t_bar = sum(wi * ti for wi, ti in zip(w, t)) / total
        y_bar = sum(wi * yi for wi, yi in zip(w, y)) / total
        # Within-epoch contrasts cancel the shared offset. Only epoch means
        # carry its variance. Combining both retains the full GLS information.
        within_tt += sum(wi * (ti - t_bar)**2 for wi, ti in zip(w, t))
        within_ty += sum(wi * (ti - t_bar) * (yi - y_bar)
                         for wi, ti, yi in zip(w, t, y))
        means.append((t_bar, y_bar, 1 / total + (group[0][3] / reference)**2))
    t1, y1, v1 = means[0]
    t2, y2, v2 = means[1]
    information = within_tt + (t2 - t1)**2 / (v1 + v2)
    slope = (within_ty + (t2 - t1) * (y2 - y1) / (v1 + v2)) / information
    return {"split_mjd": split, "rate": slope, "uncertainty": 1 / math.sqrt(information)}


def report():
    rows = campaigns()
    baseline = analyze(rows)
    limit = NormalDist().inv_cdf(0.975) * baseline.uncertainty
    # Leave-one-campaign-out is an influence diagnostic, using overlapping fits.
    deleted = [analyze(rows[:i] + rows[i+1:]).rate for i in range(len(rows))]
    return {
        "campaigns": len(rows),
        "two_epoch_stress_per_year": two_epoch_stress(rows),
        "baseline_per_julian_year": asdict(baseline),
        "gaussian_95_interval_per_year": [baseline.rate - limit, baseline.rate + limit],
        "delta_AIC_drift_minus_constant": 2 + baseline.chi2 - baseline.chi2_constant,
        "shared_reproducibility_per_year": asdict(analyze(rows, shared_fraction=1)),
        "delete_one_slope_range_per_year": [min(deleted), max(deleted)],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-upstream", action="store_true",
                        help="also fetch and verify the official archive in memory")
    if parser.parse_args().verify_upstream:
        with urlopen(MANIFEST["download"], timeout=30) as response:
            check_archive(response.read(1_000_000))
    print(json.dumps(report(), indent=2, allow_nan=False))
