"""Independent fixed-point evaluation of the pinned Mantz et al. joint likelihood."""

from dataclasses import dataclass
from functools import lru_cache
import hashlib
import json
import math
import re
from pathlib import Path
from statistics import NormalDist

import numpy as np

from .restricted_cluster_geometry import MANIFEST
from .restricted_redshift_drift import FITS, OMEGA_NU, OMEGA_RAD, expansion_rate

_NODES, _WEIGHTS = np.polynomial.legendre.leggauss(24)


@dataclass(frozen=True)
class ClusterBackground:
    params: tuple = ()
    y0: float = 1.
    baryon_fraction: float = 0.16
    helium_fraction: float = 0.24

    def hubble(self, z):
        if self.params:
            return expansion_rate(self.params, self.y0, z)
        return 70 * math.sqrt(0.3*(1 + z)**3 + 0.7)

    @lru_cache(maxsize=None)
    def comoving(self, z):
        return (z/2)*sum(w*299792.458/self.hubble((z/2)*(x+1))
                         for x, w in zip(_NODES, _WEIGHTS))


AUXILIARY = ClusterBackground()


def trained_background(endpoint):
    from camb import bbn
    from .restricted_deuterium import TABLES

    grid, _, digest = TABLES[0]
    path = Path(bbn.__file__).parent / grid
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError('BBN grid differs from the pinned training table')
    params = tuple(json.loads(FITS.read_text())['sets']['refined']['models'][endpoint]['params'])
    baryons, cdm = params[1:3]
    helium = float(bbn.get_predictor(grid).Y_He(baryons, .002))
    y0 = params[6] if endpoint == 'induced' else 1.
    return ClusterBackground(params, y0, baryons/(baryons + cdm + OMEGA_NU), helium)


def nfw_mass(x):
    return np.log1p(x) - x/(1 + x)


def concentration_draws(count):
    # The release pairs every tenth X-ray realization with the successive
    # unscrambled Sobol normal variates, restarting after 1000 entries.
    indices = 1 + np.arange(count) % 1000
    gray = indices ^ (indices >> 1)
    quantiles = sum(((gray >> bit) & 1) * 2.**(-1-bit) for bit in range(10))
    normal_quantile = NormalDist().inv_cdf
    draws = np.array([normal_quantile(p) for p in quantiles])
    c200 = 10**(0.664 + 0.061*draws)
    f = 2.5*nfw_mass(c200)/c200**3
    log_f = np.log(f)
    exponent = -0.4283 - 0.00313*log_f - 0.0000352*log_f**2
    # Match the Hu–Kravtsov approximation used for the native mass definition.
    c500 = 1/(1/np.sqrt(0.5116*f**(2*exponent) + 0.5625) + 2*f)
    return c200, c500


def projected_nfw(x):
    """Return local and mean projected density in units of 2 rho_s r_s."""
    t = x*x - 1
    lo, hi = t < -1e-4, t > 1e-4
    # Include either exact switch value in the continuous series patch.
    near = ~(lo | hi)
    geometric = np.empty_like(t)
    geometric[lo] = np.arctanh(np.sqrt(-t[lo])) / np.sqrt(-t[lo])
    geometric[hi] = np.arctan(np.sqrt(t[hi])) / np.sqrt(t[hi])
    geometric[near] = 1 - t[near]/3 + t[near]**2/5 - t[near]**3/7
    local = np.empty_like(t)
    local[near] = 1/3 - t[near]/5 + t[near]**2/7
    local[~near] = (1 - geometric[~near]) / t[~near]
    mean = 2*(np.log(x/2) + geometric)/x**2
    return local, mean


def tables(contents):
    blocks = {}
    for line in contents.splitlines():
        if '=' in line:
            key, line = line.split('=', 1)
            rows = blocks.setdefault(key.strip(), [])
        if line.strip():
            rows.append(line.split())
    return {key: np.array(rows, dtype=float) for key, rows in blocks.items()}


