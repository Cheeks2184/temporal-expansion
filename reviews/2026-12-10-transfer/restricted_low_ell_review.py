"""Review diagnostics for note 429. Give the built, twice-patched CLASS 3.3.4 directory.

Builds a diagnostic executable in a temporary copy and runs the finite-slice
photon/ur test in CDM-comoving synchronous coordinates. Does not modify CLASS.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

for thread_setting in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
                       "NUMEXPR_NUM_THREADS", "SLURM_CPUS_PER_TASK"):
    os.environ[thread_setting] = "1"

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
SLICE = Path("/sys/fs/cgroup") / Path(Path("/proc/self/cgroup").read_text().strip()
                                     .split("::", 1)[1].lstrip("/"))
SLICE = next(path for path in (SLICE, *SLICE.parents) if path.name == "app-t3code.slice")
INITIAL_PID_EVENTS = (SLICE / "pids.events").read_text()


def check_host():
    if (SLICE / "pids.events").read_text() != INITIAL_PID_EVENTS:
        raise SystemExit("New process denial in app-t3code.slice")


def insert(path, marker, code):
    source = path.read_text()
    if source.count(marker) != 1:
        raise RuntimeError(f"CLASS source mismatch in {path}: {marker}")
    path.write_text(source.replace(marker, code + "\n" + marker))


def instrument(directory):
    # Measure the actual first saved source time. The two density changes
    # sum to zero in energy units and have relative entropy epsilon * F(k).
    insert(directory / "source/perturbations.c", "        matched = true;", r"""
        class_test(ppw->approx[ppw->index_ap_rsa] != (int)rsa_off, ppt->error_message,
                   "Review launch requires photon and massless-neutrino monopoles");
        class_test(getenv("REVIEW_CHECK_TCA_OFF") && ppw->approx[ppw->index_ap_tca] != (int)tca_off,
                   ppt->error_message,"Review explicit photon hierarchy expected at matching");
        double rg = ppw->pvecback[pba->index_bg_rho_g];
        double ru = ppw->pvecback[pba->index_bg_rho_ur];
        double rd = ppw->pvecback[pba->index_bg_rho_fld];
        double enthalpy = fluid_enthalpy(pba,pba->lapse_match_a,-1.);
        double entropy = atof(getenv("REVIEW_ENTROPY")) * exp(-pow(k/0.001,2));
        ppw->pv->y[ppw->pv->index_pt_delta_g] += (4./3.)*ru/(rg+ru)*entropy;
        ppw->pv->y[ppw->pv->index_pt_delta_ur] -= (4./3.)*rg/(rg+ru)*entropy;
        if (index_k == 0)
          printf("Launch tau, first source tau [Mpc], Hconf [/Mpc], ur/(g+ur), "
                 "dark enthalpy/rho_d, dark enthalpy/rho_tot: %.12g %.12g %.12g %.12g %.12g %.12g\n",
                 match_tau,ppt->tau_sampling[0],Hconf,ru/(rg+ru),enthalpy,
                 rd*enthalpy/pow(ppw->pvecback[pba->index_bg_H],2));
""")
    # Evaluate a perturbative-amplitude guard on the isolated composition
    # response at the actual source nodes. The factor bounds sqrt(P_R) on
    # the finite k grids here. Einstein quantities have just been rebuilt.
    insert(directory / "source/perturbations.c", "    /* scalar temperature */", r"""
    if (pba->lapse_response_only && atof(getenv("REVIEW_ENTROPY"))!=0.) {
      double v=a_prime_over_a*y[ppw->pv->index_pt_theta_fld]/(k*k);
      double phi=y[ppw->pv->index_pt_eta]-a_prime_over_a*pvecmetric[ppw->index_mt_alpha];
      double du=(ppw->approx[ppw->index_ap_rsa] == (int)rsa_on) ?
        ppw->rsa_delta_ur : y[ppw->pv->index_pt_delta_ur];
      double values[]={phi,delta_g,du,y[ppw->pv->index_pt_delta_b],y[ppw->pv->index_pt_delta_cdm],
                       y[ppw->pv->index_pt_delta_fld]+3.*v,v,k*v/a_prime_over_a};
      for (double value:values)
        class_test(!isfinite(value) || 6.e-5*fabs(value)>1.e-4,ppt->error_message,
                   "Increment exceeds sampled linearity guard at k=%g, tau=%g",k,tau);
    }
