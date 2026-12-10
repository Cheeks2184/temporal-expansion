"""KL ceiling from a shared primordial field for the DESI DR1 FP sample design."""

import argparse
from hashlib import sha256
from pathlib import Path
import re
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import trapezoid
from scipy.optimize import brentq
from scipy.special import spherical_jn

from experiments.primordial_growth import run_class
from experiments.restricted_primary_entropy import nominal_inputs
from experiments.velocity_covariance_reach import BAND, LIGHT_SPEED, SIZE, binary_kl


def design_rows(path):
    if sha256(path.read_bytes()).hexdigest() != "995ff93bf80922ec652f6d1b803907f264ca50977d85d235f47a3ecf828c0788":
        raise ValueError("Unexpected Fundamental Plane figure product")
    rows = np.load(path, mmap_mode="r", allow_pickle=False)
    if rows.shape != (73822, 5) or rows.dtype != "<f4" or not rows.flags.f_contiguous:
        raise ValueError("Unknown FP release schema")
    # Only these two columns enter the registered design. No distance ratio is read.
    redshift, error = rows[:, 3].astype(float), rows[:, 4].astype(float)
    valid = np.isfinite(redshift) & np.isfinite(error) & (error > 0)
    keep = valid & (redshift >= 0.01) & (redshift <= 0.1)
    # Independent catalogue description (Lai et al. section 2.1): 73822 FP
    # galaxies, 0.01--0.1, mean log-distance uncertainty 0.12 (rounded).
    if not keep.all() or abs(error.mean()-0.12) > 0.005:
        raise ValueError("Proposed source columns fail the published FP count, redshift or error check")
    print("total, finite positive-error, eligible", len(redshift), valid.sum(), keep.sum())
    print("eligible z range", redshift[keep].min(), redshift[keep].max(),
          "log distance error range", error[keep].min(), error[keep].max())
    return redshift[keep], error[keep]


def signal(binary, model, zgrid, kgrid, fine):
    params = nominal_inputs(model)
    with TemporaryDirectory(prefix="te-pv-design-") as tmp:
        params.update(root=Path(tmp)/"pv_", gauge="newtonian", output="vTk",
                      write_background="yes", z_pk=",".join(f"{z:.12g}" for z in zgrid),
                      k_per_decade_for_pk=120 if fine else 60,
                      k_per_decade_for_bao=180 if fine else 90)
        params["P_k_max_1/Mpc"] = 0.16 if fine else 0.12
        run_class(binary, tmp, params)
        bg_path, = Path(tmp).glob("*background.dat")
        with bg_path.open() as stream:
            header = next(line for line in stream if "1:z" in line)
        cols = {name.strip(): int(index)-1 for index, name in re.findall(
            r"(\d+):(.+?)(?=\s+\d+:|\s*$)", header)}
        z, H, chi = np.loadtxt(bg_path, unpack=True, usecols=[cols[s] for s in ("z","H [1/Mpc]","comov. dist.")])
        if np.any(np.diff(z) >= 0) or z[-1] > zgrid[0] or z[0] < zgrid[-1]:
            raise ValueError("Incomplete redshift coverage")
        pivot_distance = np.interp(0.05, z[::-1], chi[::-1])
        chi = np.interp(zgrid, z[::-1], chi[::-1])
        H = LIGHT_SPEED*np.interp(zgrid, z[::-1], H[::-1])
        response = (1+zgrid)/(np.log(10)*H*chi)
        amplitudes = []
        for i, z in enumerate(zgrid, 1):
            path, = Path(tmp).glob(f"*z{i}_tk.dat")
            with path.open() as stream:
                line = stream.readline()
                if abs(float(line.partition("redshift z=")[2])-z) > 1e-7:
                    raise ValueError(f"Unexpected transfer redshift: {line}")
                names = re.findall(r"\d+:([^\s]+)", next(line for line in stream if "1:k" in line))
            kh, baryon, cold = np.loadtxt(path, unpack=True, usecols=(0,names.index("t_b"),names.index("t_cdm")))
            k = kh*params["h"]
            if k[0] > kgrid[0] or k[-1] < kgrid[-1] or np.any(np.diff(k) <= 0):
                raise ValueError("Incomplete k support")
            theta = ((params["omega_b"]*baryon + params["omega_cdm"]*cold)
                     / (params["omega_b"] + params["omega_cdm"]))
            speed = LIGHT_SPEED*theta/k*np.sqrt(params["A_s"]*(k/params["k_pivot"])**(params["n_s"]-1))
            # Retain the primordial transfer sign; no absolute-value power interpolation.
            amplitudes.append(response[i-1]*np.interp(np.log(kgrid), np.log(k), speed))
    return np.asarray(amplitudes), chi, pivot_distance


