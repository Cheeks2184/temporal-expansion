"""A finite spectral cutoff can approximate an exactly delayed contrast."""
from math import cos, fsum, pi, sin

# Fourier series of (1+cos(4x))/2 on |x| < pi/4, periodically continued by zero.
def coefficient(k):
    if k == 0:
        return 1/8
    if k == 4:
        return 1/16
    if k % 4 == 0:
        return 0.
    return -8*sin(pi*k/4)/(pi*k*(k*k-16))


def control(cutoff):
    # Parseval gives total norm squared 3/32, including both signs of k.
    power = [coefficient(0)**2] + [2*coefficient(k)**2 for k in range(1,cutoff+1)]
    mass = fsum(power)
    tail = 1 - mass / (3/32)
    sample = max(abs(fsum(p*cos(k*(j*pi/512-pi)) for k,p in enumerate(power))/mass)
                 for j in range(257))
    energy = fsum(k*p for k,p in enumerate(power))/(2*mass)
    bound = tail / (1-tail)
    assert 0 < sample <= bound + 2e-15
    return sample,bound,energy


if __name__ == '__main__':
    for cutoff in (8,16,32,64):
        sample,bound,energy = control(cutoff)
        print(f'cutoff {cutoff}: sampled early contrast {sample:.8g}, '
              f'whole-interval ceiling {bound:.8g}, mean excitation {energy:.8g}')
