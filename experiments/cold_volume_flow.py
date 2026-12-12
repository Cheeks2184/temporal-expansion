"""Rational three-dimensional growing-flow majorant, arbitrary phases."""
from fractions import Fraction as Q

from experiments.cold_moving_wave import response


def check(seed, degree=16):
    r = Q(10001,10000)
    s = seed*r
    # Arrays already carry the small exponential inflation.
    x, w, h, v = [0,s], [0,s], [0,2*s/3], [0,s]
    def source(n):
        pair = sum(x[i]*w[n-i] for i in range(1,n))
        triple = sum(x[i]*x[j]*h[n-i-j]/2
                     for i in range(1,n) for j in range(1,n-i))
        return s*s/2 if n == 2 else pair+triple
    known = s*s/2
    for n in range(2,degree+1):
        b = source(n)
        known += b
        z = b/(1-response(n))
        x.append(response(n)*z)
        w.append(z+x[n]/2)
        h.append(z+x[n]/3)
        v.append(n*x[n])
    c = response(degree+1)
    tail = Q(1,100)
    X = sum(x)+c*tail
    W = sum(w)+(1+c/2)*tail
    H = sum(h)+(1+c/3)*tail
    V = sum(v)+(degree+1)*c*tail
    margin = (1-c)*tail - (X*W+X**2*H/2-known)
    print(float(seed),degree,*map(float,(margin,X,V,(1-X)**3)))
    assert margin > 0 and X < Q(473,1000) and (1-X)**3 > Q(146,1000)


if __name__ == '__main__':
    for s in (Q(3,10),Q(2,5)):
        for n in (16,20):
            check(s,n)
