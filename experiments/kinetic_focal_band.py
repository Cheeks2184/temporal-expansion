"""First focal threshold in the reference expansion, using ln a as time."""
from math import atan, exp, log, pi

from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from experiments.annular_ricci import CALIBRATIONS

SPAN = (-log(3.33), 0.)


def coefficients(x, point):
    m, y = point
    a = exp(x)
    s = y+(1-y)*a**6
    matter = m/a**3
    om = matter/(matter+(1-m)/s**.5)
    return 2-1.5*(om+(1-om)*(1-y)*a**6/s), 1.5*om


def solve(point, eta, amplitude, phase):
    def rhs(x, state):
        friction, mass = coefficients(x, point)
        if phase:
            from math import cos, sin
            c, s = cos(state[0]), sin(state[0])
            return [s*s-friction*c*s+amplitude*mass*c*c]
        b, v = state
        return v, -friction*v-amplitude*mass*b

    initial = [atan(eta)] if phase else [1., -eta]
    result = solve_ivp(rhs, SPAN, initial, method="DOP853", max_step=.025,
                       rtol=1e-11, atol=1e-13,
                       events=None if phase else lambda x, state: state[0])
    if not result.success:
        raise ArithmeticError(result.message)
    return result.y[0, -1]-(pi/2 if phase else 0), result.t_events


def threshold(point, eta):
    def residual(a):
        return solve(point, eta, a, True)[0]
    if residual(0) >= 0:
        raise ValueError("no margin at zero")
    high = 1.
    while residual(high) < 0:
        high *= 2
    limit = brentq(residual, 0, high)
    left, right = .99*limit, 1.01*limit
    direct = brentq(lambda a: solve(point, eta, a, False)[0], left, right)
    if len(solve(point, eta, left, False)[1][0]) or len(solve(point, eta, right, False)[1][0]) != 1:
        raise ArithmeticError("first crossing not isolated")
    if abs(direct-limit) > 1e-6:
        raise ArithmeticError("phase mismatch")
    return limit, direct, solve(point, eta, 1., False)[0]


if __name__ == "__main__":
    for name, pair in CALIBRATIONS.items():
        for model, point in zip(("vacuum", "rolling"), pair):
            for eta in (0., .5):
                print(name, model, eta, *threshold(point, eta))
