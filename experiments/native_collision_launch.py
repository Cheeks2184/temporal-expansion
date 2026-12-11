"""Run the registered homogeneous weak-collision launch with FortEPiaNO v1.4.0.

Pass a local checkout containing the pinned upstream commit. Build and run in a
temporary archive. Only the Python standard library and GNU Fortran are needed.
"""
import argparse
import csv
import math
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile


REVISION = "6cac851dcc8224693937dbf8d1cbd3367c26af53"
DRIVER = Path(__file__).with_suffix(".f90").resolve()
THREADS = {key: "1" for key in (
    "OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMEXPR_NUM_THREADS"
)}
CONTINUUM = (1 - 0.0224) * (1 - 2 * 0.310) * 0.0010581164


def build(checkout, work, *, exact_launch=False):
    """Build clean upstream objects so incompatible cached flags cannot enter."""
    with tempfile.TemporaryFile() as archive:
        subprocess.run(["git", "-C", checkout, "archive", REVISION], stdout=archive, check=True)
        archive.seek(0)
        with tarfile.open(fileobj=archive) as files:
            files.extractall(work, filter="data")
    if exact_launch:
        subprocess.run(["git", "apply", DRIVER.with_name("exact_collision_launch.patch")],
                       cwd=work, check=True)
    env = os.environ | THREADS
    subprocess.run(["make", "-j1", "FULL_F_NU=1", "FULL_F_AB=1", "NO_INTERPOLATION=1"],
                   cwd=work, env=env, stdout=sys.stderr, check=True)
    objects = sorted(p for p in (work / "build").glob("*.o") if p.name != "fortepiano.o")
    binary = work / "bin" / "launch"
    subprocess.run(["gfortran", "-O2", "-ffree-line-length-none", "-fopenmp",
                    "-cpp", *(["-DEXACT_LAUNCH"] if exact_launch else []),
                    "-I", work / "build", DRIVER, *objects, "-o", binary], check=True, env=env)
    return binary


def readouts(work, binary, n, collisions, *, cutoff=25, spectrum=None, omit=None, diagnostics=None):
    settings = {}
    for line in (work / "ini/explanatory.ini").read_text().splitlines():
        if line.strip() and not line.lstrip().startswith("#"):
            key, value = line.split("=", 1)
            settings[key.strip()] = value.strip()
    settings.update({k: "F" for k in settings if k.startswith("save_")})
    disabled = "F" if collisions else "T"
    settings.update(dict(theta12="0.310", theta13="0.0224", theta23="0.545",
                         dm21="7.39e-5", dm31="2.525e-3", Ny=str(n), y_max=str(cutoff),
                         x_in=str(0.51099895 / 3), x_fin="0.171", Nx="3",
                         num_threads="1", overwrite_z_in="T", force_z_in="1",
                         outputFolder="launch_output", checkpoint="F", verbose="0",
                         collint_diagonal_zero=disabled, collint_offdiag_damping=disabled,
                         collint_damping_type="0", force_offdiagonal="T"))
    for key in ("collint_d_no_nue", "collint_d_no_nunu", "collint_od_no_nue", "collint_od_no_nunu"):
        settings[key] = "T" if omit and key.endswith("_" + omit) else disabled
    (work / "launch.ini").write_text("".join(f"{k} = {v}\n" for k, v in settings.items()))
    run = subprocess.run([binary, "launch.ini", *([] if spectrum is None else [str(spectrum)])], cwd=work, env=os.environ | THREADS,
                         capture_output=True, text=True)
    groups = {}
    for line in run.stdout.splitlines():
        if diagnostics is not None and line.startswith("NEUTRAL_FACTOR "):
            diagnostics["factor"] = float(line.split()[1])
        if diagnostics is not None and line.startswith("ELECTRON_INPUTS "):
            diagnostics["electron"] = list(map(float,line.split()[1:]))
        if line.startswith("READOUT "):
            amp, *row = map(float, line.split()[1:])
            groups.setdefault(amp, []).append(row)
    if run.returncode or set(groups) != {0., -.1, -.05, .05, .1} or any(len(rows) != n for rows in groups.values()):
        raise RuntimeError(run.stdout[-3000:] + run.stderr[-3000:])
    return groups


def evaluate(n, collisions, groups, step):
    plus, minus = groups[step], groups[-step]
    mass = []
    rates = []
    electrons = []
    trace = []
    for hi, lo in zip(plus, minus):
        y, weight, *_ = hi
        if lo[:2] != [y, weight] or not all(map(math.isfinite, hi + lo)):
            raise ValueError("Mismatched grid or nonfinite result")
        initial, trace_delta, electron, mass_rate = [
            (a-b)/(2*step) for a,b in zip(hi[2:], lo[2:])]
        mass.append(weight * initial)
        rates.append(weight * mass_rate)
        electrons.append(abs(electron))
        trace.append(abs(trace_delta))
    initial_number = math.fsum(mass)
    return dict(Ny=n, collisions=int(collisions), step=step,
                initial_number=initial_number, continuum_relative=initial_number/CONTINUUM-1,
                max_initial_trace=max(trace), max_electron_rate=max(electrons),
                mass_log_rate=math.fsum(rates)/initial_number,
                max_equilibrium_real_rate=max(max(abs(r[-1]),abs(r[-2])) for r in groups[0.]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="fortepiano-launch-") as scratch:
        work = Path(scratch)
        binary = build(args.checkout.resolve(), work)
        writer = None
        for n in (12, 20, 30):
            for collisions in (False, True):
                groups = readouts(work, binary, n, collisions)
                for step in (.1, .05):
                    row = evaluate(n, collisions, groups, step)
                    if writer is None:
                        writer = csv.DictWriter(sys.stdout, fieldnames=row, lineterminator="\n")
                        writer.writeheader()
                    writer.writerow(row)


if __name__ == "__main__":
    main()
