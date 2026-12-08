"""Infinite-line alternating matchings, using exact rational pulse rotations."""
from fractions import Fraction as F
from math import ceil, floor


def rotate(state, parity, cosine, sine):
    # Remove (-i)^j from site j. A matched left-to-right hop now has sign +.
    result = {}
    for site, amplitude in state.items():
        direction = 1 if site % 2 == parity else -1
        for target, weight in ((site, cosine), (site + direction, direction * sine)):
            result[target] = result.get(target, 0) + amplitude * weight
    return {site: value for site, value in result.items() if value}


def verify():
    for start in (F(0), F(1, 4), F(3, 4)):
        for elapsed in (F(1, 2), F(1), F(7, 2)):
            # Arbitrary-angle endpoint fragments. Sharp support only needs a
            # nonzero sine on each piece; the actual rotation can vary.
            state = {0: F(1)}
            for layer in range(floor(start), ceil(start + elapsed)):
                state = rotate(state, layer % 2, F(3, 5), F(4, 5))
            count = ceil(start + elapsed) - floor(start)
            assert state[count] == F(4, 5) ** count
            assert max(map(abs, state)) == count <= ceil(elapsed) + 1
            assert sum(value**2 for value in state.values()) == 1

    for initial, sign in ((0, 1), (1, -1)):
        state = {initial: 1}
        for layer in range(10):
            state = rotate(state, layer % 2, 0, 1)
        assert state == {initial + 10 * sign: sign**10}

    state = {0: F(1)}
    for period in range(1, 7):
        state = rotate(state, 0, F(3, 5), F(4, 5))
        state = rotate(state, 1, F(5, 13), F(12, 13))
        assert state[2 * period] ** 2 == F(48, 65) ** (2 * period)
        assert sum(value**2 for value in state.values()) == 1
    print("six periods: exact edge at site 12, edge probability", float(state[12] ** 2))


if __name__ == "__main__":
    verify()
