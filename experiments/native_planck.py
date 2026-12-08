"""Reconstruct and test a native thermodynamic Planck chain compression."""
import argparse
from hashlib import file_digest
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from experiments.mixed_bao import DATA, MODELS
from experiments.mixed_cmb import C, GeometryFit
from experiments.mixed_supernova import verify_inputs

MANIFEST = DATA / "planck-native.json"


def moments(chains):
    combined = np.concatenate(chains)
    weights, values = combined[:, 0], combined[:, 1:]
    mean = np.average(values, axis=0, weights=weights)
    centered = values - mean
    covariance = (centered.T * weights) @ centered / weights.sum()
    return mean, covariance


def extract(path, manifest):
    with path.open("rb") as stream:
        if file_digest(stream, "sha256").hexdigest() != manifest["sha256"]:
            raise ValueError("Planck release digest mismatch")
    prefix = manifest["member_prefix"]
    chains = []
    with ZipFile(path) as archive:
        assert b"burn_removed=T" in archive.read(prefix + ".properties.ini")
        names = [line.split()[0] for line in archive.read(prefix + ".paramnames").decode().splitlines()]
        cols = [0] + [2 + names.index(k) for k in ("H0*", "omegam*", "omegabh2", "thetastar*", "rstar*", "DAstar*")]
        for index in range(1,5):
            with archive.open(f"{prefix}_{index}.txt") as src:
                weight, hubble, matter, baryon, angle100, rstar, distance_gpc = np.loadtxt(src, usecols=cols).T
            distance = 100 * rstar / angle100
            assert np.max(abs(distance/(1000*distance_gpc)-1)) < 1e-5
            assert np.all(weight > 0)
            chains.append(np.column_stack((weight,np.sqrt(matter)*hubble*distance/C,
                                           100*np.pi/angle100,baryon,angle100)))
    mean, cov = moments(chains)
    assert abs(mean[3] - 1.04109) < .2*.00030
    np.linalg.cholesky(cov[:3,:3])
    shifts = []
    for variant in ([x[:len(x)//2] for x in chains], [x[len(x)//2:] for x in chains],
                    [x[int(.3*len(x)):] for x in chains]):
        altered, _ = moments(variant)
        shifts.append(((altered - mean)/np.sqrt(np.diag(cov))).tolist())
    return {"rows": [len(x) for x in chains], "total_weight": sum(x[:,0].sum() for x in chains),
            "mean": mean[:3].tolist(), "covariance": cov[:3,:3].tolist(), "theta100_mean": mean[3],
            "theta100_sd": np.sqrt(cov[3,3]), "center_shifts_sd": shifts}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("supernova_directory", type=Path)
    parser.add_argument("--verify-archive", type=Path)
    args = parser.parse_args()
    source = json.loads(MANIFEST.read_text())
    summary = source["summary"]
    if args.verify_archive:
        rebuilt = extract(args.verify_archive, source)
        for key in rebuilt:
            np.testing.assert_allclose(rebuilt[key], summary[key], rtol=1e-8, atol=1e-12)
    verify_inputs(args.supernova_directory,False)
    native = (np.array(summary["mean"]), np.linalg.inv(summary["covariance"]))
    fit = GeometryFit(args.supernova_directory,native_summary=native)
    refined = GeometryFit(args.supernova_directory,refined=True,native_summary=native)
    for model in MODELS:
        best = fit.fit(model)
        blocks, info = fit.evaluate(model,best)
        assert abs(sum(refined.evaluate(model,best)[0])-sum(blocks)) < .02
        print(model,best,"CMB BAO SN",blocks,"total",sum(blocks),"matter q0",info[:2],flush=True)
