"""Mean energy in angular frequency units; times in seconds."""
from cmath import exp
from math import atan2, comb, cos, exp as real_exp, log, pi, sin


def log_floor(a, b, late, probability, omega):
    if not (a < b < late and 0 < probability <= 1 and omega >= 0):
        raise ValueError("need a < b < T, 0 < p <= 1 and nonnegative mean energy")
    if omega == 0:
        return log(probability)
    if probability == 1:
        return -2*pi*omega*(late-a)*(late-b)/(b-a)
    y = probability / (4*omega)
    # The angle subtended by the interval avoids subtracting near-equal angles.
    weight = atan2(y*(b-a), y*y+(late-a)*(late-b))/pi
    return log(probability/4)/weight


def coherence(s, duration=1.):
    u = abs(s)/duration
    if u >= 1:
        return 0.
    return (1-u)*cos(pi*u) + sin(pi*u)/pi


def verify():
    # Independent spectral sum for a product of two-level states.
    frequency = pi/2
    for n in (1, 4, 12):
        omega = n*frequency/2
        amplitude = sum(comb(n, k)*exp(1j*k*frequency) for k in range(n+1))/2**n
        high = abs(amplitude)**2
        assert abs(high-2**-n) < 1e-14
        for p in (.5, 1.):
            assert log_floor(0., 1., 2., p, omega) <= log(p*high)
        print('spins, earlier max, perfect-click floor', n, high,
              real_exp(log_floor(0., 1., 2., 1., omega)))
    assert log_floor(0., 1., 2., .25, 0.) == log(.25)

    # Autocorrelation of the compact half-sine pulse via midpoint quadrature.
    # Its first weak derivative is square integrable, enough for finite mean energy.
    bins = 4096
    for offset in (0., .25, .5, .75, 1., 1.5):
        overlap = max(0., 1.-offset)
        samples = ((k+.5)*overlap/bins for k in range(bins))
        value = overlap/bins*sum(2*sin(pi*u)*sin(pi*(u+offset)) for u in samples)
        assert abs(value-coherence(offset)) < 1e-7
        print('offset, two click probabilities', offset,
              (1+coherence(offset))/2, (1-coherence(offset))/2)


if __name__ == '__main__':
    verify()
