"""Rational bounds on the first interval-concentration threshold."""
from fractions import Fraction as Q
from math import comb, factorial, pi, sqrt

TARGET = Q(98,100)**2
DEGREE = 30
PI_LOW = Q(31415926,10**7)
PI_HIGH = Q(31415927,10**7)


def positive(matrix):
    # Exact symmetric elimination. A negative pivot exhibits a direction
    # of negative quadratic form by minimizing over the previous variables.
    while matrix:
        a = matrix[0][0]
        assert a
        if a < 0:
            return False
        row = matrix[0][1:]
        matrix = [[x-u*v/a for x,v in zip(line[1:],row)]
                  for u,line in zip(row,matrix[1:])]
    return True


def below(c, cutoff):
    # On each parity block, G is the monomial Gram matrix on [-1,1].
    for start in (0,1):
        powers = range(start, DEGREE+1, 2)
        g = [[Q(2,i+j+1) for j in powers] for i in powers]
        a = [[(-1)**((i+j)//2+j)*comb(i+j,j)*c**(i+j+1)/factorial(i+j+1)
              if i+j<=DEGREE else Q(0) for j in powers] for i in powers]
        ag = [[sum(x*y for x,y in zip(row,col)) for col in g] for row in a]
        matrix = [[cutoff*g[i][j]-sum(x*y for x,y in zip(g[i],col))
                   for j,col in enumerate(zip(*ag))] for i in range(len(g))]
        if not positive(matrix):
            return False
    return True


def classify(c):
    # Work with pi times the integral operator; bound the sinc Taylor tail
    # using sinc(s) = integral from 0 to 1 of cos(s t) dt.
    err = 2*c*(2*c)**(DEGREE+2)/factorial(DEGREE+3)
    if below(c, PI_LOW*TARGET-err):
        return -1
    if not below(c, PI_HIGH*TARGET+err):
        return 1
    raise ArithmeticError('uncertified endpoint')


def threshold():
    lo,hi = Q(1),Q(4)
    assert classify(lo)<0<classify(hi)
    for _ in range(12):
        m = (lo+hi)/2
        if classify(m)<0:
            lo=m
        else:
            hi=m
    return lo,hi


def corner(c,n):
    x = 5.49e-56
    rate = sqrt(2.72e-11*x)/(1+x)
    z = (1+x)**1.5
    factor = (2/3)**3 if n is None else (((2*n*n+1)/(3*n))**3-1)/(n-1)**3
    return (rate**2*z*(2*pi*sqrt(3))**3/(5*(2.04e-17)**4*float(c)*factor))**(1/3)


if __name__ == '__main__':
    lo,hi = threshold()
    print('concentration',lo,hi)
    for n in (64,None):
        a,b = corner(hi,n),corner(lo,n)
        print(n,a,b)
        for h in (1,10,20,100,10**6):
            assert h<a or h>b
            print(h,h<a)
