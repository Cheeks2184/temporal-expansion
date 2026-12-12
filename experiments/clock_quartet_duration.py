"""Retarded distinct jets in the expanding radiation limit of note 700."""
from cmath import exp
from math import sqrt
from scipy.integrate import solve_ivp

TIMES = (20,50,100,200)


def solve(h, fine):
    e = 1/h
    def rhs(z, y):
        # Linear, d²=2 and d²=1 pairs, and normalized cubic output.
        f,v,p,b,q,c,s,d = y[:8]
        a = sqrt(1+2*z*e)
        drag = 3*e/a**2
        w = a**-2-6*e**2/a**4
        pair = p+2*q
        g = a**-9
        source = a**-14*f**3-(8/3)*e**2*g*f*pair
        trace = (4*g*f**3 - 2*v*(b+2*c) + 2*f*(p+q)/a**2
                 - 18*e*a**3*d - 216*e**2*a*s - 24*e**2*pair*f/a**4)
        return (v,-drag*v-w*f,b,-drag*b-(w+1/a**2)*p-g*f*f,
                c,-drag*c-w*q-g*f*f,d,-drag*d-w*s+source,
                exp(1j*z)*trace,exp(1j*2*z/(a+1))*trace)

    tol = 2e-13 if fine else 2e-11
    sol = solve_ivp(rhs,(0,TIMES[-1]),[0j,1]+[0]*8,t_eval=TIMES,method='DOP853',
                    rtol=tol,atol=tol*.01,max_step=.05 if fine else .1)
    assert sol.success
    for z, y in zip(TIMES,sol.y.T):
        f,v,p,b,q,c,s,d,j,k = y
        if not e:
            # In the frozen equations trace = f³ - (∂²+1)[f(p+2q)].
            boundary = v*(p+2*q)+f*(b+2*c)-1j*f*(p+2*q)
            assert abs(j-exp(1j*z)*(d-1j*s-boundary)) < 1e-8
        yield (j/z,k/z,exp(1j*z)*(d-1j*s)/z)


if __name__ == '__main__':
    for h in (float('inf'),1e4,1e6):
        for z, coarse, fine in zip(TIMES,solve(h,False),solve(h,True)):
            err = max(abs(x-y) for x,y in zip(coarse,fine))
            print(h,z,*(f'{x:.8f}' for x in fine), 'relative',
                  *(f'{abs(x/.375j-1):.7f}' for x in fine), 'grid',err,flush=True)
            assert err < 1e-7
