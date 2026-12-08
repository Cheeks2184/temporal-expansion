"""Check vacuum matched cones and accelerations in a family of convex actions."""
from math import log, sqrt


def matched_vacuum(b):
    # For D<0, use a_min=1 and a³ u/b fixed. A centered finite difference
    # in ln(a) independently checks conversion from the Einstein deceleration.
    log_a = -log(1-b**-2)/6
    def log_lapse(x):
        from math import exp, log1p
        return -log1p(-exp(-6*x))/2
    h = min(1e-6, log_a/1000)
    derivative = (log_lapse(log_a+h)-log_lapse(log_a-h))/(2*h)
    return (1+3*b)/2 + derivative


def convex_family(m):
    # k=−D=1 in reference density units. Scale each action to z=X/X_m=1.
    s = 7/6+1/m
    b = sqrt(s)
    x = (s-1)/2
    pressure_phi = 2*x
    slope = 1+m
    bare_kinetic = slope+2*m*(m-1)
    density_phi = 2*x*slope-pressure_phi
    pressure = 1.
    density = b**3*(bare_kinetic-slope/s)-pressure
    kinetic = bare_kinetic-density/b**3
    gradient = slope+pressure/b
    scalar2 = gradient/kinetic
    density_total = density_phi+density/b
    pressure_total = pressure_phi+b*pressure
    q_e = (1+3*pressure_total/density_total)/2
    q_m = q_e+3*(1/s-1)*scalar2
    assert kinetic > 0 and gradient > 0 and density > 0
    assert abs(scalar2-s) < 1e-9 and q_m < 0
    return b, q_m


if __name__ == "__main__":
    critical = (3+sqrt(177))/12
    print("matched vacuum b threshold", critical, "e-fold supremum", -log(1-critical**-2)/6)
    for b in (1.2, critical, 1.5, 2):
        q = matched_vacuum(b)
        assert abs(q-(7+3*b-6*b*b)/2) < 1e-7
        print("matched vacuum b, q_material", b, q)
    for m in (20, 100, 500, 2000):
        spread, q = convex_family(m)
        print("convex action order, speed spread, q_material", m, spread, q)
