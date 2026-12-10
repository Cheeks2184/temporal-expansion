"""Independent ODE replay of the leading compensated system in notes 406–407.

Run with SciPy. The integrator evolves the field Q/D_i, and Phi/alpha_i, in
linear conformal time eta/eta_i. The bounds use the separate variables u and N.
"""
from math import hypot

from scipy.integrate import solve_ivp


def replay(wavenumber, initial_field, initial_slope):
    # initial_slope is du/d ln(a). Set eta_i = D_i = 1; scale the metric by
    # alpha_i to avoid subtracting nearly equal ordinary-radiation solutions.
    def rhs(time, state):
        field, velocity, potential, rate = state
        acceleration = -2 * velocity / time + (6 / time**2 - wavenumber**2) * field
        # u_N+17u = (eta Q' + 12 Q) / eta^5.
        source = time**3 * (time * velocity + 12 * field) / 15
        return (velocity, acceleration, rate,
                -4 * rate / time - wavenumber**2 * potential / 3 + source)

    initial = (initial_field, 5 * initial_field + initial_slope, 0.0, 0.0)
    b = initial_slope + 3 * initial_field
    pos_bound = abs(initial_field) + abs(b) / 5
    grad_bound = hypot(b, wavenumber * initial_field)

    def solve(tolerance):
        return solve_ivp(rhs, (1, 16), initial, t_eval=(2.0, 4.0, 8.0, 16.0), method="DOP853",
                         rtol=tolerance, atol=tolerance * 0.01)

    fine = solve(1e-12)
    coarse = solve(1e-10)
    if not fine.success or not coarse.success:
        raise RuntimeError("Compensated evolution did not reach the requested interval")
    ratios = []
    refinement = 0
    for i, t in enumerate(fine.t):
        field, velocity, potential, rate = fine.y[:, i]
        u = field / t**5
        gradient = (t * velocity - 2 * field) / t**5
        potential_bound = t**10 / 45 * (
            grad_bound * t**-2 * (1 - t**-8) / 8 + 2 * pos_bound * t**-3 * (1 - t**-7))
        rate_bound = t**10 / 15 * (
            grad_bound * t**-2 * (1 - t**-7) / 7
            + 14 * pos_bound * t**-3 * (1 - t**-6) / 6)
        ratios.append(abs(potential) / potential_bound)
        if abs(u) > t**-3 * (abs(initial_field) + abs(b) * (1 - t**-5) / 5) + 1e-12:
            raise ArithmeticError("Displacement outside analytic envelope")
        if hypot(gradient, wavenumber * t * u) > t**-2 * grad_bound + 1e-12:
            raise ArithmeticError("Gradient outside analytic envelope")
        if abs(t * rate) > rate_bound * (1 + 1e-10):
            raise ArithmeticError("Weyl potential derivative outside analytic envelope")
        refinement = max(refinement, abs(coarse.y[2, i] - potential) / potential_bound)
        if wavenumber == 0 and b == 0:
            exact = initial_field * 14 / 150 * ((t**7 - 1) / 7 - (1 - t**-3) / 3)
            if abs(potential - exact) > 1e-10 * potential_bound:
                raise ArithmeticError("Homogeneous analytic control disagrees")
    if max(ratios) > 1 + 1e-10 or refinement > 1e-8:
        raise ArithmeticError("Weyl potential exceeds envelope or fails refinement")
    return max(ratios), refinement


if __name__ == "__main__":
    for k, field, slope in ((0, 1, -3), (0.125, 1, -3), (0.125, 0, 1), (2, 1, 0)):
        ratio, refinement = replay(k, field, slope)
        print(f"k eta_i={k:g}, u_i={field:g}, initial slope={slope:g}: "
              f"maximum sampled potential/bound={ratio:.8f}, refinement={refinement:.3g}")
