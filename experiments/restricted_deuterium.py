"""Transfer the two archived baryon densities through pinned CAMB BBN tables."""
import hashlib
import json
from pathlib import Path

from camb import bbn

FITS = Path(__file__).resolve().parents[1] / "data/induced-primary-fits.json"
TABLES = (
    ("PArthENoPE_880.2_standard.dat", "ombh2",
     "99e82051a70b8a73eed112959a5bf42bc1ea9e0e08860d65ae75fe97ce09b187"),
    ("PRIMAT_Yp_DH_ErrorMC_2024.dat", "Ombh2",
     "dd70d7fa970a43277927be277c57f2c20a84818f2283d15d29504a098f44919e"),
)


def transfer():
    trained = json.loads(FITS.read_text())["sets"]["refined"]["models"]
    densities = {name: trained[name]["params"][1] for name in ("vacuum", "induced")}
    for name, column, checksum in TABLES:
        path = Path(bbn.__file__).parent / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != checksum:
            raise ValueError(f"BBN release mismatch for {name}")
        network = bbn.BBN_table_interpolator(str(path), function_of=(column, "DeltaN"))
        for delta_n in (0.002, 0.0):
            print(name, "DeltaN", delta_n)
            abundances = []
            for model, density in densities.items():
                value = float(network.DH(density, delta_n)) * 1e5
                error = None
                if "sig(D/H)" in network.interpolators:
                    error = float(network.get("sig(D/H)", density, delta_n)) * 1e5
                abundances.append(value)
                print(model, f"omega_b={density:.9f}  1e5 D/H={value:.7f}  grid sigma={error}")
            print(f"Point separation / observational error = {abs(abundances[1] - abundances[0]) / 0.030:.6f}")


if __name__ == "__main__":
    transfer()
