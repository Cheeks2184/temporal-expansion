"""Physical-density replay of the regular radiation and rolling-clock mode."""

import math


def evolve(free_fraction, endpoint_ratio, endpoint_x, last_moment, steps):
    # Choose the radiation-only horizon at a=1. Use the physical (unshifted)
    # angular brightness from Ma and Bertschinger; stored moments are F_l/u².
    start = -10.0
    step = -start / steps

    def background(n):
        u = math.exp(n)
        x = endpoint_x * u**6
        sound = 1 / (1 + x)
        ratio = endpoint_ratio * u**4 * math.sqrt(sound)
        beta = ratio / (1 + ratio)
        alpha = 3 * beta * x * sound
        return u, sound, beta, alpha, 2 * beta - alpha / 2

    def evaluate(n, state):
        phi, dark, v, gamma, vg, nu, vn, *moments = state
        u, sound, beta, alpha, e = background(n)
        k = u * math.sqrt(1 - beta)
        psi = phi - 3 * free_fraction * moments[0]
        total_flow = (1 - free_fraction) * vg + free_fraction * vn
        momentum = 2 * (1 - beta) * total_flow + alpha * v / 2
        slope = momentum - psi
        rest = dark + 3 * v
        radiation = (1 - free_fraction) * gamma + free_fraction * nu
        constraint = 2 * k**2 * phi + 6 * momentum + 3 * (1 - beta) * radiation + alpha * dark
        deriv = [slope, -k**2*v - 12*sound*rest + 3*slope,
                 (-2+e)*v + sound*rest + psi,
                 -4*k**2*vg/3 + 4*slope, (-1+e)*vg + gamma/4 + psi,
                 -4*k**2*vn/3 + 4*slope, (-1+e)*vn + nu/4 + psi - u**2*moments[0]/2]
        deriv.append(-2*moments[0] + 8*(1-beta)*vn/15 - 3*k*moments[1]/5)
        # Reflect no incoming moment from beyond the numerical cutoff. The
        # analytical estimate uses the full hierarchy; vary this cutoff here.
        for ell in range(3, last_moment + 1):
            above = moments[ell-1] if ell < last_moment else 0.0
            stream = (ell*moments[ell-3] - (ell+1)*above) / (2*ell+1)
            deriv.append(-2*moments[ell-2] + k*stream)
        return deriv, constraint

    phi = 1 + 2 * free_fraction / 5
    state = [phi, -1.5, 0.5, -2.0, 0.5, -2.0, 0.5, 2/15] + [0.0]*(last_moment-2)
    # Use a common initial radiation shift to enforce the Hamiltonian
    # constraint while preserving its prescribed relative entropy.
    residual = evaluate(start, state)[1]
    correction = residual / (3 * (1 - background(start)[2]))
    state[3] -= correction
    state[5] -= correction
    peak = 0.0
    for index in range(steps):
        n = start + index * step
        first, residual = evaluate(n, state)
        peak = max(peak, abs(residual))
        def shifted(derivative, fraction):
            return [q + fraction*step*d for q, d in zip(state, derivative)]
        second = evaluate(n + step/2, shifted(first, 0.5))[0]
        third = evaluate(n + step/2, shifted(second, 0.5))[0]
        fourth = evaluate(n + step, shifted(third, 1))[0]
        state = [q + step*(a+2*b+2*c+d)/6
                 for q, a, b, c, d in zip(state, first, second, third, fourth)]
    return state[1] + 3*state[2], max(peak, abs(evaluate(0, state)[1]))


if __name__ == "__main__":
    for f, reference in [(0, -0.0579654552), (0.41, -0.0640940987), (1, -0.0729139275)]:
        leading, constraint0 = evolve(f, 0, 0, 10, 1200)
        finite, constraint1 = evolve(f, 1e-4, 1e-4, 8, 800)
        fine, constraint2 = evolve(f, 1e-4, 1e-4, 12, 1600)
        peak = max(constraint0, constraint1, constraint2)
        assert abs(leading - reference) < 2e-8 and abs(fine - finite) < 2e-8
        assert peak < 2e-8 and abs(fine-leading) < 0.005
        print(f"f={f:g} I={fine:.10f} correction={fine-leading:+.4e} "
              f"refinement={abs(fine-finite):.2e} constraint={peak:.2e}")
