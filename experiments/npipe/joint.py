"""Fit the registered PR4 CamSpec, PR3 low multipoles, DESI and supernova comparison."""
import argparse
import json
from hashlib import file_digest
from pathlib import Path
from time import sleep

import numpy as np
from scipy.optimize import lsq_linear, minimize

from experiments.primary_joint import JointLikelihood, OutsideDomain, start

DATA = Path(__file__).resolve().parents[2] / "data"
SPECTRA = "like_NPIPE_12.6_unified_spectra.txt"
INVERSE = "CamSpec_NPIPE_12_6_cl_covinv_7ca1326fc793dc0c41bc8bbcbd8a148a.npy"
# Coordinates and priors in Cobaya v3.6.2 TTTEEE.yaml, with the D40 gain box.
NUISANCE = [10., 20., 10., 1., 1., 1., 1., 1., 1.]
NUISANCE_BOX = [(0., 50.)]*3 + [(0., 5.)]*3 + [(None, None)]*2 + [(.97, 1.03)]
NUISANCE_SCALE = [2., 3., 2., .2, .2, .2, .01, .01, .0025]


def verify(path, digest):
    with path.open("rb") as stream:
        if file_digest(stream, "sha256").hexdigest() != digest:
            raise ValueError(f"Digest mismatch for {path}")


class CamSpec:
    def __init__(self, cache):
        root = cache / "packages/data/planck_NPIPE_CamSpec/CamSpec_NPIPE"
        verify(root/SPECTRA, "640a8f58fadbc730e70cf43e93000f5be21c65138a5bb294ec986b94801a059e")
        ranges = root / "like_NPIPE_12.6_unified_data_ranges.txt"
        verify(ranges, "11e194aa01a9a62d4bf76029e0a15c7785fab3e4f49e96be121e2245bc95b0e9")
        table = np.loadtxt(root/SPECTRA)
        # Row zero is the excluded 100 GHz channel. The remaining five columns
        # are in the order of the covariance prepared by prepare_precision.py.
        self.ell = []
        observed = []
        for column, line in enumerate(ranges.read_text().splitlines()):
            if not column or not line.strip():
                continue
            label, first, last = line.split()
            indices = np.arange(int(first), int(last)+1)
            self.ell.append(indices)
            observed.append(table[indices, column])
        self.data = np.concatenate(observed)
        self.precision = np.load(root/INVERSE, mmap_mode="r")
        if self.precision.shape != (len(self.data), len(self.data)) or len(self.data) != 9915:
            raise ValueError("CamSpec precision and selected data disagree")

    def residual(self, sky, nuisance):
        tt, te, ee = sky[:3]
        amp, tilt = nuisance[:3], nuisance[3:6]
        cal_te, cal_ee, gain = nuisance[-3:]
        bands = [tt[ell] + a*(ell/1500.)**n
                 for ell, a, n in zip(self.ell[:3], amp, tilt)]
        bands.extend([te[self.ell[3]]/cal_te, ee[self.ell[4]]/cal_ee])
        return self.data - np.concatenate(bands)/gain**2

    def profile_amplitudes(self, sky, nuisance):
        """Conditional box-constrained optimum at fixed spectra, slopes and gains."""
        amplitudes = nuisance.copy()
        amplitudes[:3] = 0.
        residual = self.residual(sky, amplitudes)
        columns = [residual]
        for axis in range(3):
            unit = amplitudes.copy()
            unit[axis] = 1.
            columns.append(residual - self.residual(sky, unit))
        gram = self.gram(np.column_stack(columns))
        upper = np.linalg.cholesky(gram[1:, 1:]).T
        target = np.linalg.solve(upper.T, gram[1:, 0])
        result = lsq_linear(upper, target, bounds=(0., 50.), method="bvls", tol=1e-12)
        if not result.success:
            raise RuntimeError(result.message)
        return result.x

    def gram(self, columns):
        # Bound temporary double-precision storage, retaining every TT/TE/EE
        # cross covariance. The native input inverse is rounded to float32.
        result = np.zeros((columns.shape[1], columns.shape[1]))
        for i in range(0, len(columns), 192):
            end = min(i+192, len(columns))
            rows = slice(i, end)
            # Native Cobaya passes the transpose of its C-order cache to DSYMV
            # with UPLO='U'. Mirror precisely that lower triangle. The released
            # matrix is slightly asymmetric after rounding.
            diagonal = np.tril(self.precision[rows, rows].astype(float))
            symmetric = diagonal + np.tril(diagonal, -1).T
            result += columns[rows].T @ (symmetric @ columns[rows])
            if i:
                cross = columns[rows].T @ (self.precision[rows, :i].astype(float) @ columns[:i])
                result += cross + cross.T
        return (result + result.T)*.5


def low(cmb, pair, smooth=False):
    tt, ee = pair.reshape(2, 28)
    index = ee/.0001
    if np.min(index) < 0 or np.max(index) >= len(cmb.low_ee)-int(smooth):
        return np.array([np.inf, np.inf])
    bins = np.floor(index).astype(int)
    col = np.arange(28)
    val = cmb.low_ee[bins, col]
    if smooth:
        val = val + (index-bins)*(cmb.low_ee[bins+1, col]-val)
    return np.array([cmb.commander(tt)-cmb.low_offset, -2*val.sum()])


def vectors(instrument, sky, nuisance):
    gain = nuisance[-1]
    low_pair = np.r_[sky[0][2:30], sky[2][2:30]]/gain**2
    prior = (nuisance[-3:]-1.)/np.array([.01, .01, .0025])
    return instrument.residual(sky, nuisance), np.r_[*sky[3:], prior], low_pair


