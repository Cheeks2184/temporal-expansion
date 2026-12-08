"""NPL/PTB lunar quadratures allowing a separate nuisance for each UTC phase and date."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from zipfile import ZipFile
import zlib

from experiments.european_tide import DATA, DAY, DAYS, MJD0, SPEEDS, dot, normalized, reject

SCORES = DATA / "npl-ptb-repeat-scores.json"


def subtract_phase_means(column, phases, counts):
    sums = [0.]*DAY
    for u, x in zip(phases, column):
        sums[u] += x
    return [x - sums[u]/counts[u] for u, x in zip(phases, column)]


def design(mask):
    times = [t for t, valid in enumerate(mask) if valid]
    phases = [t % DAY for t in times]
    dates = [t // DAY for t in times]
    counts = [0]*DAY
    for u in phases:
        counts[u] += 1

    def residualize(column):
        result = subtract_phase_means(column, phases, counts)
        return reject(result, basis)

    basis = []
    for date in sorted(set(dates))[1:]:
        basis.append(normalized(residualize([float(d == date) for d in dates])))
    omega = math.radians(SPEEDS[0])/3600
    c, s = [residualize([wave(omega*t) for t in times])
            for wave in (math.cos, math.sin)]
    cc, cs, ss = dot(c,c), dot(c,s), dot(s,s)
    det = cc*ss-cs*cs
    if det <= 1e-12*cc*ss:
        raise ValueError("Lunar phase rank lost")
    inv = ((ss/det, -cs/det), (-cs/det, cc/det))
    weights = [[x*p + y*q for x, y in zip(c,s)] for p, q in inv]
    return times, counts, weights, inv, basis


def retained_power(times, inv):
    """Extremal lunar power after removing solar phase, relative to free dates alone."""
    omega = math.radians(SPEEDS[0])/3600
    groups = {}
    for t in times:
        groups.setdefault(t//DAY, []).append((math.cos(omega*t), math.sin(omega*t)))
    aa = ab = bb = 0.
    for group in groups.values():
        c, s = zip(*group)
        a, b = math.fsum(c)/len(c), math.fsum(s)/len(s)
        aa += sum((x-a)**2 for x in c)
        ab += sum((x-a)*(y-b) for x, y in group)
        bb += sum((y-b)**2 for y in s)
    # Generalized eigenvalues of the projected Gram matrix relative to
    # the date-centered Gram matrix, independent of phase origin.
    (u, v), (_, w) = inv
    det_i, det_g = u*w-v*v, aa*bb-ab*ab
    trace = (bb*w + 2*ab*v + aa*u)/(det_i*det_g)
    disc = math.sqrt(max(0., trace**2 - 4/(det_i*det_g)))
    return (trace-disc)/2, (trace+disc)/2


def archive_contributions(path, manifest, times, counts, weights, basis):
    # Store additive daily contributions to each fitted coefficient. These
    # use the projection for the complete mask and cannot serve as daily fits.
    series = {}
    with ZipFile(path) as archive:
        for name, sha in manifest["members_sha256"].items():
            raw = archive.read(name)
            if hashlib.sha256(raw).hexdigest() != sha:
                raise ValueError(f"Changed source {name}")
            for line in raw.splitlines():
                if not line.strip() or line.startswith(b"#"):
                    continue
                mjd, val, flag, *_ = line.split()
                if int(flag):
                    t = round((float(mjd)-MJD0)*DAY)
                    if t in series:
                        raise ValueError("Duplicate valid time")
                    series[t] = float(val)*1e18
    if sorted(series) != times:
        raise ValueError("Input mask differs")
    result = {}
    for day in sorted({t//DAY for t in times}):
        result[str(MJD0+day)] = [round(math.fsum(w*series[t] for w, t in zip(h, times)
                                                if t//DAY == day), 10) for h in weights]
    beta = list(map(math.fsum, zip(*result.values())))
    omega = math.radians(SPEEDS[0])/3600
    error = [series[t]-beta[0]*math.cos(omega*t)-beta[1]*math.sin(omega*t) for t in times]
    residual = reject(subtract_phase_means(error, [t%DAY for t in times], counts), basis)
    return {"daily_contributions": result, "residual_sum_squares": round(dot(residual, residual), 3)}


def covariances(times, weights, inv):
    white = [[380**2*x for x in row] for row in inv]
    total = [row.copy() for row in white]
    # Every elapsed-second innovation enters all subsequent samples. Its
    # coefficient is the sum of their signed estimator weights.
    u = v = 0.
    h, k = weights
    for i in range(len(times)-1, 0, -1):
        u += h[i]
        v += k[i]
        q = 25*(times[i]-times[i-1])/21600
        total[0][0] += q*u*u
        total[0][1] += q*u*v
        total[1][1] += q*v*v
    total[1][0] = total[0][1]
    return white, total


def inputs():
    info = json.loads((DATA/"european-tide.json").read_text())
    mask = zlib.decompress((DATA/"npl-ptb-valid.zlib").read_bytes())
    if len(mask) != DAYS*DAY or hashlib.sha256(mask).hexdigest() != info["mask_sha256"]:
        raise ValueError("Changed mask")
    return info, mask


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-zip", type=Path)
    args = parser.parse_args()
    info, mask = inputs()
    times, counts, weights, inv, basis = design(mask)
    raw = SCORES.read_bytes()
    if hashlib.sha256(raw).hexdigest() != info["repeat_scores_sha256"]:
        raise ValueError("Changed projected data")
    scores = json.loads(raw)
    if args.verify_zip and archive_contributions(args.verify_zip, info, times, counts, weights, basis) != scores:
        raise ValueError("Archive projections differ")
    print("Valid seconds, occupied phases, repeated phases:", len(times),
          sum(n > 0 for n in counts), sum(n > 1 for n in counts))
    print("Fraction of date-centered lunar power:", retained_power(times, inv))
    c, s = map(math.fsum, zip(*scores["daily_contributions"].values()))
    df = len(times)-sum(n > 0 for n in counts)-len(basis)-2
    print("Residual degrees of freedom and RMS:", df, math.sqrt(scores["residual_sum_squares"]/df))
    for noise, cov in zip(("white", "white + drift"), covariances(times, weights, inv)):
        (a,b), (_,d) = cov
        z = (d*c*c-2*b*c*s+a*s*s)/(a*d-b*b)
        print(noise, "cos/sin", (c,s), "covariance", cov, "Wald", z, "p", math.exp(-z/2))
