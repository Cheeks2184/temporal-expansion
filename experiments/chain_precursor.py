"""Rational displacement bounds for a unit displacement released from rest."""
from fractions import Fraction
from math import factorial


def enclosure(distance, x, pairs=2):
    """Odd and even alternating partial sums on the common early interval."""
    if distance < 0 or not 0 < x <= 1 or pairs < 1:
        raise ValueError("Require unsigned distance, early time and positive pair count")
    x = Fraction(x)
    term = x**(2*distance)/factorial(2*distance)
    upper = term
    for k in range(1, 2*pairs):
        term *= x*x/(k*(2*distance+k))
        if k % 2:
            lower = upper - term
        else:
            upper = lower + term
    return lower, upper


if __name__ == "__main__":
    threshold = Fraction(1, 10**6)
    assert all(enclosure(d, 1)[0] > threshold for d in range(5))
    assert Fraction(1, factorial(10)) < threshold
    left, right = Fraction(1, 2), Fraction(1)
    for _ in range(24):
        mid = (left+right)/2
        low, high = enclosure(4, mid, pairs=5)
        if low > threshold:
            right = mid
        elif high < threshold:
            left = mid
        else:
            raise ArithmeticError("Insufficient enclosure at this precision")
    assert enclosure(4, left, 5)[1] < threshold < enclosure(4, right, 5)[0]
    print(f"At x=1 sites -4 through 4 register. Site four crosses between {left} and {right}.")
