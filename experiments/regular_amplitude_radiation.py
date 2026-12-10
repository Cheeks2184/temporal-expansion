"""Transfer the regular amplitude mode to a uniform-radiation-density event."""
from math import exp, log, sqrt

import numpy as np
from scipy.integrate import solve_ivp


def background(n, gap):
    a = exp(n)
    x = .0001*a**6
    ratio = .0001*a**4
    s = 1/(1+x)
    beta = ratio*sqrt(s)/(1+ratio*sqrt(s))
    alpha0 = 3*ratio*x
    weight = (1-beta)*s**1.5
    e = 2*beta - alpha0*weight/2
    k2 = (1-beta)*a**2
    gap2 = gap**2 * a**4 * (1-beta) * sqrt(s*1.0001)
    return x*s, alpha0, weight, beta, e, k2, gap2


def evaluate(n, state, gap):
    p, photon, vg, d, v, u, speed, event = state
    hfrac, alpha0, weight, beta, e, k2, gap2 = background(n, gap)
    rest = d + 3*v
    momentum = 2*(1-beta)*vg + weight*v/2
    slope = momentum-p
    # Radiation and metric variables carry the instantaneous normalization
    # alpha0 ∝ a^10. Dark variables use the incoming fractional amplitude.
    event_source = -k2*vg/3
    constraint = 2*k2*p + 6*momentum + 3*(1-beta)*photon + weight*d
    return [slope-10*p, 4*(slope+event_source)-10*photon,
            (-11+e)*vg+photon/4+p,
            -k2*v+3*alpha0*slope-3*((4-3*hfrac)*rest-u),
            (-2+e)*v+rest-u+alpha0*p,
            speed, -(1+e)*speed-(k2+gap2)*u+gap2*hfrac*rest,
            event_source-10*event], constraint


def transfer(gap, launch, step):
    n0 = log(launch)
    p, vg, d, v = -11/624, -1/312, 11/8, -3/8
    state = [p, 4*p, vg, d, v, 1., 0., 0.]
    # Compensate the small omitted gradient corrections at finite launch.
    _, residual = evaluate(n0, state, gap)
    state[1] -= residual / (3*(1-background(n0, gap)[3]))
    state[-1] = -p + state[1]/4
    grid = np.unique(np.r_[np.linspace(n0, 0., 221), log(.01)])
    sol = solve_ivp(lambda n, state: evaluate(n, state, gap)[0], (n0, 0), state,
                    method="DOP853", t_eval=grid, max_step=step, rtol=1e-12, atol=2e-15)
    if not sol.success:
        raise RuntimeError(sol.message)
    peak = max(abs(evaluate(n, q, gap)[1]) for n, q in zip(grid, sol.y.T))
    peak = max(peak, max(abs(sol.y[-1]+sol.y[0]-sol.y[1]/4)))
    early = sol.y[-1, np.searchsorted(grid, log(.01))]/.01**2
    return sol.y[[0, 5, -1], -1], peak, early


if __name__ == "__main__":
    for gap in (.1, 1., 10., 100.):
        coarse, old_peak, _ = transfer(gap, 1e-4, .05)
        fine, peak, early = transfer(gap, 1e-5, .025)
        drift = abs(fine[-1]-coarse[-1])
        assert drift < 1e-8 and max(old_peak, peak) < 1e-7
        if gap == .1:
            assert abs(early*11232-1) < 1e-4
        print(f"M/Hr={gap:g} phi/alpha0={fine[0]:+.10g} U={fine[1]:+.10g} "
              f"event/alpha0={fine[-1]:+.10g} refinement={drift:.3g} "
              f"constraint={max(old_peak,peak):.3g} early={early:.10g} "
              f"resolved={abs(fine[-1]) > 1e-7}")
