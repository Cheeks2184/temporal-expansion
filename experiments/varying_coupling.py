"""Check material acceleration when the disformal coefficient varies with the field."""
from math import isclose, sqrt
from experiments.potential_cones import evaluate


def main():
    # One fixed theory: D(phi)=2 phi and V=1 in reduced Planck units.
    for u in (1., 2., 4.):
        e = u*u/2
        qe, qm, spread = evaluate(0., u, e, 1., 1., 0., coupling_slope=2., check_derivative=True)
        hubble = sqrt((u*u+1)/3)
        assert isclose(qe-qm, u**3/hubble) and spread == 1 and qm < 0
        print("Simple zero, velocity, q_E, q_m, speed ratio:", u, qe, qm, spread)

    for sign, m in ((-1, .4), (1, .4), (-1, 2.)):
        coefficient = m*sqrt(2/(1+m))
        for eta in (1e3, 1e5):
            t = 1.01*coefficient/eta
            b2, z = 1-sign*t, t*t
            rho = 1.5*(t+z*(1+b2))/(1+m)
            # At m=2 the potential is small. Evaluate its factored expression.
            v = (t*(2-m) + z*(1+3*b2-2*m))/(2*(1+m))
            assert v > 0 and isclose(t/2 + z + v, rho)
            qe, qm, spread = evaluate(sign, sqrt(t), sqrt(b2)*z, 1., v, 0.,
                                      coupling_slope=eta, check_derivative=eta==1e3)
            assert isclose(qe, m) and qm < 0
            assert isclose(spread**2, b2 if sign < 0 else 1/b2)
            print("Sign, margin, slope, scaled spread, limiting coefficient:",
                  sign, m, eta, eta*(spread**2-1), coefficient)


if __name__ == "__main__":
    main()
