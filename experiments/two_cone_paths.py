"""Path mismatch for a canonical scalar with variable disformal matter coupling."""
from math import expm1, log


def measures(a):
    length = -log(a)
    return length, -expm1(-2*length)/2


def minimax(a1, a2):
    if not 0 < a1 < a2 < 1:
        raise ValueError("Require two distinct nested emission scales")
    l1, u1 = measures(a1)
    l2, u2 = measures(a2)
    gap = l1*u2-l2*u1
    return gap/(l1+l2), gap/(u1+u2), gap/(l1*u2+l2*u1)


def realized(a1, a2, epsilon):
    # Choose a²b=C a^(-ε), giving strict, constant q_m=−ε. The shared
    # normalization balances signed residuals of the two nested paths.
    l1, u1 = measures(a1)
    l2, u2 = measures(a2)
    j1, j2 = expm1(epsilon*l1)/epsilon, expm1(epsilon*l2)/epsilon
    c = (u1+u2)/(j1+j2)
    residuals = [c*j1-u1, c*j2-u2]
    assert residuals[0] > 0 > residuals[1]
    fractional_c = 2/(j1/u1+j2/u2)
    return (max(map(abs, residuals)), max(map(abs, residuals))/c,
            max(abs(fractional_c*j/u-1) for j, u in ((j1, u1), (j2, u2))))


if __name__ == "__main__":
    a1, a2 = 0.8, 0.9
    limits = minimax(a1, a2)
    print("nested paths at a=0.8,0.9: Einstein, material, fractional bounds", limits)
    for epsilon in (0.1, 0.01, 1e-4):
        values = realized(a1, a2, epsilon)
        assert all(v > l for v, l in zip(values, limits))
        print("minus deceleration", epsilon, "achieved residuals", values)
    assert all(abs(v-l) < 1e-5 for v, l in zip(values, limits))
