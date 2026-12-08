"""Dust-comoving finite-k scalar growth on the frozen note 106 backgrounds."""
from dataclasses import dataclass
from math import ceil, exp, log, sqrt

C_KMS = 299792.458


@dataclass(frozen=True)
class Model:
    matter: float = .31489759
    h: float = .66824149
    scalar: bool = True
    canonical_sound: bool = False
    y0: float = .61795352
    kappa: float = 6.


LAPSE = Model()
VACUUM = Model(scalar=False)
REFIT = Model(matter=.30216940, h=.68316567, scalar=False)
UNIT_SOUND = Model(canonical_sound=True)


def background(a, k, model):
    """Evaluate the enthalpy fraction directly, even when float(w) equals -1."""
    power = (1 - model.y0) * a**(3 * model.kappa)
    denominator = model.y0 + power
    u = power / denominator if model.scalar else 0.
    w = -model.y0 / denominator if model.scalar else -1.
    density = denominator**(-1 / model.kappa) if model.scalar else 1.
    dust = model.matter / a**3
    dark = (1 - model.matter) * density
    total = dust + dark
    om, ox = dust / total, dark / total
    sound = 1. if model.canonical_sound else -w / (model.kappa - 1)
    b = sound - (1 + model.kappa) * w
    hconf = 1 - 1.5 * (om + ox * u)
    q2 = (k * C_KMS / (a * 100 * model.h))**2 / total
    return om, ox, u, sound, b, hconf, q2


def rhs(x, state, k, model):
    d, rate, s, v = state
    om, ox, u, sound, b, hconf, q2 = background(exp(x), k, model)
    # The synchronous trace equation sources gravity with delta(rho+3p).
    pressure = sound * s + 3 * b * v
    accel = -(1 + hconf) * rate + 1.5 * (om*d + ox*u*(s + 3*pressure))
    if not model.scalar:
        return rate, accel, 0., 0.
    return (rate, accel, rate - q2*v - 3*b*(s + 3*v),
            (hconf - 1 + 3*sound)*v + sound*s)


def evolve(state, start, end, step, k, model):
    x, stop = log(start), log(end)
    n = max(1, ceil(abs(stop - x) / step))
    dx = (stop - x) / n
    def advance(y, slope, interval):
        return tuple(t + interval*p for t, p in zip(y, slope))
    for j in range(n):
        at = x + j*dx
        p = rhs(at, state, k, model)
        q = rhs(at + dx/2, advance(state, p, dx/2), k, model)
        r = rhs(at + dx/2, advance(state, q, dx/2), k, model)
        t = rhs(at + dx, advance(state, r, dx), k, model)
        state = advance(state, tuple((a+2*b+2*c+d)/6 for a,b,c,d in zip(p,q,r,t)), dx)
    return state


def growing_state(start, k, model):
    # In the regular early dust mode, s and v are O(a), with coefficients
    # fixed by the scalar conservation equations as k/H_conformal tends to zero.
    _, _, _, sound, b, _, _ = background(start, k, model)
    ratio = sound / (2.5 - 3*sound) if model.scalar else 0.
    s = start / (1 + 3*b + 9*b*ratio) if model.scalar else 0.
    return (start, start, s, ratio*s)


def transfer(k, model=LAPSE, entropy=0., start=1e-8, step=.004):
    state = growing_state(start, k, model)
    rows = []
    for end in (.5, 2/3, 1.):
        # A finite-epoch entropy excitation rings at the sound frequency.
        # Resolve its phase more finely after the second boundary condition.
        interval_step = step/10 if entropy and start >= .5 else step
        state = evolve(state, start, end, interval_step, k, model)
        if end == .5 and entropy:
            d, rate, s, v = state
            state = (d, rate, s + entropy*d, v)
        d, rate, s, v = state
        om, ox, u, *_ = background(end, k, model)
        # Poisson constraint in comoving densities; divide by early dust Phi.
        weyl = (d + ox/om*u*(s + 3*v)) / end
        rows.append((d, rate, weyl))
        start = end
    return rows


if __name__ == "__main__":
    for k in (.0003, .003, .03, .1):
        for name, model, entropy in (("lapse", LAPSE, 0.), ("vacuum", VACUUM, 0.),
                                      ("refit", REFIT, 0.), ("unit-cs", UNIT_SOUND, 0.),
                                      ("entropy", LAPSE, 1.)):
            rows = transfer(k, model, entropy)
            fine = transfer(k, model, entropy, start=1e-9, step=.002)
            assert max(abs(x/y-1) for r,s in zip(rows,fine) for x,y in zip(r,s)) < 1e-7
            print(f"{k:g} {name:7s}", "  ".join(" ".join(f"{x:.9f}" for x in r) for r in rows))
