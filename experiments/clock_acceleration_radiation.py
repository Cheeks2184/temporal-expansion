"""Finite radiation-density event response to the clock acceleration coefficient."""

from math import exp, hypot, log, sqrt

from experiments.finite_abundance_matching import rk_step


def background(a):
    # Densities in units of 3 M_Pl^2 H_*^2. At a=1 both species have density 1/2.
    radiation = 0.5 / a**4
    bare_speed_sq = 1.0 / (1 + a**6)
    dark = sqrt(bare_speed_sq / 2)
    return radiation, dark * a**6 * bare_speed_sq, bare_speed_sq, a * sqrt(radiation + dark)


def rhs(log_a, state, params):
    k, beta = params
    a = exp(log_a)
    radiation, enthalpy, bare_speed_sq, hubble = background(a)
    phi, delta_gamma, u_gamma, d, u_dark, _ = state
    rest_density = d + 3 * hubble * u_dark
    matching = beta * bare_speed_sq * (k / a)**2 / enthalpy
    effective_speed_sq = bare_speed_sq / (1 + matching)
    phi_prime = -hubble * phi + 1.5 * a**2 * (4 * radiation * u_gamma / 3 + enthalpy * u_dark)

    # Evolve the total gravitating dark density and retain both rest-to-coordinate
    # pressure terms, including the background derivative c_a^2 = -3 c_s^2.
    z_prime = -k**2 * u_gamma / 3
    d_prime = (-k**2 * u_dark + 3 * phi_prime
               - 3 * hubble * (effective_speed_sq + 3 * bare_speed_sq) * rest_density)
    rates = (phi_prime, 4 * (phi_prime + z_prime), delta_gamma / 4 + phi, d_prime,
             -hubble * u_dark + effective_speed_sq * rest_density + phi, z_prime)
    return tuple(rate / hubble for rate in rates)


def transfer(k, beta, column, steps):
    radiation, enthalpy, _, hubble = background(1)
    rest_dark, u_dark = column
    u_gamma = -enthalpy * u_dark / (4 * radiation / 3)
    delta_gamma = -enthalpy * rest_dark / radiation - 4 * hubble * u_gamma
    state = (0, delta_gamma, u_gamma, rest_dark - 3 * hubble * u_dark, u_dark, delta_gamma / 4)
    step = log(1.25) / steps
    residual = 0.0
    for index in range(steps):
        state = rk_step(rhs, index * step, step, state, (k, beta))
        a = exp((index + 1) * step)
        radiation, enthalpy, _, hubble = background(a)
        phi, delta_gamma, u_gamma, d, u_dark, z_integral = state
        total = radiation * (delta_gamma + 4 * hubble * u_gamma) + enthalpy * (d + 3 * hubble * u_dark)
        z = -phi + delta_gamma / 4
        residual = max(residual, abs(z - z_integral), abs(phi + 1.5 * a**2 * total / k**2))
    return z, residual


def main():
    # beta here denotes beta H_*^2 / rho_crit,*. One coefficient for all three modes.
    beta = 0.01 * 0.25 / (0.5 * 8**2)
    for k in (4, 8, 16):
        for coefficient in (beta, beta / 2):
            changes = []
            max_residual = max_refinement = 0.0
            for column in ((1, 0), (0, 1 / k)):
                estimates = []
                for steps in (256, 512):
                    reference, base_error = transfer(k, 0, column, steps)
                    perturbed, error = transfer(k, coefficient, column, steps)
                    estimates.append(perturbed - reference)
                    max_residual = max(max_residual, base_error, error)
                max_refinement = max(max_refinement, abs(estimates[1] - estimates[0]))
                changes.append(estimates[1])
            print(f"k={k} beta/beta*={coefficient / beta:g} density={changes[0]:+.9g} "
                  f"velocity={changes[1]:+.9g} norm={hypot(*changes):.9g} "
                  f"refinement={max_refinement:.3g} constraint/continuity={max_residual:.3g}")
            if max_refinement >= 1e-9 or max_residual >= 1e-8:
                raise ArithmeticError("Registered numerical accuracy failed")


if __name__ == "__main__":
    main()
