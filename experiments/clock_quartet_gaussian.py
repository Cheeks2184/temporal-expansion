"""One-time Gaussian clock preparation in the finite torus of note 709."""
from math import sqrt, pi, exp
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
from scipy.special import ndtr, ndtri, gammainc
from experiments.clock_quartet_band import corner


def spectrum(n):
    # Aggregate all signed harmonics by squared radius, counting the origin once.
    m = np.arange(n)
    w = np.bincount(m*m, weights=(1-m/n)**2 * np.where(m, 2., 1.))
    weights = np.convolve(np.convolve(w,w),w)
    assert abs(weights.sum()-((2*n*n+1)/(3*n))**3)<1e-8
    i = np.flatnonzero(weights)[1:]
    return np.sqrt(i/3)/(n-1), weights[i]/weights[i].sum()


def probability(u,g):
    return quad(lambda t: sqrt(2/pi)*t*t*exp(-t*t/2)*ndtr((1-g*t)/u),
                0,14,epsabs=2e-13,epsrel=2e-13)[0]


def reverse(u,g):
    # Condition instead on the scalar rate, integrating the Maxwell CDF.
    return quad(lambda t: exp(-t*t/2)/sqrt(2*pi)*gammainc(1.5,((1+u*t)/g)**2/2),
                max(-14,-1/u),14,epsabs=2e-13,epsrel=2e-13)[0]


if __name__ == '__main__':
    n = 64
    k,w = spectrum(n)
    q = ndtri(.995)
    h0 = corner(q*q/2,n)
    # u*d >= c0*h^3 with d measured in displacement half-widths.
    c0 = 1/(q*q*h0**3)
    cap = 1/q
    def witness(h,lam):
        # Saturate displacement with mode variances proportional to 1/omega.
        omega = np.sqrt(k*k+lam)
        inv = w@(1/omega)
        u = c0*h**3*sqrt((w@omega)*inv)/cap
        g = h*cap*sqrt((w@(k*k/omega))/inv)/sqrt(75)
        return probability(u,g),u,g
    def best(h):
        result = minimize_scalar(lambda t: -witness(h,exp(t))[0],
                                 bounds=(-12,12),method='bounded')
        return -result.fun,exp(result.x)
    h = brentq(lambda h: best(h)[0]-.99,5,15)
    _,lam = best(h)
    print('field/rate, candidate, lambda',h0,h,lam)
    print(witness(h,lam),cap)
    assert abs(reverse(*witness(h,lam)[1:])-.99)<1e-8
    low,high = 11.80,11.85
    prob,u,g = witness(low,.08)
    assert prob>.99 and u<cap and abs(prob-reverse(u,g))<1e-8
    print('feasible',low,prob,u,g)
    # A family of Cauchy inequalities bounds every spectrum, not just the
    # optimized example. Pointwise upper sums avoid optimizer dependence.
    edges = np.linspace(c0*high**3/cap,cap,401)
    left,right = edges[:-1],edges[1:]
    g2 = np.zeros_like(right)
    for shift in np.r_[0.,np.logspace(-5,3,161)]:
        lower = (c0*high**3*(w@np.sqrt(k*k+shift))/right)**2-shift*cap**2
        g2 = np.maximum(g2,lower*high**2/75)
    t = np.linspace(0,10,5001)
    mass = np.diff(gammainc(1.5,t*t/2))
    arg = 1-np.sqrt(g2[:,None])*t[:-1]
    upper = ndtr(arg/np.where(arg>=0,left[:,None],right[:,None]))@mass
    worst = max(upper)+1e-12  # includes Maxwell tail above ten
    print('excluded',high,worst)
    assert worst<.99 and high/low<1.01
    for htest in (1,10,20,100,10**6):
        assert htest<=low or htest>=high
        print(htest,htest<=h0,htest<=low)
