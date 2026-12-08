"""Directional DESI DR2 radial BAO test with a free common ruler."""
import argparse
from hashlib import sha256
import json
from math import sqrt
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "desi-dr2-radial.json"


def verify(directory, data):
    contents = []
    for name, (digest, count) in data["inputs"].items():
        raw = (directory / name).read_bytes()
        if len(raw) != count or sha256(raw).hexdigest() != digest:
            raise ValueError(f"Unexpected release bytes for {name}")
        contents.append([line.split() for line in raw.decode().splitlines() if line and not line.startswith("#")])
    mean_rows, covariance = contents
    ids = [i for i, (z, _, kind) in enumerate(mean_rows)
           if kind == data["observable"] and float(z) in data["redshifts"]]
    assert ids == data["rows_zero_based"]
    assert [float(mean_rows[i][1]) for i in ids] == data["means"]
    assert [[float(covariance[i][j]) for j in ids] for i in ids] == data["covariance"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-dir", type=Path)
    args = parser.parse_args()
    data = json.loads(DATA.read_text())
    if args.verify_dir:
        verify(args.verify_dir, data)
    z1, z2 = data["redshifts"]
    low, high = data["means"]
    (v1, cov), (_, v2) = data["covariance"]
    # This is the boundary kappa = 2, so all strictly accelerating events
    # have a nonpositive expected value of the measured linear contrast.
    limit = sqrt((2 + (1+z1)**-6) / (2 + (1+z2)**-6))
    statistic = low - limit*high
    sigma = sqrt(v1 - 2*limit*cov + limit**2*v2)
    print("H(high)/H(low), observed and limiting:", low/high, limit)
    print("contrast, standard deviation, standardized contrast:", statistic, sigma, statistic/sigma)
    print("smallest standardized contrast with fixed marginals:", statistic/(sqrt(v1)+limit*sqrt(v2)))


if __name__ == "__main__":
    main()
