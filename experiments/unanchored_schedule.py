"""Two finite redshift words launched in calibrated proper time without anchors."""
from math import cos, log, sin

from .coordinated_returns import A, B, PERIOD


def conformal(y, strength):
    return y + strength*(sin(y)-y)


def clock(u, strength):
    # The rate is at least 1-2*strength, so the inverse root lies in this
    # bracket on either side of the event. Use bisection to audit the schedule.
    extent = abs(u)/(1-2*strength) + 1
    lo, hi = -extent, extent
    for _ in range(54):
        mid = (lo+hi)/2
        if conformal(mid, strength) < u:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def log_rate(u, strength):
    y = clock(u, strength)
    return y-u-log(1+strength*(cos(y)-1))


def run(q, strength):
    left = -.2
    phases = [left + (i*A-left) % PERIOD for i in range(2*q+1)]
    measured, ideal = [], []
    largest = 0.
    for x, y in zip(phases, phases[1:]):
        launch, length, sign = (x,A,1) if x < y else (y,B,-1)
        true_launch = conformal(launch,strength)
        f = log_rate(true_launch+length,strength)-log_rate(true_launch,strength)
        d = log_rate(launch+length,strength)-log_rate(launch,strength)
        measured.append(sign*f)
        ideal.append(sign*d)
        largest = max(largest,abs(f-d))
    eta = phases[q]
    assert 0 < eta and abs(phases[2*q]-2*eta) < 1e-12
    mixed = sum(ideal[q:])-sum(ideal[:q])
    exact = log_rate(2*eta,strength)-2*log_rate(eta,strength)+log_rate(0.,strength)
    assert abs(mixed-exact) < 2e-12
    return largest, (sum(measured[q:])-sum(measured[:q]))/eta**2, exact/eta**2


def main():
    for q in (21,144):
        for strength in (.01,.001):
            error, observed, ideal = run(q, strength)
            print(f"q={q}, strength={strength}, largest single-edge transfer {error:.7g}, "
                  f"observed second slope {observed:.7g}, exact-coordinate slope {ideal:.7g}")


if __name__ == "__main__":
    main()
