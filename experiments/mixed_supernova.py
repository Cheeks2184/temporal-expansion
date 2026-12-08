"""Registered DES-Dovekie and DESI DR2 comparison, including q0 <= 0."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.linalg import cholesky

from experiments.mixed_bao import DATA, MODELS, DistanceFit, hubble_distance


def verify_inputs(directory, fetch, group="inputs"):
    manifest = json.loads((DATA / "des-dovekie.json").read_text())
    for name, (digest, size) in manifest[group].items():
        path = directory / name
        if fetch and not path.exists():
            with urlopen(manifest["raw_base"] + name, timeout=30) as response:
                raw = response.read(size + 1)
        else:
            raw = path.read_bytes()
        if len(raw) != size or sha256(raw).hexdigest() != digest:
            raise ValueError(f"release mismatch for {name}")
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)


def read_precision(path, count):
    with np.load(path) as packed:
        n = packed["nsn"].item()
        if n != count or n != 1820:
            raise ValueError("Unexpected DES-Dovekie row count")
        precision = np.zeros((n, n))
        precision[np.triu_indices(n)] = packed["cov"]
    return precision + np.triu(precision, 1).T


class SupernovaFit:
    def __init__(self, directory, order=24):
        rows = [line.split() for line in (directory / "DES-Dovekie_HD.csv").read_text().splitlines()
                if line.startswith(("VARNAMES:", "SN:"))]
        table = np.array(rows[1:])
        z, helio, mu = [table[:, rows[0].index(name)].astype(float) for name in ("zHD", "zHEL", "MU")]
        if not np.all(z > 0):
            raise ValueError("redshift cut requires covariance marginalization")
        precision = read_precision(directory / "STAT+SYS.npz", len(z))
        cholesky(precision)  # Check positivity once while retaining the precision for evaluation.
        self.z = z
        self.precision = precision
        self.precision_sum = precision.sum(axis=0)
        self.constant = 5 * np.log10((1 + helio) * z) - mu
        nodes, weights = np.polynomial.legendre.leggauss(order)
        self.nodes = z[:, None] * (1 + nodes) / 2
        self.weights = weights / 2

    def evaluate(self, model, params):
        distance_over_z = hubble_distance(self.nodes, model, params) @ self.weights
        return self.distance_chi2(distance_over_z)

    def distance_chi2(self, distance_over_z):
        residual = self.constant + 5 * np.log10(distance_over_z)
        # Center first so the large arbitrary zero point never enters the quadratic form.
        residual -= np.dot(self.precision_sum, residual) / self.precision_sum.sum()
        return residual @ (self.precision @ residual)


def nondeceleration(params, model):
    w0 = -1 if model == "vacuum" else (-params[1] if model == "lapse" else params[1])
    return -(1 + 3 * (1 - params[0]) * w0) / 2


def fit_joint(sn, bao, model, accelerating):
    bounds = MODELS[model]
    def objective(params):
        return sn.evaluate(model, params) + bao.evaluate(model, params)[0]
    if model == "vacuum":
        res = minimize_scalar(lambda x: objective([x]), bounds=bounds[0], method="bounded",
                              options={"xatol": 1e-11})
        return [res.x]
    seeds = {"lapse": [(0.3, 0.6, 2), (0.34, 0.35, 4), (0.3, 0.9, 6), (0.32, 0.7, 4)],
             "cpl": [(0.3, -1, 0), (0.36, -0.4, -2), (0.2, -1.5, 2), (0.4, -0.9, -3)]}
    constraints = [{"type": "ineq", "fun": lambda p: nondeceleration(p, model)}] if accelerating else []
    candidates = []
    for seed in seeds[model]:
        res = minimize(objective, seed, bounds=bounds, constraints=constraints,
                       method="SLSQP", options={"ftol": 1e-10, "maxiter": 200, "eps": 2e-7})
        if res.success and (not accelerating or nondeceleration(res.x, model) >= -1e-7):
            candidates.append(res)
    if not candidates:
        raise ValueError("no converged feasible minimum")
    return min(candidates, key=lambda res: res.fun).x


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--fetch", action="store_true", help="retrieve the pinned inputs when absent")
    args = parser.parse_args()
    verify_inputs(args.directory, args.fetch)
    sn = SupernovaFit(args.directory)
    refined = SupernovaFit(args.directory, order=48)
    bao = DistanceFit()
    vacuum = minimize_scalar(lambda om: sn.evaluate("vacuum", [om]), bounds=MODELS["vacuum"][0],
                             method="bounded", options={"xatol": 1e-10})
    print(f"SN only: matter={vacuum.x:.8f}, chi2={vacuum.fun:.7f}")
    assert abs(vacuum.x - .330) < .01
    for model in MODELS:
        for accelerating in ([True] if model == "vacuum" else [True, False]):
            params = fit_joint(sn, bao, model, accelerating)
            chi2_sn = sn.evaluate(model, params)
            chi2_bao, scale = bao.evaluate(model, params)
            total = chi2_sn + chi2_bao
            assert abs(chi2_sn - refined.evaluate(model, params)) < .001
            print(f"{model}, q0<=0={accelerating}, params={params}, q0={-nondeceleration(params, model):.5f}, "
                  f"SN={chi2_sn:.7f}, BAO={chi2_bao:.7f}, scale={scale:.6f}, total={total:.7f}, "
                  f"AIC={total+2*(len(params)+2):.7f}", flush=True)
