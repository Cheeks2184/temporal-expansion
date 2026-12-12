"""One-time necessary Gaussian clock bounds, using finite-volume cell counts."""
from math import erf, exp, pi, sqrt


def check():
    b, hr, d, r, rho = 1e-10, 1.38e-35, 2e-8, .178, 2.72e-11
    hmin = .9*hr/(1.5*b)**2
    length = 1.25*b*1000/(.672*6.39493e-30)
    halfdiag = sqrt(3)*pi/(length*hmin)
    assert halfdiag < 1e-6
    count = ((1-1e-6)**3-(.5+1e-6)**3)/(6*pi**2)
    speed = 2.68*sqrt(r*rho)*d*(1.5*b)**2
    print('H floor, box, cell, count, rate ceiling',hmin,length,halfdiag,count,speed)
    for window in (1,exp(-1)):
        rms = hmin**2*sqrt(.999*count*window/(2*sqrt(3)))
        cap = .5+.5*erf(speed/(sqrt(2)*rms))
        print('window power floor, rms floor, success ceiling',window,rms,cap)
        assert cap<.62
    narrow = 132940*200/(sqrt(3)*length**4)
    rate_floor = sqrt(r*rho)*d*b*b
    print('narrow rms scale / rate floor',sqrt(narrow)/rate_floor)
    assert sqrt(narrow)/rate_floor<1.1e-8


if __name__=='__main__':
    check()