""")
    # CLASS uses a cubic spline for the k integral. Integrate nodal unit
    # vectors with its actual endpoint rule to determine the signed weights.
    insert(directory / "source/harmonic.c", "      column_k = 0;", r"""
      if (getenv("REVIEW_WEIGHTS") && ((l==2 && index_ct==phr->index_ct_tt) || (l==11 && index_ct==phr->index_ct_pp))) {
        double *basis=(double*)calloc(3*num_k,sizeof(double));
        for (int j=0; j<num_k; j++) basis[3*j]=integrand[j*num_columns];
        double minimum=1.e100, sum=0.;
        for (int j=0; j<num_k; j++) {
          double weight;
          basis[3*j+1]=1.;
          class_call(array_spline(basis,3,num_k,0,1,2,_SPLINE_EST_DERIV_,phr->error_message),
                     phr->error_message,phr->error_message);
          class_call(array_integrate_all_trapzd_or_spline(basis,3,num_k,index_spline,0,1,2,
                     &weight,phr->error_message),phr->error_message,phr->error_message);
          sum+=weight;
          minimum=fmin(minimum,weight);
          basis[3*j+1]=0.;
        }
        printf("ell %.0f, k grid [1/Mpc], nodes, min weight, sum/span: %.12g %.12g %d %.12g %.12g\n",
               l,basis[0],basis[3*(num_k-1)],num_k,minimum,sum/(basis[3*(num_k-1)]-basis[0]));
        free(basis);
      }
