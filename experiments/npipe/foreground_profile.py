"""Reproduce the conditional TT foreground profile for PR4 CamSpec 12.6cl."""

import argparse
import ast
import hashlib
import itertools
import json
from pathlib import Path
import resource
import time

import numpy as np


AMPLITUDES = ("amp_143", "amp_217", "amp_143x217")
SLOPES = ("n_143", "n_217", "n_143x217")
GAINS = ("A_planck", "calTE", "calEE")
GAIN_SIGMA = np.array([0.0025, 0.01, 0.01])
CAMSPEC = "planck_NPIPE_highl_CamSpec.TTTEEE"
SPECTRA = ("143x143", "217x217", "143x217", "TE", "EE")
ARCHIVED_RANGES = (
    ("100x100", 30, 1400), ("143x143", 30, 2000), ("217x217", 500, 2500),
    ("143x217", 500, 2500), ("TE", 30, 2000), ("EE", 30, 2000),
)
CACHE_SUFFIX = "7ca1326fc793dc0c41bc8bbcbd8a148a"
TILE = 96
LOW = 0.0
HIGH = 50.0


def memory_guard(phase):
    status = Path("/proc/self/status").read_text().splitlines()
    threads = int(next(line.split()[1] for line in status if line.startswith("Threads:")))
    available = int(next(
        line.split()[1] for line in Path("/proc/meminfo").read_text().splitlines()
        if line.startswith("MemAvailable:")
    )) * 1024
    limits = {
        "reduced": (1.15, 0.65), "native": (2.9, 2.2), "direct": (2.0, 1.6),
    }
    requested, minimum = limits[phase]
    cap = min(int(requested * 2**30), available - int(1.75 * 2**30))
    if threads != 1 or cap < minimum * 2**30:
        raise RuntimeError(f"Cannot launch with {threads} threads and cap {cap}")
    resource.setrlimit(resource.RLIMIT_AS, (cap, cap))
    print(f"phase={phase} MemAvailable={available} address_cap={cap} threads={threads}")


