"""Local rest-frame derivatives of the spectator-matched logistic scalar action."""
from math import isclose


def coefficients(a, y0, kappa):
    denominator = y0 + (1-y0)*a**(3*kappa)
    density = denominator**(-1/kappa)
    y = y0 / denominator
    kinetic_variable = (a**3*density)**2
    coupling = -y  # rho0 = 1
    def lagrangian(Y):
        return coupling*((1-(1-y0)*Y**(kappa/2))/y0)**(1/kappa)
    # Differentiate at fixed field: K(phi) must stay fixed in these variations.
    Y = kinetic_variable
    step = .0002*Y
    low, center, high = (lagrangian(v) for v in (Y-step,Y,Y+step))
    gradient = (high-low)/(2*step)
    inertia = gradient + 2*Y*(high-2*center+low)/step**2
    assert gradient > 0 and inertia > 0
    assert isclose(2*Y*gradient-center,density,rel_tol=2e-6)
    assert isclose(gradient/inertia,y/(kappa-1),rel_tol=2e-5)
    return gradient/inertia, -(1+kappa)*y


if __name__ == "__main__":
    for a in (.8,.9,1,1.04):
        cs2,adiabatic = coefficients(a,.618,6)
        print(f"a={a:.2f} scalar rest-frame cs^2={cs2:.6f}, barotropic dp/drho={adiabatic:.6f}")
