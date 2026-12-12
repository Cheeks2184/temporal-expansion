"""Long-wavelength radiation transfer across ideal electron pair disappearance."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from experiments.lepton_weak_freezeout import START, plasma


def readings(h, slip):
    return np.array([h-1, h-1-slip, -h])


def regular(f):
    h = 1/(3+.8*f)
    return readings(h, -.8*f*h)


def replay(n, step):
    nu = 7*np.pi**2/40
    photon = np.pi**2/15
    today = 2.7255*8.617333262e-11
    entropy = 4*photon*today**3/3
    a_dec = (entropy/plasma(START, n)[1])**(1/3)
    cold = nu*(a_dec*START)**4
    f_final = cold/(cold+photon*today**4)

    def at(a):
        return np.log(START/brentq(lambda t: a**3*plasma(t,n)[1]/entropy-1,
                                   1e-6, START, xtol=1e-17))

    def evolve(y, begin, end, free):
        # Time variable is ln(T_dec/T_gamma). Stop and restart at decoupling
        # because the photon heat capacity alone then determines cooling.
        def rhs(t, state):
            h, slip = state
            temp = START*np.exp(-t)
            rho, s, heat = plasma(temp, n)
            p = s*temp-rho
            if free:
                tn = START*a_dec*(s/entropy)**(1/3)
            else:
                tn = temp
                s += 4*nu*temp**3/3
                heat += 4*nu*temp**3
            total = rho+nu*tn**4
            r = .5*(1+(3*p+nu*tn**4)/total)
            f = nu*tn**4/total if free else 0.
            return heat/(3*s)*np.array([1-(2+r)*h+slip, -2*slip-1.6*f*h])

        sol = solve_ivp(rhs, (begin,end), y, method='DOP853', max_step=step,
                        rtol=2e-12, atol=2e-14)
        assert sol.success
        return sol.y[:, -1]

    dec = evolve([1/3,0], -14, 0, False)
    start, end = at(1e-10), at(1e-6)
    incoming = evolve(dec, 0, start, True)
    reset = readings(*evolve([0,0],start,end,True))
    propagated = readings(*evolve(incoming,start,end,True))
    diff = reset - np.array([regular(f_final),regular(.40),propagated])
    print(n, 'fraction',f_final,'dec',dec,'incoming',incoming,'reset',reset)
    print(diff, 'pass',np.max(abs(diff),axis=1)<1e-8)
    return diff


if __name__ == '__main__':
    a,b = replay(96,.04), replay(192,.02)
    print('movement',np.max(abs(a-b)))
    assert np.max(abs(a-b)) < 1e-10
    assert np.array_equal(abs(a)<1e-8,abs(b)<1e-8)
