"""Frozen-patch d-wave scale and cb growth weight at the corresponding horizons."""
import argparse
from math import pi, sqrt
from pathlib import Path

from experiments.primordial_growth import measure_spectra, rms

H100_EV = 2.13312e-33
MPL_EV = 2.435e27
INV_MPC_EV = 6.39493e-30
HUBBLE_H = .66824149
Y0 = .61795352
OMEGA_CB = .0225531783+.1174184  # physical densities omega_i = Omega_i h^2
OMEGA_RAD = 2.47298e-5*(1+(7/8)*(4/11)**(4/3)*3.046)
OMEGA_X = .305895  # flat late closure including one massive neutrino


def local_scales(a):
    # The massive neutrino is relativistic at both crossing epochs (~10^-5).
    tail = (1-Y0)*a**18
    den = Y0+tail
    density = OMEGA_X*den**(-1/6)
    c2 = Y0/(5*den)
    enthalpy = 3*(MPL_EV*H100_EV)**2*density*tail/den
    e2 = (30*pi*enthalpy*c2**2.5/(1-c2))**.25
    hubble = H100_EV*sqrt(OMEGA_RAD/a**4+OMEGA_CB/a**3+density)
    return e2, hubble, sqrt(c2)


def crossings():
    result = []
    for margin in (1,18):
        lo, hi = 1e-7, 1e-3
        for _ in range(75):
            a = sqrt(lo*hi)
            e2, hubble, sound = local_scales(a)
            if e2 < margin*hubble:
                lo = a
            else:
                hi = a
        k = a*hubble/INV_MPC_EV
        result.extend((k, k/sound))
        print(f"E2={margin}H at a={a:.9g}: metric and sound k in 1/Mpc", k, k/sound)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    args = parser.parse_args()
    thresholds = [0., *crossings()]
    all_shares = []
    for fine in (False,True):
        def integrated_power(path):
            return [rms(path,k/HUBBLE_H)**2 for k in thresholds]
        values, _ = measure_spectra(args.binary.resolve(),"lapse","synchronous",fine,integrated_power)
        # The factors of 2*sigma and 2*delta(ln a) cancel in the fractional share.
        weights = [later-earlier for later,earlier in zip(values[1],values[3])]
        shares = [value/weights[0] for value in weights[1:]]
        print("fine" if fine else "nominal", *shares)
        all_shares.append(shares)
    assert max(abs(x-y) for x,y in zip(*all_shares)) < .01
