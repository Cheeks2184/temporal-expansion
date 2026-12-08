"""Shift a comparison orbit inside the true conformal window of exact nominal width."""
from math import log

from experiments.coordinated_returns import A as SHORT, B as LONG, PERIOD, hidden_history


def replay(strength, n=144):
    left = -.55
    right = left + LONG

    def conformal(y):
        return y + strength * y**3 * (y + .1)

    def residual_field(u):
        lo, hi = -1., 4.
        assert conformal(lo) <= u <= conformal(hi)
        for _ in range(54):
            mid = (lo + hi) / 2
            if conformal(mid) < u:
                lo = mid
            else:
                hi = mid
        y = (lo + hi) / 2
        return y - u - log(1 + strength*y**2*(4*y + .3))

    p, q = conformal(left), conformal(right)
    assert p > left and q - p >= LONG
    shift = p - left
    nodes = [left + (i*SHORT - left) % PERIOD for i in range(2*n+1)]
    errors, increments, edges = [], [], []
    for x, y in zip(nodes, nodes[1:]):
        launch, path, sign = (x, SHORT, 1) if x < y else (y, LONG, -1)
        measured = conformal(launch)
        shifted = launch + shift
        assert p <= measured <= q and p <= shifted <= q
        def difference(u):
            return residual_field(u + path) - residual_field(u)
        errors.append(abs(difference(measured) - difference(shifted)))
        increments.append(sign*difference(shifted))
        edges.append((launch, path))
    expected = (residual_field(nodes[-1] + shift) - 2*residual_field(nodes[n] + shift)
                + residual_field(nodes[0] + shift))
    assert abs(sum(increments[n:]) - sum(increments[:n]) - expected) < 2e-12
    # Impose an extra equality only on the indistinguishable comparison history.
    radius, jets = hidden_history(edges + [(left, LONG)])
    assert abs(jets(left)[0] - jets(right)[0]) < 1e-10*radius**4
    return shift, max(errors), radius


if __name__ == "__main__":
    for amplitude in (.002, .001, .0005):
        print("strength, comparison shift, maximum edge transfer, hidden radius",
              amplitude, *replay(amplitude))
