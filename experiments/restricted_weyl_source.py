"""Compare late-time Poisson source budgets with native signed CLASS lensing transfers."""

import argparse
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

from camb import bbn
import numpy as np
from scipy.interpolate import CubicSpline

from experiments.class_columns import class_columns
from experiments.primordial_growth import run_class
from experiments.restricted_primary_entropy import nominal_inputs
from experiments.unwise_linear_transfer import K, Z, interpolate


def budget(binary, model, fine):
    inputs = nominal_inputs(model)
    inputs["YHe"] = bbn.get_predictor("PArthENoPE_880.2_standard.dat").Y_He(inputs["omega_b"], .002)
    inputs["helium_fullreio_width"] = .4
    species = ["b", "cdm", "ncdm[0]", "g", "ur"]
    rolling = model == "lapse"
    if rolling:
        species.append("fld")
    with TemporaryDirectory(prefix="te-weyl-source-") as directory:
        root = Path(directory)
        sampling = 180 if fine else 90
        inputs.update(root=root/"source_", output="mPk,dTk,vTk", gauge="synchronous",
                      extra_metric_transfer_functions="yes", matter_source_in_current_gauge="yes",
                      z_pk=",".join(map(str, Z)), k_per_decade_for_pk=sampling,
                      k_per_decade_for_bao=sampling)
        inputs.update({"P_k_max_1/Mpc": .4, "write background": "yes"})
        if fine:
            inputs.update(tol_perturbations_integration=1e-7, k_step_sub=.025)
        run_class(binary, root, inputs)
        names = ["H [1/Mpc]", "(.)p_ncdm[0]"] + ["(.)rho_"+j for j in species]
        if rolling:
            names.append("(.)w_fld")
        ztab, *bg = class_columns(next(root.glob("*background.dat")), ["z", *names])
        background = dict(zip(names, [CubicSpline(ztab[::-1], col[::-1])(Z) for col in bg]))
        rows = []
        for index, z in enumerate(Z):
            names = ["phi", "psi"] + ["d_"+j for j in species] + ["t_"+j for j in species if j != "cdm"]
            wave, *cols = class_columns(next(root.glob(f"*z{index+1}_tk.dat")), ["k (h/Mpc)", *names])
            tr = {key: interpolate(wave*inputs["h"], col) for key, col in zip(names, cols)}
            a = 1/(1+z)
            hconf = a*background["H [1/Mpc]"][index]
            weyl = K**2*(tr["phi"] + tr["psi"])/2
            phi = K**2*tr["phi"]
            sources = {}
            for j in species:
                rho = background["(.)rho_"+j][index]
                w = {"g": 1/3, "ur": 1/3, "ncdm[0]": background["(.)p_ncdm[0]"][index]/rho}.get(j, 0.)
                if j == "fld":
                    w = background["(.)w_fld"][index]
                theta = 0 if j == "cdm" else tr["t_"+j]
                sources[j] = -1.5*a*a*rho*(tr["d_"+j]+3*hconf*(1+w)*theta/K**2)
            cb = sources["cdm"] + sources["b"]
            cb_delta = (inputs["omega_cdm"]*tr["d_cdm"] + inputs["omega_b"]*tr["d_b"])/(inputs["omega_b"]+inputs["omega_cdm"])
            nu = sources["ncdm[0]"]
            fld = sources.get("fld", np.zeros_like(K))
            radiation = sources["g"] + sources["ur"]
            # Every entry uses the same signed Weyl amplitude as denominator.
            # The shear contribution follows directly from the metric slip.
            columns = dict(weyl_per_cb=weyl/cb_delta, cb_error=cb/weyl-1,
                           cb_nu_error=(cb+nu)/weyl-1, fluid=fld/weyl,
                           cb_nu_fluid_error=(cb+nu+fld)/weyl-1,
                           radiation=radiation/weyl, slip=(weyl-phi)/weyl,
                           constraint=(cb+nu+fld+radiation-phi)/weyl)
            for i, k in enumerate(K):
                rows.append(dict(model=model, z=z, k_per_Mpc=k,
                                 **{name: values[i] for name, values in columns.items()}))
        return rows


def main(binary, output):
    reference = Path(__file__).resolve().parents[1]/"data/unwise-linear-transfer.csv"
    with reference.open() as stream:
        archived = {(r["model"], float(r["z"]), float(r["k_per_Mpc"])): float(r["PWc_Mpc"])/float(r["Pcc_Mpc3"])
                    for r in csv.DictReader(stream)}
    complete = []
    for model in ("vacuum", "lapse"):
        coarse, fine = (budget(binary, model, flag) for flag in (False, True))
        key = "rolling" if model == "lapse" else model
        archive_error = max(abs(r["weyl_per_cb"]/archived[key, r["z"], r["k_per_Mpc"]]-1) for r in fine)
        refinement = max(abs(r[name]-s[name]) for r, s in zip(coarse, fine)
                         for name in list(r)[4:])
        print(model, "archived ratio and budget refinement", archive_error, refinement)
        if archive_error >= .0005 or refinement >= .0002:
            raise ValueError("Registered numerical control failed")
        for field in ("cb_error", "cb_nu_error", "cb_nu_fluid_error", "fluid", "constraint"):
            peak = max(fine, key=lambda r: abs(r[field]))
            failed = [(r["z"], r["k_per_Mpc"]) for r in fine if abs(r[field]) >= .0025]
            print(field, peak[field], (peak["z"], peak["k_per_Mpc"]), "over allowance", failed)
        complete.extend(fine)
    with output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(complete[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(complete)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    main(args.binary.resolve(), args.output)
