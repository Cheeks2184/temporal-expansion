"""Rolling-potential background checks in reduced Planck units, M = 1."""
from math import isclose, sqrt

from experiments.fluid_cones import fluid_point


def evaluate(coupling, velocity, density, w, potential, force, *, coupling_slope=0., check_derivative=False):
    """Compute both clock decelerations and the three-speed ratio in Planck units."""
    fluid = fluid_point(coupling, velocity, density, w * density, w)
    b = fluid.speeds[1]
    rho = velocity**2 / 2 + potential + density / b
    hubble = sqrt(rho / 3)
    total_pressure = velocity**2 / 2 - potential + b * w * density
    q_einstein = (1 + 3 * total_pressure / rho) / 2
    # The Euler equation differentiates both the scalar momentum and the
    # matter lapse with respect to the field when D depends on phi.
    source = force + coupling_slope * density * velocity**2 / (2*b**3)
    acceleration = (-3 * hubble * velocity * fluid.gradient - source) / fluid.kinetic
    # This form stays regular at a turning point of the field.
    q_material = q_einstein - (coupling * velocity * acceleration + coupling_slope * velocity**3 / 2) / (b**2 * hubble)
    speeds = fluid.speeds[:3]
    spread = max(speeds) / min(speeds)

    if not check_derivative:
        return q_einstein, q_material, spread

    # At the moderate parameters of this replay, independently approximate
    # the time derivative. Extremely steep slopes require higher precision.
    # Differentiate the Friedmann root along the sourced scalar and current
    # equations. The step scales with the local field and fluid timescales.
    step = 1e-5 * min(1 / hubble, (abs(velocity) or 1) / (abs(acceleration) or 1))
    def material_hubble(dt):
        u = velocity + dt * acceleration
        e = density - dt * 3 * hubble * density * (1 + w)
        v = potential + dt * force * velocity
        local_coupling = coupling + dt * coupling_slope * velocity
        lapse = sqrt(1 - local_coupling * u**2)
        return sqrt((u**2 / 2 + v + e / lapse) / 3) / lapse

    derivative = (material_hubble(step) - material_hubble(-step)) / (2 * step)
    direct = -1 - derivative / (b * (hubble / b)**2)
    assert isclose(direct, q_material, abs_tol=2e-6, rel_tol=2e-6), (direct, q_material)
    return q_einstein, q_material, spread


def main():
    q0, slope = 0.4, 2.0
    for excess in (0.02, 0.002, 0.0002):
        x = 1 + q0 / (3 + slope) + excess
        u = sqrt(x - 1)
        potential = u**2 * (3 / (1 + q0) - 1.5)
        force = slope * u**2 / sqrt(1 + q0)
        qe, qm, spread = evaluate(-1, u, sqrt(x) * u**2, 0, potential, force, check_derivative=True)
        assert isclose(qe, q0) and isclose(qm, -(3 + slope) * excess, abs_tol=1e-12)
        assert isclose(spread**2, x)
        print(f"dust  R={spread:.8f}  q_E={qe:.6f}  q_m={qm:.6f}")

    for u in (0.2, 0.1, 0.05):
        x = 1 + u**2
        qe, qm, spread = evaluate(-1, u, sqrt(x) * u**2, 1, 0, 2, check_derivative=True)
        expected = 1 + x - 3 * x * (x - 1) - 2 * sqrt(2)
        assert isclose(qe, 1 + x) and isclose(spread, x) and isclose(qm, expected)
        print(f"stiff R={spread:.8f}  q_E={qe:.6f}  q_m={qm:.6f}")

    # Positive coupling, a regular turning point, and the minimal-coupling limit.
    for coupling, velocity in ((0.25, 0.4), (-0.25, 0), (0, 0.4)):
        qe, qm, spread = evaluate(coupling, velocity, 0.6, 0.2, 0.1, -4, check_derivative=True)
        if not coupling or not velocity:
            assert isclose(qe, qm)
        else:
            hubble = sqrt((velocity**2 / 2 + 0.1 + 0.6 / sqrt(1 - coupling * velocity**2)) / 3)
            assert qe - qm <= abs(-4 / (hubble * velocity)) * (spread**2 - 1)


if __name__ == "__main__":
    main()
