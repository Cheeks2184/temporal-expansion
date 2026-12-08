"""Exact coefficient signs on the entire q_m=0 surface (SymPy 1.14.0)."""
import sympy as sp


def sign_certificate():
    t, y, h, a, b, x, z = sp.symbols("t y h A B x z")
    s, kinetic, gradient = 1-t, 1-y, 1+h
    surface = kinetic*(2*t+y+3*h) - 3*t*gradient*(t+2*y)
    # These are the three derivatives with respect to ln(scale), multiplied
    # by the same positive K*s/3. Unit sound slope minimizes F' at F=0.
    tangent = (-2*s**2*t*gradient,
               s*(-kinetic*(y+s*h) + 3*y*t*gradient),
               -kinetic*(y+s*h) + s*h*t*gradient)
    crossing = sum(surface.diff(var)*rate for var, rate in zip((t,y,h), tangent))
    chart = {t: a/(1+a+b), y: b/(1+a+b)}
    boundary_b = (-a**2+(6*h+2)*a+3*h)/((3*h+5)*a-3*h-1)
    if sp.cancel(surface.subs(chart).subs(b, boundary_b)) != 0:
        raise ArithmeticError("Parametrization misses the boundary")

    # The root U of the numerator and the root L of the denominator
    # enclose precisely the allowed A interval at fixed pressure.
    upper = 2+x
    pressure = x*upper/(6*upper+3)
    lower = (1+3*pressure)/(5+3*pressure)
    interior = sp.factor((lower+upper*z)/(1+z))
    reduced = sp.factor(crossing.subs(chart).subs(b, boundary_b))
    numerator, denominator = sp.fraction(reduced)
    # The reduced denominator is [D(1+A+B)]^4, already positive in this chart.
    d = (3*h+5)*a-3*h-1
    if sp.cancel(denominator-(d*(1+a+boundary_b))**4) != 0:
        raise ArithmeticError("Unexpected denominator")
    transformed = sp.factor(numerator.subs({a: interior, h: pressure}, simultaneous=True))
    counts = []
    for part in sp.fraction(transformed):
        poly = sp.Poly(part, x, z)
        # x may vanish. z is strictly positive. A term independent of x
        # proves strict positivity even on the zero-pressure boundary.
        if min(poly.coeffs()) <= 0 or all(i > 0 for (i,j), c in poly.terms()):
            raise ArithmeticError("Coefficient positivity failed")
        counts.append(len(poly.terms()))
    return tuple(counts)


if __name__ == "__main__":
    print("Positive coefficients (numerator, denominator):", sign_certificate())
