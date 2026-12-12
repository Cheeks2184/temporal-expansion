"""Direct radial integration after the energy delta function, note 528."""
import math


def rate(c, w=1.0, k=1.0):
    # M_P = 1. Three Gauss points integrate the quartic radial polynomial.
    if w <= c*k:
        return 0.0
    if k < 0 or c <= 0:
        raise ValueError("Require nonnegative momentum and positive speed")
    total = 0.0
    for x, weight in ((-math.sqrt(.6), 5/9), (0, 8/9), (math.sqrt(.6), 5/9)):
        # Cancel dp/k before evaluation. The factored transverse momentum
        # avoids a spurious singularity at k=0 and cancellation near threshold.
        transverse = (w-c*k)*(w+c*k)*(1-x*x)/4
        total += weight * transverse**2 / 2
    return total/(8*math.pi*c**3)/(4*w)


if __name__ == "__main__":
    for speed in (1/3, 2/3, 9/10):
        for omega in (1., 1.4):
            exact = (omega**2-speed**2)**2/(960*math.pi*omega*speed**3)
            result = rate(speed, omega)
            print(speed, omega, result)
            assert math.isclose(result, exact, rel_tol=1e-10)
    assert rate(1) == rate(1, .8) == 0
    for k in (0., 1e-16, 2.-2**-50):
        expected = ((1-k/2)*(1+k/2))**2/(120*math.pi)
        assert math.isclose(rate(.5, k=k), expected, rel_tol=1e-12)
