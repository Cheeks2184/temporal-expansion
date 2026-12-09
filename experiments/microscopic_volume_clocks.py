"""Regress the Fermi susceptibility and positive oscillator on dimensionless examples."""
from math import asinh, hypot, isclose, sqrt


def filled_energy(n, mass):
    # Units place the coefficient of density in the kinetic energy at one.
    return (n*hypot(mass, n) + mass**2*asinh(n/mass))/2


def polarized_energy(n, imbalance, splitting):
    return sum(filled_energy(n*(1+sign*imbalance), 1+sign*splitting/2)
               for sign in (-1, 1))


def oscillator_roots(x, pin):
    # m=1. Compute the high root from the matrix discriminant and recover
    # the soft frequency from the determinant to avoid loss of precision.
    trace = 1+x*x+pin*pin
    difference = hypot(1-x*x-pin*pin, 2*x)
    high = sqrt((trace+difference)/2)
    return pin/high, high, difference


def main():
    step = 0.0002
    for n in (0.125, 1, 8):
        mixed = sum(i*j*polarized_energy(n, i*step, j*step)
                    for i in (-1, 1) for j in (-1, 1))/(4*step**2)
        exact = n/hypot(1, n)
        assert isclose(mixed, exact, rel_tol=3e-7)
        pressure = n*hypot(1, n)-filled_energy(n, 1)
        assert pressure > 0
        print(f"n/n*={n:g} mixed energy={mixed:.8f} analytic={exact:.8f}")

    for pin in (0.01, 0.1, 0.5):
        worst = 0
        for x in (0.02, 0.2, 0.8, 1, 1.5, 4, 20, sqrt(1-pin**2/2)):
            soft, high, difference = oscillator_roots(x, pin)
            assert isclose(high**2 + soft**2, 1+x*x+pin*pin)
            target = pin/hypot(1, x)
            assert 1/sqrt(1+pin**2/(1+x*x)) <= soft/target <= 1
            # x is proportional to inverse volume. Check pressure by varying
            # the volume at fixed comoving occupation and momentum.
            plus = oscillator_roots(x/(1+step), pin)[0]
            minus = oscillator_roots(x/(1-step), pin)[0]
            pressure_ratio = -(plus-minus)/(2*step*soft)
            assert isclose(pressure_ratio, -x*x/difference, rel_tol=3e-7)
            worst = max(worst, 1-soft/target)
        assert isclose(worst, 1-sqrt(1-pin**2/4), abs_tol=2e-15)
        print(f"pin/gap={pin:g} maximum relative frequency deficit={worst:.7g}")


if __name__ == "__main__":
    main()
