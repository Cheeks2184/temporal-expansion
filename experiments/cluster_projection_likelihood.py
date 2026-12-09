"""Measure the effect of the registered local NFW series on direct native integrals."""
import argparse
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

from .cluster_native_mass_tables import HOLDOUTS, clipped_rule, native_output
from .cluster_reference_likelihood import release_reader, released_mass_centers, trained_background


def build_pair(release, stage):
    """Compile the same native sources twice; change only the removable-singularity patch."""
    src = release / "src"
    manifest, read = release_reader(release)
    names = ("clusters", "fgas", "lensing", "wrapper", "xray", "ConfigFile")
    sources = [src / (name + ".cpp") for name in names]
    # The native binary opens the catalog and per-lens measurements directly.
    # Verify their bytes along with every other fingerprint before compiling.
    for name in manifest:
        read(name)
    original = sources[0].read_text()
    # The native functions expose different normalizations for local and excess
    # surface density. No mass, redshift, calibration or quadrature code changes.
    helper = """
  static double local_projection_series(double t) {
    double result = 1.0/33.0;
    for (int j=14; j>=0; --j)
      result = 1.0/(2*j+3) - t*result;
    return result;
  }
"""
    altered = original
    for name, expression in (
            ("shear", "4.0*(log(x/2.0) + (1.0-t*local))/(x*x) - 2.0*local"),
            ("kappa", "local")):
        key = f"  double NFWmodel::unn_{name}(const double x) {{"
        if altered.count(key) != 1:
            raise ValueError("Unrecognized projection source")
        branch = """
    const double t=(x-1.0)*(x+1.0);
    if (std::abs(t) <= 1.0/16.0) {
      const double local=local_projection_series(t);
      return """ + expression + ";\n    }"
        altered = altered.replace(key, (helper if name == "shear" else "") + key + branch)
    patched = stage / "regular_projection.cpp"
    patched.write_text(altered)
    driver = Path(__file__).with_name("cluster_native_control.cpp")
    binaries = []
    for tag, first in (("literal", sources[0]), ("regular", patched)):
        binary = stage / tag
        subprocess.run(["g++", "-O2", "-std=gnu++98", "-I" + str(src),
                        driver, first, *sources[1:], "-o", binary], check=True)
        binaries.append(binary)
    return binaries


def evaluate(binary, release, background):
    queries = [released_mass_centers(release)]
    for offset, scatter in HOLDOUTS:
        for order in (16, 32):
            nodes, weights = clipped_rule(order, 8)
            queries.append((offset, scatter, len(nodes), *np.column_stack((nodes, weights)).ravel()))
    lines = native_output(binary, release, background, "--lens-draw-queries", queries)
    names = lines[0].split()
    center_checks = np.loadtxt(lines[1:13])
    logs = np.loadtxt(lines[13:])
    if (len(set(names)) != 12 or center_checks.shape != (12, 2)
            or not np.isfinite(center_checks).all() or np.max(abs(np.diff(center_checks))) >= 1e-6
            or logs.shape != (8, 12) or not np.isfinite(logs).all()):
        raise ArithmeticError("Invalid native controls")
    return names, logs.reshape(4, 2, 12)


def run(release):
    with TemporaryDirectory() as directory:
        literal, regular = build_pair(release.resolve(), Path(directory))
        passed = True
        for endpoint in ("vacuum", "induced"):
            background = trained_background(endpoint)
            names, base = evaluate(literal, release, background)
            alt_names, alt = evaluate(regular, release, background)
            if names != alt_names:
                raise ValueError("Lenses differ between builds")
            for holdout, ref, stable in zip(HOLDOUTS, base, alt, strict=True):
                # Check fixed-node differences at both resolutions as well as
                # each build's separate convergence in every individual lens.
                shifts = np.vstack((stable-ref, ref[1]-ref[0], stable[1]-stable[0]))
                max_lens = np.max(abs(shifts), axis=1)
                joint = shifts.sum(axis=1)
                ok = max(np.max(max_lens), np.max(abs(joint))) < 1e-4
                print(endpoint, holdout, "lens_max", max_lens, "joint", joint,
                      "dominant_fine", names[np.argmax(abs(shifts[1]))], "pass", ok, flush=True)
                passed &= ok
        return passed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release", type=Path)
    args = parser.parse_args()
    raise SystemExit(0 if run(args.release) else 1)
