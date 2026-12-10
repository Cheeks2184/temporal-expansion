"""Information in a common band-limited three-component velocity measurement."""

import argparse
from math import ceil, inf, log1p
from pathlib import Path
import re
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import quad
from scipy.special import rel_entr
from scipy.stats import chi2

from experiments.primordial_growth import run_class
from experiments.restricted_primary_entropy import nominal_inputs


BAND = (0.005, 0.08)  # physical inverse Mpc
SIZE = 0.05
LIGHT_SPEED = 299792.458  # km/s


def spectrum(binary, model, fine):
    params = nominal_inputs(model)
    with TemporaryDirectory(prefix="te-bulk-flow-") as tmp:
        params.update(root=Path(tmp) / "flow_", gauge="newtonian", output="vTk",
                      z_pk=0.03, k_per_decade_for_pk=120 if fine else 60,
                      k_per_decade_for_bao=180 if fine else 90)
        params["P_k_max_1/Mpc"] = 0.16 if fine else 0.12
        run_class(binary, tmp, params)
        path, = Path(tmp).glob("*tk.dat")
        with path.open() as stream:
            header = next(line for line in stream if "1:k" in line)
        columns = dict((name, int(i)-1) for i, name in re.findall(r"(\d+):([^\s]+)", header))
        kh, baryon, cold = np.loadtxt(path, unpack=True, usecols=(0, columns["t_b"], columns["t_cdm"]))
    k = kh * params["h"]
    if k[0] > BAND[0] or k[-1] < BAND[1] or np.any(np.diff(k) <= 0):
        raise ValueError("Transfer output does not cover the physical band")
    theta = (params["omega_b"]*baryon + params["omega_cdm"]*cold)/(params["omega_b"] + params["omega_cdm"])
    # P_v is the power of the longitudinal speed, before angular projection.
    primordial = 2*np.pi**2 * params["A_s"] * (k/params["k_pivot"])**(params["n_s"]-1) / k**3
    power = primordial * (LIGHT_SPEED * theta/k)**2
    if not np.all(np.isfinite(power) & (power > 0)):
        raise ArithmeticError("Invalid velocity power")
    return np.log(k), np.log(power)


def binary_kl(p, q):
    return rel_entr(p, q) + rel_entr(1-p, 1-q)


def variance_cost(ratio):
    return 0.5 * (ratio-1-log1p(ratio-1))


def information_limits(ratio):
    # Shared Gaussian noise can move a generalized eigenvalue toward unity.
    ends = np.array([min(1., ratio.min()), max(1., ratio.max())])
    forward = max(variance_cost(x) for x in ends)
    reverse = max(variance_cost(1/x) for x in ends)
    if forward == 0 or reverse == 0:
        return SIZE, inf
    # A decision is itself a Bernoulli observation. Invert data processing in
    # both directions, retaining the upper (conservative) bisection endpoint.
    lower, upper = SIZE, 1.
    for _ in range(55):
        mid = (lower + upper)/2
        if binary_kl(mid, SIZE) <= 3*forward and binary_kl(SIZE, mid) <= 3*reverse:
            lower = mid
        else:
            upper = mid
    rank = ceil(max(binary_kl(0.5, SIZE)/forward, binary_kl(SIZE, 0.5)/reverse))
    return upper, rank


def rms(logk, logpower):
    # The angular integral of k_i^2/k^2 is 1/3; W is squared in the covariance.
    def integrand(x):
        return np.exp(3*x + np.interp(x, logk, logpower) - (np.exp(x)*100)**2)
    variance = quad(integrand, logk[0], logk[-1], points=logk[1:-1],
                    limit=len(logk)+2, epsabs=0, epsrel=1e-8)[0] / (6*np.pi**2)
    return np.sqrt(variance)


def compare(rolling, vacuum):
    all_knots = np.unique(np.concatenate((rolling[0], vacuum[0])))
    low, high = np.log(BAND)
    grid = np.r_[low, all_knots[(all_knots > low) & (all_knots < high)], high]
    log_r, log_v = [np.interp(grid, x, y) for x, y in (rolling, vacuum)]
    ratio = np.exp(log_r-log_v)
    ceiling, rank = information_limits(ratio)
    sr, sv = rms(grid, log_r), rms(grid, log_v)
    variance_ratio = (sr/sv)**2
    if sr == sv:
        power = SIZE
    elif sr > sv:
        power = chi2.sf(chi2.isf(SIZE, 3)/variance_ratio, 3)
    else:
        power = chi2.cdf(chi2.ppf(SIZE, 3)/variance_ratio, 3)
    if power > ceiling + 1e-12:
        raise ArithmeticError("Attainable power exceeds information bound")
    return np.array([ratio.min(), ratio.max(), sr, sv, power, ceiling, rank])


def run(binary):
    prior = None
    for fine in (False, True):
        vacuum = spectrum(binary, "vacuum", fine)
        if not np.array_equal(compare(vacuum, vacuum)[4:], [SIZE, SIZE, inf]):
            raise ArithmeticError("Identical-input null failed")
        values = compare(spectrum(binary, "lapse", fine), vacuum)
        print("fine" if fine else "coarse", "min/max P ratio, rms rolling/vacuum [km/s],",
              "Gaussian-window power, rank-3 power ceiling, minimum necessary rank:", values)
        if prior is not None:
            if (max(abs(values[:2]-prior[:2])) >= 0.002 or
                    max(abs(values[2:4]/prior[2:4]-1)) >= 0.005 or
                    (values[5] < 0.5) != (prior[5] < 0.5)):
                raise ArithmeticError("Registered refinement failed")
        prior = values


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_binary", type=Path)
    run(parser.parse_args().class_binary.resolve())
