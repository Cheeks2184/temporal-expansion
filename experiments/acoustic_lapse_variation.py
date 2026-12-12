"""Symbolic stress and Ward identity for the FLRW bulk action, note 531."""
import sympy as sp

x, h, d, j, snap = sp.symbols("x H D J S")
flow = {x: -6*h*x*(1-x), h: d, d: j, j: snap}


def dot(expr):
    return sum(v*expr.diff(u) for u, v in flow.items())


def adj(expr):
    return dot(expr) + 3*h*expr


def check():
    f = ((1+6*x)*d + (5-3*x+18*x**2)*h**2)**2/(2*x**sp.Rational(3, 2))
    rho = h*f.diff(h)+2*d*f.diff(d)-f-adj(h*f.diff(d))
    pressure = f-2*x*(1-x)*f.diff(x) + (adj(adj(f.diff(d)))-adj(f.diff(h)))/3
    assert sp.expand(dot(rho)+3*h*(rho+pressure)) == 0
    assert sp.simplify(rho.diff(j) + h*(1+6*x)**2/x**sp.Rational(3, 2)) == 0
    # For H proportional to a^(-n), the next two derivatives are fixed.
    for n, endpoint, expected in [(2, 1, 180), (sp.Rational(3,2), 0, -sp.Rational(63,8))]:
        def normalized(expr):
            value = sp.cancel(sp.expand(x**sp.Rational(3, 2)*expr)).subs(
                {d: -n, j: 2*n*n, snap: -6*n**3, h: 1})
            return value.subs(x, endpoint)
        density, stress = normalized(rho), normalized(pressure)
        print(n, endpoint, density, stress)
        assert density == expected
        assert stress == density * ((4*sp.sympify(n)-9*(1-endpoint))/3-1)


if __name__ == "__main__":
    check()
