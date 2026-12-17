"""Prove existence of five-field pairs by a box contraction with Arb.

Run with python-flint 0.9.0. No stochastic inputs. See proofs/finite-stress.md
for the physics, the normalization, and the separate general existence proof.
"""
from flint import arb, arb_mat, ctx

HEAVY = ("1.02", "3.06", "9.18", "27.54")
CENTERS = (
    "1.93131624553317796424290023757023927284368580719015851380",
    "2.58629381039330865041326550768755782540622187924622957153",
    "9.41917674762518447028390931373131574942066889737165550981",
    "26.5502507342656522714486960050565159976897154999043639855",
)
TIMES = ("1/8", "1/4", "1/2", "1")


def k(z, order):
    """K_order decreases for z>0 by its positive integral representation."""
    if not z > 0:
        raise ValueError("Need strictly positive Bessel argument")
    return z.lower().bessel_k(order).union(z.upper().bessel_k(order))


def profile(z):
    """(4*pi^2)^2 t^8 times the one-species covariance and its z derivative."""
    h = z * k(z, 1)
    a = z**2 * k(z, 2)
    dh, da = -z * k(z, 0), -z * h
    value = z**4 * h**2 + 3 * z**2 * h * a + (6 - z**2) * a**2
    deriv = (4*z**3*h**2 + 2*z**4*h*dh + 6*z*h*a + 3*z**2*(dh*a + h*da)
             - 2*z*a**2 + 2*(6 - z**2)*a*da)
    return value, deriv


def sum_at(masses, t):
    return sum(profile(m * t)[0] for m in masses)


def system(x):
    times = list(map(arb, TIMES))
    base = list(map(arb, ("1", *HEAVY)))
    terms = [[profile(t * m) for m in x] for t in times]
    residual = arb_mat([[24 + sum(p for p, _ in row) - sum_at(base, t)]
                        for t, row in zip(times, terms, strict=True)])
    jacobian = arb_mat([[t * d for _, d in row]
                        for t, row in zip(times, terms, strict=True)])
    return residual, jacobian


def require(statement, message):
    # Keep validity checks active in optimized Python too.
    if not statement:
        raise ArithmeticError(message)


def certify(centers=CENTERS):
    """Exact centers and radius are dyadic. Decimal inputs only locate them."""
    ctx.prec = 300
    ctx.threads = 1
    n = len(TIMES)
    x = [arb(m).mid() for m in centers]
    require(len(x) == n, "Dimension mismatch")
    r = arb(2) ** -132
    box = [m + arb(0, r) for m in x]
    require(all(a < b for a, b in zip([arb(1), *box], box)), "Mass order")
    f, j = system(x)
    a = j.inv().mid()
    _, j_box = system(box)
    defect = arb_mat([[int(i == j) for j in range(n)] for i in range(n)]) - a * j_box
    d = max(sum(abs(defect[i, j]) for j in range(n)).upper() for i in range(n))
    eta = max(abs(w).upper() for w in a * f)
    # Strict outward-rounded bounds, independent of any printed decimals.
    require(d < arb("1e-30"), "Derivative test failed")
    require(eta < arb("1e-50"), "Residual test failed")
    require(eta + r*d < r, "Contraction does not map the box into itself")
    late = arb(10)
    massive = sum_at(list(map(arb, ("1", *HEAVY))), late)
    soft = 24 + sum_at(box, late)
    require(0 < massive < arb("0.000057"), "Massive tail bound failed")
    require(24 < soft < arb("24.000001"), "Massless tail bound failed")
    return d, eta, r, massive, soft


if __name__ == "__main__":
    for name, value in zip(("defect", "step", "radius", "gapped(10)", "gapless(10)"),
                           certify(), strict=True):
        print(name, value.str(12))
