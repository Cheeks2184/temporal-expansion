"""Explicit periodic indistinguishable clock records, normalized period 2π seconds."""
from math import floor


def witnesses(budget):
    # In the timing pair F(s)=s+η(1−cos(ns))/2 maps optical seconds to
    # labels. The two models give the same exact redshift at each label.
    v, eta, delta = 0.1, budget, budget
    n = floor((1/(4*v*eta))**(1/3))
    f1, f2, f3 = 1+eta*n/2, eta*n*n/2, eta*n**3/2
    assert 1-eta*n/2 > 0
    assert v*f1 <= 1 and v*(f1**3 + 3*f1*f2 + f3) <= 1
    timing_gap = v*eta*n*n/2
    m = floor((1/delta)**(1/3))
    assert delta*m/2 <= 1 and delta*m**3/2 <= 1
    redshift_gap = delta*m*m/2
    return timing_gap, redshift_gap


if __name__ == "__main__":
    for eps in (1e-4, 1e-7, 1e-10):
        timing, redshift = witnesses(eps)
        print("budget", eps, "gaps in log-lapse second derivative", timing, redshift)
