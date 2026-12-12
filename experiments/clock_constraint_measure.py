"""Exact single-mode bracket and symplectic checks for note 527."""
import sympy as sp


def check():
    a, ell, x, p, pl, px, f, g = sp.symbols("a ell x p pl px f g")
    m, u, k, r = sp.symbols("M U k r", positive=True)
    phase = sp.Matrix([a, ell, x, p, pl, px])
    j = sp.zeros(6)
    j[:3, 3:] = sp.eye(3)
    j[3:, :3] = -sp.eye(3)
    for d in (r*k, r):  # unit vector and divergence coordinates
        h = (p-f*ell)**2/(2*m) + u*a**2/2 + d*ell*x + g*ell**2
        secondary = sp.Matrix([h.diff(ell), h.diff(x)])
        constraints = sp.Matrix([pl, px]).col_join(secondary)
        jac = constraints.jacobian(phase)
        assert (jac*j*jac.T).det() == d**4
        assert secondary.jacobian([ell, x]).det() == -d**2
        root, = sp.solve(constraints, [ell, x, pl, px], dict=True)
        tangent = phase.subs(root).jacobian([a, p])
        assert tangent.T*j*tangent == sp.Matrix([[0, 1], [-1, 0]])
        assert sp.simplify(h.subs(root) - p**2/(2*m) - u*a**2/2) == 0


if __name__ == "__main__":
    check()
