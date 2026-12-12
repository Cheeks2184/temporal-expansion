"""Absolute sixth harmonic of the in-plane equilateral tree bispectrum."""
import numpy as np

from experiments.smooth_redshift_kernel import compare, Z


def projected(f, delta, e, b, local, tidal, selection):
    angle = 2*np.pi*np.arange(96)/96
    mu = np.cos(angle[None, :]+2*np.pi*np.arange(3)[:, None]/3)
    total = np.zeros_like(angle)
    for i, j, k in [(0,1,2), (1,2,0), (2,0,1)]:
        u, v, w = mu[i], mu[j], mu[k]
        a, d = b+f*u*u, b+f*v*v
        z2 = (b*(2/7+.75*delta) + w*w*(f/14+.75*e)
              + f*(u+v)*(u*d+v*a)/2 + local/2 - tidal/12
              + selection*((u*u+v*v)/2-1/3))
        total += 2*a*d*z2
    return 2*np.mean(total*np.cos(6*angle))


if __name__ == "__main__":
    for rolling in (True, False):
        for z, (f, delta, velocity, _, _) in zip(Z, compare(rolling, True)):
            e = velocity*f
            base = 3*f*f/16*(f/14-f*f/8)
            shift = 9*f*f*e/64
            full = base+shift
            for b in (1, 2):
                for d, v, local, tidal, sel, target in (
                    (delta, e, .5, -.4, 0, full), (0, 0, -.8, .7, 0, base),
                    (0, 0, 0, 0, -1.5*e, full)):
                    assert abs(projected(f,d,v,b,local,tidal,sel)-target)<1e-10
            print(rolling, z, base, shift, full, abs(shift/full) if full else None)
