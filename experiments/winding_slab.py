"""Local period words and an invisible smooth conformal-clock perturbation."""
from math import exp, isclose, sqrt


def local_word(x, low, high, a, b, nplus, nminus):
    # Positive steps are used whenever legal. If both signs remain, a
    # width of at least a+b rules out simultaneous obstruction at both ends.
    for _ in range(nplus+nminus):
        if nplus and x+a <= high:
            x += a
            nplus -= 1
        else:
            assert nminus and x-b >= low-1e-12
            x -= b
            nminus -= 1
    return x


def verify():
    a, b = 1., sqrt(2)
    width = a+b
    # Each Pell convergent gives a short net displacement from a long word.
    for p,q in ((7,5), (17,12), (41,29), (99,70), (239,169)):
        delta = p*a-q*b
        x = 0. if delta > 0 else width
        assert isclose(local_word(x,0,width,a,b,p,q), x+delta, abs_tol=2e-12)

    low, high = -.95, 1.25
    def lift(x):
        return low+(x-low) % width
    centers = [0.]
    for sign in (-1,1):
        for k in range(1,100):
            u = lift(sign*k*a)
            if u > high:
                break
            centers.append(u)
        else:
            raise AssertionError('orbit did not leave the short slab')
    assert len(centers) == 11

    def bump(y):
        distance = min((y-u for u in centers), key=abs)
        scaled = distance/.01
        if abs(scaled) >= 1:
            return 0.
        return distance**3 * exp(1-1/(1-scaled**2))

    max_error = 0.
    for length in (a,b):
        for i in range(10001):
            y = low+(high-low-length)*i/10000
            max_error = max(max_error, abs(bump(y+length)-bump(y)))
    assert max_error < 1e-18
    print("orbit copies", len(centers), "sampled translation error", max_error,
          "third derivative at reference", 6)


if __name__ == '__main__':
    verify()
