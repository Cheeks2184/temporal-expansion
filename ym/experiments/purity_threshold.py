"""Certified constants for the short-axis partition-function implication.

Uses python-flint 0.9.0. These are sufficient conditions, not simulations or
measurements of a Wilson partition function. See ../proofs/purity.md.
"""
from flint import arb, ctx


def odds(p):
    y = (2*p - 1).sqrt()
    return (1-y)/(1+y)


def threshold(x):
    # The upper comparison drift is negative iff -log(x) > threshold(x) for 0<x<.04.
    return 3*(1+x)*(1+x).log() / x / (1 - 4*x*(1+x)/(1+x*x))


def cost(w):
    # Positive and decreasing in w throughout the integration range.
    x = (-w).exp()
    return (1-x) / (1-4*x-3*x*x) / (w-threshold(x))


def require(statement):
    if not statement:
        raise ArithmeticError("Insufficient enclosure or failed certificate")


def bound(p, count):
    x = odds(arb(p))
    start = -x.log()
    stop = arb(2000).log()
    require(0 < x < arb("0.04") and start < stop and start > threshold(x))
    step = (stop-start)/count
    first, last = cost(start), cost(stop)
    inner = sum(cost(start + i*step) for i in range(1, count))
    lo, hi = step*(inner + last), step*(inner + first)
    require(0 < lo < hi)
    # Reaching F <= 1/1000 by size n exp(hi+o(1)) gives this rate.
    return lo, hi, (arb(1000)/81).log() * (-hi).exp()


def certify(count=4096):
    ctx.prec = 160
    ctx.threads = 1
    # Prove a bracket for the sign change, not optimality among all tests.
    a, b = odds(arb("0.94230552358627")), odds(arb("0.94230552358628"))
    require(a > b > 0 and -a.log() < threshold(a) and -b.log() > threshold(b))
    x = arb(1)/2000
    require(0 < 2*(1+x).log() - (1+x*x).log() < arb("0.001"))
    for p, claimed in [("0.943", "0.0318"), ("0.95", "0.1888"),
                       ("0.96", "0.3731"), ("0.98", "0.8285"),
                       ("0.99", "1.2344")]:
        lo, hi, gamma = bound(p, count)
        require(gamma > arb(claimed))
        print(p, "extended integral lower", lo.str(10), "extended integral upper", hi.str(10),
              "rate lower", gamma.str(10))


if __name__ == "__main__":
    certify()
