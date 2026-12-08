"""Fit the registered PR4 CamSpec, PR3 low multipoles, DESI and supernova comparison."""
import argparse
import json
from hashlib import file_digest
from pathlib import Path
from time import sleep

import numpy as np
from scipy.optimize import lsq_linear, minimize

from experiments.primary_joint import JointLikelihood, OutsideDomain, start
from experiments.primary_search import profile_stepped_gain
from experiments.primary_transfer import REFINED

DATA = Path(__file__).resolve().parents[2] / "data"
SPECTRA = "like_NPIPE_12.6_unified_spectra.txt"
INVERSE = "CamSpec_NPIPE_12_6_cl_covinv_7ca1326fc793dc0c41bc8bbcbd8a148a.npy"
# Coordinates and priors in Cobaya v3.6.2 TTTEEE.yaml, with the D40 gain box.
NUISANCE = [10., 20., 10., 1., 1., 1., 1., 1., 1.]
NUISANCE_BOX = [(0., 50.)]*3 + [(0., 5.)]*3 + [(None, None)]*2 + [(.97, 1.03)]
NUISANCE_SCALE = [2., 3., 2., .2, .2, .2, .01, .01, .0025]

# Isolate the three changes that enter the project's full refined CLASS run.
# Each one-group control holds the remaining settings at their nominal values.
GROUPS = {"remapping": ("accurate_lensing", "delta_l_max"),
          "ell": ("l_linstep", "l_logstep"),
          "integration": ("k_max_tau0_over_l_max", "k_step_sub", "q_linstep",
                          "tol_perturbations_integration")}


def precision_group(name):
    return {key: REFINED[key] for key in GROUPS.get(name, ())}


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


def polish_gain(instrument, cmb, sky, nuisance):
    """At fixed sky and foregrounds compress the exact high-ell gain dependence."""
    seed = nuisance[-1]
    residual = instrument.residual(sky, nuisance)
    theory = instrument.data - residual
    gram = instrument.gram(np.column_stack((residual, theory)))
    pair = np.r_[sky[0][2:30], sky[2][2:30]]

    def objective(gain):
        coeff = np.array([1., 1.-(seed/gain)**2])
        return coeff@gram@coeff + low(cmb, pair/gain**2).sum() + ((gain-1.)/.0025)**2

    return profile_stepped_gain(sky[2][2:30], len(cmb.low_ee), objective, seed)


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
    joint = JointLikelihood(args.binary, args.planck, args.supernova, refined=args.refined, linear=args.linear,
                            precision=precision_group(args.precision_group))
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
    if args.initial_theta is not None:
        point[0] = args.initial_theta
        joint.acoustic = True
    sky, info = evaluate(joint, args.model, point[:-9])
    if args.score_only:
        parts = score(instrument, joint.cmb, vectors(instrument, sky, point[-9:]))
        print(json.dumps(dict(model=args.model, params=[info[5], *point[1:]],
                              blocks=parts.tolist(), total=parts.sum())), flush=True)
        return
    if args.initial_theta is None and not args.physical:
        point[0] = info[-1]
        joint.acoustic = True
        sky, info = evaluate(joint, args.model, point[:-9])
    scale = np.array([.00035 if joint.acoustic else .006, .00015, .0013, .014, .005, .008]
                     + {"vacuum": [], "lapse": [.08, .8], "cpl": [.12, .4]}[args.model]
                     + NUISANCE_SCALE)
    box = joint.parameter_box(args.model) + NUISANCE_BOX
    lower = np.array([-np.inf if a is None else a for a, _ in box])
    upper = np.array([np.inf if b is None else b for _, b in box])
    for iteration in range(args.iterations+1):
        point[-9:-6] = instrument.profile_amplitudes(sky, point[-9:])
        if args.polish_gain:
            point[-1] = polish_gain(instrument, joint.cmb, sky, point[-9:])
            point[-9:-6] = instrument.profile_amplitudes(sky, point[-9:])
        v = vectors(instrument, sky, point[-9:])
        parts = score(instrument, joint.cmb, v)
        print(json.dumps(dict(model=args.model, iteration=iteration,
                              params=[info[5], *point[1:]], blocks=parts.tolist(),
                              acoustic_input=point[0] if joint.acoustic else None,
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
    parser.add_argument("--linear", action="store_true", help="omit nonlinear matter corrections for a sensitivity check")
    accuracy = parser.add_mutually_exclusive_group()
    accuracy.add_argument("--precision-group", choices=GROUPS, help="isolate part of the refined CLASS settings")
    accuracy.add_argument("--refined", action="store_true", help="use the note 122 refined precision settings")
    parser.add_argument("--polish-gain", action="store_true", help="scan the native low-EE calibration steps")
    chart = parser.add_mutually_exclusive_group()
    chart.add_argument("--initial-theta", type=float, help="replay the exact saved acoustic shooting input")
    chart.add_argument("--physical", action="store_true", help="search directly in physical h")
    parser.add_argument("--score-only", action="store_true", help="score physical coordinates without refitting")
    parser.add_argument("--seed", choices=("pr3", "distance"), default="pr3")
    parser.add_argument("--iterations", type=int, default=4)
    parser.add_argument("--radius", type=float, default=2.)
    parser.add_argument("--initial", type=float, nargs="+")
    fit(parser.parse_args())
