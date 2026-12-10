"""Check the homogeneous ensemble and the frozen clock–modulus derivatives."""
from decimal import Decimal, localcontext
from math import isclose, sqrt

from .normalized_clock_boundary import residual_root


def check_material(y, curvature):
    # Set r=m=s=1 at the test event. X and the multiplier stay fixed while
    # differentiating the off-shell pressure, exactly as in the matter action.
    one = Decimal(1)
    x = y-one
    multiplier = -y.sqrt()
    step = Decimal('1e-14')
    def pressure(radial, clock_x):
        return radial**3*(radial**2+clock_x).sqrt()

    def gradient_x(radial):
        return (pressure(radial, x+step)-pressure(radial, x-step))/(2*step)

    pressure_rr = (pressure(one+step, x)-2*pressure(one, x)
                   +pressure(one-step, x))/step**2
    pressure_xr = (gradient_x(one+step)-gradient_x(one-step))/(2*step)
    mu2 = curvature-multiplier*pressure_rr
    mixing = -2*multiplier*pressure_xr*(1-y).sqrt()
    expected_mu2 = curvature+6*y+7-1/y
    assert abs(mu2-expected_mu2) < Decimal('1e-14')
    assert abs(mixing-(1-y).sqrt()*(3-1/y)) < Decimal('1e-14')
    assert abs(mu2+y*mixing**2-(curvature+21*y-9*y**2)) < Decimal('1e-12')

    # At fixed wavenumber the product and sum give stable quadratic roots.
    k2 = one
    product = y*k2*(k2+mu2)
    total = (1+y)*k2+mu2+y*mixing**2
    high = (total+(total**2-4*product).sqrt())/2
    low = product/high
    if low < 0:
        assert -low < one
    print(f"y={float(y):.9g}  fixed-X mass²={float(mu2):.9g}  "
          f"mixing={float(mixing):.9g}  ω²(k=1)=({float(low):.9g}, {float(high):.9g})")
    return low, mixing


def main():
    with localcontext() as context:
        context.prec = 76
        crossing, mixing = check_material(Decimal(1)/3, Decimal(4))
        late, _ = check_material(Decimal('0.01'), Decimal(4))
        assert crossing > 0 and abs(mixing) < Decimal('1e-18') and late < 0

    # This is the Dirichlet-clock ensemble with D=K=U=1. A common vacuum
    # shift does not appear in the residual equation for the proper volume.
    def density(v):
        return 1/v+1/sqrt(v*v+1)

    for final in (2, 8, 32):
        coarse = residual_root(density, 1, final, 2048)
        fine = residual_root(density, 1, final, 4096)
        assert 0 < fine < density(final) and isclose(coarse, fine, rel_tol=2e-6)
        print(f"Vf={final}  residual={-fine:.9f}  final matter density={density(final):.9f}")


if __name__ == '__main__':
    main()
