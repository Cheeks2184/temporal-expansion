"""Time-dependent pressureless two-wave response with measured linear histories."""
import argparse
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

from camb import bbn
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

from experiments.class_columns import class_columns
from experiments.primordial_growth import run_class
from experiments.restricted_primary_entropy import nominal_inputs


WAVES = np.array([.02, .10])
FINAL = np.log(.8)


def raw_transfers(binary, model, waves):
    """Read signed, synchronous species transfers at the supplied physical wavenumbers."""
    pars = nominal_inputs(model)
    ob, oc = pars["omega_b"], pars["omega_cdm"]
    pars["YHe"] = bbn.get_predictor("PArthENoPE_880.2_standard.dat").Y_He(ob, .002)
    n = np.linspace(-np.log(50.), FINAL, 65)
    redshifts = np.expm1(-n)
    with TemporaryDirectory(prefix="te-cold-modes-") as tmp:
        root = Path(tmp)
        pars.update(root=root/"linear_", output="mPk,dTk", gauge="synchronous",
                    matter_source_in_current_gauge="yes", helium_fullreio_width=.4,
                    k_per_decade_for_pk=180, k_per_decade_for_bao=180,
                    tol_perturbations_integration=1e-7, k_step_sub=.025)
        pars.update({"P_k_max_1/Mpc": .4, "write background": "yes"})
        # CLASS has a finite input-string length. Split files into batches while
        # preserving the same transfer settings and slice order in each batch.
        density = []
        for batch in np.array_split(redshifts, 3):
            pars["z_pk"] = ",".join(f"{z:.9f}" for z in batch)
            run_class(binary, tmp, pars)
            for index, z in enumerate(batch, 1):
                path, = root.glob(f"*z{index}_tk.dat")
                with path.open() as stream:
                    reported = float(stream.readline().split("z=")[1])
                if abs(reported-z) > 5e-5:
                    raise ValueError(f"Unexpected transfer redshift {reported} for {z}")
                k, baryon, cdm = class_columns(path, ["k (h/Mpc)", "d_b", "d_cdm"])
                k *= pars["h"]
                if not (k[0] < min(waves) <= max(waves) < k[-1]):
                    raise ValueError("Input transfer does not cover both waves")
                cold = (ob*baryon + oc*cdm)/(ob+oc)
                density.append([CubicSpline(np.log(k), field)(np.log(waves))
                                for field in (cold, baryon, cdm)])
            # CLASS can choose a new output prefix on rerun. Each batch owns
            # only its temporary output files; save background from the last.
            files = list(root.glob("*background.dat"))
            zbg, h, rb, rc = class_columns(files[0], ["z", "H [1/Mpc]", "(.)rho_b", "(.)rho_cdm"])
            for path in root.glob("linear_*"):
                path.unlink()
    nbg = -np.log1p(zbg)
    log_h = CubicSpline(nbg, np.log(h))
    gravity = CubicSpline(nbg, 1.5*(rb+rc)/h**2)
    return n, np.asarray(density), ob/(ob+oc), lambda x: 2+log_h(x, 1), gravity


def transfer(binary, model):
    n, fields, _, drag, gravity = raw_transfers(binary, model, WAVES)
    cold = fields[:, 0]
    return n, cold/cold[-1], drag, gravity


def component_transfer(binary, model, waves):
    n, fields, fraction, drag, gravity = raw_transfers(binary, model, waves)
    # All species refer to one unit of final total cold contrast at each k.
    return n, fields[:, 1:]/fields[-1, 0], fraction, drag, gravity


def growth_history(n, density):
    # Log growth is exactly linear in log(a) for an EdS growing mode.
    if np.any(density <= 0):
        raise ValueError("Growth history must retain its sign relative to the final epoch")
    curve = CubicSpline(n, np.log(density))

    def evaluate(x, derivative):
        value = np.exp(curve(x))
        return value if derivative == 0 else value*curve(x, 1)

    return evaluate


