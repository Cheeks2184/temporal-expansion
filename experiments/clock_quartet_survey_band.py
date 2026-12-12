"""Comoving physical-mode test without CLASS, measured vectors or transfer fits."""
from itertools import product
from math import pi, sqrt, exp, erfc
from scipy.constants import hbar, c, electron_volt, parsec
from experiments.boss_primary_growth import inputs
from experiments.cold_crossing_risk import lattice,L


def run():
    h = inputs('induced')['H0']/100
    k,count = lattice()
    size = sum(2**sum(i>0 for i in v) for v in product(range(33),repeat=3)
               if .05<=2*pi*sqrt(sum(i*i for i in v))/L<=.2)
    unit = hbar*c/electron_volt/(1e6*parsec)
    assert size==count.sum() and abs(unit/6.39493e-30-1)<.001
    y = h*.2*unit*1e-6/(.9*1.38e-35)
    print('count, unit, ymax',size,unit,y)
    assert y<.07
    def gamma(a):
        return 5*1.38e-35*size*(unit*h/L)**3/(2.72e-11*.178*a**11)
    lo,hi = (1e-10*(gamma(1e-10)*f*b)**(1/11) for f,b in
             ((.9,11083/4096),(1.01,5543/2048)))
    print('threshold',lo,hi)
    assert hi/lo<1.05
    for a in (3e-11,4.2e-11,1e-10,1.5e-10):
        g = gamma(a)
        s = sqrt(1.01*g/2)
        overshoot = s*exp(-.5/s**2)/sqrt(2*pi)
        fail = .5*erfc(.9/(sqrt(2)*s))+3*erfc(.1*5/(sqrt(6)*y*s))
        print(a,g,1/(.9*g),.5*(.9*g/1.09)**2,s,overshoot,fail)
        if a<lo:
            assert .5*(.9*g/1.09)**2>1
        else:
            assert a>hi and overshoot<.01 and fail<.01 and erfc(1/(sqrt(2)*s))<.01


if __name__ == '__main__':
    run()
