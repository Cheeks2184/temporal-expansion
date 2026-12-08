"""Matched DES width reductions and a replay of the independent trial-exponent scan."""
import argparse
import hashlib
import json
from math import fsum, isfinite, log, log1p, ulp
from pathlib import Path
from pickletools import genops
from statistics import median
from struct import iter_unpack

MANIFEST = Path(__file__).resolve().parents[1] / "data/des-widths.json"


def numeric_blocks(directory, name, sources):
    # These layouts are specific to the pinned upstream products. Read just
    # literal binary array storage without deserializing any Python objects.
    payload = (directory / name).read_bytes()
    if hashlib.sha256(payload).hexdigest() != sources[name]["sha256"]:
        raise ValueError(f"Unexpected {name} digest")
    return [value for op, value, _ in genops(payload) if op.name == "BINBYTES"]


def width_rows(blocks):
    ids, floating = blocks
    identifiers = [v for v, in iter_unpack("<q", ids)]
    n = len(identifiers)
    if len(floating) != 5*n*8 or len(set(identifiers)) != n:
        raise ValueError("Invalid width table")
    # z, width, combined error, floor error, simulated data error in blocks.
    values = [v for v, in iter_unpack("<d", floating)]
    return {cid: (z, w) for cid, z, w, e in
            zip(identifiers, values[:n], values[n:2*n], values[2*n:3*n], strict=True)
            if all(map(isfinite, (z, w, e))) and 0 < e < w}


def vertex_counts(rows):
    # Count acceptances independently in each arm before the paired join.
    return [sum(abs(width - pivot*(1+z)) <= 32*ulp(pivot*(1+z)) for z,width in rows.values())
            for pivot in (.95, 1., 1.05)]


def cross_products(x, a, b):
    mx, ma, mb = (fsum(v)/len(v) for v in (x, a, b))
    return [fsum((t-mx)**2 for t in x),
            fsum((t-mx)*(y-ma) for t, y in zip(x, a)),
            fsum((t-mx)*(y-mb) for t, y in zip(x, b))]


def reductions(directory, sources):
    result = {}
    for band in "griz":
        filename = band+"BAND_pickled_data"
        scaled = width_rows(numeric_blocks(directory, filename, sources))
        raw = width_rows(numeric_blocks(directory, filename+"_non_deredshifted", sources))
        ids = sorted(scaled.keys() & raw.keys())
        if any(scaled[i][0] != raw[i][0] for i in ids):
            raise ValueError("Matched redshifts disagree")
        redshifts = [scaled[i][0] for i in ids]
        moments = cross_products([log1p(z) for z in redshifts],
                                 [log(scaled[i][1]) for i in ids], [log(raw[i][1]) for i in ids])
        block, = numeric_blocks(directory, "power_dispersion_pickle_"+band, sources)
        values = [v for v, in iter_unpack("<d", block)]
        if len(values) % 30:
            raise ValueError("Invalid dispersion grid")
        # The 30-point grid misses both exponents. Compare the nearest
        # available columns within each stack; one physical SN can recur.
        pairs = [(x, y) for x, y in zip(values[10::30], values[19::30])
                 if x > 0 and y > 0 and isfinite(x) and isfinite(y)]
        result[band] = dict(vertex_counts=[vertex_counts(scaled), vertex_counts(raw)],
                            near_one_lower=sum(y < x for x,y in pairs),
                            near_one_equal=sum(y == x for x,y in pairs), valid_pairs=len(pairs),paired=len(ids), accepted=[len(scaled),len(raw)],
                            redshift_range=[min(redshifts),max(redshifts)], cross_products=moments,
                            dispersion_rows=len(values)//30,
                            dispersion_medians=[median(v for v in values[i::30] if v > 0) for i in range(30)])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-dir", type=Path, help="directory holding the twelve pinned upstream products")
    args = parser.parse_args()
    data = json.loads(MANIFEST.read_text())
    results = data["reductions"]
    if args.verify_dir and reductions(args.verify_dir, data["sources"]) != results:
        raise ValueError("Recomputed DES reductions disagree with the manifest")
    # A constant scale cancels with a free intercept; an injected power
    # shifts the paired slope by its exponent regardless of absolute width.
    x, y = [.1,.3,.65,.9], [.5,-.2,.1,.3]
    for injected in (0., .73):
        xx, a, b = cross_products(x, [s+2+injected*t for s,t in zip(y,x)], y)
        assert abs((a-b)/xx - injected) < 1e-13
    for band, row in results.items():
        xx, a, b = row["cross_products"]
        print(f"{band}: {row['paired']} pairs, scaled {a/xx:.5f}, unscaled {b/xx:.5f}, difference {(a-b)/xx:+.5f}, "
              f"lower scatter near one: {row['near_one_lower']}/{row['valid_pairs']}")
    scan = [fsum(results[c]["dispersion_medians"][i] for c in "riz")/3 for i in range(30)]
    index = min(range(30), key=scan.__getitem__)
    for i in (0, 10, index, 29):
        print(f"b={-1+3*i/29:.5f}, mean r,i,z median dispersion {scan[i]:.8f}")


if __name__ == "__main__":
    main()
