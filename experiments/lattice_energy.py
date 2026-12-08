"""Rational all-site integrals for stored spring energy and dashpot heat."""
from fractions import Fraction
from math import factorial

from experiments.resonant_detector import step


def squared_integral(coefficients):
    # The monomial indices are time powers, including the derivative factor
    # already contained in velocity coefficients. Integrate every cross term.
    return sum(c*d/(i+j+1) for i, c in coefficients.items()
               for j, d in coefficients.items())


def scores(damped):
    order = 48 if damped else 24
    u, y = {0: 1}, {0: 1}
    v, w = {}, {}
    series = {}
    for j in range(order+1):
        first, second = (v, w) if damped else (u, y)
        for n in first.keys() | second.keys():
            value = second.get(n, 0) - first.get(n, 0)
            if value:
                series.setdefault(n, {})[j] = Fraction(value, factorial(j))
        # Propagate integer derivatives at zero. The local drag force acts
        # equally and oppositely on the two masses and removes mechanical work.
        next_v, next_w = step(u, y)
        if damped:
            for n in v.keys() | w.keys():
                drag = w.get(n, 0) - v.get(n, 0)
                next_v[n] = next_v.get(n, 0) + drag
                next_w[n] = next_w.get(n, 0) - drag
        u, y, v, w = v, w, next_v, next_w
    if damped:
        remainder = Fraction(2*8**49, factorial(49))/(1-Fraction(8, 50))
    else:
        remainder = Fraction(2*6**13, factorial(26))/(1-Fraction(6, 27*28))
    # Mechanical energy bounds |r/A| by √2 and |dr/dx/A| by 2.
    # Use the rational upper bounds 3 > 2√2 and 4 respectively.
    error = remainder*((4 if damped else 3)+remainder)
    return {n: squared_integral(p) for n, p in series.items()}, error, remainder**2


def classify(damped):
    data, error, exterior = scores(damped)
    threshold = Fraction(1, 10**12)
    # Conservative comparison to a separately read source-off control.
    noise = 2*Fraction(1, 10**13)
    on = sorted(n for n, value in data.items() if value-error-noise > threshold)
    assert all(data[n]+error+noise < threshold for n in data if n not in on)
    assert exterior+noise < threshold and on == list(range(-4, 5))
    return data, error, on


if __name__ == "__main__":
    for damped in (False, True):
        data, error, on = classify(damped)
        print("dissipated heat" if damped else "integrated stored energy")
        for n in (3, 4, 5, 6):
            print(n, float(data[n]))
        print("score error below", float(error), "registered", on)