@dataclass
class GasMeasurement:
    pixel: float
    inner: float
    outer: float
    fraction: float
    fraction_error: float
    mass: float
    mass_error: float
    correlation: float
    ref_distance: float
    ref_gravity_density: float


def geometry(z, gas, background=AUXILIARY):
    helium_mass = 6.64465620 / 1.67262158
    helium = background.helium_fraction
    helium_number = helium / ((1 - helium)*helium_mass)
    electrons = 1 + 2*helium_number
    particles_per_electron = 1 + (1 + helium_number)/electrons
    mu = (1 + helium_mass*helium_number)/(electrons*particles_per_electron)
    distance = background.comoving(z)/(1 + z)
    size = gas.pixel*distance
    proton = 8.4089e-58
    gravity = 5.340e43 * proton * mu
    critical = 2.77536627e11*(background.hubble(z)/100)**2
    mass_conversion = gravity/size
    gas_conversion = (1 + z)/(2e7 * math.sqrt(3.0857e24**5 * math.pi*electrons*size**3)
                               * particles_per_electron*mu*proton*distance*(1 + z)**2)
    aperture = (distance/gas.ref_distance)*math.sqrt(gravity*critical/gas.ref_gravity_density)
    return distance, critical, mass_conversion, gas_conversion, aperture


def gas_log_likelihood(z, gas, mass_slope, cal_evolution, background=AUXILIARY):
    _, _, mtot, mgas, aperture = geometry(z, gas, background)
    depletion = max(0.001, 0.848*background.baryon_fraction*aperture**0.390)
    expected = (depletion*0.95*(1 + z*cal_evolution)*mgas/mtot
                * (gas.mass/(mtot*3e14*aperture**1.065))**mass_slope)
    variance = (0.05**2 + gas.fraction_error**2 + (mass_slope*gas.mass_error)**2
                - 2*mass_slope*gas.correlation*gas.fraction_error*gas.mass_error)
    return -(math.log(expected/gas.fraction)**2/variance + math.log(variance))/2


class LensMeasurement:
    def __init__(self, z, gas, xray, lensing, background=AUXILIARY):
        distance, self.critical, mtot, _, _ = geometry(z, gas, background)
        rs_pixel, potential, aperture = xray['nfw'][::10].T
        self.xray_mass = rs_pixel*potential*nfw_mass(aperture/rs_pixel)/mtot
        self.aperture = aperture*gas.pixel*distance
        self.c200, self.c500 = concentration_draws(len(aperture))
        self.profile_density = self.critical*(200/3)*self.c200**3/nfw_mass(self.c200)
        angles, self.shear, self.sigma = lensing['gprof'].T
        self.radii = distance*np.deg2rad(angles/60)
        zs, counts = lensing['zhisto'].T
        # Foreground objects contribute zero efficiency and retain their weight.
        beta = np.array([1-background.comoving(z)/background.comoving(s) if s > z else 0 for s in zs])
        self.beta = np.average(beta, weights=counts)
        self.beta2 = np.average(beta**2, weights=counts)
        self.inv_sigma_critical = 4*math.pi*distance/2.090e19
        self.z = z

    def scale_radius(self, log_mass):
        # The released r500 exponent is rounded. Preserve it for native replay.
        return (3*np.exp(log_mass)/(4*math.pi*500*self.critical))**0.33333 / self.c500

    def aperture_log_ratio(self, rs):
        wl_mass = 4*math.pi*self.profile_density*rs**3*nfw_mass(self.aperture/rs)
        return np.log(wl_mass/self.xray_mass)

    def shear_chi2(self, rs):
        local, mean = projected_nfw(self.radii[None, :]/rs[:, None])
        weight = (2*rs*self.profile_density*self.inv_sigma_critical)[:, None]
        reduced = self.beta*weight*(mean-local)/(1 - self.beta2/self.beta*weight*local)
        return np.sum(((reduced-self.shear)/self.sigma)**2, axis=1)

    def log_calibration(self, evolution, calibration=0.95, lens_systematic=0.96,
                        lens_evolution=-0.09):
        return math.log(calibration*(1 + self.z*evolution)
                        * (lens_systematic + lens_evolution*(self.z-0.4)))

    def log_likelihood(self, log_mass, cal_evolution, scatter=0.17, *,
                       calibration=0.95, lens_systematic=0.96, lens_evolution=-0.09):
        rs = self.scale_radius(log_mass)
        center = self.log_calibration(cal_evolution, calibration, lens_systematic, lens_evolution)
        residual = (center - self.aperture_log_ratio(rs))/scatter
        chi2 = self.shear_chi2(rs) + residual**2
        return np.logaddexp.reduce(-chi2/2) - math.log(len(rs)*scatter)


