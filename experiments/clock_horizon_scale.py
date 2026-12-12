"""Launch only. No spin, time extrapolation or plasma likelihood."""
import hashlib
import json
from math import isclose, pi
from pathlib import Path

YEAR = 365.25 * 86400
C = 299792458
GM = 1.3271244e20
MPC = 1e6 * 648000 * 149597870700 / pi


def flux(mass, hubble, g):
    """Coefficient per unit Omega_dark, solar masses per Julian year."""
    crossing = 2 * GM * mass / C**3
    exponent = 3 * hubble * crossing * (1 - g) / g**1.5
    rate = mass * exponent * hubble * YEAR
    # Geometric length accreted per light travel length, then convert to mass.
    length = 2 * GM * mass / C**2
    rho = 3 * (hubble / C)**2 / (8 * pi)
    direct = 4 * pi * length**2 * rho * (1 - g) / g**1.5 * C**3 * YEAR / GM
    assert isclose(rate, direct, rel_tol=1e-13)
    return exponent, rate


def main():
    raw = (Path(__file__).resolve().parents[1] / 'data/induced-primary-fits.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '7ae8ed8ad8eb5ea3c0c4bf51be48c2296ab97185c49b539f477a675f0082c7f7'
    p = json.loads(raw)['sets']['refined']['models']['induced']['params']
    hubble, g = 1e5 * p[0] / MPC, p[6]
    print('H/s^-1, g', hubble, g)
    for name, masses, proxy in [('M87', (5.6e9, 6.5e9, 7.4e9), 3e-4),
                                ('SgrA', (3.4e6, 4e6, 5.1e6), 5e-9)]:
        for mass in masses:
            exponent, rate = flux(mass, hubble, g)
            print(name, mass, exponent, rate, rate/proxy)
            assert flux(mass, hubble, 1) == (0, 0)
            assert 0 < exponent < .01
            if name == 'M87':
                assert rate < .01 * proxy


if __name__ == '__main__':
    main()
