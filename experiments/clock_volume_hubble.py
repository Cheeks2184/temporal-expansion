"""Hamiltonian volume expansion versus the Raychaudhuri result in 565."""
import numpy as np
import sympy as sp

from experiments.clock_growing_acceleration import states


def coefficient(b,f,g,q2,m,p,d,z):
    div = q2*z-p
    t = div+3*b*z
    curvature = b*m+f*d-div
    return ((g*f*d**2+b*q2*z**2-curvature**2/q2)/3
            +(div**2-t**2)/9-2*g*d*t/3)


def identity():
    b,g,q,m,p,d,z = sp.symbols('b g q M P D z')
    f = (sp.Rational(3,2)-b)*(1-g)
    n = b+f
    # q here stands for the squared Hubble-scaled wavenumber.
    evolution = {b:b*(2*n-3),g:-6*g*(1-g),q:2*(n-1)*q,
                 m:p+3*f*z,p:(n-2)*p+b*m+f*d,
                 d:p-9*g*d-(q+3*b)*z,z:g*d-n*z}
    h2 = coefficient(b,f,g,q,m,p,d,z)
    derivative = sum(h2.diff(key)*value for key,value in evolution.items())
    div = q*z-p
    t = div+3*b*z
    l = -g*d
    acc = ((2+3*g)*t**2/9-(7+3*g)*l*t/3-3*l**2/2-2*div**2/9
           -2*l*(b*m+f*d-div)/3-q*l**2/3-b*q*z**2/2
           +(3-2*b)*(sp.Rational(1,2)-(1-g)*(7/(12*g)+sp.Rational(1,4)))*l**2)
    remainder = sp.cancel((1-n)*h2+derivative/2-acc)
    print('acceleration residual', remainder)
    assert remainder == 0


def solve(k,fine):
    for b,f,g,q,m,p,d,z,_ in states(k,fine):
        yield coefficient(b,f,g,q,m,p,d,z)*q/m**2, b*((p/m)**2-b)/3


if __name__ == '__main__':
    identity()
    for k in (150,300,600):
        a,b = (np.array(list(solve(k,f))) for f in (False,True))
        print(k,b[:,0],abs(b[:,0]-b[:,1]).max(),abs(a-b).max())
        assert (b[:,0]<0).all()
        assert abs(b[:,0]-b[:,1]).max() < .0025
        assert abs(a-b).max() < .00001
