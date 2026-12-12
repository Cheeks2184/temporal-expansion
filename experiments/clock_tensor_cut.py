"""Direct radial integration after the energy delta function, note 528."""
import math


def rate(c, w=1.0, k=1.0):
    # M_P = 1. Three Gauss points integrate the quartic radial polynomial.
    if w <= c*k:
        return 0.0
    center = w/(2*c)
    total = 0.0
    for x, weight in ((-math.sqrt(.6), 5/9), (0, 8/9), (math.sqrt(.6), 5/9)):
        p = center + k*x/2
        q = w/c - p
        longitudinal = (p*p + k*k - q*q)/(2*k)
        vertex_squared = c**4 * (p*p - longitudinal**2)**2
        total += weight * k/2 * vertex_squared
    return total/(8*math.pi*c**3*k)/(4*w)


if __name__ == "__main__":
    for speed in (1/3, 2/3, 9/10):
        for omega in (1., 1.4):
            exact = (omega**2-speed**2)**2/(960*math.pi*omega*speed**3)
            result = rate(speed, omega)
            print(speed, omega, result)
            assert math.isclose(result, exact, rel_tol=1e-10)
    assert rate(1) == rate(1, .8) == 0