def content_hash(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def read_inputs(root):
    from getdist import IniFile

    fixture_file = root / "test_cosmo_planck_NPIPE.py"
    tree = ast.parse(fixture_file.read_text())
    fields = {"cosmo_params", "nuisance_params", "chi2_planck_NPIPE"}
    fixture = {
        node.targets[0].id: ast.literal_eval(node.value)
        for node in tree.body
        if isinstance(node, ast.Assign)
        and isinstance(node.targets[0], ast.Name)
        and node.targets[0].id in fields
    }
    spectrum_file = root / "reference_cls.npz"
    with np.load(spectrum_file) as spectra:
        assert np.array_equal(spectra["ell"][:2501], np.arange(2501))
        theory = {key: spectra[key] for key in ("tt", "te", "ee")}
    for path in (fixture_file, spectrum_file):
        print(path.name, content_hash(path))
    nominal = fixture["nuisance_params"]
    # Fixed stress test, chosen before scoring to displace every nuisance group.
    displaced = dict(zip(
        AMPLITUDES + SLOPES + GAINS,
        (5.0, 26.0, 12.0, 0.30, 1.65, 2.40, 0.965, 1.024, 0.982),
        strict=True,
    ))

    folder = root / "packages/data/planck_NPIPE_CamSpec/CamSpec_NPIPE"
    dataset = folder / "CamSpec_NPIPE_12_6_cl.dataset"
    ini = IniFile(str(dataset))
    ini.params["use_cl"] = " ".join(SPECTRA)
    assert "use_range" not in ini.params
    key = hashlib.md5(str(ini.params).encode("utf8")).hexdigest()
    assert key == CACHE_SUFFIX
    cache = folder / f"{dataset.stem}_covinv_{key}.npy"
    rows = []
    for line in (folder / ini.params["data_ranges"]).read_text().splitlines():
        if line.strip():
            name, lo, hi = line.split()
            rows.append((name, int(lo), int(hi)))
    assert tuple(rows) == ARCHIVED_RANGES
    observations = np.loadtxt(folder / ini.params["cl_hat_file"])
    selected = [
        (name, np.arange(lo, hi + 1), observations[lo:hi + 1, index])
        for index, (name, lo, hi) in enumerate(rows)
        if name in SPECTRA
    ]
    assert tuple(name for name, _, _ in selected) == SPECTRA
    return (fixture, theory, {"fixture": nominal, "displaced": displaced}, selected,
            cache, folder / ini.params["covmat_fiducial"])


def basis_for(theory, selected, slopes):
    """Stack [unit-gain residual, TT, TE, EE, three foreground power laws]."""
    slopes = np.asarray(slopes)
    if slopes.shape != (3,) or not np.all((0 <= slopes) & (slopes <= 5)):
        raise ValueError("Expected three slopes in [0, 5]")
    parts = []
    for i, (_, ell, observed) in enumerate(selected):
        block = np.zeros((ell.size, 7))
        block[:, 0] = observed
        if i < 3:
            block[:, 1] = theory["tt"][ell]
            block[:, i + 4] = (ell / 1500.0) ** slopes[i]
        else:
            key = ("te", "ee")[i - 3]
            block[:, i - 1] = theory[key][ell]
        # Center the fixed sky term to avoid cancellation of large Gram entries.
        block[:, 0] -= block[:, 1:4].sum(axis=1)
        parts.append(block)
    return np.concatenate(parts)


def symmetric_gram(vectors, apply_precision):
    raw = vectors.T @ apply_precision(vectors)
    return (raw + raw.T) * 0.5


def memory_mapped_precision(cache, n, *, use_native_triangle=True):
    precision = np.load(cache, mmap_mode="r")
    assert precision.dtype == np.float32 and precision.shape == (n, n)

    if not use_native_triangle:
        def apply_full(vectors):
            result = np.empty_like(vectors)
            for start in range(0, n, TILE):
                stop = min(n, start + TILE)
                result[start:stop] = precision[start:stop].astype(np.float64) @ vectors
            return result

        return apply_full

    # Cobaya 3.6.2 dsymv uses the upper triangle of its Fortran-order argument.
    # For this C-order cache it passes a transpose, so mirror the stored lower triangle.
    use_upper = np.isfortran(precision)
    print("Native cached precision triangle", "upper" if use_upper else "lower")

    def apply(vectors):
        result = np.zeros_like(vectors)
        for start in range(0, n, TILE):
            stop = min(n, start + TILE)
            diagonal = precision[start:stop, start:stop].astype(np.float64)
            if use_upper:
                earlier = precision[:start, start:stop].T.astype(np.float64)
                diagonal = np.triu(diagonal)
            else:
                earlier = precision[start:stop, :start].astype(np.float64)
                diagonal = np.tril(diagonal)
            diagonal = diagonal + diagonal.T - np.diag(np.diag(diagonal))
            result[start:stop] = earlier @ vectors[:start] + diagonal @ vectors[start:stop]
            result[:start] += earlier.T @ vectors[start:stop]
        return result

    return apply


def split_gram(gram, gains):
    absolute, te, ee = gains
    g = absolute**2
    coeff = np.array([1.0, 1.0 - 1.0 / g, 1.0 - 1.0 / (g * te), 1.0 - 1.0 / (g * ee)])
    constant = coeff @ gram[:4, :4] @ coeff
    rhs = (gram[4:, :4] @ coeff) / g
    curvature = gram[4:, 4:] / g**2
    return constant, rhs, curvature


def objective(constant, rhs, curvature, amplitudes):
    return float(constant - 2.0 * rhs @ amplitudes + amplitudes @ curvature @ amplitudes)


def solve_box(rhs, curvature):
    """Test the stationary point on each interior, face, edge and corner."""
    best_score = np.inf
    best = None
    for state in itertools.product((-1, 0, 1), repeat=3):
        state = np.array(state)
        free = state == 0
        fixed = ~free
        current = np.where(state == 1, HIGH, LOW)
        if free.any():
            current[free] = np.linalg.solve(
                curvature[np.ix_(free, free)],
                rhs[free] - curvature[np.ix_(free, fixed)] @ current[fixed],
            )
        if ((current < LOW) | (current > HIGH)).any():
            continue
        score = objective(0.0, rhs, curvature, current)
        if score < best_score:
            best_score = score
            best = current
    return best


def check_solution(rhs, curvature, best):
    from scipy.optimize import lsq_linear

    chol = np.linalg.cholesky(curvature)
    bvls = lsq_linear(chol.T, np.linalg.solve(chol, rhs), bounds=(LOW, HIGH),
                      method="bvls", tol=1e-13)
    assert bvls.success, bvls.message
    np.testing.assert_allclose(best, bvls.x, atol=1e-9, rtol=0)
    half_gradient = curvature @ best - rhs
    free = (best > LOW) & (best < HIGH)
    assert np.all(half_gradient[best == LOW] >= -1e-10)
    assert np.all(half_gradient[best == HIGH] <= 1e-10)
    assert np.all(np.abs(half_gradient[free]) <= 1e-10)
    return half_gradient


def get_values(point, names):
    return np.array([point[name] for name in names])


def profile_points(theory, points, selected, apply_precision):
    output = {}
    for name, point in points.items():
        basis = basis_for(theory, selected, get_values(point, SLOPES))
        gram = symmetric_gram(basis, apply_precision)
        gains = get_values(point, GAINS)
        constant, rhs, curvature = split_gram(gram, gains)
        best = solve_box(rhs, curvature)
        half_gradient = check_solution(rhs, curvature, best)
        score_at_point = objective(constant, rhs, curvature, get_values(point, AMPLITUDES))
        score_at_profile = objective(constant, rhs, curvature, best)
        output[name] = {
            "raw_at_point": score_at_point,
            "raw_at_profile": score_at_profile,
            "profile_amplitudes": best.tolist(),
            "unbounded_amplitudes": np.linalg.solve(curvature, rhs).tolist(),
            "curvature_eigenvalues": np.linalg.eigvalsh(curvature).tolist(),
            "kkt_half_gradient": half_gradient.tolist(),
            "gain_penalties": (((gains - 1.0) / GAIN_SIGMA)**2).tolist(),
        }
        print(name, json.dumps(output[name], sort_keys=True))
    return output


def native_points(root, theory, points, selected, results, fixture):
    from cobaya.likelihoods.planck_NPIPE_highl_CamSpec.TTTEEE import TTTEEE

    params = TTTEEE.get_defaults()["params"]
    for name in AMPLITUDES:
        assert params[name]["prior"] == {"dist": "uniform", "min": 0, "max": 50}
    for name in SLOPES:
        assert params[name]["prior"] == {"dist": "uniform", "min": 0, "max": 5}
    for name, sigma in zip(GAINS, GAIN_SIGMA, strict=True):
        assert params[name]["prior"] == {"dist": "norm", "loc": 1, "scale": sigma}
    fixed = {name: params[name] for name in (
        "amp_100", "n_100", "cal0", "cal2", "use_fg_residual_model",
    )}
    assert fixed == {"amp_100": 0, "n_100": 1, "cal0": 1, "cal2": 1,
                     "use_fg_residual_model": 0}
    native = TTTEEE(packages_path=str(root / "packages"))
    assert native.cov.shape == (9915, 9915)
    assert tuple(np.asarray(native.cl_names)[native.cl_used]) == SPECTRA
    np.testing.assert_array_equal(native.data_vector,
                                  np.concatenate([row[2] for row in selected]))
    for name, point in points.items():
        inputs = fixed | point
        profiled = inputs | dict(zip(AMPLITUDES, results[name]["profile_amplitudes"],
                                     strict=True))
        cl = [theory[x] for x in ("tt", "te", "ee")]
        for label, nuisance in (("point", inputs), ("profile", profiled)):
            raw = native.chi_squared(*cl, nuisance)
            delta = raw - results[name][f"raw_at_{label}"]
            print(f"{name} {label} native={raw:.14f} native-reduced={delta:+.14g}")
            assert abs(delta) < 1e-8
            if name == "fixture" and label == "point":
                assert abs(raw - fixture["chi2_planck_NPIPE"][CAMSPEC]) < 0.10


def raw_covariance(covfile):
    from scipy.linalg.lapack import dgetrf, dgetrs

    raw = np.memmap(covfile, dtype=np.float32, mode="r", shape=(11286, 11286))
    selected_cov = raw[1371:, 1371:]
    factor = np.empty(selected_cov.shape, dtype=np.float64, order="F")
    for start in range(0, factor.shape[0], TILE):
        factor[start:start + TILE] = selected_cov[start:start + TILE]
    del raw, selected_cov
    started = time.perf_counter()
    factor, pivots, info = dgetrf(factor, overwrite_a=True)
    assert info == 0
    print(f"Double selected covariance LU seconds={time.perf_counter() - started:.3f}")

    def apply(vectors):
        solved, info = dgetrs(factor, pivots, vectors)
        assert info == 0
        return solved

    return apply


def independent_residual(theory, selected, point):
    # Independent direct prediction, without using a basis, a Gram or a profile.
    tt1, tt2, tt3, te, ee = [row[1] for row in selected]
    a = point["A_planck"] ** 2
    values = (
        (theory["tt"][tt1] + point["amp_143"] * (tt1 / 1500)**point["n_143"]) / a,
        (theory["tt"][tt2] + point["amp_217"] * (tt2 / 1500)**point["n_217"]) / a,
        (theory["tt"][tt3] + point["amp_143x217"] * (tt3 / 1500)**point["n_143x217"]) / a,
        theory["te"][te] / (a * point["calTE"]),
        theory["ee"][ee] / (a * point["calEE"]),
    )
    return np.concatenate([row[2] - prediction
                           for row, prediction in zip(selected, values, strict=True)])


def direct_points(theory, points, selected, results, covfile, cache):
    apply = raw_covariance(covfile)
    apply_full_cache = memory_mapped_precision(cache, 9915, use_native_triangle=False)
    full_results = profile_points(theory, points, selected, apply)
    max_native_difference = 0.0
    for name, point in points.items():
        cache_result = results[name]
        best = cache_result["profile_amplitudes"]
        np.testing.assert_allclose(best, full_results[name]["profile_amplitudes"],
                                   atol=1e-4, rtol=0)
        at_cached_profile = point | dict(zip(AMPLITUDES, best, strict=True))
        raw_best = full_results[name]["profile_amplitudes"]
        at_raw_profile = point | dict(zip(AMPLITUDES, raw_best, strict=True))
        for label, nuisance in (("point", point), ("profile", at_cached_profile)):
            residual = independent_residual(theory, selected, nuisance)
            # dgetrs expects a two-dimensional right-hand side here.
            raw = residual @ apply(residual[:, None])[:, 0]
            full_cache = residual @ apply_full_cache(residual[:, None])[:, 0]
            native = cache_result[f"raw_at_{label}"]
            delta = raw - native
            max_native_difference = max(max_native_difference, abs(delta))
            print(f"{name} {label} direct_LU={raw:.14f} direct-reduced={delta:+.14g} "
                  f"full_cache-direct={full_cache-raw:+.14g} "
                  f"native-full_cache={native-full_cache:+.14g}")
            if label == "profile":
                residual_best = independent_residual(theory, selected, at_raw_profile)
                raw = residual_best @ apply(residual_best[:, None])[:, 0]
            assert abs(raw - full_results[name][f"raw_at_{label}"]) < 1e-8
    print(f"max native-vs-archive difference={max_native_difference:.14g} "
          f"below initial 0.001 diagnostic={max_native_difference < 0.001}")


def main():
    import importlib.metadata

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("reduced", "native", "direct"))
    parser.add_argument("root", type=Path)
    parser.add_argument("result_file", type=Path)
    args = parser.parse_args()
    started = time.perf_counter()
    memory_guard(args.phase)
    print("versions", {name: importlib.metadata.version(name)
                       for name in ("numpy", "scipy", "cobaya", "camb", "getdist")})
    fixture, theory, points, selected, cache, covfile = read_inputs(args.root)
    if args.phase == "reduced":
        assert cache.stat().st_size == 393_229_028
        print("archive_sha256", content_hash(args.root / "CamSpec_NPIPE.zip"))
        print("cache_sha256", content_hash(cache))
        g = np.array([[2.0, 0.2, 0.1], [0.2, 3.0, 0.1], [0.1, 0.1, 1.0]])
        h = g @ [-8.0, 56.0, 14.0]
        test = solve_box(h, g)
        check_solution(h, g, test)
        np.testing.assert_allclose(test, [0.0, 50.0, 13.8], atol=1e-12, rtol=0)
        print("synthetic two-bound regression", test.tolist())
        apply = memory_mapped_precision(cache, 9915)
        results = profile_points(theory, points, selected, apply)
        args.result_file.write_text(json.dumps(results, indent=2) + "\n")
    else:
        results = json.loads(args.result_file.read_text())
        if args.phase == "native":
            native_points(args.root, theory, points, selected, results, fixture)
        else:
            direct_points(theory, points, selected, results, covfile, cache)
    status = Path("/proc/self/status").read_text().splitlines()
    threads = next(line for line in status if line.startswith("Threads:")).split()[1]
    vm_hwm = next(line for line in status if line.startswith("VmHWM:")).split()[1]
    assert threads == "1"
    print(f"seconds={time.perf_counter() - started:.3f} "
          f"VmHWM_KiB={vm_hwm} final_threads={threads}")


if __name__ == "__main__":
    main()
