"""Joint M2 fit to the released NPL minus PTB ratio, with exact bin-average drift covariance."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from zipfile import ZipFile
import zlib

from experiments.european_tide import DATA, DAY, DAYS, MJD0, SPEEDS, dot, normalized, reject

MEANS = DATA / "npl-ptb-bin-means.txt"


def extract(archive, manifest, mask):
    sums = [[] for _ in range(len(mask) // 600)]
    seen = bytearray(len(mask))
    with ZipFile(archive) as source:
        for name, digest in manifest["members_sha256"].items():
            raw = source.read(name)
            if hashlib.sha256(raw).hexdigest() != digest:
                raise ValueError(f"Changed clock record {name}")
            for line in raw.splitlines():
                if not line.strip() or line.startswith(b"#"):
                    continue
                mjd, ratio, flag, *_ = line.split()
                if int(flag):
                    t = round((float(mjd) - MJD0) * DAY)
                    if not 0 <= t < len(mask) or seen[t]:
                        raise ValueError("Duplicate or out-of-range valid sample")
                    seen[t] = 1
                    sums[t // 600].append(float(ratio)*1e18)
    if seen != mask:
        raise ValueError("Coverage differs from the published mask")
    return "".join(f"{math.fsum(v)/len(v):.12f}\n" for v in sums if len(v) >= 180).encode()


def bins(mask, means):
    rates = [math.radians(speed)/3600 for speed in (*SPEEDS, 15.)]
    rows = []
    for start in range(0, len(mask), 600):
        times = [start+i for i, flag in enumerate(mask[start:start+600]) if flag]
        if len(times) >= 180:
            waves = [math.fsum(wave(rate*t) for t in times)/len(times)
                     for rate in rates for wave in (math.cos, math.sin)]
            rows.append((times, waves))
    return [(t, w, y) for (t, w), y in zip(rows, means, strict=True)]


def fit(rows, drift_variance=25/21600, trend=False, daily=False):
    """Whiten response and regressors with the same scalar innovations filter."""
    days = sorted({times[0]//DAY for times, _, _ in rows})
    previous = rows[0][0][0]
    variance = 0.
    whitened = []
    state = None
    for times, waves, y in rows:
        n = len(times)
        # A Brownian increment before valid second i enters (n-i)/n of the bin.
        increments = [drift_variance*(b-a) for a, b in zip([previous]+times[:-1], times)]
        fractions = [(n-i)/n for i in range(n)]
        cross = variance + dot(increments, fractions)
        innovation = 380**2/n + variance + sum(q*f*f for q, f in zip(increments, fractions))
        cols = [1., *waves[2:]]
        if trend:
            cols.append(sum(times)/n/DAY)
        if daily:
            cols.extend(float(times[0]//DAY == day) for day in days[1:])
        cols.extend([*waves[:2], y])
        if state is None:
            state = [0.]*len(cols)
        residual = [a-b for a, b in zip(cols, state)]
        whitened.append([v/math.sqrt(innovation) for v in residual])
        state = [v + cross/innovation*r for v, r in zip(state, residual)]
        variance += sum(increments) - cross*cross/innovation
        previous = times[-1]

    *nuisance, c, s, response = map(list, zip(*whitened))
    basis = []
    for col in nuisance:
        basis.append(normalized(reject(col, basis)))
    a, b = [reject(col, basis) for col in (c, s)]
    aa, ab, bb = dot(a,a), dot(a,b), dot(b,b)
    det = aa*bb-ab*ab
    if det <= 1e-12*aa*bb:
        raise ValueError("Unidentified lunar quadratures")
    cov = ((bb/det, -ab/det), (-ab/det, aa/det))
    scores = (dot(a, response), dot(b, response))
    beta = [dot(row, scores) for row in cov]
    error = reject(response, basis)
    residual = [v - beta[0]*x - beta[1]*z for v, x, z in zip(error, a, b)]
    return beta, cov, dot(beta, scores), dot(residual, residual), len(rows)-len(basis)-2


def load(archive=None):
    info = json.loads((DATA/"european-tide.json").read_text())
    mask = zlib.decompress((DATA/"npl-ptb-valid.zlib").read_bytes())
    if len(mask) != DAYS*DAY or hashlib.sha256(mask).hexdigest() != info["mask_sha256"]:
        raise ValueError("Changed mask")
    raw = MEANS.read_bytes()
    if hashlib.sha256(raw).hexdigest() != info["bin_means_sha256"]:
        raise ValueError("Changed bin means")
    if archive and extract(archive, info, mask) != raw:
        raise ValueError("Archive means differ")
    return bins(mask, map(float, raw.splitlines()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-zip", type=Path)
    rows = load(parser.parse_args().verify_zip)
    for name, options in (("baseline", {}), ("white", {"drift_variance": 0}),
                          ("linear", {"trend": True}), ("daily + linear", {"trend": True, "daily": True})):
        print(name, fit(rows, **options))
    for day in sorted({t[0]//DAY for t, _, _ in rows}):
        print("Omit MJD", MJD0+day, fit([r for r in rows if r[0][0]//DAY != day]))