def score(instrument, cmb, vectors_at_point):
    high, late, pair = vectors_at_point
    return np.r_[instrument.gram(high[:, None])[0, 0], low(cmb, pair),
                 late[:13]@late[:13], late[13:-3]@late[13:-3], late[-3:]@late[-3:]]


def evaluate(joint, model, params):
    """A thread-starved CLASS run gets a fresh scratch directory on retry."""
    for attempt in range(15):
        try:
            return joint.observables(model, params)
        except (BlockingIOError, RuntimeError) as error:
            if "Resource temporarily unavailable" not in str(error) or attempt == 14:
                raise
            sleep(min(4, attempt + 1))


def fit(args):
    verify(args.binary, json.loads((DATA/"primary-fits.json").read_text())["nominal_binary_sha256"])
    instrument = CamSpec(args.npipe)
    joint = JointLikelihood(args.binary, args.planck, args.supernova)
    if args.initial:
        point = np.array(args.initial)
    elif args.seed == "pr3":
        stored = json.loads((DATA/"primary-fits.json").read_text())["sets"]["nominal"]["models"]
        point = np.r_[stored[args.model]["params"][:-1], NUISANCE]
    else:
        point = np.r_[start(args.model), NUISANCE]
    box = joint.parameter_box(args.model) + NUISANCE_BOX
    if len(point) != len(box) or not np.isfinite(point).all():
        raise ValueError("Expected finite physical cosmology and nine nuisance coordinates")
    if any((a is not None and x < a) or (b is not None and x > b)
           for x, (a, b) in zip(point, box)):
        raise ValueError("Initial point is outside the registered parameter box")
    sky, info = evaluate(joint, args.model, point[:-9])
    if args.score_only:
        parts = score(instrument, joint.cmb, vectors(instrument, sky, point[-9:]))
        print(json.dumps(dict(model=args.model, params=point.tolist(),
                              blocks=parts.tolist(), total=parts.sum())), flush=True)
        return
    point[0] = info[-1]
    joint.acoustic = True
    scale = np.array([.00035, .00015, .0013, .014, .005, .008]
                     + {"vacuum": [], "lapse": [.08, .8], "cpl": [.12, .4]}[args.model]
                     + NUISANCE_SCALE)
    box = joint.parameter_box(args.model) + NUISANCE_BOX
    lower = np.array([-np.inf if a is None else a for a, _ in box])
    upper = np.array([np.inf if b is None else b for _, b in box])
    # Shoot the initial acoustic coordinate as well. Report physical h so the
    # saved coordinates can be replayed independently of the search chart.
    sky, info = evaluate(joint, args.model, point[:-9])
    for iteration in range(args.iterations+1):
        point[-9:-6] = instrument.profile_amplitudes(sky, point[-9:])
        v = vectors(instrument, sky, point[-9:])
        parts = score(instrument, joint.cmb, v)
        print(json.dumps(dict(model=args.model, iteration=iteration,
                              params=[info[5], *point[1:]], blocks=parts.tolist(),
                              total=parts.sum(), trust=args.radius)), flush=True)
        if iteration == args.iterations:
            break
        lo, hi = (lower-point)/scale, (upper-point)/scale
        columns = [[base] for base in v]
        for axis in range(len(point)):
            for factor in (.18, -.18, .045, -.045):
                if not lo[axis]-1e-9 <= factor <= hi[axis]+1e-9:
                    continue
                trial = point.copy()
                trial[axis] += scale[axis]*factor
                try:
                    shifted = evaluate(joint, args.model, trial[:-9])[0] if axis < len(point)-9 else sky
                except OutsideDomain:
                    continue
                trial_vectors = vectors(instrument, shifted, trial[-9:])
                for group, shifted_vector in zip(columns, trial_vectors):
                    group.append((shifted_vector-group[0])/factor)
                break
            else:
                raise ValueError(f"No feasible derivative at axis {axis}")
        high, distances, low_pair = map(np.column_stack, columns)
        gram = instrument.gram(high) + distances.T @ distances
        bounds = list(zip(np.maximum(lo, -args.radius), np.minimum(hi, args.radius)))

        def approx(delta, smooth):
            coeff = np.r_[1., delta]
            return coeff@gram@coeff + low(joint.cmb, low_pair@coeff, smooth).sum()

        proposal = minimize(approx, np.zeros(len(point)), args=(True,), method="SLSQP",
                            bounds=bounds, options={"ftol": 1e-8, "eps": 2e-6, "maxiter": 120})
        direct = minimize(approx, proposal.x, args=(False,), method="Powell", bounds=bounds,
                          options={"xtol": .001, "ftol": 1e-6, "maxiter": 4})
        best = parts.sum()
        accepted = None
        for delta in (direct.x, proposal.x, .5*direct.x, .25*proposal.x):
            trial = np.clip(point + delta*scale, lower, upper)
            try:
                shifted, trial_info = evaluate(joint, args.model, trial[:-9])
            except OutsideDomain:
                continue
            actual = score(instrument, joint.cmb, vectors(instrument, shifted, trial[-9:])).sum()
            if actual < best:
                best = actual
                accepted = trial, shifted, trial_info
        if accepted:
            point, sky, info = accepted
        else:
            args.radius *= .45


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("binary", "planck", "supernova", "npipe"):
        parser.add_argument(name, type=Path)
    parser.add_argument("model", choices=("vacuum", "lapse", "cpl"))
    parser.add_argument("--score-only", action="store_true", help="score physical coordinates without refitting")
    parser.add_argument("--seed", choices=("pr3", "distance"), default="pr3")
    parser.add_argument("--iterations", type=int, default=4)
    parser.add_argument("--radius", type=float, default=2.)
    parser.add_argument("--initial", type=float, nargs="+")
    fit(parser.parse_args())
