"""Propagate a bounded relative linear-power error through ACT cross-band components."""

import argparse
import csv
import hashlib
import json
from pathlib import Path

from astropy.io import fits
import camb
from camb import bbn
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator
from scipy.special import roots_legendre

from experiments.restricted_primary_entropy import nominal_inputs
from experiments.unwise_angular_support import MANIFEST, WINDOW, interpolation_knots, interpolation_response
from experiments.unwise_linear_transfer import camb_parameters


def cosmology(nz=65, density=50, prescription=None):
    pars = nominal_inputs("vacuum")
    pars["YHe"] = bbn.get_predictor("PArthENoPE_880.2_standard.dat").Y_He(pars["omega_b"], .002)
    pars["helium_fullreio_width"] = .4
    params = camb_parameters(pars)
    params.set_accuracy(AccuracyBoost=2, lAccuracyBoost=2, lSampleBoost=2)
    if prescription is not None:
        params.NonLinearModel.set_params(halofit_version=prescription)
    params.set_matter_power(redshifts=list(np.expm1(np.linspace(np.log(4.), 0., nz))),
                            kmax=10.2, k_per_logint=density, nonlinear=False)
    state = camb.get_results(params)
    powers = [state.get_matter_power_interpolator(nonlinear=False, var1="Weyl", var2=field,
                                                  hubble_units=False, k_hunit=False)
              for field in ("delta_nonu", "Weyl")]
    return state, powers


def source_functions(root, sample, zgrid, chi):
    # Density bias is one after the release normalization on the projection
    # interval. Magnification uses the cross-match pdf normalized on its own support.
    z, d = np.loadtxt(root / f"unWISE_{sample}_xcorr_bdndz.txt", unpack=True)
    inside = (z >= 0) & (z <= 3)
    assert z[inside][0] == 0 and z[inside][-1] == 3
    density = d / np.trapezoid(d[inside], z[inside])
    zs, ds = np.loadtxt(root / f"unWISE_{sample}_xmatch_dndz.txt", unpack=True)
    ns = np.interp(zgrid, zs, ds/np.trapezoid(ds, zs), left=0, right=0)
    assert ns[0] == 0
    ratio = np.divide(ns, chi(zgrid), out=np.zeros_like(ns), where=zgrid > 0)
    ratio[0] = ratio[1]
    # Flat-space kernel ∫ n(z_s)(1-χ/χ_s) dz_s. Integrating from the
    # far end avoids subtraction of two nearly equal cumulative totals.
    tails = [cumulative_simpson(v[::-1], x=-zgrid[::-1], initial=0.)[::-1] for v in (ns, ratio)]
    efficiency = PchipInterpolator(zgrid, tails[0] - chi(zgrid)*tails[1])
    return lambda t: np.interp(t, z, density, left=0, right=0), efficiency


def integrate_knots(knots, ztab, chi, inv_chi, hubble, star, powers, sources, order):
    gauss, weights = roots_legendre(order)
    total = []
    for ell in knots:
        transverse = ell+.5
        # Include all shape knots and the three k boundaries in the redshift rule.
        crossing = [float(inv_chi(transverse/k)) for k in (.005, .2, 10.)
                    if transverse/k < chi(3.)]
        edges = np.unique(np.r_[ztab, crossing])
        mid, half = (edges[1:]+edges[:-1])/2, np.diff(edges)/2
        z = (mid[:, None]+half[:, None]*gauss).ravel()
        w = (half[:, None]*weights).ravel()
        r = chi(z)
        k = transverse/r
        keep = k <= 10.
        r, z, w, k = r[keep], z[keep], w[keep], k[keep]
        if not len(k):
            total.append(np.zeros((2, 2, 3)))
            continue
        if k.min() < max(p.kmin for p in powers) or k.max() > min(p.kmax for p in powers):
            raise ValueError("Requested wave number outside actual CAMB grid")
        kg = -r*(1-r/star)
        pcw, pww = [p.P(z, k, grid=False) for p in powers]
        if not (np.all(pcw < 0) and np.all(pww > 0)):
            raise ValueError("Signed Weyl input changed convention")
        inside = (z >= .25) & (k >= .005) & (k <= .2)
        components = []
        for density, efficiency in sources:
            tracer = w * kg/r**2 * density(z) * pcw
            mag = w * kg/r**2 * (-r*efficiency(z)) / hubble(z) * pww
            components.append([[np.sum(c), np.sum(c[inside]), np.sum(abs(c[~inside]))]
                               for c in (tracer, mag)])
        total.append(components)
    return np.array(total)


