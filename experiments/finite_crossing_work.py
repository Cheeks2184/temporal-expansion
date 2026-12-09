"""Renormalized work across symmetric matching surfaces of one free linear sweep."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre

SURFACES = np.array([4., 8.])


def work(order, tolerance, cutoff=8.):
    nodes, weights = roots_legendre(order)
    q = (nodes + 1)*cutoff/2
    measure = weights*cutoff/2 * q**2*np.exp(-math.pi*q*q/2)/(2*math.pi**2)

    def derivatives(s, state):
        even, de, odd, do, integrated = state.reshape(5, -1)
        omega2 = q*q + s*s
        # The last row integrates the mass force along the flight independently
        # of the endpoint energy expression. Both use the same real modes.
        return np.array([de, -omega2*even, do, -omega2*odd, 2*s*even*odd]).ravel()

    initial = np.zeros((5, order))
    initial[[0, 3]] = 1.
    sol = solve_ivp(derivatives, (0., SURFACES[-1]), initial.ravel(), method='DOP853',
                    rtol=tolerance, atol=tolerance/100, t_eval=SURFACES)
    if not sol.success:
        raise ArithmeticError(sol.message)
    even, de, odd, do, integrated = sol.y.reshape(5, order, -1)
    energy = de*do + (q[:, None]**2 + SURFACES**2)*even*odd
    return np.stack((measure @ energy, measure @ integrated))


def tail_bound(surface, cutoff=8.):
    alpha = math.pi/2
    return (math.exp(-alpha*cutoff**2)*(cutoff**2 + surface**2 + 1/alpha)
            /(4*math.pi**2*alpha))


def main():
    previous = work(64, 2e-10)
    fine = work(96, 2e-12)
    for i, s in enumerate(SURFACES):
        energy, force_work = fine[:, i]
        residual = abs(energy - force_work)
        change = np.max(np.abs(previous[:, i] - fine[:, i]))
        tail = tail_bound(s)
        print(f's={s:g} energy={energy:.12g} work={force_work:.12g} '
              f'residual={residual:.3g} refinement={change:.3g} tail_bound={tail:.3g} '
              f'mass_only={s/(2*math.pi)**3:.12g}')
        if not np.isfinite(fine[:, i]).all() or max(residual, change, tail) >= 1e-8:
            raise ArithmeticError('Finite crossing control missed its accuracy requirement')


if __name__ == '__main__':
    main()
