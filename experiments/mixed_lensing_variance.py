"""Exact disconnected contractions for three distinct Fourier vectors."""
from itertools import product
from math import prod
import sympy as sp


def check():
    x, y, r = sp.symbols("x y r", real=True)
    # 0 is the matched tracer and 1 the convergence.
    cov = sp.Matrix([[1+x, 1+r], [1+r, 1+y]])
    terms = {(1,0,0):1, (0,1,0):1, (0,0,1):1, (0,0,0):-2}
    def contract(weights):
        return sp.expand(sum(a*b*prod(cov[i,j] for i,j in zip(left,right))
                             for left,a in weights.items() for right,b in weights.items()))
    v = contract(terms)
    assert sp.expand(v - (1+3*x**2+4*x**3+3*y*(1+x)**2
                          +6*(1+x)*(r**2-2*x*r))) == 0
    assert sp.expand(v.subs({y:x,r:x})-(1+x)**3) == 0
    # Expansion in independent fields indexed by matter, tracer and lens noise.
    total = 0
    for labels in product(range(3), repeat=3):
        weight = sum(a for key,a in terms.items()
                     if all(label in (0,i+1) for label,i in zip(labels,key)))
        total += weight**2 * prod([1,x,y][t] for t in labels)
    assert sp.expand(total-v.subs(r,0)) == 0
    a, b = sp.symbols("a b")
    alt = dict(terms)
    alt.update({(1,0,0):1+a, (0,1,0):1+b, (0,0,1):1-a-b})
    assert sp.expand(contract(alt)-v - (a*a+b*b+(a+b)**2)*(1+x)*cov.det()) == 0
    print(v)


if __name__ == "__main__":
    check()
