"""Finite compression with dust-synchronous gravity, protocols 659–660."""
from math import sqrt

import numpy as np
from scipy.integrate import solve_ivp

K = 150.0
START = 0.95


def background(a):
    g = 17 / (17 + 3 * a**6)
    dust = 0.93 / a**3
    rho = 2.07 * sqrt(g / 0.85)
    return g, dust, rho * (1 - g), sqrt((dust + rho) / 3)


def evolve(ratio, shifted, tol):
    v = ratio * sqrt(background(START)[2])

    def evaluate(a, y, check=False):
        x, dx, h, dh, eta, q, dq = y
        g, dust, w, hub = background(a)
        mass = w - v**2
        strain = x - h / 2
        if ratio:
            mu = 0.99 * mass
            bulk = 0.01 * mass - 4 * mu / 3
            penalty = bulk + 3 * g * w - v**2
            b = 3 * hub * penalty / v
            curvature = 9 * hub**2 * penalty / v**2 + 1.5 * (dust + w)
        else:
            # Joint v, epsilon limit. No heavy oscillator is evolved.
            mu, bulk, b, curvature = w, -3 * g * w, 0, 0
        density = -dust * h / 2 + mass * strain + v * (dq - 3 * hub * q)
        pressure = bulk * strain + b * q + v * (dq + 3 * hub * q)
        if check:
            terms = (hub * dh, -2 * K**2 * eta / a**2, -density)
            return sum(terms), max(1, *map(abs, terms)), sqrt(curvature)

        axial = bulk * strain + b * q + 4 * mu * (strain - 3 * eta) / 3
        drag = hub * (5 - 3 * (1 - 3 * g) * w / mass)
        # State rates use proper time. Integration uses scale factor.
        return np.array([
            dx, -drag * dx - (K / a)**2 * axial / mass,
            dh, -2 * hub * dh - density - 3 * pressure,
            (v * q - a**2 * mass * dx / K**2) / 2,
            dq, -3 * hub * dq - (curvature + (K / a)**2) * q - b * strain - v * dh / 2,
        ]) / (a * hub)

    q0 = -v / (3 * background(START)[3]) if shifted else 0
    initial = [0, 0, -2, 0, 0, q0, 0]
    initial[4] = evaluate(START, initial, True)[0] * START**2 / (2 * K**2)
    sol = solve_ivp(evaluate, (START, 1), initial, method="DOP853",
                    atol=tol / 1000, rtol=tol, t_eval=np.linspace(START, 1, 101))
    if not sol.success:
        raise RuntimeError(sol.message)
    checks = np.array([evaluate(a, y, True) for a, y in zip(sol.t, sol.y.T)])
    error = np.max(abs(checks[:, 0]) / checks[:, 1])
    return np.array([sol.y[0, -1], -sol.y[2, -1] / 2]), error, checks[0, 2]


if __name__ == "__main__":
    for ratio in (0, 0.003, 0.03, 0.3):
        for shifted in ((True, False) if ratio else (False,)):
            coarse, ec, _ = evolve(ratio, shifted, 1e-9)
            fine, ef, scale = evolve(ratio, shifted, 1e-11)
            drift = np.max(abs(fine - coarse) / np.maximum(1, abs(fine)))
            print(ratio, shifted, *fine, max(ec, ef), drift, scale, abs(fine[0]) > 10)
            assert max(ec, ef, drift) < 1e-6