""")
    check_host()
    subprocess.run(["make", "-s", "-j1", "class"], cwd=directory, check=True)
    check_host()


def spectra(binary, run_dir, fine, kmin, entropy=0., pure=False, split=True, weights=False, offsets=(0, 0), wide=False, early_tca=False):
    h, ob, oc, loga, ns, tau, y0, _ = json.loads(
        (ROOT / "data/induced-primary-fits.json").read_text()
    )["sets"]["nominal"]["models"]["induced"]["params"]
    inputs = dict(h=h, omega_b=ob, omega_cdm=oc, A_s=np.exp(loga)*1e-10, n_s=ns,
                  tau_reio=tau, lapse_y0=y0, lapse_kappa=2, Omega_Lambda=0,
                  fluid_equation_of_state="logistic_lapse", use_ppf="no", T_cmb=2.7255,
                  N_ncdm=1, m_ncdm=0.06, T_ncdm=0.71611,
                  N_ur=3.046-(0.71611/(4./11)**(1./3))**4,
                  k_pivot=0.05, recombination="RECFAST", YHe=0.245,
                  output="tCl,pCl,lCl", l_max_scalars=128, lensing="no",
                  l_logstep=1.0001, k_min_tau0=kmin, gauge="synchronous",
                  lapse_response_only=int(pure), lapse_match_a=0.0001 if split else 0.,
                  start_small_k_at_tau_c_over_tau_h=0.00005,
                  tol_perturbations_integration=2.e-7 if fine else 1.e-6,
                  root=run_dir / "cmb", headers="yes", overwrite_root="yes")
    inputs.update(lapse_match_I=offsets[0], lapse_match_J=offsets[1])
    if early_tca:
        inputs.update(tight_coupling_trigger_tau_c_over_tau_h=0.0004)
    if wide:
        inputs.update(k_max_tau0_over_l_max=7.2)
    if fine:
        inputs.update(k_step_sub=.025, q_linstep=.3)
    ini = run_dir / "review.ini"
    ini.write_text("".join(f"{key} = {value}\n" for key, value in inputs.items()))
    env = dict(os.environ, REVIEW_ENTROPY=str(entropy))
    if early_tca:
        env["REVIEW_CHECK_TCA_OFF"] = "1"
    if weights:
        env["REVIEW_WEIGHTS"] = "1"
    check_host()
    proc = subprocess.run([binary, ini], cwd=run_dir, env=env,
                          capture_output=True, text=True)
    check_host()
    if proc.returncode:
        raise RuntimeError(proc.stdout + proc.stderr)
    if weights:
        print(proc.stdout.strip(), flush=True)
    cl_file, = run_dir.glob("cmb*cl.dat")
    ell, tt, ee, te, pp = np.loadtxt(cl_file, usecols=(0, 1, 2, 3, 5), unpack=True)
    assert np.array_equal(ell, np.arange(2, 129))
    return np.array([tt, ee, te, pp])


def main(source, early_tca_only):
    with TemporaryDirectory(prefix="lv2-review-") as tmp:
        build = Path(tmp) / "class_public"
        shutil.copytree(source, build)
        instrument(build)
        binary = build / "class"
        results = Path(tmp) / "results"
        results.mkdir()
        if early_tca_only:
            opts = dict(fine=True, kmin=.01, early_tca=True)
            base = spectra(binary, results, **opts)
            rows = [0, 1, 3]
            amplitude = np.zeros_like(base[rows])
            for offsets in [(1, 0), (0, 1)]:
                pure = spectra(binary, results, pure=True, offsets=offsets, **opts)
                amplitude += np.sqrt(pure[rows] / base[rows])
            t, e, _ = amplitude
            bounds = np.vstack((2*amplitude+amplitude**2, t+e+t*e))
            print("Early TCA release dark-only maxima (TT EE pp normalized TE)",
                  bounds.max(axis=1), "ell", 2+bounds.argmax(axis=1))
            normalizers = base.copy()
            normalizers[2] = np.sqrt(base[0]*base[1])
            mixed = spectra(binary, results, entropy=.01, **opts)
            print("Early TCA release, signed composition changes at ell=2 (TT EE TE pp)",
                  ((mixed-base)/normalizers)[:, 0])
            return

        for fine, kmin in [(False, .1), (True, .1), (True, .01)]:
            print("Grid", fine, kmin, flush=True)
            base = spectra(binary, results, fine, kmin, weights=True)
            normalizers = base.copy()
            normalizers[2] = np.sqrt(base[0]*base[1])
            unsplit = spectra(binary, results, fine, kmin, split=False)
            print("Unsplit reference, max normalized change", np.max(
                np.abs(unsplit-base)/normalizers, axis=1), flush=True)
            for sign in (1., -1.):
                mixed = spectra(binary, results, fine, kmin, sign*.01)
                print("S_gamma,ur coefficient", sign*.01,
                      "signed normalized changes at ell=2 (TT EE TE pp)",
                      ((mixed-base)/normalizers)[:, 0], flush=True)
            independent = spectra(binary, results, fine, kmin, .01, pure=True)
            print("Uncorrelated addition at ell=2 (TT EE TE pp)",
                  (independent/normalizers)[:, 0], flush=True)
            if fine and kmin == .01:
                # Hold l_max fixed. Increase the upper non-Limber projection
                # support by four. This is outside the frozen decision rule.
                wide_base = spectra(binary, results, fine, kmin, wide=True)
                rows = [0, 1, 3]
                amplitude = np.zeros_like(base[rows])
                for offsets in [(1, 0), (0, 1)]:
                    response = spectra(binary, results, fine, kmin, pure=True,
                                       offsets=offsets, wide=True)
                    amplitude += np.sqrt(response[rows]/wide_base[rows])
                t, e, _ = amplitude
                bounds = np.vstack((2*amplitude+amplitude**2, t+e+t*e))
                print("Wide/registered ordinary quadrupole (TT EE pp)",
                      (wide_base/base)[rows, 0], flush=True)
                print("Wide dark-only maxima (TT EE pp normalized TE)",
                      bounds.max(axis=1), "ell", 2+bounds.argmax(axis=1), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("patched_class_tree", type=Path)
    parser.add_argument("--early-tca-only", action="store_true",
                        help="release tight coupling before matching on every mode")
    args = parser.parse_args()
    main(args.patched_class_tree.resolve(), args.early_tca_only)
