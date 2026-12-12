"""Scale comparison only. Temperatures in MeV, rates and field radii in eV."""
from math import erfc, exp, hypot, log, pi, sqrt


def replay():
    gamma = 3*sqrt(pi*pi*10.75/90)*1e12/2.4e27
    # At the worst allowed H_I / disk, use a rounded-up lattice rms.
    noise = 1.178/(2*pi*300)
    s = hypot(.001992, 3.6*noise)
    speed = hypot(.01557, 28*noise)
    failure = 1e27*(erfc(.04/(sqrt(2)*1.00001*noise))
                    + log(1e4)*speed*2*exp(-.5*(.04/s)**2)/.005)
    print("gamma per MeV squared, failure", gamma, failure)
    assert failure < .01
    for d in (1e-8, 2e-8):
        scale = sqrt(2.72e-11*.178)/1.38e-35*d**5
        for multiple in (3, 10):
            lo = sqrt(.198*scale/(300*multiple*gamma))
            hi = sqrt(.2*scale/(300*multiple*gamma))
            print(d, multiple, lo, hi)
            assert lo > 5.96 or hi < 5.96


if __name__ == '__main__':
    replay()
