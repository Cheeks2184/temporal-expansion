"""Check the material-clock stress and the soft frequency of the carrier spin."""
from math import isclose
from experiments.microscopic_volume_clocks import oscillator_roots


def spin_frequency_squared(x, gap, pin):
    # f=m=1, n=2x. The root lies below the pinning frequency for the
    # samples here, safely below both the bare anisotropy and spin poles.
    low, high = 0., pin**2
    for _ in range(60):
        z = (low+high)/2
        inertia = 1+x*gap/(gap**2-z)
        curvature = x*gap**2/(gap**2-z)
        determinant = (pin**2-inertia*z)*(1-inertia*z)-curvature**2*z
        if determinant > 0:
            low = z
        else:
            high = z
    return (low+high)/2


def main():
    for x in (0.1, 1., 5.):
        # Independent cycle average of the canonical stress-energy of both
        # sinusoidal fields. Their relative amplitude is fixed by the mode.
        pin = 0.1
        soft, _, discriminant = oscillator_roots(x, pin)
        amplitude_sq = (x*soft/(1-soft**2))**2
        kinetic = soft**2*(1+amplitude_sq)
        potential = pin**2+amplitude_sq
        w = (kinetic-potential)/(kinetic+potential)
        assert isclose(w, -x*x/discriminant, abs_tol=1e-13)

        gap = 8.
        expected = 1+x/gap+x*x
        pin = 0.001
        squared_lapse = pin**2/spin_frequency_squared(x, gap, pin)
        assert isclose(squared_lapse, expected, rel_tol=1e-6)
        print(f"density/transition={x:g} cycle w={w:.8f} "
              f"finite-gap squared lapse={squared_lapse:.8f} limit={expected:.8f}")


if __name__ == "__main__":
    main()
