"""Reproduce the registered cluster shell geometry from upstream redshifts only."""

import hashlib
import json
import math
from pathlib import Path
import sys

from .local_current import midpoint_integral
from .restricted_redshift_drift import FITS, expansion_rate

MANIFEST = FITS.parent / "restricted-cluster-inputs.json"


def catalog_redshifts(catalog, expected):
    data = catalog.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError("The gas-fraction catalog differs from the registered release")
    header, *rows = data.decode().splitlines()
    clusters = [(fields[0], float(fields[1])) for row in rows if (fields := row.split())]
    if int(header) != len(clusters) or len({name for name, _ in clusters}) != len(clusters):
        raise ValueError("Unexpected cluster count or repeated identifier")
    return clusters


def shell_factor(params, y0, z, panels):
    def hubble(redshift):
        return expansion_rate(params, y0, redshift)

    distance = midpoint_integral(lambda x: 299792.458 / hubble(x), 0, z, panels) / (1 + z)
    # Upstream X-ray conversion and radius correction with common plasma composition,
    # zero mass slope, and radial gas-fraction index fixed to its prior center.
    return -1.5 * math.log(distance) + 0.390 * math.log(distance * hubble(z))


def geometry(catalog):
    manifest = json.loads(MANIFEST.read_text())
    clusters = catalog_redshifts(catalog, manifest["files"]["data/fgas.dat"]["sha256"])
    models = json.loads(FITS.read_text())["sets"]["refined"]["models"]
    vacuum, rolling = (models[name]["params"] for name in ("vacuum", "induced"))
    log_contrasts = []
    largest_change = 0
    for name, z in clusters:
        low, high = (
            shell_factor(rolling, rolling[6], z, panels) - shell_factor(vacuum, 1, z, panels)
            for panels in (2048, 4096)
        )
        log_contrasts.append((high, name, z))
        largest_change = max(largest_change, abs(high - low))
    return min(log_contrasts), max(log_contrasts), largest_change


if __name__ == "__main__":
    low, high, change = geometry(Path(sys.argv[1]))
    print("minimum and maximum log shell contrasts", low, high)
    print("centered radius", (high[0] - low[0]) / 2)
    print("largest quadrature change", change)
