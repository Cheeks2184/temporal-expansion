"""Resolution bound for the two PR3 histories at the registered BC03 age pivots."""
import argparse
import csv
import hashlib
import json
from math import hypot, isclose, sqrt
from pathlib import Path

from experiments.restricted_redshift_drift import FITS, OMEGA_NU, expansion_rate

TABLE_SHA256 = "32ce92caf251cb60a7a837c71f1856bea2b44fa5c1041f85410d11cb8164da98"


def neutrino_error(params, z):
    """Bound the change of H(z) when the present massive density is kept fixed."""
    # sqrt(1+x) <= 1+x/2, with <p²>/T² = 15 zeta(5)/zeta(3) < 13.
    # Round the thermal momentum to mass ratio upwards for the archived species.
    scale = 1 + z
    kinetic_fraction = 6.5 * (.003 * scale)**2
    return 50 * OMEGA_NU * scale**1.5 * kinetic_fraction / sqrt(params[1] + params[2])


def evaluate(table):
    raw = table.read_bytes()
    if hashlib.sha256(raw).hexdigest() != TABLE_SHA256:
        raise ValueError("BC03 table differs from the registered release")
    rows = csv.reader(line for line in raw.decode().splitlines() if line and not line.startswith("#"))
    params = json.loads(FITS.read_text())["sets"]["refined"]["models"]
    vacuum = params["vacuum"]["params"]
    induced = params["induced"]["params"]
    y0 = induced[6]
    for endpoint, y in ((vacuum, 1.), (induced, y0)):
        assert isclose(expansion_rate(endpoint, y, 0), 100 * endpoint[0], rel_tol=1e-14)

    # Only positions and uncertainty columns enter this bound.
    redshifts, contrasts, diagonal, thermal = [], [], [], []
    for row in rows:
        z, total, stat = map(float, (row[0], row[2], row[3]))
        assert total >= stat > 0 and (not redshifts or z > redshifts[-1])
        delta = expansion_rate(induced, y0, z) - expansion_rate(vacuum, 1., z)
        redshifts.append(z)
        contrasts.append(delta / stat)
        diagonal.append(delta / total)
        thermal.append((neutrino_error(vacuum, z) + neutrino_error(induced, z)) / stat)
    assert len(redshifts) == 15
    upper = hypot(*contrasts)
    peak = max(range(len(redshifts)), key=lambda i: abs(contrasts[i]))
    print("rows, z range", len(redshifts), redshifts[0], redshifts[-1])
    print("statistical upper bound", upper, "published diagonal bound", hypot(*diagonal))
    print("largest |difference|/stat, z", abs(contrasts[peak]), redshifts[peak])
    print("thermal correction norm bound", hypot(*thermal))
    print("minimum uniform precision gain for three, including thermal bound", 3 / (upper + hypot(*thermal)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path)
    evaluate(parser.parse_args().table)
