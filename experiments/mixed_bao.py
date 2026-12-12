"""Fit the registered three expansion histories to DESI DR2's full covariance."""
import json
from hashlib import sha256
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import differential_evolution, minimize, minimize_scalar

DATA = Path(__file__).resolve().parents[1] / "data"
MODELS = {
    "vacuum": [(0.05, 0.6)],
    "lapse": [(0.05, 0.6), (0.35, 1.0), (2.0, 6.0)],
    "cpl": [(0.05, 0.6), (-2.0, 0.0), (-3.0, 3.0)],
}


def hubble_distance(z, model, params):
    matter = params[0]
    scale = 1 + z
    dark = 1.0
    if model == "lapse":
        y0, power = params[1:]
        dark = (y0 + (1 - y0) * scale**(-3 * power))**(-1 / power)
    elif model == "cpl":
        w0, wa = params[1:]
        dark = scale**(3 * (1 + w0 + wa)) * np.exp(-3 * wa * z / scale)
    elif model != "vacuum":
        raise ValueError(model)
    return 1 / np.sqrt(matter * scale**3 + (1 - matter) * dark)


class DistanceFit:
    def __init__(self, order=48):
        manifest = json.loads((DATA / "desi-dr2-radial.json").read_text())
        for name, (digest, length) in manifest["inputs"].items():
            raw = (DATA / "desi-dr2" / name).read_bytes()
            if len(raw) != length or sha256(raw).hexdigest() != digest:
                raise ValueError(f"DESI release mismatch in {name}")
        prefix = DATA / "desi-dr2" / "desi_gaussian_bao_ALL_GCcomb"
        table = np.loadtxt(str(prefix) + "_mean.txt", dtype=str)
        self.z = table[:, 0].astype(float)
        self.kind = table[:, 2]
        self.chol = cholesky(np.loadtxt(str(prefix) + "_cov.txt"), lower=True)
        self.measured = solve_triangular(self.chol, table[:, 1].astype(float), lower=True)
        nodes, weights = np.polynomial.legendre.leggauss(order)
        self.nodes = self.z[:, None] * (1 + nodes) / 2
        self.weights = weights / 2

    def evaluate(self, model, params):
        radial = hubble_distance(self.z, model, params)
        transverse = self.z * (hubble_distance(self.nodes, model, params) @ self.weights)
        return self.score_distances(radial, transverse)

    def whiten_distances(self, radial, transverse):
        """Map flat-FLRW distances in Hubble units into the release basis."""
        volume = np.cbrt(self.z * radial * transverse**2)
        predictions = np.select(
            [self.kind == "DH_over_rs", self.kind == "DM_over_rs", self.kind == "DV_over_rs"],
            [radial, transverse, volume], default=np.nan,
        )
        return solve_triangular(self.chol, predictions, lower=True)

    def score_distances(self, radial, transverse):
        """Profile one common ruler for flat-FLRW distances in Hubble units."""
        shape = self.whiten_distances(radial, transverse)
        scale = np.dot(shape, self.measured) / np.dot(shape, shape)
        if scale <= 0:
            raise ValueError("unphysical acoustic scale")
        residual = self.measured - scale * shape
        return np.dot(residual, residual), scale

    def fit(self, model):
        bounds = MODELS[model]
        objective = lambda params: self.evaluate(model, params)[0]
        if len(bounds) == 1:
            result = minimize_scalar(lambda x: objective([x]), bounds=bounds[0], method="bounded",
                                     options={"xatol": 1e-12})
            candidates = [[bounds[0][0]], [result.x], [bounds[0][1]]]
        else:
            candidates = []
            for seed in (17, 83):
                result = differential_evolution(objective, bounds, seed=seed, tol=1e-9)
                candidates.append(result.x)
            # Check every face explicitly, including Lambda and both kappa boundaries.
            for axis, interval in enumerate(bounds):
                for edge in interval:
                    face = list(bounds)
                    face[axis] = (edge, edge)
                    start = np.clip(candidates[0], *np.asarray(face).T)
                    result = minimize(objective, start, bounds=face, method="L-BFGS-B",
                                      options={"ftol": 1e-14, "gtol": 1e-8})
                    candidates.append(result.x)
        best = min(candidates, key=objective)
        chi2, scale = self.evaluate(model, best)
        return best, chi2, scale


if __name__ == "__main__":
    fit = DistanceFit()
    refined = DistanceFit(order=80)
    for model in MODELS:
        best, chi2, scale = fit.fit(model)
        assert abs(refined.evaluate(model, best)[0] - chi2) < 1e-8
        print(f"{model}: params={np.asarray(best)}, scale={scale:.7f}, "
              f"chi2={chi2:.8f}, AIC={chi2 + 2 * (1 + len(best)):.6f}")
