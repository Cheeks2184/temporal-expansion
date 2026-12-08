"""Lift one synchronous dust/scalar Fourier mode into preferred lapse coordinates."""
from experiments.finite_growth import LAPSE, background, evolve, growing_state
from math import exp, log


def spatial_labels(a, k, state):
    d, _, s, v = state
    _, _, _, cs, _, _, _ = background(a, k, LAPSE)
    w = -cs*(LAPSE.kappa-1)
    # Move to the clock slice. Its lapse and spatial metric trace still use
    # the old spatial labels. A longitudinal relabelling enforces A=w*chi.
    lapse = -cs*(s + 3*v)
    volume = -d - 3*v
    native_volume = lapse/w
    return volume-native_volume, native_volume


def check(a, k, state, step=.00002):
    # Differentiate the required relabelling and the reconstructed charge
    # on adjacent slices, independently of the local algebraic shift formula.
    x = log(a)
    nearby = []
    for dx in (-step, step):
        end = exp(x+dx)
        current = evolve(state, a, end, 2*step, k, LAPSE)
        labels, volume = spatial_labels(end, k, current)
        u = background(end, k, LAPSE)[2]
        nearby.append((labels, LAPSE.kappa*u*volume))
    _, _, u, _, _, _, q2 = background(a, k, LAPSE)
    shift_from_metric = -q2*state[3] - (nearby[1][0]-nearby[0][0])/(2*step)
    shift_from_charge = (nearby[1][1]-nearby[0][1])/(2*step*u)
    assert abs(shift_from_metric-shift_from_charge) < 1e-7
    return shift_from_metric, shift_from_charge


if __name__ == "__main__":
    k = .003
    start = 1e-8
    state = growing_state(start,k,LAPSE)
    for a in (.5, 2/3, 1.):
        state = evolve(state, start, a, .002, k, LAPSE)
        print(f"a={a:.6f} shift divergence / d(ln a)/dt:", *check(a,k,state))
        start = a
