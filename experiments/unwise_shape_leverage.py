"""Reciprocal linear shape tests at the two fixed primary fits."""
import argparse
import csv
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

from camb import bbn
import numpy as np
from scipy.interpolate import PchipInterpolator, RectBivariateSpline
from scipy.linalg import null_space

from experiments.unwise_joint_source_allowance import project
from experiments.unwise_linear_cuts import MANIFEST, check_files, covariance, nuisance, read
from experiments.unwise_linear_transfer import class_columns, nominal_inputs, run_class


class SignedPower:
    def __init__(self, zs, k, power):
        self.kmin, self.kmax = k[0], k[-1]
        self.sign = np.sign(power[0,0])
        if not np.all(power*self.sign > 0):
            raise ArithmeticError("Unexpected sign reversal")
        self.surface = RectBivariateSpline(zs, np.log(k), np.log(abs(power)))

    def P(self, z, k, grid=False):
        return self.sign*np.exp(self.surface(z, np.log(k), grid=grid))


def transfer(binary, kernels, model, fine):
    p = nominal_inputs(model)
    p["YHe"] = bbn.get_predictor("PArthENoPE_880.2_standard.dat").Y_He(p["omega_b"], .002)
    p["helium_fullreio_width"] = .4
    zs = np.linspace(0, 3, 65 if fine else 33)
    density = 100 if fine else 50
    with TemporaryDirectory(prefix="green-shape-") as tmp:
        root = Path(tmp)
        p.update(output="dTk", root=root/"transfer_", gauge="synchronous",
                 extra_metric_transfer_functions="yes", matter_source_in_current_gauge="yes",
                 z_pk=",".join(map(str,zs)), k_per_decade_for_pk=density,
                 k_per_decade_for_bao=density, tol_perturbations_integration=1e-7 if fine else 1e-6)
        p.update({"P_k_max_1/Mpc":10.2, "write background":"yes", "write thermodynamics":"yes"})
        run_class(binary, root, p)
        bg, = root.glob("*background.dat")
        th, = root.glob("*thermodynamics.dat")
        z, chi, hub = class_columns(bg, ("z","comov. dist.","H [1/Mpc]"))
        tz, visibility = class_columns(th, ("z","g [Mpc^-1]"))
        distance = PchipInterpolator(z[::-1],chi[::-1],extrapolate=False)
        star = distance(tz[np.argmax(visibility)])
        grid = np.linspace(0,3,12001)
        expansion = PchipInterpolator(z[::-1],hub[::-1])(grid)
        spectra = []
        for i in range(1,len(zs)+1):
            path, = root.glob(f"*z{i}_tk.dat")
            kh, db, dc, phi, psi = class_columns(path, ("k (h/Mpc)","d_b","d_cdm","phi","psi"))
            if i == 1:
                k = kh*p["h"]
            np.testing.assert_array_equal(k, kh*p["h"])
            cold = (p["omega_b"]*db+p["omega_cdm"]*dc)/(p["omega_b"]+p["omega_cdm"])
            weyl = k**2*(phi+psi)/2
            primordial = 2*np.pi**2*p["A_s"]*(k/p["k_pivot"])**(p["n_s"]-1)/k**3
            spectra.append([primordial*weyl*cold, primordial*weyl**2])
    powers = [SignedPower(zs,k,values) for values in np.moveaxis(spectra,1,0)]
    rows = project(kernels,grid,distance(grid),expansion,star,powers)
    return np.array([r["total"] for r in rows if r["sample"]=="green"]).reshape(7,2)[:4]


def calculate(binary, kernels, aux):
    check_files(kernels, MANIFEST)
    check_files(aux, MANIFEST.with_name("unwise-joint-source-inputs.json"))
    raw = covariance(aux)[7:,7:]*384/399
    limits, center = nuisance()
    vertices = np.array(list(product(*limits[:,2:].T))).T
    camb = np.array([float(r["total"]) for r in read("unwise-nonlinear-bands.csv")
                     if r["model"]=="linear" and r["sample"]=="green"]).reshape(7,2)[:4]
    runs = {}
    for model in ("vacuum","lapse"):
        for fine in (False,True):
            values = transfer(binary,kernels,model,fine)
            print(model, fine, values, flush=True)
            runs[model,fine] = values
    for model, other in (("vacuum","lapse"),("lapse","vacuum")):
        for n in (3,4):
            white = np.linalg.inv(np.linalg.cholesky(raw[:n,:n]*399/(398-n)))
            for fine in (False,True):
                ref = runs[model,fine][:n]
                contrast = null_space((white@ref).T).T@white
                delta = contrast@(runs[other,fine][:n]-ref)
                row = dict(reference=model, n=n, fine=int(fine),
                           central=np.linalg.norm(delta@center[2:]),
                           maximum=max(np.linalg.norm(delta@vertices,axis=0)),
                           refinement=np.max(abs(runs[model,False][:n]/runs[model,True][:n]-1)),
                           cross=np.max(abs(runs["vacuum",True][:n]/camb[:n]-1)))
                row.update({f"band{i+1}_{key}":ref[i,j] for i in range(n)
                            for j,key in enumerate(("density","magnification"))})
                yield row


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("binary","kernels","aux","output"):
        parser.add_argument(name,type=Path)
    args = parser.parse_args()
    rows = list(calculate(args.binary.resolve(),args.kernels,args.aux))
    with args.output.open("w",newline="") as out:
        writer = csv.DictWriter(out,fieldnames=rows[-1],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
