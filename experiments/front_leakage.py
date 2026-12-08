"""Exact coherent leakage control and four-step momentum-lattice transfer."""
from fractions import Fraction
from math import atan2, cos, factorial, isclose, pi, sin


def bond(state, left, cosine, sine):
    # The same (-i)^j gauge as the infinite matched-layer replay.
    a, b = (state.get(left + i, 0) for i in range(2))
    state[left] = cosine * a - sine * b
    state[left + 1] = sine * a + cosine * b


def verify():
    c, s = Fraction(399, 401), Fraction(40, 401)
    epsilon = atan2(s, c)
    state = {0: 1}
    for x in range(8):
        bond(state, x, 0, 1)
        bond(state, x + 1, c, s)
        bond(state, x + 2, 0, 1)
        exterior = state[x + 3] ** 2
        assert isclose(float(exterior), sin((x + 1) * epsilon) ** 2)
        assert sum(v ** 2 for v in state.values()) == 1
    assert exterior > 8 * s ** 2
    for q in range(1, 7):
        state = {0: 1}
        for j in range(q):
            bond(state, 2 * j, 0, 1)
            bond(state, 2 * j + 1, c, s)
        bond(state, 2 * q, 0, 1)
        assert state[2 * q + 1] == s ** q
        assert abs(state[2 * q + 1]) <= (q * epsilon) ** q / factorial(q)
    edge = cos(pi / 20) ** 16
    print("Xiao four-period bounded-area model: minimum edge population", edge,
          "minimum signed edge spin", edge / 2)


if __name__ == "__main__":
    verify()
