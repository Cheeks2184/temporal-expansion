"""BOSS covariance-only transfer design. Never extract the observed vector."""
import argparse
import hashlib
import io
import json
from math import exp
from pathlib import Path
import tarfile
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import trapezoid
from scipy.special import spherical_jn

from experiments.primary_transfer import vacuum_inputs
from experiments.primordial_growth import run_class

DATA = Path(__file__).resolve().parents[1]/"data"
Z = (.38, .51, .61)


def covariance(path):
    info = json.loads((DATA/"boss-dr12-growth-design.json").read_text())
    if hashlib.sha256(path.read_bytes()).hexdigest() != info["archive_sha256"]:
        raise ValueError("wrong release")
    with tarfile.open(path) as archive:
        raw = archive.extractfile(info["member"]).read()
    if hashlib.sha256(raw).hexdigest() != info["member_sha256"]:
        raise ValueError("wrong covariance")
    c = np.loadtxt(io.BytesIO(raw))
    np.testing.assert_allclose(c, c.T)
    np.linalg.cholesky(c)
    gg = c[2::3, 2::3]
    keep = np.arange(9)%3 != 2
    cross = c[2::3, keep]
    return gg, gg-cross@np.linalg.solve(c[keep][:, keep], cross.T)


def inputs(name):
    raw = (DATA/"induced-primary-fits.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != "7ae8ed8ad8eb5ea3c0c4bf51be48c2296ab97185c49b539f477a675f0082c7f7":
        raise ValueError("training archive mismatch")
    p = json.loads(raw)["sets"]["refined"]["models"][name]["params"]
    pars = vacuum_inputs()
    for key in ("non linear","hmcode_version","feedback_model","l_max_scalars","format","lensing"):
        del pars[key]
    pars.update(H0=100*p[0], omega_b=p[1], omega_cdm=p[2], A_s=exp(p[3])*1e-10,
                n_s=p[4], tau_reio=p[5], output="mPk", gauge="synchronous")
    if name == "induced":
        pars.update(Omega_Lambda=0, fluid_equation_of_state="logistic_lapse",
                    lapse_y0=p[6], lapse_kappa=2, use_ppf="no")
    return pars


def spectra(binary, name, fine, zs, *, radii=None):
    pars = inputs(name)
    with TemporaryDirectory(prefix="growth-522-") as tmp:
        pars.update({"root": Path(tmp)/"model_", "z_pk": ",".join(map(str,zs)),
                     "P_k_max_h/Mpc": 10 if fine else 5,
                     "k_per_decade_for_pk": 90 if fine else 45,
                     "k_per_decade_for_bao": 120 if fine else 90,
                     "tol_perturbations_integration": 1e-6})
        run_class(binary, tmp, pars)
        def sigma(index, suffix, radius):
            path, = Path(tmp).glob(f"*z{index+1}_pk{suffix}.dat")
            with path.open() as f:
                if abs(float(f.readline().split("z=")[1].split()[0])-zs[index]) > 1e-5:
                    raise ValueError("wrong redshift")
            k, power = np.loadtxt(path, unpack=True)
            window = 3*spherical_jn(1, k*radius)/(k*radius)
            return np.sqrt(trapezoid(k**3*power*window**2, np.log(k))/(2*np.pi**2))
        if radii is None:
            radii = (("_cb",8), ("",8), ("_cb",8*pars["H0"]/68))
        samples = [[sigma(i, suffix, r) for i in range(len(zs))]
                   for suffix,r in radii]
    return np.array(samples)


def calculate(binary, name, fine):
    step = .005 if fine else .01
    zs = [(1+z)*exp(sign*step)-1 for z in Z for sign in (-1, 1)]
    values = spectra(binary, name, fine, zs)
    return (values[:,::2]-values[:,1::2])/(2*step)


def norms(c, pair):
    a,b = np.linalg.solve(np.linalg.cholesky(c), np.array(pair).T).T
    def project(x,y):
        return np.linalg.norm(x-max(0,x@y/(y@y))*y)
    return np.linalg.norm(a-b), project(a,b), project(b,a)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    cov = covariance(args.archive)
    for fine in (False, True):
        rows = np.array([calculate(args.binary.resolve(), name, fine)
                         for name in ("induced", "vacuum")])
        scores = np.array([[norms(c, pair) for c in cov] for pair in rows.transpose(1,0,2)])
        print("fine", fine, rows, scores)
        if fine:
            print("refinement", np.max(abs(old/rows-1)), np.max(abs(previous-scores)))
            np.testing.assert_allclose(old, rows, rtol=.002, atol=0)
            np.testing.assert_allclose(previous, scores, rtol=0, atol=.02)
        old, previous = rows, scores