def run(root, output):
    for name, expected in json.loads(MANIFEST.read_text()).items():
        with (root / name).open("rb") as stream:
            assert hashlib.file_digest(stream, "sha256").hexdigest() == expected
    window = np.load(root / WINDOW, allow_pickle=True).item()["kg"]["bandwindow"]
    ell = np.arange(window.shape[1])
    pixel = fits.getdata(root / "pixel_window_n2048.fits")["TEMPERATURE"][ell]
    knots = interpolation_knots(ell)
    state, powers = cosmology()
    star = state.conformal_time(0)-state.tau_maxvis
    zstar = state.redshift_at_comoving_radial_distance(star)
    if not 1000 < zstar < 1200:
        raise ValueError("Missing last-scattering visibility maximum")
    print("chi_star (Mpc)", star, "z at visibility peak", zstar, "k_min", powers[0].kmin)
    reference = MANIFEST.with_name("unwise-linear-transfer.csv")
    with reference.open() as stream:
        errors = []
        for entry in csv.DictReader(stream):
            if entry["model"] != "vacuum":
                continue
            z, k = float(entry["z"]), float(entry["k_per_Mpc"])
            for power, field in zip(powers, ("PWc_Mpc", "PWW_per_Mpc")):
                errors.append(abs(power.P(z, k)/float(entry[field])-1))
    print("max difference from archived signed CLASS inputs", max(errors))
    if max(errors) >= .01:
        raise ValueError("Independent signed normalization check failed")
    samples = ("blue", "green")
    results = []
    for order in (4, 8):
        # Mesh contains all released hundredth-redshift knots; refine both
        # the distance/efficiency interpolation and band integration together.
        zg = np.linspace(0, 3, 1200*order+1)
        distances = state.comoving_radial_distance(zg)
        chi = PchipInterpolator(zg, distances)
        inv_chi = PchipInterpolator(distances, zg)
        hubble = PchipInterpolator(zg, state.h_of_z(zg))
        sources = [source_functions(root, s, zg, chi) for s in samples]
        values = integrate_knots(knots, np.linspace(0, 3, 301), chi, inv_chi, hubble,
                                 star, powers, sources, order)
        table = []
        for idx, sample in enumerate(samples):
            gain = np.loadtxt(root / f"transfer_unWISExACT-DR6_{sample}_baseline.dat")[:, 2]
            for i in range(1, 8):
                row = interpolation_response(ell, gain[i]*pixel*window[i], knots)
                for j, component in enumerate(("density", "magnification")):
                    full, within = row @ values[:, idx, j, :2]
                    outside = abs(row) @ values[:, idx, j, 2]
                    table.append(dict(sample=sample, component=component, ell_lo=52+50*(i-1),
                                      band=full, inside=within, l_out=outside,
                                      eta_for_one_percent=.01*abs(full)/outside))
        results.append(table)
    coarse, fine = results
    errors = [abs(a[k]/b[k]-1) for a, b in zip(coarse, fine) for k in ("band", "l_out")]
    print("max radial refinement", max(errors))
    if max(errors) >= .002:
        raise ValueError("Registered refinement failed")
    with output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(fine[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(fine)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    run(args.root, args.output)
