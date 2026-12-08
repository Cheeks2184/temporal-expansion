"""PR3 primary spectrum likelihood for lensed D_ell TT, TE and EE in microkelvin²."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import cholesky, solve_triangular

MANIFEST = Path(__file__).resolve().parents[1] / 'data/primary-planck.json'


def archives(directory, fetch=False):
    info = json.loads(MANIFEST.read_text())
    directory.mkdir(parents=True, exist_ok=True)
    files = {}
    for name, (size, digest) in info['archives'].items():
        path = directory/name
        if not path.exists() and fetch:
            with urlopen(info['archive_root'] + name, timeout=30) as handle:
                raw = handle.read(size + 1)
            if len(raw) != size or sha256(raw).hexdigest() != digest:
                raise ValueError(f"download mismatch: {name}")
            path.write_bytes(raw)
        raw = path.read_bytes()
        if len(raw) != size or sha256(raw).hexdigest() != digest:
            raise ValueError(f"invalid cached Planck release: {name}")
        with ZipFile(BytesIO(raw)) as package:
            for member in package.namelist():
                files[member] = package.read(member)
    return files


class PrimaryPlanck:
    def __init__(self, files):
        def table(name):
            return np.loadtxt(BytesIO(files[name]))
        self.starts = table('blmin.dat').astype(int)
        self.ends = table('blmax.dat').astype(int)
        self.high_data = table('cl_cmb_plik_v22.dat')[:, 1]
        ell = np.arange(30, 2509)
        self.weight = table('bweight.dat')[:len(ell)] * (2*np.pi / (ell*(ell+1)))
        # One little-endian Fortran record; the populated half is lower in C order.
        binary = files['c_matrix_plik_v22.dat']
        n = len(self.high_data)
        if len(binary) != 8*n*n+8 or int.from_bytes(binary[:4], 'little') != 8*n*n or binary[:4] != binary[-4:]:
            raise ValueError("Invalid Plik covariance record")
        triangular = np.frombuffer(binary, dtype='<f8', count=n*n, offset=4).reshape(n,n)
        self.high_chol = cholesky(np.tril(triangular) + np.tril(triangular,-1).T, lower=True)
        # Commander uses one Gaussianizing map and its Jacobian for each low multipole.
        abscissa = table('cl2x_1.txt')[:, :28].T
        values = table('cl2x_2.txt')[:, :28].T
        self.maps = [CubicSpline(x, y) for x, y in zip(abscissa, values)]
        self.domain = np.array([(x[np.flatnonzero(abs(y+5)>=1e-4)[0]+2],
                                 x[np.flatnonzero(abs(y-5)>=1e-4)[-1]-2])
                                for x, y in zip(abscissa, values)])
        self.low_mean = table('mu.txt')[:28]
        self.low_chol = cholesky(table('cov.txt')[:28, :28], lower=True)
        self.low_offset = self.commander(table('mu_sigma.txt')[:28])
        self.low_ee = table('prob_table.txt')

    def commander(self, tt):
        if np.any((tt < self.domain[:, 0]) | (tt > self.domain[:, 1])):
            return np.inf
        transformed = np.array([f(x) for f, x in zip(self.maps, tt)])
        jacobian = np.array([f(x, 1) for f, x in zip(self.maps, tt)])
        if np.any(jacobian <= 0):
            return np.inf
        residual = solve_triangular(self.low_chol, transformed-self.low_mean, lower=True)
        return residual @ residual - 2*np.log(jacobian).sum()

    def bandpowers(self, tt, te, ee):
        bands = []
        for spectrum, bins in ((tt,215),(te,199),(ee,199)):
            for lo, hi in zip(self.starts[:bins], self.ends[:bins]):
                bands.append(self.weight[lo:hi+1] @ spectrum[30+lo:31+hi])
        return np.array(bands)

    def whiten_bands(self, bands):
        return solve_triangular(self.high_chol, bands, lower=True)

    def components(self, tt, te, ee, calibration):
        if not np.isfinite(calibration) or calibration <= 0:
            raise ValueError("calibration must be finite and positive")
        if any(len(spectrum) < limit for spectrum, limit in ((tt,2509),(te,1997),(ee,1997))):
            raise ValueError("Incomplete multipole coverage")
        cal2 = calibration**2
        residual = self.whiten_bands(self.bandpowers(tt, te, ee)/cal2-self.high_data)
        low_ee = ee[2:30]/cal2
        indices = np.floor(low_ee/.0001).astype(int)
        valid = np.all((indices >= 0) & (indices < len(self.low_ee)))
        return np.array([residual @ residual,
                         self.commander(tt[2:30]/cal2)-self.low_offset,
                         -2*self.low_ee[indices, np.arange(28)].sum() if valid else np.inf])


def reference_spectra(*, boosted=False, linear=False, unlensed=False):
    import camb
    params = camb.CAMBparams()
    params.set_cosmology(cosmomc_theta=.01040909, ombh2=.022383, omch2=.12011,
                         tau=.0543, mnu=.06, nnu=3.044, num_massive_neutrinos=1,
                         bbn_predictor='PArthENoPE_880.2_standard.dat')
    params.InitPower.set_params(As=np.exp(3.0448)*1e-10, ns=.96605)
    if boosted:
        params.set_accuracy(AccuracyBoost=1.5, lAccuracyBoost=1.5, lSampleBoost=1.5)
    params.set_for_lmax(2508, lens_potential_accuracy=3 if boosted else 1,
                        lens_margin=800 if boosted else 150, nonlinear=not linear)
    params.NonLinearModel.set_params(halofit_version='mead2016')
    result = camb.get_results(params)
    get_cls = result.get_unlensed_scalar_cls if unlensed else result.get_total_cls
    tt, ee, _, te = get_cls(lmax=2508, CMB_unit='muK').T
    return tt, te, ee


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    like = PrimaryPlanck(archives(args.directory, args.fetch))
    spectra = reference_spectra()
    scores = like.components(*spectra, 1.00044)
    print("Plik_lite, Commander, SimAll:", scores)
    # If both D_ell and gain are rescaled consistently the sky prediction is identical.
    control = like.components(*(1.02**2 * block for block in spectra), 1.02*1.00044)
    np.testing.assert_allclose(control, scores, rtol=0, atol=1e-8)
    targets = json.loads(MANIFEST.read_text())['target_components']
    if not np.all(abs(scores-targets) < .15):
        raise SystemExit("Published reference gate failed")
