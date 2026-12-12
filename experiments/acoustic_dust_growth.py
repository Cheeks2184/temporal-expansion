"""Interval comparison for incoming dust at fixed initial comoving dark data."""
from fractions import Fraction as Q
from experiments.acoustic_dust_feedback import bounds
from experiments.acoustic_retimed_phase import Band


def residual(a, beta, k):
    alpha, back, drive = bounds(a, beta, k)
    x = 17/(17+3*a*a*a*a*a*a)
    rho = Q(207,100)*(x/Q(17,20)).root()
    f = rho*(1-x)
    h = (Q(31,100)/(a*a*a)+rho/3).root()
    m = 1+beta*x*k*k/(a*a*f)
    s = (x/m).root()
    b = a*a*(f/x.root()).root()*m.root().root()
    A, B = a*a*f/2, Q(93,200)/a
    L = A/x+beta*k*k/2
    lp = a*h*A/x*(5+3*x)
    d = a*h*(1+3*x-(1-1/m)*(5+3*x)/4)/(k*s)
    u = 1/(k*b)
    density = (1+d*d).root()/(b*s)
    # Components multiply the supremum of phase and dust norms respectively.
    ex = max(((3*A+L)*u).hi, (lp*u+L*A*density/(k*k)).hi)
    ey = max((3*A/(k*k)).hi, (L*B/(k*k)).hi)
    eta = (1/(a*a*h)).hi
    return [alpha, back, drive, ex*eta, ey*eta, (3*A/(k*k)).hi*eta], (L*u).hi


def certificate(count, bands):
    worst = [0, 0]
    scale = 10**12
    for j in range(bands):
        k = Band(150+Q(450*j,bands), 150+Q(450*(j+1),bands))
        total = [0]*6
        endpoint = 0
        for i in range(count):
            a = Band(Q(count+i,2*count), Q(count+i+1,2*count))
            row, correction = residual(a, Band(0,Q(1,10**8)), k)
            endpoint = max(endpoint, correction)
            for t, value in enumerate(row):
                total[t] += 1+int(value*scale)
        alpha, back, drive, ex, ey, original = [Q(v,2*count*scale) for v in total]
        assert alpha < 1
        ratio = back/(1-alpha)
        for idx, cost in enumerate((3*(drive*ratio+original),
                                    3*(ex*ratio+ey)+endpoint*ratio)):
            assert cost < 1
            worst[idx] = max(worst[idx], 3*cost/(1-cost))
    return worst


if __name__ == "__main__":
    for grid in [(16,4), (32,8)]:
        raw, improved = certificate(*grid)
        print(grid, float(raw), float(improved))
        assert raw < Q(1,100) and improved < Q(1,100)
    assert raw < Q(615,10**6) and improved < Q(624,10**7)
