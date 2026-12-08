"""Complete spatial moments for two finite-channel readout tests."""
from fractions import Fraction

from experiments.rhombic_cage import hop


def arm_readout(state, epsilon):
    cells = {cell for cell, _ in state}
    result = {}
    for cell in cells:
        up = state.get((cell, "upper"), 0)
        down = state.get((cell, "lower"), 0)
        value = up-down+epsilon*(up+down)
        if value:
            result[cell] = value
    return result


def endpoint_moments(n, coupled):
    state = {(0, 0): 1}
    for _ in range(2*n):
        yield {cell: v for (cell, site), v in state.items() if site == 0}
        following = {}
        for (cell, site), v in state.items():
            edges = [(cell, s) for s in (site-1, site+1) if 0 <= s < n]
            if coupled and site == n-1:
                edges.extend(((cell-1, site), (cell+1, site)))
            for neighbor in edges:
                following[neighbor] = following.get(neighbor, 0)+v
        state = following


if __name__ == "__main__":
    # imbalance=2 in the preceding rhombic convention makes every bond +1.
    state = {(0, "upper"): 1}
    epsilon = Fraction(1, 1000)
    for j in range(13):
        assert arm_readout(state, 0) == ({0: 1} if j == 0 else {})
        if j and j % 2 == 0:
            d = j//2
            assert arm_readout(state, epsilon)[d] == epsilon*2**d
        state = hop(state, 2)
    for n in (1, 2, 3, 5):
        fixed = list(endpoint_moments(n, False))
        moving = list(endpoint_moments(n, True))
        assert fixed[:-1] == moving[:-1] and moving[-1][1] == moving[-1][-1] == 1
        print("channels", n, "first distinguishing return derivative", 2*n-1)
