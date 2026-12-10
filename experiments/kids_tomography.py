"""Blinded K1K source, alignment and tomographic shear projection benchmark."""
import argparse
import ast
import io
import itertools
import tarfile
from pathlib import Path
from types import SimpleNamespace

import camb
import numpy as np
from astropy.io import fits
from scipy.integrate import cumulative_trapezoid, quad
from scipy.interpolate import CubicSpline, interp1d

from experiments.kids_response import ARCHIVE_SHA, FITS_SHA, verified


NATIVE_SHA = "d6f25753c4cc05b33f3503746b41ec6d0deb9921136992b50f80c4f472969141"
CALIBRATION_SHA = "7a0a36040e065f43131f4a208fbda8f8290868eb9867bd2704a86b00f1cad5f1"
CENTERS = np.array([0.0, 0.181, 1.110, 1.395, -1.265])
PAIRS = list(itertools.combinations_with_replacement(range(5), 2))
HUBBLE = 0.7
OMEGA_M = (0.022 + 0.125) / HUBBLE**2


def sources(archive):
    with tarfile.open(fileobj=io.BytesIO(verified(archive.read_bytes(), ARCHIVE_SHA))) as tar:
        entry, = [e for e in tar.getmembers() if "/data_fits/cosebis_" in e.name
                  and e.name.endswith(".fits") and e.isfile()]
        native = verified(tar.extractfile(entry).read(), FITS_SHA)
    with fits.open(io.BytesIO(native)) as product:
        table = product["NZ_SOURCE"].data
        redshift = np.r_[0.0, table["Z_MID"]]
        density = np.stack([np.r_[0.0, table[f"BIN{i}"]] for i in range(1, 6)])
    return redshift, density


def native_projection(path):
    # Preserve the selected upstream method bodies and class name (its private
    # pair-index method is name-mangled). Exclude the observed-data constructor.
    tree = ast.parse(verified(path.read_bytes(), NATIVE_SHA))
    source, = [entry for entry in tree.body if isinstance(entry, ast.ClassDef)
               and entry.name == "K1K_COSEBIs"]
    names = {"get_shear_power_spectrum", "get_lensing_kernel", "get_IA_factor",
             "get_critical_density", "__one_dim_index"}
    source.body = [method for method in source.body if getattr(method, "name", None) in names]
    if len(source.body) != len(names):
        raise ValueError("Missing projection method in the pinned likelihood")
    source.bases = []
    tree.body = [source]
    scope = {"np": np, "xrange": range}
    exec(compile(tree, str(path), "exec"), scope)
    return scope["K1K_COSEBIs"]()


def matter_inputs(redshifts, ells):
    params = camb.CAMBparams()
    params.set_cosmology(H0=100*HUBBLE, ombh2=0.022, omch2=0.125, mnu=0,
                         omk=0, TCMB=2.7255)
    params.InitPower.set_params(As=2.1e-9, ns=0.965, pivot_scalar=0.05)
    params.WantCls = False
    params.set_matter_power(redshifts=np.linspace(redshifts[-1], 0, 32),
                            kmax=1.1, nonlinear=False)
    result = camb.get_results(params)
    spectrum = result.get_matter_power_interpolator(nonlinear=False, hubble_units=False,
                                                    k_hunit=False)
    distance = result.comoving_radial_distance(redshifts)
    dz_dr = result.hubble_parameter(redshifts) / 299792.458
    k = (ells[:, None] + 0.5) / distance
    power = np.zeros_like(k)
    band = k <= 1
    z = np.broadcast_to(redshifts, k.shape)
    if k[band].min() < spectrum.kmin or k[band].max() > spectrum.kmax:
        raise ValueError("The requested matter band exceeds the CAMB wavenumber grid")
    if redshifts[0] < spectrum.zmin or redshifts[-1] > spectrum.zmax:
        raise ValueError("The requested source grid exceeds the CAMB redshift grid")
    power[band] = spectrum.P(z[band], k[band], grid=False)
    return distance, dz_dr, power


def growth(z):
    # The registered alignment law uses scale-independent matter+Lambda growth.
    a = 1 / (1 + z)
    e = lambda t: np.sqrt(OMEGA_M / t**3 + 1 - OMEGA_M)
    return e(a) * quad(lambda t: (t * e(t))**-3, 0, a, epsabs=1e-13)[0]


