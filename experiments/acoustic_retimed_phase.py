"""Rational intervals for the exact single-operator example of note 537."""
from fractions import Fraction as Q
from math import isqrt


class Band:
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = self.lo if hi is None else Q(hi)
        assert self.lo <= self.hi

    def __add__(self, b):
        b = band(b)
        return Band(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Band(-self.hi, -self.lo)

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return b + (-self)

    def __mul__(self, b):
        b = band(b)
        vals = [i*j for i in (self.lo, self.hi) for j in (b.lo, b.hi)]
        return Band(min(vals), max(vals))

    __rmul__ = __mul__

    def __truediv__(self, b):
        b = band(b)
        assert b.lo > 0
        return self*Band(1/b.hi, 1/b.lo)

    def __rtruediv__(self, b):
        return band(b)/self

    def root(self):
        scale = 10**10
        def floor(v):
            return isqrt(int(v*scale**2))
        assert self.lo >= 0
        return Band(Q(floor(self.lo), scale), Q(floor(self.hi)+1, scale))

    def mag(self):
        return max(abs(self.lo), abs(self.hi))


def band(x):
    return x if isinstance(x, Band) else Band(x)


def cell(a, beta):
    k = 15000
    a3 = a*a*a
    x = 17/(17+3*a3*a3)
    c = x.root()
    rho = Q(207, 100)*(x/Q(17, 20)).root()
    h2 = Q(31, 100)/a3 + rho/3
    n = (3-x*rho/h2)/2
    r = beta*k*k*x/(rho*(1-x)*a*a)
    m = 1+r
    g = r/m
    slope = -5-3*x
    xp = -6*x*(1-x)
    w = 1+3*x+g*slope/4
    wp = 3*xp+(g*(1-g)*slope*slope-3*g*xp)/4
    potential = m*((4-n-3*x+g*slope/2)*w+wp+w*w)-3*x*n
    # |V| dν/k per da, using H_s=aH/c.
    bound = potential.mag()*h2.root()/(k*c*m.root())
    delay = k*(1-1/m.root())*c/(a*a*h2.root())
    return bound.hi, delay.lo


def certificate(count, bins):
    # Round cell contributions outwards to keep exact sums inexpensive.
    scale = 10**12
    errors, delay = [0]*bins, 0
    for i in range(count):
        a = Band(1+Q(i, count), 1+Q(i+1, count))
        for j in range(bins):
            beta = Band(Q(j, bins*10**8), Q(j+1, bins*10**8))
            errors[j] += int(cell(a, beta)[0]*scale)+1
        delay += int(cell(a, Q(1, 10**8))[1]*scale)
    return Q(max(errors), count*scale), Q(delay, count*scale)


if __name__ == "__main__":
    for grid in [(16, 4), (32, 8)]:
        bound, delay = certificate(*grid)
        print(grid, float(bound), float(bound/(1-bound)), float(delay))
        assert 0 <= bound < Q(18, 10000) and delay > 1500
    assert bound < Q(743, 10**6) and delay > 1705
