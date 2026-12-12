"""Exact Taylor brackets for transverse velocity-law ambiguity at z=0."""
from fractions import Fraction as Q
from math import factorial

from experiments.cold_sum_wave import Band


def cosine(z):
    assert 0 <= z <= Q(3,2)
    terms = [(-1)**j*z**(2*j)/factorial(2*j) for j in range(12)]
    return Band(sum(terms),sum(terms[:-1]))


def width(k, cap):
    scale = k/200
    rms = 300
    lower = cosine(scale*rms)
    if cap is None:
        # At phase 2π the cosine returns to one.
        return Band(1)-lower
    prob = Q(rms**2,cap**2)
    assert 0 < prob <= 1 and prob*cap**2 == rms**2
    return 1-prob*(1-cosine(scale*cap))-lower


if __name__ == '__main__':
    for k in (Q(1,20),Q(1,10),Q(1,5)):
        for cap in (600,1500,None):
            w = width(k,cap)
            assert 0 < w.lo and w.hi-w.lo < Q(1,10**15)
            assert w.hi < Q(1,100) or w.lo > Q(1,100)
            print(float(k),cap,float(w.lo),w.hi<Q(1,100))
