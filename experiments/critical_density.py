"""Check the accumulated density correction against independently integrated conservation."""
from math import cos, exp, log, pi, sin


def integrated_log_ratio(t0, t1, kappa, steps=512):
    # ln(t) keeps the integration resolved over widely separated densities.
    step = log(t1/t0)/steps
    total = 0.
    for i in range(steps + 1):
        t = t0*exp(i*step)
        slope = -3*kappa/(5 + 3*kappa/t)
        weight = 1 if i in (0, steps) else (4 if i % 2 else 2)
        total += weight*slope
    return total*step/3


def oscillating_law(log_scale, epsilon):
    phase = log(log_scale)
    ratio = exp(epsilon*sin(phase))
    delta = -epsilon*cos(phase)/(3*log_scale)
    # d ln E/dL = 5+3 delta, dp/de = w + dw/d ln E.
    delta_prime = epsilon*(cos(phase)+sin(phase))/(3*log_scale**2)
    return ratio, 2/3 + delta, 2/3 + delta + delta_prime/(5+3*delta)


if __name__ == "__main__":
    for kappa in (-1., 0., 1.):
        t0, t1 = 10., 1e8
        exact = -(3*kappa/5)*log((5*t1+3*kappa)/(5*t0+3*kappa))
        replay = integrated_log_ratio(t0, t1, kappa)
        assert abs(exact-replay) < 1e-9
        print("kappa", kappa, "R(t1)/R(t0)", exp(replay))
    for cycle in (1, 2, 3):
        for phase in (pi/2, 3*pi/2):
            ratio, w, sound2 = oscillating_law(exp(2*pi*cycle+phase), 0.5)
            assert 0 < sound2 < 1
            print("cycle", cycle, "R, w, sound speed squared", ratio, w, sound2)
