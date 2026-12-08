"""Evaluate the registered primary Planck, DESI and supernova likelihood in one cosmology."""
import argparse
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from camb import bbn
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import cholesky, solve_triangular

from experiments.mixed_bao import DistanceFit, MODELS
from experiments.mixed_supernova import SupernovaFit, verify_inputs
from experiments.primary_planck import PrimaryPlanck, archives
from experiments.primary_transfer import REFINED, read_spectra
from experiments.primordial_growth import class_inputs, run_class

# Coordinates are h, physical baryon/CDM densities, log primordial amplitude, tilt,
# optical depth, and the model-specific shape. Gain is evaluated outside CLASS.
START = {
    "vacuum": [.68316567, .0225157584, .117866435],
    "lapse": [.66824149, .0225531783, .1174184, .61795352, 6.],
    # Shared-magnitude distance optimum of note 132, with h=0.68 and
    # independent initial early parameters. The induced model has no free kappa.
    "induced": [.68, .02237, .30711*.68**2-.02237-.00064487, .80812],
    "cpl": [.67418036, .0224302071, .119116849, -.81951008, -.64598131],
}
BOX = [(.5,.9),(.018,.026),(.06,.18),(2.5,3.7),(.85,1.1),(.01,.15)]


def start(model):
    return np.array([*START[model][:3], 3.0448, .96605, .0543, *START[model][3:]])


def spectrum_inputs(model, params, helium, *, acoustic=False, linear=False):
    """Shared training-fit physics for a physical or acoustic cosmological point."""
    h, ob, oc, loga, ns, tau, *shape = params
    inputs = class_inputs("lapse" if model == "lapse" else "vacuum")
    inputs.update(h=h, omega_b=ob, omega_cdm=oc, A_s=np.exp(loga)*1e-10, n_s=ns,
                  tau_reio=tau, YHe=helium.Y_He(ob, .002), helium_fullreio_width=.4,
                  output="tCl,pCl,lCl", lensing="yes", format="camb", l_max_scalars=2508,
                  thermodynamics_verbose=1)
    if acoustic:
        inputs.pop("h")
        inputs["theta_s_100"] = params[0]
    if model == "lapse":
        inputs.update(lapse_y0=shape[0], lapse_kappa=shape[1])
    elif model == "cpl":
        inputs.update(Omega_Lambda=0, w0_fld=shape[0], wa_fld=shape[1],
                      use_ppf="yes", cs2_fld=1.)
    if not linear:
        inputs.update({"non linear": "hmcode", "hmcode_version": "2016",
                       "feedback_model": "emu_dmonly"})
    return inputs


class OutsideDomain(ValueError):
    """A valid numerical solution falls outside the registered physical parameter box."""


