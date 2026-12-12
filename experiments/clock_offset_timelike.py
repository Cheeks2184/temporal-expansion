"""One-position necessary condition on the launch gradient of the linear data."""
from math import erf, exp, pi, sqrt

from experiments.boss_primary_growth import inputs
from experiments.cold_crossing_risk import L, lattice


def replay():
    kh, count = lattice()
    h = inputs('induced')['H0']/100
    a, d = 1e-10, 2e-8
    k_phys = h*kh*6.39493e-30/a
    rms = sqrt(count @ ((2*pi**2/(L*kh)**3)*k_phys**2)/3)
    speed = 1.202*sqrt(2.72e-11*.178)*d*a*a
    for T in (6, 9):
        scale = 9*sqrt(pi*pi*10.75/90)*(T*1e6)**2/2.4e27
        sigma = scale*rms/(2*pi)
        z = speed*sqrt(1.002)/sigma
        upper = erf(z/sqrt(2))-sqrt(2/pi)*z*exp(-z*z/2)+2*exp(-.5*(.001/5.38e-5)**2)
        print(T, scale, sigma, z, upper)


if __name__ == '__main__':
    replay()
