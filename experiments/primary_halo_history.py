"""Fixed-cosmology sensitivity of primary spectra to the halo growth history."""
import argparse
from pathlib import Path

import numpy as np

from experiments.primary_planck import PrimaryPlanck, archives
from experiments.primary_transfer import lensed_spectra
from experiments.primordial_growth import class_inputs


def inputs_for(model):
    inputs = class_inputs("vacuum" if model == "cpl" else model)
    if model == "cpl":
        inputs.update(h=.67418036, omega_b=.0224302071, omega_cdm=.119116849,
                      Omega_Lambda=0, w0_fld=-.81951008, wa_fld=-.64598131, use_ppf="yes")
    inputs.update({"output": "tCl,pCl,lCl", "lensing": "yes", "format": "camb",
                   "l_max_scalars": 2508, "tau_reio": .0543, "non linear": "hmcode",
                   "hmcode_version": "2016", "feedback_model": "emu_dmonly"})
    return inputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("corrected", type=Path)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    likelihood = PrimaryPlanck(archives(args.directory))

    def bands(binary, inputs):
        spectra = lensed_spectra(binary.resolve(), inputs)
        return likelihood.bandpowers(*spectra)

    def norm(first, second):
        whitened = likelihood.whiten_bands(first-second)
        return whitened @ whitened

    for model in ("vacuum", "cpl", "lapse"):
        inputs = inputs_for(model)
        legacy = bands(args.baseline, inputs)
        corrected = bands(args.corrected, inputs)
        print(model, "squared change", norm(legacy, corrected), flush=True)
        if model != "lapse":
            np.testing.assert_array_equal(legacy, corrected)
        else:
            linear = bands(args.corrected, {k:v for k,v in inputs.items()
                           if k not in ("non linear", "hmcode_version", "feedback_model")})
            print("linear Weyl remapping vs baseline and corrected squared changes",
                  norm(linear, legacy), norm(linear, corrected), flush=True)


if __name__ == "__main__":
    main()
