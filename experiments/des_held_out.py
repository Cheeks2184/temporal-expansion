"""Predict normalized flux for whole held-out DES supernovae at two fixed exponents."""
from bisect import bisect_left
from collections import Counter, defaultdict
import gzip
import json
from math import ceil, isclose
from statistics import mean, median

from experiments.des_epoch_width import DATA


def profile(training, exponent):
    # Tie order uses row identity, never the flux being predicted.
    points = sorted((t / (1 + z)**exponent, index, flux)
                    for index, cid, band, z, t, flux in training)
    stride = ceil(len(points) / 15)
    centers, values = [], []
    for start in range(0, len(points), stride):
        group = points[start:start + stride]
        centers.append(median(x for x, _, _ in group))
        values.append(median(flux for _, _, flux in group))
    assert all(a < b for a, b in zip(centers, centers[1:]))
    return centers, values


def interpolate(profile_data, phase):
    centers, values = profile_data
    if phase < centers[0] or phase > centers[-1]:
        return None
    right = bisect_left(centers, phase)
    if centers[right] == phase:
        return values[right]
    left = right - 1
    weight = (phase - centers[left]) / (centers[right] - centers[left])
    return values[left] + weight * (values[right] - values[left])


def held_out(rows, common_redshift=False, band_proxy=False):
    if common_redshift:
        rows = [(i, cid, band, 0.47545, t, flux) for i, cid, band, z, t, flux in rows]
    losses, coverage = [], Counter()
    for fold in range(5):
        training = [r for r in rows if r[1] % 5 != fold]
        test = [r for r in rows if r[1] % 5 == fold]
        if band_proxy:
            # Use one redshift per training event. The test contributes only its band.
            training_redshifts = defaultdict(dict)
            for _, cid, band, z, _, _ in training:
                training_redshifts[band][cid] = z
            proxy = {band: median(by_id.values()) for band, by_id in training_redshifts.items()}
            training = [(i, cid, b, proxy[b], t, f) for i, cid, b, z, t, f in training]
            test = [(i, cid, b, proxy[b], t, f) for i, cid, b, z, t, f in test]
        models = [profile(training, b) for b in (0, 1)]
        for i, cid, band, z, t, flux in test:
            predictions = [interpolate(model, t / (1 + z)**b)
                           for b, model in enumerate(models)]
            missing = tuple(p is None for p in predictions)
            coverage[band, missing] += 1
            if common_redshift:
                assert missing[0] == missing[1]
                if not missing[0]:
                    assert isclose(*predictions, abs_tol=1e-12, rel_tol=0)
            if not any(missing):
                losses.append((i, cid, band, *(abs(flux - p) for p in predictions)))
    assert sum(coverage.values()) == len(rows)
    return losses, coverage


def scores(losses):
    events = defaultdict(list)
    for _, cid, _, a, b in losses:
        events[cid].append((a, b))
    epoch = [mean(r[k] for r in losses) for k in (3, 4)]
    event = [mean(mean(pair[k] for pair in pairs) for pairs in events.values()) for k in (0, 1)]
    return len(losses), len(events), *epoch, *event


def main():
    with gzip.open(DATA / "des-1303317-i.json.gz", "rt") as f:
        data = json.load(f)
    rows = [(i, cid, band, z, t, flux) for i, ((cid, band, z, t), (_, flux))
            in enumerate(zip(data["origins"], data["reference"], strict=True))]
    losses, coverage = held_out(rows)
    control, _ = held_out(rows, common_redshift=True)
    print("Common-redshift control:", scores(control))
    print("Group, epochs, events, epoch MAE (0,1), event MAE (0,1)")
    print("all", scores(losses))
    for band in sorted({r[2] for r in rows}):
        print(band, scores([r for r in losses if r[2] == band]))
        print("  missed at 0 only, 1 only, both:",
              [coverage[band, k] for k in ((True, False), (False, True), (True, True))])
    # Retrospective comparison uses exactly the same observations in all three models.
    proxy_losses, _ = held_out(rows, band_proxy=True)
    common_ids = {r[0] for r in losses} & {r[0] for r in proxy_losses}
    for label, sample in (("individual redshifts", losses), ("training band medians", proxy_losses)):
        print(label, scores([r for r in sample if r[0] in common_ids]))
    for fold in range(5):
        print("fold", fold, scores([r for r in losses if r[1] % 5 == fold]))


if __name__ == "__main__":
    main()
