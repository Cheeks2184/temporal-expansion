"""Apply the released ACT band windows to angular errors and map their scale support."""

import argparse
import csv
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from astropy.io import fits
from scipy.integrate import cumulative_trapezoid, quad
from scipy.interpolate import PchipInterpolator

from experiments.class_columns import class_columns
from experiments.primordial_growth import run_class
from experiments.restricted_primary_entropy import nominal_inputs


MANIFEST = Path(__file__).resolve().parents[1] / "data/unwise-support-inputs.json"
REDSHIFTS = (.25, .5, 1., 2., 3.)
WINDOW = "bandwindow_unWISExACT-DR6_Clgg+Clkg.npy"


def radial_distance(binary, model):
    with TemporaryDirectory(prefix="unwise-dist-") as scratch:
        root = Path(scratch)
        params = nominal_inputs(model)
        params.update({"root": root / "bg_", "write background": "yes", "output": ""})
        run_class(binary, root, params)
        background, = root.glob("*background.dat")
        z, chi = class_columns(background, ["z", "comov. dist."])
    near = z < 3.1
    return PchipInterpolator(z[near][::-1], chi[near][::-1], extrapolate=False)


def angular_rows(windows, pixel, transfer, model, sample, distances):
    for column, spectrum in enumerate(("gg", "kg"), start=1):
        # With zero additive shot noise the two coupling matrices cancel in
        # (bandwindow @ inv(coupling)) @ coupling. Work on integer input ells.
        matrix = windows[spectrum]["bandwindow"]
        ell = np.arange(matrix.shape[1])
        pix = pixel[ell] ** (2 if spectrum == "gg" else 1)
        for index in range(2 if spectrum == "gg" else 1, 8):
            lo, hi = 52 + 50 * (index - 1), 101 + 50 * (index - 1)
            center, gain = transfer[index, [0, column]]
            if not (np.isclose(center, (lo + hi) / 2) and np.isfinite(gain) and gain > 0):
                raise ValueError("Transfer bins differ from registered ACT bins")
            row = gain * pix * matrix[index]
            knots = interpolation_knots(ell)
            for sampling, axis, response in (("integer", ell, row),
                                            ("native", knots, interpolation_response(ell, row, knots))):
                absolute = np.abs(response)
                norm = absolute.sum()
                if not np.isfinite(norm) or norm <= 0:
                    raise ValueError("Empty or non-finite window")
                weight = absolute / norm
                record = dict(model=model, sample=sample, spectrum=spectrum, sampling=sampling,
                              ell_lo=lo, ell_hi=hi, outside_bin=weight[(axis < lo) | (axis > hi)].sum(),
                              negative=weight[response < 0].sum(), above_401=weight[axis > 401].sum())
                for z in REDSHIFTS:
                    k = (axis + .5) / distances(z)
                    record[f"outside_k_z{z:g}"] = weight[(k < .005) | (k > .2)].sum()
                yield record


def interpolation_knots(ell):
    # The native default uses dense low multipoles and 225 further knots.
    high = ell[ell > 30]
    density = np.minimum(1., 403 / high)
    cdf = cumulative_trapezoid(density, high, initial=0.)
    nodes = np.rint(np.interp(np.linspace(0, 1, 225), cdf/cdf[-1], high)).astype(int)
    return np.r_[ell[:31], nodes]


def interpolation_response(ell, row, knots):
    # Apply the transpose of linear interpolation to the signed row before
    # taking absolute values. Cancellation matters on the coarser knot grid.
    right = np.clip(np.searchsorted(knots, ell), 1, len(knots)-1)
    left = right - 1
    alpha = (ell-knots[left]) / (knots[right]-knots[left])
    reduced = np.bincount(left, weights=(1-alpha)*row, minlength=len(knots))
    reduced += np.bincount(right, weights=alpha*row, minlength=len(knots))
    probe = np.cos(.031*knots)
    np.testing.assert_allclose(reduced @ probe, row @ np.interp(ell, knots, probe),
                               rtol=1e-12, atol=1e-14)
    return reduced


def source_readings(path, distances, magnification):
    # Same zero-padded piecewise-linear shape as get_dn_dz. Split on every
    # tabulated knot, including the two ends where padding can jump.
    z, density = np.loadtxt(path, usecols=(0, 1), unpack=True)
    if not np.all(np.diff(z) > 0):
        raise ValueError("Redshift nodes are unordered")
    def integral(a, b, efficiency=False):
        left, right = max(a, z[0]), min(b, z[-1])
        if right <= left:
            return 0.
        def integrand(t):
            value = np.interp(t, z, density)
            if efficiency:
                value *= 1 - distances(a) / distances(t)
            return value
        points = z[(z > left) & (z < right)]
        return quad(integrand, left, right, points=points, limit=len(points)+100)[0]

    total = integral(0, 3)
    # The fraction uses the projected interval. The actual magnification
    # integral normalizes the cross-match distribution on its full tabulated range.
    fraction = integral(0, .25) / total
    efficiency = integral(.1, 3, True) / np.trapezoid(density, z) if magnification else None
    return fraction, efficiency


def run(binary, directory, output):
    for name, expected in json.loads(MANIFEST.read_text()).items():
        with (directory / name).open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
                raise ValueError(f"Input checksum mismatch for {name}")
    # ACT serializes its window dictionary as a NumPy object. Check the exact
    # public release bytes above before loading that object.
    windows = np.load(directory / WINDOW, allow_pickle=True).item()
    pixel = fits.getdata(directory / "pixel_window_n2048.fits")["TEMPERATURE"]
    rows = []
    for model in ("vacuum", "lapse"):
        chi = radial_distance(binary, model)
        print(model, "comoving Mpc", [round(float(chi(z)), 4) for z in REDSHIFTS])
        for sample in ("blue", "green"):
            transfer = np.loadtxt(directory / f"transfer_unWISExACT-DR6_{sample}_baseline.dat")
            rows.extend(angular_rows(windows, pixel, transfer, model, sample, chi))
            for kind in ("xcorr_bdndz", "xmatch_dndz"):
                path = directory / f"unWISE_{sample}_{kind}.txt"
                fraction, efficiency = source_readings(path, chi, kind == "xmatch_dndz")
                print(model, sample, kind, "low-z fraction", fraction, "efficiency", efficiency)
    with output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("binary", "directory", "output"):
        parser.add_argument(key, type=Path)
    args = parser.parse_args()
    run(args.binary.resolve(), args.directory, args.output)
