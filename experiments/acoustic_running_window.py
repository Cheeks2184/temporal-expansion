"""Exact tensor Bernstein enclosure on the full fraction cube for note 532."""
from itertools import product
from math import comb
import sympy as sp


def enclosure():
    x, r, y = sp.symbols("x r y")
    # r radiation, y the rolling fraction of nonradiation.
    z = (1-r)*y
    mean = r/3-z*x
    var = r/9+z*x**2-mean**2
    n = 3*(1+mean)/2
    xp = -6*x*(1-x)
    np = -9*var/2-3*z*xp/2
    u, v = 1+6*x, 5-3*x+18*x**2
    ell = v-n*u
    ellp = (v.diff(x)-6*n)*xp-u*np
    coefficient = (3*ell**2/2 - (12-9*x-3*n)*u*ell
                   - 6*xp*ell-u*ellp)
    assert coefficient.subs({x: 1, r: 1}) == 180
    assert coefficient.subs({x: 0, r: 0}) == -sp.Rational(63, 8)
    poly = sp.Poly(x*coefficient, x, r, y)
    degrees = poly.degree_list()
    values = []
    # Each monomial t^i has degree-d Bernstein coefficients C(j,i)/C(d,i).
    for j in product(*(range(d+1) for d in degrees)):
        value = 0
        for powers, a in poly.terms():
            for index, power, degree in zip(j, powers, degrees):
                a *= sp.Rational(comb(index, power), comb(degree, power))
            value += a
        values.append(value)
    return degrees, min(values), max(values)


if __name__ == "__main__":
    degrees, low, high = enclosure()
    limit = max(abs(low), abs(high))*30/(16*sp.pi*10**8)
    print(degrees, low, high, limit.evalf())
    assert limit < sp.Rational(1, 100)
