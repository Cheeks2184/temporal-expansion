"""Rational variation-of-constants enclosure for the linear dust return, note 539."""
from fractions import Fraction as Q

from experiments.acoustic_retimed_phase import Band, cell


def bounds(a, beta):
    k = 15000
    a3 = a*a*a
    x = 17/(17+3*a3*a3)
    rho = Q(207,100)*(x/Q(17,20)).root()
    f = rho*(1-x)
    h = ((Q(93,100)/a3+rho)/3).root()
    m = 1+beta*x*k*k/(a*a*f)
    speed = (x/m).root()
    b = a*a*(f/x.root()).root()*m.root().root()
    w = 1+3*x-(1-1/m)*(5+3*x)/4
    d = a*h*w/(k*speed)
    length = (1+d*d).root()
    dark = a*a*f/2
    dust = Q(93,200)/a
    deta = 1/(a*a*h)
    # Triangle upper bounds in the Euclidean phase norm and dust infinity norm.
    alpha = dark*(3*speed + length*length/speed)/k
    back = b*dust*(length+3*speed/k)/k
    drive = dark*(length/speed+3/k)/b
    assert dust.hi < 1 and (1+3*dark/(k*k)).hi < Q(101,100)
    return [cell(a, beta)[0]+(alpha*deta).hi, (back*deta).hi, (drive*deta).hi]


def certificate(count, bins):
    scale = 10**12
    worst = 0
    for j in range(bins):
        total = [0]*3
        beta = Band(Q(j, bins*10**8), Q(j+1, bins*10**8))
        for i in range(count):
            a = Band(1+Q(i, count), 1+Q(i+1, count))
            for t, val in enumerate(bounds(a, beta)):
                total[t] += 1+int(val*scale)
        alpha, back, drive = [Q(t, count*scale) for t in total]
        cost = alpha+3*back*drive
        assert cost < 1
        worst = max(worst, cost/(1-cost))
    return worst


if __name__ == "__main__":
    for shape in ((16, 4), (32, 8)):
        error = certificate(*shape)
        print(shape, float(error), error < Q(1,100))
        assert error < Q(1,100)
    assert error < Q(937,10**6)