def release_reader(release):
    manifest = json.loads(MANIFEST.read_text())['files']

    def read(name):
        data = (release/name).read_bytes()
        if hashlib.sha256(data).hexdigest() != manifest[name]['sha256']:
            raise ValueError(f'Unexpected release content in {name}')
        return data.decode()

    return manifest, read


def catalog(release, background=AUXILIARY):
    manifest, read = release_reader(release)
    header, *rows = read('data/fgas.dat').splitlines()
    if int(header) != len(rows) or len(rows) != 44:
        raise ValueError('Unexpected cluster catalog size')
    for row in rows:
        name, redshift, *values = row.split()
        z = float(redshift)
        gas = GasMeasurement(*map(float, values))
        lens = None
        if f'data/{name}.lens' in manifest:
            lens = LensMeasurement(z, gas, tables(read(f'data/{name}.xray')),
                                   tables(read(f'data/{name}.lens')), background)
        yield name, z, gas, lens


def released_mass_centers(release):
    _, read = release_reader(release)
    ini = read('cosmomc/fgas.ini')
    initial_masses = dict(re.findall(r'param\[fg_lnMwl_(\d+)\]\s*=\s*([\d.]+)', ini))
    return [float(initial_masses[str(i)]) for i in range(1, 13)]


def reference(release, release_centers, background=AUXILIARY):
    log_masses = released_mass_centers(release)
    if not release_centers:
        # The original native driver used different sixth and ninth masses.
        log_masses[5], log_masses[8] = 34.2, 34.3
    gas_sums = np.zeros(2)
    lens_sums = np.zeros(2)
    n_lens = 0
    for _, z, gas, lens in catalog(release, background):
        for i, (slope, evolution) in enumerate(((0., 0.), (0.15, 0.02))):
            gas_sums[i] += gas_log_likelihood(z, gas, slope, evolution, background)
            if lens is not None:
                lens_sums[i] += lens.log_likelihood(log_masses[n_lens], evolution)
        if lens is not None:
            n_lens += 1
    if n_lens != 12 or n_lens != len(log_masses):
        raise ValueError('Unexpected cluster catalog or lens count')
    for i in range(2):
        print(f'point={i} gas={gas_sums[i]:.12f} lens={lens_sums[i]:.12f} '
              f'joint={gas_sums[i]+lens_sums[i]:.12f}')


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('release', type=Path)
    parser.add_argument('--release-centers', action='store_true')
    parser.add_argument('--endpoint', choices=('vacuum', 'induced'))
    parser.add_argument('--print-native-background', action='store_true',
                        help='Print the six physical inputs for the native control on stdin')
    args = parser.parse_args()
    if args.print_native_background and not args.endpoint:
        parser.error('--print-native-background requires --endpoint')
    background = trained_background(args.endpoint) if args.endpoint else AUXILIARY
    if args.print_native_background:
        h, baryons, cdm = background.params[:3]
        print(h, baryons + cdm + OMEGA_NU, OMEGA_RAD, background.y0,
              background.baryon_fraction, background.helium_fraction)
    else:
        reference(args.release, args.release_centers, background)