def kernel(mu, growth, drag, gravity, z_start):
    p, q = WAVES
    alpha_p, alpha_q = 1+mu*q/p, 1+mu*p/q
    beta = mu*(p/q+q/p+2*mu)/2
    eds = 5/7 + mu*(p/q+q/p)/2 + 2*mu*mu/7
    start = -np.log1p(z_start)

    def sources(x):
        dp, dq = growth(x, 0)
        vp, vq = growth(x, 1)
        flux = (alpha_p*vp*dq + alpha_q*vq*dp)/2
        return dp*dq, vp*dq+vq*dp, flux, beta*vp*vq

    def rhs(x, state):
        density, velocity, response, response_v = state
        prod, _, flux, convection = sources(x)
        friction, poisson = drag(x), gravity(x)
        return (velocity+flux, -friction*velocity+poisson*density+convection,
                response_v, -friction*response_v+poisson*response+prod)

    prod, derivative, flux, _ = sources(start)
    launch = [eds*prod, eds*derivative-flux, 0., 0.]
    solution = solve_ivp(rhs, (start, FINAL), launch, method="DOP853",
                         rtol=2e-10, atol=2e-13, max_step=.04)
    if not solution.success:
        raise ArithmeticError(solution.message)
    actual, _, response, _ = solution.y[:, -1]
    if response <= 0:
        raise ArithmeticError("Positive forcing must have positive terminal response")
    return actual, eds, response


def run(binary):
    for model in ("vacuum", "lapse"):
        n, density, drag, gravity = transfer(binary, model)
        for mu in (-.5, 0., .5):
            rows = []
            for stride in (2, 1):
                growth = growth_history(n[::stride], density[::stride])
                eds_growth = growth_history(n[::stride], np.repeat(np.exp(n[::stride,None]-FINAL), 2, axis=1))
                # Analytic EdS growth tests the ODE. Also test the sampled
                # histories and report the interpolation error independently.
                def analytic(x, derivative):
                    return np.full(2, np.exp(x-FINAL))
                exact, eds, _ = kernel(mu, analytic, lambda x: .5, lambda x: 1.5, 49)
                if abs(exact-eds) >= 1e-7:
                    raise ArithmeticError("EdS kernel control failed")
                sampled, _, _ = kernel(mu, eds_growth, lambda x: .5, lambda x: 1.5, 49)
                if abs(sampled-eds) >= 1e-7:
                    raise ArithmeticError("Sampled EdS kernel control failed")
                early, _, response = kernel(mu, growth, drag, gravity, 49)
                later, _, _ = kernel(mu, growth, drag, gravity, 24)
                rows.append((early, later, response, abs(sampled-eds)))
            early, later, response, eds_drift = rows[-1]
            drift = max(abs(early-rows[0][0]), abs(later-rows[0][1]))
            if drift >= .0001:
                raise ArithmeticError(f"Cold-kernel refinement failed at {model}, {mu}: {drift}")
            for amp in (.1, .2):
                diff = amp*abs(early-eds)
                sensitivity = amp*abs(early-later)
                yield dict(model=model, mu=mu, amplitude=amp, eds=eds, kernel49=early,
                           kernel24=later, resolution_drift=drift, eds_sample33=rows[0][3],
                           eds_sample65=eds_drift, eds_analytic_error=abs(exact-eds),
                           shortcut_error=diff, launch_error=sensitivity,
                           response=response, epsilon_remaining=max(0., .0025-diff-sensitivity)/(amp*response))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = list(run(args.binary.resolve()))
    for model in ("vacuum", "lapse"):
        cases = [r for r in rows if r["model"] == model]
        shortcut = max(r["shortcut_error"] for r in cases)
        launch = max(r["launch_error"] for r in cases)
        print(model, "max shortcut and launch fractions", shortcut, launch,
              "PASS" if max(shortcut, launch) < .0025 else "MISS")
    with args.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
