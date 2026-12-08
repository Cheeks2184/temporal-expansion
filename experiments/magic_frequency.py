"""Replay the seven Sr+ trap-frequency scans and their absolute-scale degeneracy."""
import hashlib
import math
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "data" / "lindvall"
CHECKSUMS = {
    "EMM_shifts.txt": "82d64470a9f633d5545a62836aab9fda1f158c108c6c9fc793da48068a92404b",
    "zero_crossing_DSSP_data.txt": "771244b3ea98819588149f3ba559158e07f8afac9fd1c398041a15fe267ffec7",
}
PIVOT_MHZ = 14.4


def rows(name):
    data = (ROOT / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != CHECKSUMS[name]:
        raise ValueError(f"Upstream checksum differs for {name}")
    return [list(map(float, line.split())) for line in data.decode().splitlines()
            if line and not line.startswith("#")]


def fit_scan(points):
    # At fixed Mathieu parameters all harmonic corrections enter the root.
    # Center f^-2 for the weighted regression and propagate the fit covariance.
    x = [1 - (PIVOT_MHZ / f)**2 for f, _, _ in points]
    weights = [1 / sigma**2 for _, _, sigma in points]
    total = sum(weights)
    mean_x = sum(w * t for w, t in zip(weights, x)) / total
    mean_y = sum(w * y for w, (_, y, _) in zip(weights, points)) / total
    spread = sum(w * (t - mean_x)**2 for w, t in zip(weights, x))
    slope = sum(w * (t - mean_x) * (y - mean_y)
                for w, t, (_, y, _) in zip(weights, x, points)) / spread
    root_x = mean_x - mean_y / slope
    root = PIVOT_MHZ / math.sqrt(1 - root_x)
    sigma_x = math.sqrt(1 / total + (root_x - mean_x)**2 / spread) / abs(slope)
    sigma_root = root * sigma_x / (2 * (1 - root_x))
    chi2 = sum(w * (y - mean_y - slope * (t - mean_x))**2
               for w, t, (_, y, _) in zip(weights, x, points))
    return root, sigma_root, slope * (1 - root_x), chi2


def main():
    groups = defaultdict(list)
    for group, f, _, shift, sigma in rows("EMM_shifts.txt"):
        groups[int(group)].append((f, shift, sigma))
    summaries = rows("zero_crossing_DSSP_data.txt")
    assert len(groups) == len(summaries) == 7 and sum(map(len, groups.values())) == 24
    chi2 = 0
    max_root_delta = 0
    max_shift_delta = 0
    for row in summaries:
        group = int(row[0])
        root, sigma, amplitude, misfit = fit_scan(groups[group])
        chi2 += misfit
        max_root_delta = max(max_root_delta, abs(root - row[10]))
        # In fitted units y=F(P-K*r/f²). Scale P,K together, divide F
        # by the same factor. r holds the known reference root squared.
        for f, _, _ in groups[group]:
            baseline = amplitude * (1 - (root / f)**2)
            alternative = (amplitude / 1.7) * (1.7 - 1.7 * (root / f)**2)
            max_shift_delta = max(max_shift_delta, abs(baseline - alternative))
        print(f"scan {group} root {root:.6f} ± {sigma:.6f} MHz; "
              f"published {row[10]:.4f} MHz; chi² {misfit:.3f}")
    print(f"summed chi² {chi2:.3f} for 10 residual degrees of freedom")
    print(f"largest published root difference {1000 * max_root_delta:.4f} kHz")
    print(f"maximum scale-transformation residual {max_shift_delta:.2g} Hz")
    # Steinel Eq. 4.51, its wavelength transfer and the Lindvall RF summary.
    optical, transfer, rf = -4.05, 0.99021, -4.8314
    ratio = optical / (transfer * rf)
    uncertainty = ratio * math.hypot(0.26 / optical, 0.00042 / transfer, 0.0020 / rf)
    print(f"single optical to RF scale ratio {ratio:.5f} ± {uncertainty:.5f}")


if __name__ == "__main__":
    main()
