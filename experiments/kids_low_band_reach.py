"""Noise-normalized low-band response with two high-band uncertainty templates."""

import argparse
from io import BytesIO
from itertools import combinations_with_replacement
from pathlib import Path

import numpy as np

from experiments.kids_response import selected_covariance, verified


VECTOR_SHA = "f1c2ab99f5317d49c610aff6835441f166d0ee27a85234792e1f338da5896287"


def archived_table():
    path = Path(__file__).resolve().parents[1] / "data/kids-finite-band-vectors.txt"
    table = np.loadtxt(BytesIO(verified(path.read_bytes(), VECTOR_SHA)))
    expected = [(i, j, n) for i, j in combinations_with_replacement(range(1, 6), 2)
                for n in range(1, 6)]
    if table.shape != (75, 6) or not np.array_equal(table[:, :3], expected):
        raise ValueError("Theory coordinates differ from the selected covariance")
    return table


def run(archive):
    table = archived_table()
    covariance, _ = selected_covariance(archive)
    covariance = (covariance + covariance.T) / 2
    signal = 0.1 * table[:, 3]
    templates = np.diff(table[:, 3:], axis=1)
    chol = np.linalg.cholesky(covariance)
    s = np.linalg.solve(chol, signal)
    t = np.linalg.solve(chol, templates)
    coefficients, _, rank, _ = np.linalg.lstsq(t, s, rcond=None)
    residual = s - t @ coefficients
    null = np.linalg.norm(residual)
    if rank != 2 or null <= 0:
        raise ValueError("Degenerate template space or zero signal")
    unit = residual / null
    leakage = np.linalg.norm(t.T @ unit, ord=1)
    full = np.linalg.norm(s)
    upper = min(full, null + 0.25 * np.linalg.norm(coefficients, ord=np.inf))

    # Reconstruct the projection in the survey's original coordinates.
    inverse_templates = np.linalg.solve(covariance, templates)
    gram = templates.T @ inverse_templates
    alternate = np.linalg.solve(gram, inverse_templates.T @ signal)
    raw = signal - templates @ alternate
    alternate_null = np.sqrt(raw @ np.linalg.solve(covariance, raw))
    check = max(leakage, abs(alternate_null - null), np.max(abs(alternate - coefficients)))
    if check > 1e-8:
        raise ArithmeticError("The independent projections disagree")
    print(f"unconstrained {full:.10g}; exact null {null:.10g}; "
          f"squared fraction {(null / full)**2:.10g}; budget upper {upper:.10g}")
    print(f"template coefficients {coefficients}; leakage {leakage:.3g}; "
          f"maximum check discrepancy {check:.3g}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    run(parser.parse_args().archive)
