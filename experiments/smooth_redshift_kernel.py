"""Second-order growth shortcuts in density and velocity for note 544."""
import numpy as np
from scipy.integrate import solve_ivp

Z = np.array([0., .44, .60, .73])


def compare(rolling, fine):
    def rhs(n, state):
        a = np.exp(n)
        x = 17/(17+3*a**6) if rolling else 1.
        density = .69*np.sqrt(x/.85) if rolling else .69
        m = .31/(.31+a**3*density)
        c = .5+1.5*x*(1-m)
        f, delta, e = state
        return [1.5*m-f*f-c*f, e-2*f*delta,
                1.5*m*delta-(2*f+c)*e+3*(m-f*f)/7]

    start = 1e-5 if fine else 1e-3
    tol = 1e-12 if fine else 1e-9
    sol = solve_ivp(rhs, (np.log(start), 0), [1., 0., 0.], t_eval=-np.log1p(Z[::-1]),
                    method="DOP853", rtol=tol, atol=tol/100)
    assert sol.success
    f, delta, e = sol.y[:, ::-1]
    assert np.all(f>0) and np.all(delta>0) and np.all(e>0)
    return np.array([f, delta, e/f, delta+e, 2*delta+e]).T


if __name__ == "__main__":
    for rolling in (True, False):
        coarse, fine = [compare(rolling, flag) for flag in (False, True)]
        print(rolling, abs(coarse-fine).max(), fine, .2*fine[:, 1:] < .0025)
        np.testing.assert_allclose(coarse, fine, rtol=0, atol=1e-7)
