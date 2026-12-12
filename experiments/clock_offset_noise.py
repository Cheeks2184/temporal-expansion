"""Compensated spectator noise on the finite 593 band, independent of curvature."""
from math import erf, erfc, exp, hypot, log, pi, sqrt

from experiments.cold_crossing_risk import L, lattice


def replay():
    kh, count = lattice()
    flat = sqrt(count @ (2*pi**2/(L*kh)**3))
    print("unit flat rms", flat)
    for d in (1e-8, 2e-8):
        disk = .198*sqrt(2.72e-11*.178)/1.38e-35*d**5
        for scale in (1e-14, 1e-11):
            noise = scale*flat/(2*pi*disk)
            # Upper bound using only the field at one launch point.
            upper = erf(.05*(1+3.02*(1e-10/d)**4)/(sqrt(2)*noise))
            # Independent linear responses add in quadrature in each variance.
            s = hypot(.001992, 3.6*noise)
            derivative = hypot(.01557, 28*noise)
            initial = erfc(.04/(sqrt(2)*1.00001*noise))
            motion = log(1e4)*derivative*sqrt(2)*exp(-.25*(.04/s)**2)/.005
            failure = min(1., 1e27*(initial+motion))
            # Conditional Gaussian regression avoids the square root of a tail.
            sharp = log(1e4)*derivative*2*exp(-.5*(.04/s)**2)/.005
            refined = min(1., 1e27*(initial+sharp))
            # A zero of the continuous zero-mean spatial covariance exists.
            pair = upper**2
            print(d, scale, noise, s, failure, upper, refined, pair)
            if scale == 1e-14:
                assert refined < .01
            else:
                assert pair < .99


if __name__ == '__main__':
    replay()
