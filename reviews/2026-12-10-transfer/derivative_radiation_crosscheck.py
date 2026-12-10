"""Independent replay of the synthetic radiation event at revision 1800ddd.

Evolve both uniform-density curvatures in scale factor. Solve the Hamiltonian
constraint algebraically and integrate the momentum constraint as a diagnostic.
No project solver or third-party numerical package is used.
"""

from math import hypot, sqrt


def material(a):
    c2 = 1 / (1 + a**6)
    rho = sqrt(c2 / 2)
    rad = 0.5 / a**4
    return c2, rho * a**6 * c2, rad, a * sqrt(rho + rad)


def potential(a, k, state):
    zd, zg, ud, ug, _ = state
    _, h, rad, hubble = material(a)
    grav = 1.5 * a**2
    return -grav * (3 * h * (zd + hubble * ud) + 4 * rad * (zg + hubble * ug)) / (
        k**2 + grav * (3 * h + 4 * rad)
    )


def rates(a, state, k, beta):
    zd, zg, ud, ug, _ = state
    phi = potential(a, k, state)
    c2, h, rad, hubble = material(a)
    speed = c2 / (1 + beta * c2 * (k / a)**2 / h)
    rest = 3 * (zd + phi + hubble * ud)
    prime = (-k**2 * ud / 3 - hubble * (speed + 3 * c2) * rest,
             -k**2 * ug / 3, -hubble * ud + speed * rest + phi,
             zg + 2 * phi, -hubble * phi + 1.5 * a**2 * (h * ud + 4 * rad * ug / 3))
    return tuple(value / (a * hubble) for value in prime)


def midpoint(a, state, interval, count, k, beta):
    step = interval / count
    past = state
    now = tuple(x + step * v for x, v in zip(state, rates(a, state, k, beta)))
    for index in range(1, count):
        slope = rates(a + index * step, now, k, beta)
        past, now = now, tuple(x + 2 * step * v for x, v in zip(past, slope))
    end_slope = rates(a + interval, now, k, beta)
    return tuple((x + y + step * v) / 2 for x, y, v in zip(past, now, end_slope))


def solve(k, beta, velocity, steps):
    _, h, rad, hubble = material(1)
    rest, ud = (0, 1/k) if velocity else (1, 0)
    ug = -3 * h * ud / (4 * rad)
    state = (rest / 3 - hubble * ud, -h * rest / (4 * rad) - hubble * ug, ud, ug, 0)
    error = 0
    interval = 0.25 / steps
    for index in range(steps):
        a = 1 + index * interval
        estimates = [midpoint(a, state, interval, n, k, beta) for n in (2, 4, 8)]
        # Extrapolate the even-power error expansion twice.
        fine = [tuple((4*y - x)/3 for x, y in zip(left, right))
                for left, right in zip(estimates, estimates[1:])]
        state = tuple((16*y-x)/15 for x, y in zip(*fine))
        error = max(error, abs(potential(a + interval, k, state) - state[-1]))
    return state[1], error


def main():
    for k in (4, 8, 16):
        for beta in (1/12800, 1/25600):
            rows = []
            constraint = 0
            for steps in (32, 64):
                row = []
                for velocity in (False, True):
                    base, err0 = solve(k, 0, velocity, steps)
                    change, err1 = solve(k, beta, velocity, steps)
                    row.append(change - base)
                    constraint = max(constraint, err0, err1)
                rows.append(row)
            refinement = max(abs(x-y) for x, y in zip(*rows))
            assert refinement < 1e-9 and constraint < 1e-8
            print(k, beta, *(f"{v:+.10g}" for v in rows[1]), f"{hypot(*rows[1]):.10g}",
                  f"refinement={refinement:.3g}", f"momentum={constraint:.3g}")


if __name__ == "__main__":
    main()