def budget(signal_r, signal_v, zgrid, kgrid, z, error, dilation=0.):
    amp_r, pos_r, _ = signal_r
    amp_v, pos_v, _ = signal_v
    # A change in the joint coupling of the *latent* fields leaves both
    # predicted catalogue laws fixed. The square root implements the change of
    # white-noise measure per logarithmic wavenumber for the rolling field.
    coordinate = np.log(kgrid/kgrid[0])
    width = coordinate[-1]
    angle = np.pi*coordinate/width
    mapped_k = kgrid*np.exp(dilation*np.sin(angle)**2)
    if np.pi*abs(dilation) >= width:
        raise ValueError("Radial map is not guaranteed to be monotone")
    jacobian = 1 + dilation*np.pi/width*np.sin(2*angle)
    if dilation:
        transformed = np.array([np.interp(np.log(mapped_k), np.log(kgrid), row) for row in amp_r])
        transformed *= np.sqrt(jacobian)
        variance_error = np.max(abs(trapezoid(transformed**2, coordinate, axis=1)
                                    / trapezoid(amp_r**2, coordinate, axis=1) - 1))
        print("dilation, minimum Jacobian, self-variance drift", dilation, jacobian.min(), variance_error)
        if variance_error >= 0.002:
            raise ArithmeticError("Marginal variance preservation check failed")
        amp_r = transformed
    phase = abs(pos_r[:, None]*mapped_k - pos_v[:, None]*kgrid)
    # j0-2j2 is the angular covariance of radial projections relative to zero lag.
    # The series avoids subtracting two almost identical floats near the origin.
    one_minus = np.where(phase < 0.01, 3*phase**2/10-phase**4/56+phase**6/2160,
                         1-spherical_jn(0,phase)+2*spherical_jn(2,phase))
    amplitude_term = (amp_r-amp_v)**2
    totals = []
    for integrand in (amplitude_term + 2*amp_r*amp_v*one_minus, amplitude_term):
        if not np.all(np.isfinite(integrand) & (integrand >= 0)):
            raise ArithmeticError("Invalid squared coupled difference")
        one_row = trapezoid(integrand, np.log(kgrid), axis=1)/6
        totals.append(np.sum(np.interp(z,zgrid,one_row)/error**2))
    return np.array(totals)


def ceiling(cost):
    if cost == 0:
        return SIZE
    return brentq(lambda p: max(binary_kl(p, SIZE), binary_kl(SIZE, p)) - cost, SIZE, 1.)


def run(binary, path, dilated):
    z, error = design_rows(path)
    prior = None
    previous_dilated = None
    for fine in (False, True):
        kgrid = np.geomspace(*BAND, 513 if fine else 257)
        zgrid = np.linspace(0.01,0.1,33 if fine else 17)
        vac = signal(binary, "vacuum", zgrid, kgrid, fine)
        roll = signal(binary, "lapse", zgrid, kgrid, fine)
        if np.any(budget(vac,vac,zgrid,kgrid,z,error) != 0) or ceiling(0) != SIZE:
            raise ArithmeticError("Identical-input control failed")
        kl = budget(roll,vac,zgrid,kgrid,z,error)
        power = np.array([ceiling(cost) for cost in kl])
        print("fine" if fine else "coarse", "full/light-cone and common-position KL", kl,
              "power ceilings",power,flush=True)
        if prior is not None:
            old_kl, old_power = prior
            if abs(kl[0]/old_kl[0]-1) >= 0.02 or abs(min(power)-min(old_power)) >= 0.005:
                raise ArithmeticError("Registered refinement failed")
            print("registered full covariance discrimination ceiling below 50% on both grids",
                  bool(max(old_power[0], power[0])<0.5))
        if dilated:
            if budget(vac, vac, zgrid, kgrid, z, error, np.log(vac[2]/vac[2]))[0] != 0:
                raise ArithmeticError("Dilated equal-input control failed")
            expected = 0.98057444 if fine else 0.98082776
            if abs(kl[0]-expected) > 1e-5:
                raise ArithmeticError("Fixed-k reference was not recovered")
            warped = budget(roll, vac, zgrid, kgrid, z, error, np.log(vac[2]/roll[2]))[0]
            upper = ceiling(warped)
            print("radially coupled KL and power ceiling", warped, upper, flush=True)
            if previous_dilated is not None:
                old_kl, old_upper = previous_dilated
                if abs(warped/old_kl-1) >= 0.02 or abs(upper-old_upper) >= 0.005:
                    raise ArithmeticError("Registered radial refinement failed")
                print("radially coupled ceiling below 50% on both grids", max(upper,old_upper)<0.5)
            previous_dilated = warped, upper
        prior = kl, power


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_binary", type=Path)
    parser.add_argument("fp_figure_file", type=Path)
    parser.add_argument("--dilated", action="store_true")
    args = parser.parse_args()
    run(args.class_binary.resolve(), args.fp_figure_file, args.dilated)
