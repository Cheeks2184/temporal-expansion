"""A single calibrated return with bounded slope of the deceleration parameter."""
from math import exp, expm1, hypot, log, sqrt

Q_MIN, Q_MAX = -1.0, 2.0


def _simpson(function, start, stop, panels=128):
    step = (stop-start)/panels
    return step/3 * (function(start) + function(stop) +
                     sum((4 if i % 2 else 2)*function(start+i*step)
                         for i in range(1, panels)))


def duration_envelope(q, zlog, slope):
    """Return W and derivatives in q and Z for a signed ramp clipped at the DEC limits."""
    if zlog <= 0 or not Q_MIN <= q <= Q_MAX:
        raise ValueError("Require positive log redshift and an admissible emission state")
    limit = Q_MAX if slope > 0 else Q_MIN
    ramp_end = min(zlog, (limit-q)/slope) if slope else zlog

    def weight(y):
        ramp = min(y, ramp_end)
        integrated_q = q*ramp + slope*ramp*ramp/2 + limit*(y-ramp)
        return exp(y + integrated_q)

    # Split quadrature at the point where the DEC clips the extremal trajectory.
    value, derivative = 0.0, 0.0
    for a, b in ((0.0,ramp_end), (ramp_end,zlog)):
        if b > a:
            value += _simpson(weight, a, b)
            derivative += _simpson(lambda y: weight(y)*min(y, ramp_end), a, b)
    return value, derivative, weight(zlog)


def feasible_interval(w, zlog, margin):
    if zlog <= 0 or margin < 0 or not zlog <= w <= expm1(3*zlog)/3:
        raise ValueError("Observation or slope bound outside the constant DEC envelope")

    def root(slope):
        # Generalized inverse: if this side has no interior root, the DEC end
        # point itself is feasible. The two outer duration checks come first.
        lo, hi = Q_MIN, Q_MAX
        for _ in range(52):
            mid = (lo+hi)/2
            if duration_envelope(mid, zlog, slope)[0] < w:
                lo = mid
            else:
                hi = mid
        return (lo+hi)/2

    return root(margin), root(-margin)


def linearized_error(q, zlog, slope, err_log_w, err_z, correlation):
    """Standard-error scale of an interior endpoint for joint (ln W, Z) errors."""
    value, dq, dz = duration_envelope(q, zlog, slope)
    if not -1 <= correlation <= 1 or min(err_log_w, err_z) < 0 or dq <= 0:
        raise ValueError("Require valid marginal errors, correlation and a regular root")
    a, b = value*err_log_w/dq, -dz*err_z/dq
    return hypot(a + correlation*b, sqrt(1-correlation**2)*b)


if __name__ == "__main__":
    zlog, margin = log(2), 0.5
    lower, upper = feasible_interval(1, zlog, margin)
    print(f"Sharp q_e interval at R=2, W=1, M=0.5: [{lower:.7f}, {upper:.7f}]")
    for corr in (-0.8, 0, 0.8):
        errors = [linearized_error(q,zlog,k,0.01,0.003,corr)
                  for q,k in ((lower, margin), (upper, -margin))]
        print(f"Illustrative correlation {corr:+.1f}: endpoint error scales {errors}")
