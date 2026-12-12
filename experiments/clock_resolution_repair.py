"""Outward margins for the fixed finite-start rate and linear measurements."""
from math import exp, log, pi, sqrt


def check():
    start, end, d = 6e-11, 1.5e-10, 2e-8
    hr, rho, r = 1.38e-35, 2.72e-11, .178
    ref = hr/start**2
    speed = 100*ref**2/sqrt(rho)
    # Enclose the potential and Lorentz corrections instead of subtracting tiny
    # differences from one in floating point.
    ratio = speed/(sqrt(r)*d*start**2)
    assert speed*1.001 < 3e-22 and 9.27e6 < ratio*.9999 < ratio*1.0001 < 9.28e6
    upper = 9.28e6
    for stop, limit in ((end, 1.001), (d, 1.38)):
        fifth = 1+5/.998*(.75*(stop/d)**4+1.12*upper*(start/d)**4)
        print('endpoint, label / d ceiling', stop, fifth**.2)
        assert fifth < limit**5
    assert upper*(start/d)**5 < 2.26e-6 and log(2.673)/2.5 < .45

    # Bound the entire lattice by cell volume, without generating its modes.
    kmin = 2*pi*.671*6.39493e-30/(1000*end)
    hmin = .9*hr/end**2
    mass_cost = 7*hr**2/d**4/(kmin*hmin)
    assert mass_cost < .085 and 1e-40*5*ref/hmin < 1e-37
    side = 8*1.001*hr*1000/(1.25e-10*.671*6.39493e-30)+2
    assert side < 2.1e8
    margin = 99*(start/end)**.1*sqrt(6*pi**2/1.001)/4.04**2
    local = 2*exp(-42**2/8)+6*exp(-42**2/24)
    print('speed, normalized momentum, mass cost, mean/rms floor', speed, ratio, mass_cost, margin)
    print('grid log failure ceiling, local failure ceiling', 3*log(2.1e8)-42**2/2, local)
    # The grid bound underflows in binary64. Test it in log units.
    assert margin > 42 and 3*log(2.1e8)-42**2/2 < -820 and local < 1e-30


if __name__ == '__main__':
    check()
