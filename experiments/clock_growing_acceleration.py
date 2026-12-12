"""Single growing cosine on the rounded mathematical dust history."""
from math import exp, log, sqrt

import numpy as np
from scipy.integrate import solve_ivp


def background(a,k):
    g = 17/(17+3*a**6)
    density = .69*sqrt(g/.85)
    e2 = .31/a**3+density
    b = 1.5*.31/a**3/e2
    f = 1.5*density*(1-g)/e2
    return b, f, g, k**2/(a*a*e2)


def states(k,fine):
    def rhs(time, state):
        b,f,g,q2 = background(exp(time),k)
        m,p,d,z = state
        # Divide all four variables by a to regularize the incoming state.
        return (p+3*f*z-m,(b+f-3)*p+b*m+f*d,
                p-(9*g+1)*d-(q2+3*b)*z,g*d-(b+f+1)*z)
    start = 1e-13 if fine else 1e-11
    tol = 1.e-12 if fine else 1.e-10
    sol = solve_ivp(rhs,(log(start),0),(1,1,5/59,2/59),method='DOP853',
                    rtol=tol,atol=tol*1e-6,t_eval=np.log([.5,2/3,1]))
    assert sol.success
    for time,(m,p,d,z) in zip(sol.t,sol.y.T):
        b,f,g,q2 = background(exp(time),k)
        yield b,f,g,q2,m,p,d,z,rhs(time,(m,p,d,z))[2]+d


def solve(k,fine):
    for b,f,g,q2,m,p,d,z,dp in states(k,fine):
        l = -g*d
        div = q2*z-p
        t = div+3*b*z
        curvature = 4*(b*m+f*d-div)
        # The Hamiltonian constraint uses dust density on the clock slice.
        np.testing.assert_allclose(curvature/4+t,b*(m+3*z)+f*d,atol=1e-11)
        np.testing.assert_allclose(-g*dp+6*g*(1-g)*d,g*t-3*(2+g)*l,atol=1e-11)
        terms = np.array([(2+3*g)*t*t/9-(7+3*g)*l*t/3-1.5*l*l,
                          -2*div**2/9, -l*curvature/6, -q2*l*l/3,
                          -b*q2*z*z/2, (3-2*b)*(.5-(1-g)*(7/(12*g)+.25))*l*l])
        yield terms.sum()*q2/m**2, b*b/3-b/2*(p/m)**2


if __name__ == '__main__':
    for k in (150,300,600):
        a,b = (np.array(list(solve(k,f))) for f in (False,True))
        print(k,b,'error',b[:,0]-b[:,1],'movement',abs(a-b).max(),flush=True)
        assert (b[:,0]>0).all()
        assert abs(b[:,0]-b[:,1]).max() < .0025
        assert abs(a-b).max() < .00001
