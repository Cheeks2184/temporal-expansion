"""Exact hopping amplitudes for the finite-range rhombic tight-binding model."""
from fractions import Fraction
from math import factorial


def hop(state, imbalance):
    # The matrix H/J is real in this cell basis. A relative sign on the
    # fourth bond supplies π flux. Adjust its magnitude in the control.
    result = {}
    for (cell, site), value in state.items():
        if site == "hub":
            links = ((cell, "upper", 1), (cell-1, "upper", 1),
                     (cell, "lower", 1), (cell-1, "lower", imbalance-1))
        elif site == "upper":
            links = ((cell, "hub", 1), (cell+1, "hub", 1))
        else:
            links = ((cell, "hub", 1), (cell+1, "hub", imbalance-1))
        for n, channel, weight in links:
            result[n, channel] = result.get((n, channel), 0) + weight*value
    return {key: value for key, value in result.items() if value}


def verify():
    for site in ("hub", "upper", "lower"):
        first = hop({(0, site): 1}, 0)
        second = hop(first, 0)
        third = hop(second, 0)
        assert third == {key: 4*v for key, v in first.items()}
        assert all(abs(n) <= 1 for n, _ in first.keys() | second.keys())
    eta = Fraction(1, 20)
    state = {(0, "hub"): 1}
    for d in range(1, 7):
        assert (d, "hub") not in state
        state = hop(hop(state, eta), eta)
        assert state[d, "hub"] == eta**d
        print("distance", d, "first wave amplitude coefficient magnitude",
              float(state[d, "hub"]/factorial(2*d)))


if __name__ == "__main__":
    verify()
