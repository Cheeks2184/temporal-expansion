"""Registered signed density/Weyl input test for the ACT–unWISE projection."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import camb
from camb import bbn
import numpy as np
from scipy.interpolate import CubicSpline

from experiments.class_columns import class_columns
from experiments.primordial_growth import run_class
from experiments.restricted_primary_entropy import nominal_inputs


K = np.array([.005, .01, .02, .05, .1, .2])
Z = np.array([.25, .5, 1., 2., 3.])
PAIRS = (("delta_nonu", "delta_nonu"), ("Weyl", "delta_nonu"), ("Weyl", "Weyl"))


def interpolate(k, values):
    if np.any(np.diff(k) <= 0) or not (k[0] < K[0] and K[-1] < k[-1]):
        raise ValueError("Registered grid is outside native coverage")
    return CubicSpline(np.log(k), values)(np.log(K))


def class_power(binary, inputs, refined):
    h, ob, oc = (inputs[name] for name in ("h", "omega_b", "omega_cdm"))
    rows = []
    with TemporaryDirectory(prefix="te-unwise-linear-") as directory:
        root = Path(directory)
        sampling = 180 if refined else 90
        params = dict(inputs, root=root/"transfer_", output="mPk,dTk", gauge="synchronous",
                      extra_metric_transfer_functions="yes", matter_source_in_current_gauge="yes",
                      z_pk=",".join(map(str, Z)), k_per_decade_for_pk=sampling,
                      k_per_decade_for_bao=sampling)
        params["P_k_max_1/Mpc"] = .4
        if refined:
            params.update(tol_perturbations_integration=1e-7, k_step_sub=.025)
        run_class(binary, root, params)
        for index, z in enumerate(Z, 1):
            path, = root.glob(f"*z{index}_tk.dat")
            with path.open() as stream:
                assert float(stream.readline().split("z=")[1]) == z
            wave, baryon, cold, phi, psi = class_columns(
                path, ("k (h/Mpc)", "d_b", "d_cdm", "phi", "psi"))
            wave *= h
            c = interpolate(wave, (ob*baryon+oc*cold)/(ob+oc))
            w = K**2*interpolate(wave, (phi+psi)/2)
            primordial = 2*np.pi**2*inputs["A_s"]*(K/inputs["k_pivot"])**(inputs["n_s"]-1)/K**3
            powers = np.array([c*c, w*c, w*w])*primordial
            native, = root.glob(f"*z{index}_pk_cb.dat")
            with native.open() as stream:
                assert float(stream.readline().split("z=")[1].split()[0]) == z
            kh, pk = np.loadtxt(native, unpack=True)
            direct = np.exp(interpolate(kh*h, np.log(pk/h**3)))
            np.testing.assert_allclose(powers[0], direct, atol=0, rtol=3e-4)
            rows.append(powers)
    return np.array(rows)


def camb_parameters(inputs):
    params = camb.CAMBparams()
    deg = (inputs["T_ncdm"]/(4/11)**(1/3))**4
    params.set_cosmology(H0=100*inputs["h"], ombh2=inputs["omega_b"], omch2=inputs["omega_cdm"],
                         mnu=inputs["m_ncdm"], nnu=inputs["N_ur"]+deg, num_massive_neutrinos=1,
                         standard_neutrino_neff=3*deg, YHe=inputs["YHe"],
                         TCMB=inputs["T_cmb"], tau=inputs["tau_reio"])
    params.set_classes(recombination_model="Recfast")
    params.Recomb.set_params(recfast_approx_model="planck")
    params.Reion.helium_delta_redshift = inputs["helium_fullreio_width"]
    params.InitPower.set_params(As=inputs["A_s"], ns=inputs["n_s"], pivot_scalar=inputs["k_pivot"])
    params.WantCls = False
    return params


def camb_power(inputs, refined):
    params = camb_parameters(inputs)
    params.set_matter_power(redshifts=list(Z[::-1]), kmax=.4, k_per_logint=80 if refined else 40,
                            nonlinear=False)
    if refined:
        params.set_accuracy(AccuracyBoost=2, lAccuracyBoost=2, lSampleBoost=2)
    state = camb.get_results(params)
    print("CAMB massive degeneracy, massless count, physical neutrino density",
          list(params.nu_mass_degeneracies), params.num_nu_massless, params.omnuh2, flush=True)
    powers = []
    for first, second in PAIRS:
        spectrum = state.get_matter_power_interpolator(nonlinear=False, var1=first, var2=second,
                                                       hubble_units=False, k_hunit=False)
        powers.append(spectrum.P(Z, K))
    return np.stack(powers, axis=1)


def check(label, previous, current, tolerance):
    if not (np.all(np.isfinite(current)) and np.all(np.isfinite(previous)) and
            np.all(current != 0) and np.all(previous*current > 0)):
        raise ArithmeticError(f"{label} has nonfinite, zero or inconsistent signs")
    error = abs(previous/current-1)
    for j, pair in enumerate(PAIRS):
        iz, ik = np.unravel_index(np.argmax(error[:, j]), (len(Z), len(K)))
        print(label, pair, "max relative error", error[iz, j, ik], "z,k", Z[iz], K[ik])
    for iz, j, ik in np.argwhere(error >= tolerance):
        print(label, "failed", Z[iz], PAIRS[j], K[ik], previous[iz,j,ik], current[iz,j,ik])
    return np.all(error < tolerance)


def main(binary):
    def inputs(model):
        pars = nominal_inputs(model)
        pars["YHe"] = bbn.get_predictor("PArthENoPE_880.2_standard.dat").Y_He(pars["omega_b"], .002)
        pars["helium_fullreio_width"] = .4
        return pars

    vac = inputs("vacuum")
    coarse, fine = (class_power(binary, vac, flag) for flag in (False, True))
    camb_base, camb_fine = (camb_power(vac, flag) for flag in (False, True))
    accepted = all([check("vacuum CLASS precision", coarse, fine, .002),
                    check("vacuum CAMB precision", camb_base, camb_fine, .002),
                    check("vacuum CLASS vs CAMB", fine, camb_fine, .01)])
    if not accepted:
        print("Vacuum control failed. The rolling grid is unscored.")
        return
    kc, kf = (class_power(binary, inputs("lapse"), flag) for flag in (False, True))
    passed = check("rolling CLASS precision", kc, kf, .002)
    for model, panel in (("vacuum", fine), ("rolling", kf)):
        np.testing.assert_allclose(panel[:,1]**2, panel[:,0]*panel[:,2], rtol=1e-12, atol=0)
        for i, z in enumerate(Z):
            for j, k in enumerate(K):
                print(model, z, k, *panel[i,:,j])
    print("Signed input control", "passed" if passed else "failed", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_binary", type=Path)
    main(parser.parse_args().class_binary.resolve())
