"""GRAVITY S2 radial baseline. All lengths in light seconds, masses in solar units."""
from math import exp, fsum, log, sqrt
import hashlib
import json
from pathlib import Path

from experiments.clock_horizon_scale import C, GM, MPC


def shell(mass, H, g, n, logarithmic):
    # The fitted angular semimajor axis in arcseconds times parsecs yields au.
    a = .12495 * 8277 * 149597870700 / C
    lo, hi = a * (1 - .88441), a * (1 + .88441)
    rs = 2 * GM * mass / C**3
    norm = 1.5 * H**2 * C**3 / GM

    def tail(r):
        x = rs / (g*r)
        t = (1-g) * x * (1+x+x*x)
        return t / (1+sqrt(1+t)), g*t / (sqrt(1+t)*(1+sqrt(1+t)))

    def pressure(r):
        return norm * r**3 * tail(r)[1]

    def integrand(u):
        if logarithmic:
            r = lo * exp(u * log(hi/lo))
            jac = r * log(hi/lo)
        else:
            r = lo + u * (hi-lo)
            jac = hi-lo
        return jac * r**2 * tail(r)[0]

    # Independent radial coordinates and resolutions for composite Simpson.
    density = norm * fsum((1 if i in (0,n) else 2 if i%2 == 0 else 4)
                          * integrand(i/n) for i in range(n+1)) / (3*n)
    leading = norm * (1-g) * rs * (hi**2-lo**2) / (4*g)
    return density, pressure(hi)-pressure(lo), leading, 2*g*leading


def main():
    raw = (Path(__file__).resolve().parents[1]/'data/induced-primary-fits.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '7ae8ed8ad8eb5ea3c0c4bf51be48c2296ab97185c49b539f477a675f0082c7f7'
    p = json.loads(raw)['sets']['refined']['models']['induced']['params']
    H, g = 1e5*p[0]/MPC, p[6]
    for mass in (3.4e6, 4e6, 5.1e6):
        d, b, d0, b0 = shell(mass, H, g, 1024, True)
        check = shell(mass, H, g, 512, False)[0]
        print(mass, d, b, (abs(d)+abs(b))/3000, d0/d-1, b0/b-1, check/d-1)
        assert abs(check/d-1) < 1e-6 and max(abs(d0/d-1),abs(b0/b-1)) < .01
        assert d > 0 and b > 0 and abs(d)+abs(b) < 30
        assert shell(mass,H,1,16,False) == (0,0,0,0)


if __name__ == '__main__':
    main()
