"""Rank, wavelength and binning controls on a measured DES reference stack."""
import gzip
import json
from math import ceil
from statistics import median, pstdev

from experiments.des_epoch_width import DATA


def scatter(points, exponent, bins, equal_time=False, common_redshift=False):
    scaled = sorted((t/(1+(0.47545 if common_redshift else z))**exponent, flux)
                    for t, flux, z, band in points)
    if equal_time:
        # Fix the edges by the trial's own extrema, close the final bin,
        # and use the population standard deviation as in the released code.
        lo, hi = scaled[0][0], scaled[-1][0]
        groups = [[] for _ in range(bins)]
        for t, flux in scaled:
            i = min(bins-1, int(bins*(t-lo)/(hi-lo)))
            groups[i].append(flux)
    else:
        stride = ceil(len(scaled)/bins)
        groups = [[y for _, y in scaled[i:i+stride]] for i in range(0,len(scaled),stride)]
    return median(pstdev(group) for group in groups if group)


def swaps(points):
    within = between = 0
    for i, (t, _, z, band) in enumerate(points):
        corrected = t/(1+z)
        for s, _, zr, other in points[:i]:
            if (t-s)*(corrected-s/(1+zr)) < 0:
                if band == other:
                    within += 1
                else:
                    between += 1
    return within, between


def main():
    with gzip.open(DATA / "des-1303317-i.json.gz","rt") as f:
        data = json.load(f)
    points = [(t, flux, z, band) for (_, flux), (cid, band, z, t)
              in zip(data["reference"], data["origins"], strict=True)]
    grid = [-1+3*i/29 for i in range(30)]
    archive = json.loads((DATA / "des-epoch-width.json").read_text())["archived_i_dispersion"]["values"]
    for band in ("all","r","i","z"):
        subset = [r for r in points if band == "all" or r[3] == band]
        print(band, len(subset), "redshifts", min(r[2] for r in subset), max(r[2] for r in subset))
        for bins, equal_time in ((15, False),(30, False),(15, True),(30, True)):
            scan = [scatter(subset, b, bins, equal_time) for b in grid]
            print(f"  {bins} {'time' if equal_time else 'count'}: score at 0 and 1 "
                  f"{scatter(subset,0,bins,equal_time):.7f}, {scatter(subset,1,bins,equal_time):.7f}; "
                  f"first grid minimum {grid[scan.index(min(scan))]:.5f}")
            if band == "all" and bins == 15 and not equal_time:
                print("  Maximum absolute archived-row difference:",max(abs(x-y) for x,y in zip(scan,archive,strict=True)))
            # A uniform dilation leaves both order and normalized time-bin
            # positions invariant. This check retains the measured fluxes.
            null = [scatter(subset, b, bins, equal_time, True) for b in (-1.,0.,1.,2.)]
            assert max(null)-min(null) < 1e-12
    print("Strict within-band and cross-band order reversals, b=0 vs b=1:",swaps(points))


if __name__ == "__main__":
    main()
