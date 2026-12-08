"""Retrospective detector-coordinate audit of the Mukherjee Fig. 1 histogram."""
from gzip import decompress
from hashlib import sha256
from statistics import median, pstdev

from experiments.ptb_clock import DATA

EXPECTED = "bd85bf3cb7a357891f60d57640b37d0088da363812e867012473d666c24282d0"
WINDOWS = ((210, 245), (216, 240), (220, 237))
CANDIDATES = tuple(range(958, 939, -2))


def reduce_counts():
    raw = decompress((DATA / "mukherjee-fig1.txt.gz").read_bytes())
    assert sha256(raw).hexdigest() == EXPECTED
    # Keep the exploratory baseline and signal band. Every row still enters
    # the per-column exposure check. No calibrated cavity-pass labels enter.
    totals = [0] * 1024
    saved = {}
    lines = raw.splitlines()
    assert len(lines) == 1024
    for code, line in enumerate(lines):
        row = list(map(int, line.split()))
        totals = [a + b for a, b in zip(totals, row, strict=True)]
        if code == 0 or 100 <= code < 245:
            saved[code] = row
    assert set(totals) == {46_061_376}
    print("fraction of entries at code zero", sum(saved[0]) / sum(totals))
    baseline = list(map(median, zip(*(saved[i] for i in range(100, 200)), strict=True)))
    for lo, hi in WINDOWS:
        excess = [sum(values) - (hi - lo) * b for values, b in
                  zip(zip(*(saved[i] for i in range(lo, hi)), strict=True), baseline, strict=True)]
        ranked = sorted(range(len(excess)), key=excess.__getitem__, reverse=True)
        assert ranked[:4] == list(CANDIDATES[:4])
        pairs = [(excess[j], excess[j - 2]) for j in CANDIDATES[::2]]
        print("codes", lo, hi, "candidate-pair excess fractions",
              [round(a / (a + b), 4) for a, b in pairs])
    peaks = [max(range(216, 240), key=lambda i: saved[i][col])
             for col in (958, 954, 950, 946)]
    figure = [20, 17, 14, 11]
    assert peaks == [228, 230, 224, 227]
    print("raw peaks", peaks, "offset-only RMS for each sign",
          [pstdev(p - sign * f for p, f in zip(peaks, figure)) for sign in (1, -1)])


if __name__ == "__main__":
    reduce_counts()