class JointLikelihood:
    def __init__(self, binary, planck_dir, sn_dir, *, refined=False, linear=False, free_lowz=False, precision=None):
        self.acoustic = False
        self.binary = binary.resolve()
        self.cmb = PrimaryPlanck(archives(planck_dir))
        self.sky_data = self.cmb.whiten_bands(self.cmb.high_data)
        self.bao = DistanceFit()
        verify_inputs(sn_dir, False)
        self.sn = SupernovaFit(sn_dir)
        self.sn_whiten = cholesky(self.sn.precision, lower=False)
        self.lowz_direction = None
        if free_lowz:
            nearby = (self.sn.z < .1).astype(float)
            nearby -= self.sn.precision_sum@nearby/self.sn.precision_sum.sum()
            direction = self.sn_whiten@nearby
            self.lowz_direction = direction/np.linalg.norm(direction)
        self.helium = bbn.get_predictor("PArthENoPE_880.2_standard.dat")
        self.refined = refined
        self.precision = dict(precision or {})
        self.linear = linear

    def parameter_box(self, model):
        # The angular coordinate is used for local minimization only. The physical
        # h prior is enforced after shooting the CLASS background in every run.
        first = [(0.5,1.8)] if self.acoustic else BOX[:1]
        shape_box = MODELS["lapse"][1:2] if model == "induced" else MODELS[model][1:]
        return first+BOX[1:]+shape_box

    def observables(self, model, params):
        """Return full lensed D_ell and distance residuals before instrument compression."""
        shape = list(params[len(BOX):])
        box = self.parameter_box(model)
        if len(params) != len(box) or any(
            not lo <= x <= hi for x,(lo,hi) in zip(params, box)
        ):
            raise OutsideDomain("Parameter box")
        if model == "induced":
            model = "lapse"
            shape.append(2.)
            params = [*params, 2.]
        if model == "cpl" and sum(shape) >= 0:
            raise OutsideDomain("Early CPL equation of state")
        if (model == "lapse" and shape[0] == 1.) or (model == "cpl" and shape == [-1.,0.]):
            model = "vacuum"
        inputs = spectrum_inputs(model, params, self.helium, acoustic=self.acoustic, linear=self.linear)
        inputs.update(REFINED if self.refined else self.precision)
        with TemporaryDirectory(prefix="temporal-joint-") as scratch:
            directory = Path(scratch)
            inputs.update({"root": directory/"theory_", "write background": "yes"})
            log = run_class(self.binary, directory, inputs)
            drag = float(re.search(r"sound horizon rs = ([\d.]+) Mpc", log)[1])
            theta = float(re.search(r"sound horizon angle 100\*theta_s = ([\d.]+)", log)[1])
            zstar = float(re.search(r"optical depth crosses one at z_\* = ([\d.]+)", log)[1])
            tt, te, ee = read_spectra(directory)
            bg, = directory.glob("*background.dat")
            with bg.open() as stream:
                header = next(line for line in stream if re.match(r"#\s+1:z", line))
                names = [field.strip() for field in re.split(r"\s+\d+:",header)[1:]]
                keys = ["z","H [1/Mpc]","comov. dist.","(.)rho_tot","(.)p_tot","Omega_m(z)",
                        "(.)rho_lambda" if model == "vacuum" else "(.)rho_fld"]
                z, hubble, distance, rho, pressure, om, dark = np.loadtxt(
                    stream, usecols=[names.index(key) for key in keys]).T[:,::-1]
        q0 = .5*(1+3*pressure[0]/rho[0])
        early = np.interp(np.geomspace(100,zstar,33), z, dark/rho).max()
        physical_h = hubble[0]*299792.458/100
        if not .5-1e-10 <= physical_h <= .9+1e-10:
            raise OutsideDomain("Physical Hubble prior")
        if not .05 <= om[0] <= .6 or q0 > 1e-7 or early >= .001:
            raise OutsideDomain(f"matter={om[0]}, q0={q0}, early dark fraction={early}")
        # CLASS exports H/c and the flat comoving distance in Mpc.
        late = z < max(self.bao.z.max(), self.sn.z.max())+.1
        dm = CubicSpline(z[late], distance[late])
        zbao = self.bao.z
        radial = 1/(CubicSpline(z[late],hubble[late])(zbao)*drag)
        transverse = dm(zbao)/drag
        bao = np.select([self.bao.kind == "DM_over_rs",self.bao.kind == "DH_over_rs"],
                        [transverse,radial], default=np.cbrt(zbao*transverse**2*radial))
        bao = self.bao.measured-solve_triangular(self.bao.chol,bao,lower=True)
        sn = self.sn.constant+5*np.log10(dm(self.sn.z)/self.sn.z)
        sn -= self.sn.precision_sum@sn/self.sn.precision_sum.sum()
        sn = self.sn_whiten@sn
        if self.lowz_direction is not None:
            sn -= self.lowz_direction*(self.lowz_direction@sn)
        return (tt, te, ee, bao, sn), (drag,zstar,om[0],q0,early,physical_h,theta)

    def theory(self, model, params):
        (tt, te, ee, bao, sn), info = self.observables(model, params)
        prediction = np.r_[self.cmb.whiten_bands(self.cmb.bandpowers(tt,te,ee)),
                           tt[2:30],ee[2:30],bao,sn]
        return prediction, info

    def scores(self, prediction, gain, *, smooth=False):
        high, tt, ee, bao, sn = np.split(prediction,[613,641,669,682])
        high = high/gain**2-self.sky_data
        index = ee/(gain**2*.0001)
        limit = len(self.cmb.low_ee) - int(smooth)
        if not .97 <= gain <= 1.03 or np.any((index < 0) | (index >= limit)):
            return np.full(6, np.inf)
        bins = np.floor(index).astype(int)
        column = np.arange(28)
        low = self.cmb.low_ee[bins,column]
        if smooth:
            # Continuous proposal only; every reported score uses the released staircase.
            low = low+(index-bins)*(self.cmb.low_ee[bins+1,column]-low)
        return np.array([high@high, self.cmb.commander(tt/gain**2)-self.cmb.low_offset,
                         -2*low.sum(), ((gain-1)/.0025)**2, bao@bao, sn@sn])


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("planck", type=Path)
    parser.add_argument("supernova", type=Path)
    parser.add_argument("--refined", action="store_true")
    parser.add_argument("--linear", action="store_true")
    parser.add_argument("--free-lowz", action="store_true")
    return parser


if __name__ == "__main__":
    args = arguments().parse_args()
    fit = JointLikelihood(args.binary, args.planck, args.supernova,
                          refined=args.refined, linear=args.linear, free_lowz=args.free_lowz)
    for model in START:
        prediction, info = fit.theory(model, start(model))
        print(model,"blocks",fit.scores(prediction,1.),"drag,z*,matter,q0,early",info,flush=True)
