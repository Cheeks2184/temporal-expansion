"""Linear transfer on the exact physical distance copy, in dust-comoving gauge."""
from math import exp, log

import numpy as np
from scipy.integrate import solve_ivp

from experiments.annular_ricci import CALIBRATIONS
from experiments.finite_growth import C_KMS, Model, background, rhs

SPAN = (-log(3.33), -log(1.295))


def integrate(fn, data, tol):
    result = solve_ivp(fn, SPAN, data, method="DOP853", rtol=tol, atol=tol/1000)
    if not result.success:
        raise RuntimeError(result.message)
    return result.y[:, -1]


def transfer(model, K, forced, tol):
    k = K*100*model.h/C_KMS
    om, ox, u, s, b, j, q2 = background(exp(SPAN[0]), k, model)
    S = V = 0.
    if forced:
        # A'/A = M'/M + P/D - s'/s. The constrained s obeys s'/s=-6u.
        A = 1.5*om/s
        derivative = A*(-1-2*j+1+(0 if model.canonical_sound else 6*u))
        B = -3*(1-j)+3*(s-b)*A-derivative-2*j*A
        V = (1+B/q2)/q2
        S = A/q2-3*V
    d, p, S, V = integrate(lambda x, y: rhs(x, y, k, model), [1, 1, S, V], tol)
    om, ox, u, *_ = background(exp(SPAN[1]), k, model)
    return np.array([d, p, om*d+ox*u*(S+3*V)])


def leading(model, tol):
    # At K=1, inverse q² equals (a H/H0)².
    def terms(x):
        om, ox, u, s, _, j, q2 = background(exp(x), 100*model.h/C_KMS, model)
        return 1.5*om, 1+j, 1.5*ox*u*u/(s*q2)

    def evolution(x, y):
        d, p, f, v = y
        mass, friction, direct = terms(x)
        return p, mass*d-friction*p, v, mass*(f+direct*d)-friction*v

    d, p, f, v = integrate(evolution, [1, 1, 0, 0], tol)
    return np.array([f/d, v/p, f/d+terms(SPAN[1])[2]])


def compare(tol):
    for name, (_, (m, y)) in CALIBRATIONS.items():
        models = [Model(matter=m, y0=y, kappa=2, canonical_sound=c) for c in (False, True)]
        expected = leading(models[0], tol)
        print(name, "limit", *expected)
        yield expected
        for forced in (True, False):
            for K in (10, 30, 100, 300, 1000):
                r, c = [transfer(model, K, forced, tol) for model in models]
                scaled = K*K*(r-c)/c
                print(name, forced, K, *scaled, "relative error", scaled[2]/expected[2]-1)
                yield scaled


if __name__ == "__main__":
    coarse, fine = (np.array(list(compare(t))) for t in (1e-10, 1e-12))
    print("max refinement", np.max(np.abs(coarse-fine)))
    np.testing.assert_allclose(coarse, fine, rtol=0, atol=1e-6)
