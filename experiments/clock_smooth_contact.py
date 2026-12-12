"""Replay the registered fixed-history quartic diagnostic with mpmath 1.3.0."""
from mpmath import mp

WIDTH_DENOMINATORS = (2, 10, 100, 1000, 10000, 1000000)


def slope(t):
    return 1 + mp.exp(-1/t) / mp.sqrt(1-t)


def contact(t, width, primitive):
    """Use Taylor coefficients in t, keeping the tiny charge separate."""
    release = mp.mpf('1e-8')
    x = mp.mpf('.178') * release**6
    tension = mp.mpf('2.72e-11') / (1+x)
    # K/lambda_0 through fourth order, from the analytic first derivative.
    coeff = mp.taylor(slope, t, 3)
    k = [1 + x*width*primitive] + [x*width*c/i for i,c in enumerate(coeff, 1)]

    def inverse_field_slope(h):
        p = t+h
        j = 1-width*p
        multiplier = mp.polyval(k[::-1], h)
        g = slope(p)
        a = release * mp.root(j/(multiplier*g), 6)
        ratio = x*j*g/multiplier
        speed = mp.sqrt(ratio/(1+ratio))
        dg = (g-1)*(1/p**2 + 1/(2*(1-p)))
        log_rate = -(width/j + x*width*g/multiplier + dg/g)/6
        return mp.mpf('1.38e-35')/(a*a*mp.sqrt(tension*multiplier)*speed*log_rate)

    # Each application of (dt/dq) d/dt consumes one Taylor coefficient.
    inverse = mp.taylor(inverse_field_slope, 0, 3)
    field = [tension*c for c in k]
    for order in range(4, 0, -1):
        field = [mp.fsum(inverse[i-j]*(j+1)*field[j+1] for j in range(i+1))
                 for i in range(order)]
    return field[0]


def sample(places):
    with mp.workdps(places):
        grid = [(n, 1/mp.mpf(n)) for n in range(2, 33)]
        inputs = [(n, t, mp.quad(slope, [0, t])) for n,t in grid]
        return {d: max(((n, contact(t, 1/mp.mpf(d), primitive))
                        for n,t,primitive in inputs), key=lambda pair: abs(pair[1]))
                for d in WIDTH_DENOMINATORS}


if __name__ == '__main__':
    coarse, fine = sample(45), sample(70)
    with mp.workdps(70):
        for d, (n, value) in fine.items():
            old_n, old = coarse[d]
            change = abs(old/value-1)
            print(d, n, mp.nstr(value, 14), mp.nstr(change, 4),
                  'exceeds' if abs(value) > 8*mp.pi else 'unresolved')
            assert n == old_n and change < mp.mpf('1e-10')
