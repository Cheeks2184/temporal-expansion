"""Normal-energy and integrated momentum test without a tilt or derivative prior."""
from math import pi, sqrt


def check():
    hi = 9*sqrt(pi*pi*10.75/90)*(6e6)**2/2.4e27
    k = 2*pi*8/1000*.6716280741178966*6.39493e-30
    e = 3*(2.4e27*2*hi)**2/2.72e-11
    eps, a, sa = 1e-17, 3e-11, 7.59e-30
    x = 2*k/(a*hi)
    slow = 2.2*x**3*eps/sa
    fast = ((4*eps/3)**2*1.1*x**3*e*eps/sa)**(1/3)
    print('energy ratio, doubling, slow, fast', e, x, slow, fast)
    p = 3.
    required = max(1., (slow + fast*p**(2/3))/(p-2.30012))
    threshold = p/2*.412190+.001527
    risk = .000284 + 5.518e-6/(sqrt(2/pi)-threshold)**2
    print('sufficient scale ratio', required, 'threshold and cost', threshold, risk)
    assert required == 1 and slow < 2.75e-9 and fast < .23704 and threshold < sqrt(2/pi) and risk < .01


if __name__ == '__main__':
    check()
