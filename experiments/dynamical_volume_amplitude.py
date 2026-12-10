"""Symbolic action, aligned-branch and finite-harmonic pole checks for note 457."""
import sympy as sp


def main():
    A, b, F, charge, ell, z, Y, mu = sp.symbols("A b F C ell z Y mu", positive=True)
    s = sp.symbols("s", positive=True)
    shape = 1 - A*Y
    matter = -sp.sqrt(ell)*(shape*z + ell/z)/(2*b)
    bare = -ell*sp.sqrt(shape)/b
    stationary = {z: sp.sqrt(ell/shape)}
    for variable in (Y, ell):
        residual = sp.diff(matter, variable).subs(stationary) - sp.diff(bare, variable)
        assert sp.simplify(residual.subs(Y, (1-s)/A)) == 0
    assert sp.simplify(sp.diff(matter, z).subs(stationary).subs(Y, (1-s)/A)) == 0
    aligned = {ell: charge*s, z: sp.sqrt(charge), Y: (1-s)/A}
    rho = 2*Y*sp.diff(matter, Y) - matter
    h = 2*Y*sp.diff(matter, Y)
    assert sp.simplify((z*rho.diff(z)/h).subs(aligned) - 1) == 0
    assert sp.simplify((rho.diff(Y)-matter.diff(Y)).subs(aligned)) == 0
    # Obtain the two kinetic coefficients and the velocity-amplitude mixing
    # directly from derivatives before imposing the stationary solution.
    velocity_form = matter.subs(Y, mu**2)
    kinetic = velocity_form.diff(mu, 2)
    mixing2 = velocity_form.diff(mu, z)**2 / (kinetic*F**2)
    mixing2 = mixing2.subs(mu**2, Y).subs(aligned)
    mass2 = -matter.diff(z, 2).subs(aligned)/F**2
    gap2 = sp.simplify(mass2+mixing2)
    assert sp.simplify(gap2-sp.sqrt(s)/(b*F**2)) == 0
    assert sp.simplify(mass2/gap2-s) == 0
    wave2, omega2 = sp.symbols("q2 omega2", positive=True)
    pencil = (wave2-omega2)*(wave2+mass2-omega2)-mixing2*omega2
    closure = (wave2-omega2)*(wave2+gap2-omega2)-wave2*gap2*(1-s)
    assert sp.simplify(pencil-closure) == 0
    print("Partial variations, rest stress, frozen gap and both characteristic polynomials agree.")


if __name__ == "__main__":
    main()
