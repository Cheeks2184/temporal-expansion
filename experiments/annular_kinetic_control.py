"""Exact angular averages of conserved momenta through fourth order in time."""
from math import factorial

import sympy as sp

t, z, u = sp.symbols("t z u")  # u is squared radial direction cosine
H, rate = sp.Rational(2,5), -sp.Rational(3,7)


def truncate(expr):
    return sp.Poly(expr,t).rem(sp.Poly(t**5,t)).as_expr()


def exponential(arg):
    term = result = sp.Integer(1)
    for n in range(1,5):
        term = truncate(term*arg)
        result += term/factorial(n)
    return result


def shell(shear):
    def factor(e):
        return exponential(-2*H*t + shear*e*(t**2-2*rate*t**3/3))

    # Comoving momentum is conserved. Number dilution is independent of shear.
    radial = z*u*factor(-2)
    total = radial+z*(1-u)*factor(1)
    shift = sp.expand(total-z)
    power = energy = inverse = sp.Integer(1)
    for n in range(1,5):
        power = truncate(power*shift)
        energy += sp.binomial(sp.Rational(1,2),n)*power
        inverse += sp.binomial(-sp.Rational(1,2),n)*power

    def average(expr):
        poly = sp.Poly(truncate(exponential(-3*H*t)*truncate(expr)),u)
        return sp.expand(sum(c/(2*i+1) for (i,),c in poly.terms()))

    return average(energy), average(total*inverse/3), average((radial-total/3)*inverse)


def check():
    rho, pressure, pi = [a-b for a,b in zip(shell(1),shell(0))]
    qr = z*(5-z)/15
    qp = z*(10-9*z+3*z**2)/45
    # E:E=6. Recover both moments using only observed stress coefficients.
    recovered = -pi.coeff(t,2)/2
    second = (pi.coeff(t,3)-4*rate*recovered/3)/(6*H)-recovered
    for residual in (rho-6*qr*t**4/4, pressure-6*qp*t**4/4,
                     recovered-qr, second-qp, pi.subs(t,0), pi.coeff(t,1)):
        if sp.expand(residual) != 0:
            raise ArithmeticError(residual)
    return tuple(sp.factor(p) for p in (recovered,second))


if __name__ == "__main__":
    for q in check():
        print(q, "cold", q.subs(z,0), "massless", q.subs(z,1))
