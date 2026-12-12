"""Sufficient canonical Taylor bounds for the displaced local action, natural units."""
from math import exp, sqrt


def bounds():
    rho, r, hr = 2.72e-11, .178, 1.38e-35
    d, start = 1e-8, 1e-10
    scale = sqrt(rho*r)/hr
    radius = .198*scale*d**5
    # W(a) <= 1.003 across the interval. Below d only 1.001 is needed.
    energy = 30*1.003*hr/start**2
    ratio = radius/energy
    # Bound a²/t⁹ using t>=d and a/t<=exp(.36), without
    # independently maximizing the inverse energy and the inverse radius.
    cubic = 3*rho*r*exp(.72)/(.198*scale)**3/d**7/(30*hr)
    return dict(radius_eV=radius, radius_over_E=ratio,
                minimum_a=sqrt(300*1.001*hr/radius),
                potential_tail=cubic/(1-1/ratio),
                mass_ratio=6.2*exp(1.44)/900,
                gradient_ratio=energy**4/(.99999*rho))


if __name__ == '__main__':
    for name, value in bounds().items():
        print(name, value)
