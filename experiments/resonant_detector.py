"""Uniform rational error enclosure for a closed mass-in-mass detector chain."""
from fractions import Fraction
from math import factorial


def step(outer, inner):
    """One dimensionless acceleration operator on finitely supported coefficients."""
    sites = set(outer) | set(inner) | {n+i for n in outer for i in (-1, 1)}
    new_outer, new_inner = {}, {}
    for n in sites:
        u, y = outer.get(n, 0), inner.get(n, 0)
        new_outer[n] = outer.get(n-1, 0)+outer.get(n+1, 0)-3*u+y
        new_inner[n] = u-y
    return new_outer, new_inner


def response(order=12, x=Fraction(1)):
    """The extension is y-u. All sites outside the polynomial share its tail bound."""
    x = Fraction(x)
    if order < 1 or not 0 <= x <= 1:
        raise ValueError("Require positive truncation order and 0 <= x <= 1")
    outer, inner = {0: 1}, {0: 1}
    extension = {}
    for j in range(1, order+1):
        outer, inner = step(outer, inner)
        factor = x**(2*j)/factorial(2*j)
        for n, u in outer.items():
            extension[n] = extension.get(n, 0) + factor*(inner[n]-u)
    first = 2*(6*x*x)**(order+1)/factorial(2*order+2)
    ratio = 6*x*x/((2*order+3)*(2*order+4))
    return extension, first/(1-ratio)


if __name__ == "__main__":
    values, error = response()
    threshold, noise = Fraction(1, 10**6), Fraction(1, 4*10**6)
    on = sorted(n for n, value in values.items() if abs(value)-error-noise > threshold)
    off = [n for n, value in values.items() if abs(value)+error+noise < threshold]
    assert error+noise < threshold and len(on)+len(off) == len(values)
    assert on == list(range(-4, 5))
    for n in range(6):
        print("distance", n, "signed extension/A", float(values[n]))
    print("uniform truncation error below", float(error), "registered sites", on)
