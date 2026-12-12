"""Preparation and analytic bootstrap constants for the finite velocity repair."""
from math import erfc, exp, pi, sqrt
import numpy as np


def check():
    k = np.linalg.norm(np.mgrid[-32:33,-32:33,-32:33].reshape(3,-1).T,axis=1)*2*pi
    k = k[(k>=50)&(k<=200)]
    assert len(k) == 132940
    cost = 0.
    for w in (k**-3,k**-1):
        # Squared rms at most 1.5 times its expectation, counting both signs.
        cost += 8*np.sum((w/w.sum())**2)
    z = 1.8*(1-3*32*pi/4000)/.181
    cost += 4000**3*(erfc(z/sqrt(2))+sqrt(2/pi)*z*exp(-z*z/2))
    lift = sqrt(len(k)*1.5)*exp(.05)
    print("risk, initial field and gradient norms",cost,lift*.000054,lift*sqrt(3)*.181)
    assert cost < .01 and lift*.000054 < .026 and lift*sqrt(3)*.181 < 148
    # Analytic width in units where the largest launch frequency is one.
    print("remaining width", .05-.001*.7)
    print("minimum leading speed in x-weighted units",1.2*((2/3)**(-.4)+(2/3)**.6))


if __name__ == '__main__':
    check()
