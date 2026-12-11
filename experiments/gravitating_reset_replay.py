"""Density and velocity evolution with a compensated reset and explicit stress."""
import csv
from math import exp, log, sqrt
import sys

import numpy as np
from scipy.integrate import solve_ivp


def background(t):
    x, r = 1e-4*t**6, 1e-4*t**4
    s = 1/(1+x)
    beta = r*sqrt(s)/(1+r*sqrt(s))
    a0 = 3*r*x
    h = (1-beta)*s**1.5
    return s, beta, a0, h, 2*beta-a0*h/2, t*sqrt(1-beta)


def trajectory(f, initial, start, end, step, reset=False):
    # In difference runs divide dark variables by D(u/t)^3, and all
    # metric and radiation variables by alpha_0 times the same scale.
    def rates(time, state, check=False):
        t = exp(time)
        s, beta, a0, h, e, k = background(t)
        d, v, phi, photon, g, neutrino, w = state[:7]
        tail = state[7:]  # brightness multipoles divided by t^2
        source, feedback = (h,a0) if reset else (a0*h,1.)
        psi = phi-3*f*tail[0]
        momentum = 2*(1-beta)*((1-f)*g+f*w)+source*v/2
        slope = momentum-psi
        if check:
            return 2*k*k*phi+6*momentum+source*d+3*(1-beta)*((1-f)*photon+f*neutrino)
        out = np.empty_like(state)
        out[0] = -k*k*v-12*s*(d+3*v)+3*feedback*slope
        out[1] = (-2+e)*v+s*(d+3*v)+feedback*psi
        out[2] = slope
        out[3] = 4*slope-4*k*k*g/3
        out[4] = (-1+e)*g+photon/4+psi
        out[5] = 4*slope-4*k*k*w/3
        out[6] = (-1+e)*w+neutrino/4+psi-t*t*tail[0]/2
        out[7] = -2*tail[0]+8*(1-beta)*w/15-3*k*tail[1]/5
        for j in range(1,len(tail)):
            ell = j+2
            higher = tail[j+1] if j+1<len(tail) else 0.
            out[7+j] = -2*tail[j]+k*(ell*tail[j-1]-(ell+1)*higher)/(2*ell+1)
        if reset:
            out[:2] += 3*state[:2]
            out[2:] -= 7*state[2:]
        return out

    sol = solve_ivp(rates,(log(start),log(end)),initial,method="DOP853",
                    max_step=step,rtol=2e-12,atol=2e-14,dense_output=True)
    if not sol.success:
        raise ArithmeticError(sol.message)
    residual = max(abs(rates(t,y,True)) for t,y in zip(sol.t,sol.y.T))
    return sol.sol, residual


def calculate():
    for f in (0.,.41,1.):
        for ell,start,step in ((8,1e-5,.05),(16,1e-6,.025)):
            state = np.zeros(ell+6)
            _, beta, a0, h, _, k = background(start)
            phi = 1+2*f/5
            momentum = 1-beta+a0*h/4
            rad = (-2*k*k*phi-6*momentum+1.5*a0*h)/(3*(1-beta))
            state[:8] = -1.5,.5,phi,rad,.5,rad,.5,2/15
            growing, residual = trajectory(f,state,start,.5,step)
            for u in (.5,.125,1/32,1/128):
                d,_,_,photon,_,nu,_ = growing(log(u))[:7]
                entropy = .75*((1-f)*photon+f*nu)-d
                s, beta, a0, h, _, _ = background(u)
                change = entropy/(1+a0*h/(4*(1-beta)))
                state.fill(0)
                state[0] = 1.
                state[3] = state[5] = -s**1.5/3
                diff, error = trajectory(f,state,u,1.,step,True)
                final = diff(0.)
                yield dict(f=f,ell=ell,start=start,u=u,entropy=entropy/u**2,
                           clock=change*(final[0]+3*final[1])/u**2,
                           weyl=change*(final[2]-1.5*f*final[7])/u**2,
                           growing_error=residual,reset_error=error)


if __name__ == "__main__":
    rows = list(calculate())
    writer = csv.DictWriter(sys.stdout,fieldnames=rows[0],lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
