"""Conservative rational arithmetic certificate for the example in 534."""
from fractions import Fraction as Q


def check():
    low, high = Q(17, 209), Q(17, 20)
    # x=1/(1+3 a^6/17). Bounds on c and H in units of H0.
    assert low > Q(285, 1000)**2 and high < Q(923, 1000)**2
    assert Q(31, 800) + Q(69, 100)*Q(285, 923) > Q(1, 4)
    for x in (low, high):
        assert Q(207, 100)**2*x/high*(1-x)**2 > Q(3, 10)**2
    k = 15000
    r = Q(1, 10**16)*high*k*k/Q(3, 10)
    eps = 2/Q(28, 100)/k
    # log(2) < 0.7 and exp(I)-1 <= I/(1-I) for 0 <= I < 1.
    curvature = Q(7, 10)*20*eps
    kinetic = Q(7, 10)*2*k*r/(1-r)*(1+16*eps**2)
    total = curvature+kinetic
    assert eps < Q(1, 100) and total < Q(1, 101)
    # E0^4=(6 pi/5) rho_star c^6, with rho_star > 2 M_P^2 H0^2.
    assert (10*k)**4 < 6*10**120*low**3
    r0 = -Q(1, 10**8)*high*k*k/(Q(207, 100)*(1-high))
    assert 1+r0 < 0
    print(*(float(t) for t in (eps, curvature, kinetic, total/(1-total), r0)))


if __name__ == "__main__":
    check()
