"""Linear full-sky CMB convergence from the fitted metric and primordial spectrum."""
import argparse
from math import pi
from pathlib import Path
from tempfile import TemporaryDirectory

from experiments.primordial_growth import class_inputs, run_class

MULTIPOLES = (50,100,200,400,750)
# Fine synchronous cb rms values from the registered note 111 replay.
TODAY_POWER_RESCALE = (.8067575056539665/.7910920658656023)**2


def convergence(binary, model, fine=False, maximum=None, nonlinear=False, amplitude=1., *, calibrated=None):
    with TemporaryDirectory(prefix="temporal-lensing-") as tmp:
        inputs = class_inputs(model) if calibrated is None else dict(calibrated)
        # Request temperature sources to start the Weyl sampling before
        # recombination. In this CLASS release lCl alone starts at z_max_pk+1.
        inputs.update(output="tCl,lCl", root=Path(tmp)/"sky_", l_max_scalars=maximum or (2000 if fine else 1200),
                      tol_perturbations_integration=1e-6, l_switch_limber=40 if fine else 10,
                      k_max_tau0_over_l_max=3.2 if fine else 2.4)
        if fine:
            inputs.update(q_logstep_limber=1.01, k_max_limber_over_l_max_scalars=.003,
                          perturbations_sampling_stepsize=.04, l_logstep=1.035,
                          l_linstep=8, k_step_sub=.025)
        inputs["A_s"] *= amplitude
        if nonlinear:
            inputs["non linear"] = "halofit"
        run_class(binary, tmp, inputs)
        (cl,) = Path(tmp).glob("sky_*cl.dat")
        lines = cl.read_text().splitlines()
        if not any("3:phiphi" in line for line in lines):
            raise ValueError("Expected a CLASS-format lensing-potential spectrum")
        result = {}
        for line in lines:
            if line.strip() and not line.startswith("#"):
                ell, _, dl, *_ = line.split()
                ell = int(ell)
                # CLASS outputs L(L+1)C_phi/(2 pi). Kappa adds two angular gradients.
                result[ell] = float(dl)*pi*ell*(ell+1)/2
        return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    args = parser.parse_args()
    for fine in (False,True):
        vacuum, lapse = [convergence(args.binary.resolve(),m,fine) for m in ("vacuum","lapse")]
        for ell in MULTIPOLES:
            ratio = lapse[ell]/vacuum[ell]
            print("fine" if fine else "nominal", ell, vacuum[ell], lapse[ell], ratio-1,
                  ratio*TODAY_POWER_RESCALE-1, flush=True)
