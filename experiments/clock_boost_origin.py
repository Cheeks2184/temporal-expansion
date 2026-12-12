"""Dimensionless bound using the weakest expansion floor in the stress test."""
from math import log, pi, sqrt


def check():
    b, d, r, hr = 1e-10, 2e-8, .178, 1.38e-35
    speed = sqrt(r)*d*b*b
    ceiling = 18*sqrt(pi*pi*10.75/90)*(6e6)**2/2.4e27
    field = sqrt(r)*(1.000001*d)**5/(5*hr)
    k = (2*pi*8/1000)*.6716280741178966*6.39493e-30
    for floor in (1., .9):
        x = k*b/(floor*hr)
        eps = field*ceiling/log(2)
        incoming = (2*x)**3*eps/sqrt(1-eps**2)/speed
        force = 2*1.000001*1.000052/floor
        print(floor, x, eps, incoming, force, (incoming+force)/.99999)
        assert x < 1.75e-6 and eps < 1e-17 and incoming < 1e-5
        assert (incoming+force)/.99999 < 2.39998


if __name__ == '__main__':
    check()
