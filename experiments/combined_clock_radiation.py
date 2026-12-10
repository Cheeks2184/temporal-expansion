"""Order-reduced response of a complete Hessian invariant at a radiation event."""

from math import exp, log

from experiments.clock_acceleration_radiation import background, rhs, transfer
from experiments.finite_abundance_matching import rk_step


def pressure_source(a, state, k, rates):
    """Derivative of the excess dark rest pressure / enthalpy on a bare solution."""
    radiation, h, s, conformal_h = background(a)
    H = conformal_h / a
    H_dot = -1.5 * (h + 4*radiation/3)
    s_dot = -6*H*s*(1-s)
    _, _, u_gamma, d, u_dark, _ = state
    D = d + 3*conformal_h*u_dark
    # The bare momentum and Einstein constraints eliminate the metric derivatives.
    relative_u = u_gamma - u_dark
    F = -k**2*u_dark/a + 6*a*radiation*relative_u
    D_dot = F - 9*H*s*D
    ug_dot, ud_dot = H*rates[2], H*rates[4]
    F_dot = k**2/a*(H*u_dark - ud_dot) + 6*a*radiation*(ug_dot - ud_dot - 3*H*relative_u)
    U = -2*s*(F - 3*H*s*D)
    U_dot = -2*s_dot*(F - 3*H*s*D) - 2*s*(
        F_dot - 3*(H_dot*s + H*s_dot)*D - 3*H*s*D_dot)
    alpha = -s*D
    return (1-s)**2/h * (-2*s*U_dot + 6*H*s*(1-4*s)*U - s*(1+s)**2*(k/a)**2*alpha)


def tangent_rhs(log_a, state, params):
    k, insertion = params
    bare, tangent = state[:6], state[6:]
    rates = rhs(log_a, bare, (k, 0))
    response = list(rhs(log_a, tangent, (k, 0)))
    a = exp(log_a)
    conformal_h = background(a)[3]
    source = insertion*pressure_source(a, bare, k, rates)
    response[3] -= 3*source
    response[4] += source/conformal_h
    return (*rates, *response)


def event(k, column, steps, insertion=1):
    rad, h, _, conformal_h = background(1)
    D, ud = column
    ug = -h*ud/(4*rad/3)
    photon = -h*D/rad - 4*conformal_h*ug
    state = (0, photon, ug, D-3*conformal_h*ud, ud, photon/4) + (0,)*6
    residual = 0
    step = log(1.25)/steps
    for i in range(steps):
        state = rk_step(tangent_rhs, i*step, step, state, (k, insertion))
        a = exp((i+1)*step)
        rad, h, _, conformal_h = background(a)
        for part in (state[:6], state[6:]):
            phi, photon, ug, d, ud, Z = part
            comoving = rad*(photon+4*conformal_h*ug) + h*(d+3*conformal_h*ud)
            residual = max(residual, abs(phi + 1.5*a*a*comoving/k**2), abs(Z+phi-photon/4))
    return state[5], state[-1], residual


def main():
    for k in (4, 8, 16):
        for column in ((1, 0), (0, 1/k)):
            older = event(k, column, 256)
            base, derivative, residual = event(k, column, 512)
            null = event(k, column, 256, insertion=0)
            benchmark = transfer(k, 0, column, 512)[0]
            drift = abs(derivative-older[1])
            if (abs(base-benchmark) > 1e-12 or null[1] != 0 or
                    max(residual, older[2], null[2]) >= 1e-8 or drift >= 1e-7):
                raise ArithmeticError("Registered numerical control failed")
            print(k, column, "base", base, "derivative", derivative, "refinement", drift,
                  "constraint and continuity", residual, "resolved", abs(derivative)>10*max(1e-8, drift))


if __name__ == "__main__":
    main()
