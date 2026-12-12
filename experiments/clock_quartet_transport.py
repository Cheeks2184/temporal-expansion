"""Comoving mode cost and a uniform covariance comparison for note 711."""
from experiments.clock_quartet_gaussian import spectrum, corner, ndtri, np, sqrt, probability
from scipy.special import gammaincc


def check(n=64,h=11.80,lam=.08):
    k,w = spectrum(n)
    q = ndtri(.995)
    c = 1/(q*q*corner(q*q/2,n)**3)
    omega = np.sqrt(k*k+lam)
    v = 1/(q*q*(w@(1/omega))*omega)
    u2 = (c*h**3)**2/v
    alpha = 5*c*h**2*q*q*(w@(1/omega))
    assert np.allclose(u2/v,(alpha*h*omega/5)**2,rtol=1e-13)
    u,g = sqrt(w@u2),h*sqrt(w@(v*k*k)/75)
    print('alpha, u, g, lower', alpha,u,g,probability(u,g)-gammaincc(1.5,.5/g**2))
    # Count raw Fourier modes on exactly the same shell grid, without gains.
    m = np.arange(n)
    a = np.bincount(m*m,weights=np.where(m,2.,1.))
    counts = np.convolve(np.convolve(a,a),a)
    counts = counts[np.flatnonzero(counts)[1:]]
    assert counts.sum()==(2*n-1)**3-1
    b = counts/(((2*n*n+1)/(3*n))**3-1)
    raw = sqrt(b@v),sqrt(b@u2)
    print('raw d,u, geometric lower',*raw,sqrt(c*h**3*b.sum()))
    assert .804<alpha<.806 and probability(u,g)-gammaincc(1.5,.5/g**2)>.99
    assert min(raw)>1 and c*h**3*b.sum()>1/q**2


if __name__ == '__main__':
    check()
