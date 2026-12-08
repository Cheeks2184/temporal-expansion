"""Conditional kinematic and weak-source checks for signed disformal coupling."""
from math import isclose, sqrt

if __name__ == "__main__":
    # In units M=H_E=1, compute the lapse derivative two ways. The slope of
    # D can remain finite at D=0, when all metric null cones coincide.
    u, acceleration, slope = 1.0, -0.25, 1.0
    for coupling in (-0.2, 0.0, 0.3):
        b_squared = 1 - coupling * u**2
        charge = (coupling * acceleration + slope * u**2 / 2) / b_squared
        step = 1e-6

        def lapse(time):
            field = u * time + acceleration * time**2 / 2
            speed = u + acceleration * time
            return sqrt(1 - (coupling + slope * field) * speed**2)

        margin = -(lapse(step) - lapse(-step)) / (2 * step * lapse(0))
        assert isclose(margin, u * charge, rel_tol=1e-8)
    minimum_charge = 0.5 / sqrt(6)
    print(f"gap 1/2: minimum |Q|={minimum_charge:.7f}, force ratio={2*minimum_charge**2:.7f}")
    # H_min=70 km/s/Mpc and a 0.01 Mpc trajectory, with c in km/s.
    hubble_path = 70 * 0.01 / 299792.458
    margin_ceiling = sqrt(3) * 2e-15 / hubble_path
    assert 1.48e-9 < margin_ceiling < 1.49e-9
    print(f"10 kpc event, homogeneous path: sustained gap <= {margin_ceiling:.4g}")
