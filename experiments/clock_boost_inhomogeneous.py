"""First-doubling field multiplier and final spatial increment bounds for 615."""
from math import log, pi, sqrt


def run():
    d, a, hr, r = 2e-8, 3e-11, 1.38e-35, .178
    hi = 9*sqrt(pi*pi*10.75/90)*(6e6)**2/2.4e27
    k = 2*pi*8/1000*.6716280741178966*6.39493e-30
    ratio = 2*k*a/(.99*hr)
    eps = 2*hi*sqrt(r)*(1.035*d)**5/(5*hr*log(2))
    small = 1.1*2/sqrt(3)*ratio**3*eps/(sqrt(r)*d*a*a)
    force = 2*1.1*1.035*1.000052/.99
    # The fast part of the first doubling only needs a lower bound on
    # the inverse normal-frame Lorentz factor squared of the field flow.
    for gap in (.19, 1e-12):
        fast = 2*eps/gap
        bound = (force+small)/(1-fast)
        threshold = bound/2*.412190+.001527
        var = 5.518e-6
        cost = .000284+var/(var+(sqrt(2/pi)-threshold)**2)
        print(gap, ratio, eps, small, force, fast, bound, threshold, cost)
        assert fast < 1 and bound < 2.31 and threshold < sqrt(2/pi) and cost < .00034


if __name__ == '__main__':
    run()
