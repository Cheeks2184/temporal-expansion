"""Lagrangian majorant for fixed Fourier outputs of two cold waves."""
from fractions import Fraction as Q
from math import factorial

from experiments.cold_sum_wave import Band, rows


def exp_upper(t):
    assert 0 <= t < 2
    return sum(t**i/factorial(i) for i in range(30)) + 2*t**30/factorial(30)


def response(n):
    return Q(11, n*(6*n+5))


def remainder(mu, control, degree=16):
    # Shell sums for gradient of displacement, scaled acceleration minus
    # half displacement, and velocity. Include both signs of each wave.
    a = Q(1,5)
    x, w, v = [0, 2*a], [0, a], [0, 2*a]
    for n in range(2, degree+1):
        source = sum(x[i]*w[n-i] for i in range(1,n))
        if n == 2:
            source = a*a*(1-mu**2)
        z = source/(1-response(n))
        x.append(response(n)*z)
        w.append(z+x[n]/2)
        v.append(n*x[n])

    # Upper bound for all omitted acceleration gradients, inflated in
    # degree for differentiability. The implicit quadratic is checked
    # at one rational supersolution.
    r = Q(10001,10000)
    X = sum(t*r**i for i,t in enumerate(x))
    W = sum(t*r**i for i,t in enumerate(w))
    high = sum(s*t*r**(i+j) for i,s in enumerate(x) for j,t in enumerate(w)
               if i+j>degree)
    c = response(degree+1)
    tail = 3*high
    assert high+X*(1+c/2)*tail+c*tail*(W+(1+c/2)*tail) <= (1-c)*tail
    assert X+c*tail < 1

    # For the pushforward use uninflated coefficients and the same tail.
    length = Q(3) if control else Band(26+10*mu).root().hi
    phase = [t*length for t in x]
    phase[1] = a*(3+3*abs(mu)/5 if control else abs(1+5*mu)+abs(1+mu/5))
    # All degree-two gradients are mixed, hence have frequency >= sqrt(21).
    phase[2] /= Band(21).root().lo
    e = [Q(1)]
    jac = [0]
    for n in range(1,degree+1):
        e.append(sum(i*phase[i]*e[n-i] for i in range(1,n+1))/n)
        jac.append(v[n]+sum(x[i]*v[n-i] for i in range(1,n)))
    total = exp_upper(sum(phase)+length*c*tail)
    jtotal = (1+sum(x)+c*tail)*(sum(v)+(degree+1)*c*tail)
    low = sum(s*t for i,s in enumerate(e) for j,t in enumerate(jac) if i+j<=degree)
    return (total-sum(e))/a, (total*jtotal-low)/a


if __name__ == "__main__":
    for angle in (Q(1,2),Q(0)):
        table = rows(16,5,angle)
        for mu in sorted({angle,-angle}):
            for control in (False,True):
                k = (3,0) if control else (1,-1 if mu<0 else 1)
                for j,error in enumerate(remainder(mu,control)):
                    poly = sum((row[k][j]*2*Q(1,5)**(i-1)
                                for i,row in enumerate(table) if i>2 and k in row), Band(0))
                    print(mu, k, j, float(error), float(poly.lo-error),
                          float(poly.hi+error), flush=True)
                    assert 0 < error < Q(105,10**6)
                    if control:
                        assert poly.lo-error > Q(1,400)
                    elif mu>0:
                        assert poly.hi+error < -Q(1,400)
                    else:
                        assert poly.mag()+error < Q(1,400)
