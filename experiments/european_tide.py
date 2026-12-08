"""Clock availability and solar/lunar template separation, with no beat-value fit."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from zipfile import ZipFile
import zlib

DATA = Path(__file__).resolve().parents[1] / "data"
DAYS = 7
DAY = 86400
MJD0 = 60018
SPEEDS = (28.9841042, 30.0)  # M2, S2 in degrees per hour, NOAA NOS Appendix C.


def extracted_mask(archive, members):
    """Check each original daily file before reducing it to one bit of availability."""
    mask = bytearray(DAYS * DAY)
    with ZipFile(archive) as source:
        for name, digest in members.items():
            raw = source.read(name)
            if hashlib.sha256(raw).hexdigest() != digest:
                raise ValueError(f"Changed member {name}")
            for line in raw.splitlines():
                if not line.strip() or line.startswith(b"#"):
                    continue
                mjd, _, flag, *_ = line.split()
                second = round((float(mjd) - MJD0) * DAY)
                if not 0 <= second < len(mask):
                    raise ValueError("Timestamp outside selected week")
                if int(flag):
                    if mask[second]:
                        raise ValueError("Duplicate valid sample")
                    mask[second] = 1
    return mask


def sampled_columns(mask):
    """Average the two quadratures at the actual valid seconds in each retained bin."""
    rates = [math.radians(speed) / 3600 for speed in SPEEDS]
    counts, columns = [], [[], [], [], []]
    for start in range(0, len(mask), 600):
        chunk = mask[start:start + 600]
        count = sum(chunk)
        if count < 180:
            continue
        times = [start + i for i, valid in enumerate(chunk) if valid]
        counts.append(count)
        for index, rate in enumerate(rates):
            for j, wave in enumerate((math.cos, math.sin)):
                columns[2 * index + j].append(sum(wave(rate*t) for t in times) / count)
    return counts, columns


def dot(x, y):
    return math.fsum(a*b for a, b in zip(x, y, strict=True))


def reject(x, basis):
    result = x.copy()
    for unit in basis:
        coefficient = dot(result, unit)
        result = [a - coefficient*b for a, b in zip(result, unit)]
    return result


def normalized(x):
    norm = math.sqrt(dot(x, x))
    if norm < 1e-12:
        raise ValueError("Rank-deficient harmonic or offset")
    return [a/norm for a in x]


def surviving_power(counts, columns):
    # Whiten using inverse variance proportional to valid seconds, then remove DC.
    root_w = [math.sqrt(n) for n in counts]
    offset = normalized(root_w)
    centered = [reject([w*x for w, x in zip(root_w, column)], [offset])
                for column in columns]
    bases = []
    for cosine, sine in (centered[:2], centered[2:]):
        first = normalized(cosine)
        bases.append([first, normalized(reject(sine, [first]))])
    # Eigenvalues of the residual Gram matrix on the orthonormal lunar plane.
    r, s = [reject(unit, bases[1]) for unit in bases[0]]
    rr, rs, ss = dot(r, r), dot(r, s), dot(s, s)
    radius = math.hypot(rr - ss, 2*rs)
    return (rr + ss - radius)/2, (rr + ss + radius)/2


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-zip", type=Path, help="Verify validity mask from the Zenodo ZIP")
    args = parser.parse_args()
    info = json.loads((DATA / "european-tide.json").read_text())
    mask = zlib.decompress((DATA / "npl-ptb-valid.zlib").read_bytes())
    if len(mask) != DAYS*DAY or hashlib.sha256(mask).hexdigest() != info["mask_sha256"]:
        raise ValueError("Changed validity mask")
    if args.verify_zip and extracted_mask(args.verify_zip, info["members_sha256"]) != mask:
        raise ValueError("Derived mask differs")
    for label, sample in (("observed", mask), ("continuous calendar week", bytes([1])*len(mask))):
        counts, columns = sampled_columns(sample)
        low, high = surviving_power(counts, columns)
        print(f"{label}: seconds {sum(sample)}, accepted bins {len(counts)}, "
              f"retained seconds {sum(counts)}, residual power [{low:.6f}, {high:.6f}]")
