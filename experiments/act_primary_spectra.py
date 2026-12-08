"""Generate ACT DR6 transfer spectra at the archived PR3 joint-fit cosmologies."""
import argparse
import json
from hashlib import file_digest
from pathlib import Path

from camb import bbn
import numpy as np

from experiments.primary_joint import spectrum_inputs
from experiments.primary_transfer import REFINED, lensed_spectra


def generate(binary, directory, lmax, precisions):
    data = Path(__file__).resolve().parents[1]/"data"/"primary-fits.json"
    saved = json.loads(data.read_text())
    with binary.open("rb") as stream:
        if file_digest(stream, "sha256").hexdigest() != saved["nominal_binary_sha256"]:
            raise ValueError("CLASS binary differs from the registered training fit")
    directory.mkdir(parents=True, exist_ok=True)
    helium = bbn.get_predictor("PArthENoPE_880.2_standard.dat")
    for precision, settings in (("nominal", {}), ("refined", REFINED)):
        if precision not in precisions:
            continue
        for model in ("vacuum", "lapse", "cpl"):
            # The trailing gain belongs to Planck and never enters the sky.
            point = saved["sets"]["nominal"]["models"][model]["params"][:-1]
            inputs = spectrum_inputs(model, point, helium)
            inputs.update(settings, l_max_scalars=lmax)
            tt, te, ee = lensed_spectra(binary.resolve(), inputs)
            target = directory/f"{precision}-{model}.npz"
            temporary = target.with_suffix(".partial.npz")
            np.savez(temporary, tt=tt, te=te, ee=ee)
            temporary.replace(target)
            print(precision, model, len(tt)-1, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--lmax", type=int, default=9001)
    parser.add_argument("--precision", nargs="+", choices=("nominal", "refined"),
                        default=("nominal", "refined"))
    args = parser.parse_args()
    generate(args.binary, args.directory, args.lmax, args.precision)
