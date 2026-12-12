"""Unit-volume rectangular Epstein sums from a split heat integral."""
from math import exp, factorial, pi, sqrt

from scipy.integrate import quad


def theta_tail(t, sides, count=12):
    # Accumulate the nonzero terms separately to avoid subtracting nearly equal ones.
    tail = 0.
    for side in sides:
        one = 2*sum(exp(-pi*t*(n*side)**2) for n in range(1, count+1))
        tail += one*(1+tail)
    return tail


def epstein(sides, power, split):
    dual = [1/x for x in sides]
    def upper(t, shape, exponent):
        return quad(lambda x: x**(exponent-1)*theta_tail(x, shape),
                    t, float("inf"), epsabs=2e-13, epsrel=1e-12)[0]
    # theta(t)=t^(-3/2) theta_dual(1/t) since prod(sides)=1.
    value = split**(power-1.5)/(power-1.5)-split**power/power
    value += upper(split, sides, power)+upper(1/split, dual, 1.5-power)
    return pi**power*value/factorial(power-1)


def compute(split):
    shapes = ((1,1,1), (2,1/sqrt(2),1/sqrt(2)))
    cube, long = [[epstein(shape, p, split) for p in (2,3)] for shape in shapes]
    return (*cube, *long, -(long[0]-cube[0])/(2*pi*pi), -3*(long[1]-cube[1])/pi**2)


if __name__ == "__main__":
    a,b = compute(.75), compute(1.5)
    print(a,b,sep="\n")
    if max(abs(x-y) for x,y in zip(a,b)) >= 1e-9:
        raise ArithmeticError("heat-kernel split mismatch")