def independent_projection(z, nodes, histograms, shifts, aligned, distance, dz_dr, power):
    distributions = np.array([CubicSpline(nodes, hist, extrapolate=False)(z + shift)
                              for hist, shift in zip(histograms, shifts)])
    distributions = np.nan_to_num(distributions, nan=0.0)
    norm = np.trapezoid(distributions, z, axis=1)
    pr = distributions * dz_dr / norm[:, None]

    # Factor the distance ratio in the source integral. Both cumulative
    # integrals start at the most distant source and run back to the lens.
    def tail(function):
        return -cumulative_trapezoid(function[:, ::-1], distance[::-1],
                                     axis=1, initial=0)[:, ::-1]

    efficiency = tail(pr) - distance * tail(pr / distance)
    lens = 1.5 * OMEGA_M * (HUBBLE / 2997.9)**2 * (1 + z) * efficiency
    if aligned:
        mpc_cm, solar_mass_g, gravitational_cgs = 3.08568025e24, 1.98892e33, 6.673e-8
        h100_seconds = 1e7 / mpc_cm
        critical_over_h2 = (3 * h100_seconds**2 / (8 * np.pi * gravitational_cgs)
                            * mpc_cm**3 / solar_mass_g)
        relative_growth = np.array([growth(value) / growth(0) for value in z])
        lens -= (5e-14 * critical_over_h2 * OMEGA_M / relative_growth) * pr / distance
    # K1K starts each radial integrand at zero in its first grid cell.
    lens[:, 0] = 0
    return np.array([np.trapezoid(power * lens[i] * lens[j], distance, axis=1)
                     for i, j in PAIRS])


def replay(archive, calibration, upstream):
    nodes, histograms = sources(archive)
    matrix = np.loadtxt(io.BytesIO(verified(calibration.read_bytes(), CALIBRATION_SHA)))
    root = np.linalg.cholesky(matrix)
    z = np.linspace(0, nodes[-1], 121)
    z[0] = 0.0001
    ells = np.geomspace(1, 10000, 50)
    distance, dz_dr, power = matter_inputs(z, ells)
    native = native_projection(upstream)
    native.nzmax, native.nzbins, native.nzcorrs, native.nells = len(z), 5, 15, len(ells)
    native.ells, native.z_p = ells, z
    native.z_samples = np.tile(nodes, (5, 1))
    native.splines_pz = [interp1d(nodes, h, kind="cubic") for h in histograms]
    native.L_matrix_D_z = root
    native.shift_n_z_by_D_z = np.ones(5, dtype=bool)
    native.use_linear_pk_for_IA = False
    native.write_out_Cls = False
    native.get_matter_power_spectrum = lambda *args: (power, power)
    cosmo = SimpleNamespace(Omega_m=lambda: OMEGA_M, h=lambda: HUBBLE,
                            scale_independent_growth_factor=growth,
                            z_of_r=lambda requested: (distance, dz_dr))
    print("Physical shifts in the published n(z + shift) convention:", root @ CENTERS)
    passed = True
    for case, (whitened, aligned) in enumerate(((np.zeros(5), False), (CENTERS, False),
                                                (CENTERS, True))):
        parameters = {f"D_z{i+1}": {"current": value, "scale": 1}
                      for i, value in enumerate(whitened)}
        if aligned:
            parameters["A_IA"] = {"current": 1, "scale": 1}
        primary, keys = native.get_shear_power_spectrum(cosmo, SimpleNamespace(mcmc_parameters=parameters))
        if keys != [f"bin_{j+1}_{i+1}" for i, j in PAIRS]:
            raise ValueError("Native pair keys disagree with release ordering")
        other = independent_projection(z, nodes, histograms, root @ whitened, aligned,
                                      distance, dz_dr, power)
        if case == 0:
            autos = [primary[PAIRS.index((i, i))] for i in range(5)]
            scale = np.array([np.sqrt(autos[i] * autos[j]) for i, j in PAIRS])
            valid = scale > 0
            previous = primary
            if not valid.any():
                raise ValueError("No nonzero GG auto-power scales")
            print("Multipoles omitted for every pair:", ells[~np.any(valid, axis=0)])
            for pair, mask in zip(PAIRS, valid):
                partial = ~mask & np.any(valid, axis=0)
                if partial.any():
                    print("Additional omissions:", pair, ells[partial])
        if not np.all(np.isfinite(primary)) or not np.all(np.isfinite(other)):
            raise ValueError("Invalid projection")
        if np.any(primary[~valid] != 0) or np.any(other[~valid] != 0):
            print("Nonzero unscored entries at a zero auto-power scale")
        discrepancy = np.max(np.abs(primary - other)[valid] / scale[valid])
        change = np.max(np.abs(primary - previous)[valid] / scale[valid])
        print(f"case {case}, checked {valid.sum()}/{valid.size}, max normalized "
              f"discrepancy {discrepancy:.9g}, change from previous {change:.9g}")
        if case:
            response = np.divide(np.abs(primary - previous), scale,
                                 out=np.zeros_like(scale), where=valid)
            pair, index = np.unravel_index(np.argmax(response), response.shape)
            print("Maximum change at one-based pair", tuple(i+1 for i in PAIRS[pair]),
                  f"ell={ells[index]:.9g}, signed delta={primary[pair,index]-previous[pair,index]:.9g},"
                  f" normalizer={scale[pair,index]:.9g}")
        if discrepancy >= 1e-8 or (case and change == 0):
            passed = False
        previous = primary
    if not passed:
        raise ArithmeticError("Registered tomographic projection check failed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("archive", "calibration", "upstream"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    replay(args.archive, args.calibration, args.upstream)
