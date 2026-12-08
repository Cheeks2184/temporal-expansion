"""Cold-matter + baryon rms from a patched CLASS v3.3.4 linear power spectrum."""
import argparse
from math import cos, exp, log, pi, sin, sqrt
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


def rms(path, min_k=0.):
    # CLASS native files give k in h/Mpc and linear P in (Mpc/h)^3.
    previous = None
    variance = 0.
    for line in path.read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        k, power = map(float, line.split())
        x = 8*k
        window = 1-x*x/10 if x < .01 else 3*(sin(x)-x*cos(x))/x**3
        sample = k**3*power*window**2/(2*pi**2)
        if previous and k > min_k:
            left = max(previous[0], min_k)
            fraction = log(left/previous[0])/log(k/previous[0])
            left_sample = previous[1]+fraction*(sample-previous[1])
            variance += .5*(sample+left_sample)*log(k/left)
        previous = (k, sample)
    return sqrt(variance)


def class_inputs(model):
    if model not in ("lapse", "vacuum"):
        raise ValueError("Unknown frozen cosmology")
    h, baryon, cold = ((.66824149, .0225531783, .1174184) if model == "lapse"
                       else (.68316567, .0225157584, .117866435))
    inputs = {"h": h, "omega_b": baryon, "omega_cdm": cold,
              "T_cmb": 2.7255, "N_ncdm": 1, "m_ncdm": .06,
              "T_ncdm": .71611, "N_ur": 3.046-(.71611/(4/11)**(1/3))**4,
              "A_s": 2.1e-9, "n_s": .965, "k_pivot": .05,
              "recombination": "RECFAST", "YHe": .245, "headers": "yes"}
    if model == "lapse":
        inputs.update(Omega_Lambda=0, fluid_equation_of_state="logistic_lapse",
                      lapse_y0=.61795352, lapse_kappa=6., use_ppf="no")
    return inputs


def run_class(binary, directory, inputs):
    ini = Path(directory)/"theory.ini"
    ini.write_text("".join(f"{k} = {v}\n" for k, v in inputs.items()))
    result = subprocess.run([str(binary), str(ini)], cwd=directory, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(result.stdout)
    return result.stdout


def measure_spectra(binary, model, gauge, fine, measure, extra_inputs=None):
    step = .005 if fine else .01
    zs = [0., 1.51*exp(-step)-1, .51, 1.51*exp(step)-1]
    with TemporaryDirectory(prefix="temporal-power-") as tmp:
        inputs = class_inputs(model)
        inputs.update({"output": "mPk", "root": Path(tmp)/"spectrum_", "gauge": gauge,
                       "z_pk": ",".join(map(str, zs)), "P_k_max_h/Mpc": 10 if fine else 5,
                       "k_per_decade_for_pk": 90 if fine else 45,
                       "k_per_decade_for_bao": 120 if fine else 90,
                       "tol_perturbations_integration": 1e-6})
        inputs.update(extra_inputs or {})
        run_class(binary, tmp, inputs)
        sigmas = []
        for index, z in enumerate(zs, start=1):
            matches = list(Path(tmp).glob(f"spectrum_*z{index}_pk_cb.dat"))
            if len(matches) != 1:
                raise RuntimeError(f"Missing unique linear cb spectrum for z={z}")
            header = matches[0].read_text().splitlines()[0]
            if abs(float(header.split("z=")[1].split()[0]) - z) > 1e-5:
                raise ValueError(f"Unexpected spectrum redshift {header}")
            sigmas.append(measure(matches[0]))
    return sigmas, step


def prediction(binary, model, gauge="synchronous", fine=False):
    sigmas, step = measure_spectra(binary, model, gauge, fine, rms)
    derivative = (sigmas[1] - sigmas[3])/(2*step)
    return sigmas[0], sigmas[2], derivative, derivative/sigmas[0]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    args = parser.parse_args()
    for model in ("vacuum", "lapse"):
        runs = []
        for gauge, fine in (("synchronous", False), ("synchronous", True), ("newtonian", True)):
            values = prediction(args.binary.resolve(), model, gauge, fine)
            print(model, gauge, "fine" if fine else "nominal", *values, flush=True)
            if runs:
                assert max(abs(x/y-1) for x,y in zip(values,runs[0])) < .002
            runs.append(values)
