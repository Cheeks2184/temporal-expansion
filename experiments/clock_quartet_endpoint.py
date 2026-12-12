"""Dimensionless finite-mode kinetic lower bounds for a prescribed endpoint."""
from math import pi,sqrt
from scipy.special import airy, ai_zeros
import numpy as np


def check(h=11.8,n=64):
    # Glue two decaying Airy solutions for V(x)=max(x,-8x).
    e = 1.5
    def slope(x):
        a,b,_,_ = airy(x)
        return b/a
    jump = slope(-e)+2*slope(-e/4)
    root = -ai_zeros(1)[0][0]
    print('root, trial jump',root,jump)
    assert e<root and jump<0
    mu2 = 2.72e-11*5.49e-56
    unit = (2.04e-17)**4/mu2
    # Sum the reference on the physical cube without duplicating the origin.
    j = np.arange(1-n,n)
    gain = (1-abs(j)/n)**2
    for raw in (True,False):
        w = np.ones_like(gain) if raw else gain
        count = w.sum()**3-1
        volume = (2*pi*sqrt(3)*(n-1)/h)**3
        comm = 5*count*unit/volume
        speed = sum(a*np.sum(np.outer(w,w)*np.sqrt(x*x+j[:,None]**2+j**2))
                    for x,a in zip(j,w))*h/(sqrt(3)*(n-1))
        ref = speed*unit/(2*volume)
        print('raw',raw,'comm',comm,'reference rate squared',ref)
        for energy,mean in ((root,1),(e,1.09)):
            lower = 4*energy**3*comm**2/(27*mean**2)
            print('rate squared, h edge, kinetic/plateau',lower,h/lower**(1/6),lower*5.49e-56/2)
            assert (lower>max(1,ref)) if raw else (lower<1)


if __name__ == '__main__':
    check()
