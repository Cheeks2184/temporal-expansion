"""Growing spherical dust outflow at a prescribed nonlinear enclosed deficit."""
from math import cosh, exp, log, sinh, sqrt
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def eds(u):
    eta = brentq(lambda t: 4.5*(sinh(t)-t)**2/(cosh(t)-1)**3 - (1-u), .1, 6)
    return 3*(1.5*sinh(eta)*(sinh(eta)-eta)/(cosh(eta)-1)**2-1)/u


def shell(kind, z, target, fine):
    start = 5e-5 if fine else 1e-4
    tol = 2e-12 if fine else 1e-10

    def rhs(n, state):
        f, u, w = state
        a = exp(n)
        x = 17/(17+3*a**6) if kind == 'rolling' else 1.
        dark = .69*sqrt(x/.85) if kind == 'rolling' else .69
        m = 1. if kind == 'eds' else .31/(.31+dark*a**3)
        lam = 1.5*m/f**2
        return (1.5*m-f*(f+.5+1.5*x*(1-m)), f*u*w*(1-u),
                f*(lam-(lam-1)*w-(1-2*u/3)*w*w))

    def terminal(amplitude):
        # Vary the enclosed seed until each history reaches the same deficit.
        u = amplitude*start
        sol = solve_ivp(rhs,(log(start),-log(1+z)),(1.,u,1+4*u/21),
                        method='DOP853',rtol=tol,atol=tol*1e-4)
        assert sol.success
        return sol.y[1:,-1]

    seed = brentq(lambda d: terminal(d)[0]-target, .01, 30)
    return terminal(seed)[1]


if __name__ == '__main__':
    for z in (.54,.69):
        for u in (.2,.5,.8):
            rows = [[shell(k,z,u,fine) for k in ('rolling','vacuum','eds')]
                    for fine in (False,True)]
            movement = max(abs(a-b) for a,b in zip(*rows))
            r,v,e = rows[-1]
            print(z,u,r,v,r/v-1,e,movement,abs(e-eds(u)))
            assert movement < 1e-6 and abs(e-eds(u)) < 1e-6
