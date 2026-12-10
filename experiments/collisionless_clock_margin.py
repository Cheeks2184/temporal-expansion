"""Exact rational Taylor coefficients for the regular material clock in radiation."""

from fractions import Fraction as F


def advance(moments, n, phi, slip, fluid=False):
    # D_0 = delta_nu - 4 Phi removes the metric derivative from the hierarchy.
    # Streaming raises angular order by at most one at each Taylor order.
    new = []
    for ell in range(2 if fluid else len(moments) + 1):
        lower = moments[ell-1] if ell else 0
        higher = moments[ell+1] if ell+1 < len(moments) else 0
        value = (ell*lower - (ell+1)*higher) * F(1, 2*ell+1)
        if ell == 1:
            value += F(4, 3)*(2*phi - slip)
        new.append(value / (n+1))
    return new


def series(f, order):
    phi, slip = 1 + F(2, 5)*f, F(2, 5)*f
    v = y = F(1, 2)
    nu = [-2-4*phi]
    photon = [nu[0], F(0)]
    result = []
    for n in range(0, order+1, 2):
        if n:
            prev_phi, prev_slip, prev_v = phi, slip, v
            d0, _, d2, _, d4 = (nu + [F(0)]*4)[:5]
            b = F(2, 3)*d0 - (F(4, 3)+F(9, 7))*d2 + F(12, 7)*d4
            a = F(3, 5)*f/((n+1)*(n+2))
            forcing = (prev_phi+prev_slip)/(3*n)
            slip = a*(b-F(16, 3)*forcing/(n+3))/(1+F(8, 3)*a*(1-F(2, n+3)))
            phi = (slip-forcing)/(n+3)
            y = (-prev_v + 4*(phi-slip) + 3*n*phi)/(n+8)
            v = (y+phi-slip)/(n+3)
            rest = -((n+2)*prev_v+prev_phi+prev_slip)/((n+3)*(n+8))
            assert y-v == rest
            if n == 2:
                assert rest == -F(3, 50) - F(2, 125)*f
        delta = f*nu[0] + (1-f)*photon[0] + 4*phi
        expected = -2*(n*phi+phi-slip)
        if n:
            expected -= F(2, 3)*prev_phi
        assert delta == expected
        nu = advance(nu, n, phi, slip)
        photon = advance(photon, n, phi, slip, fluid=True)
        assert f*nu[1]+(1-f)*photon[1] == F(2, 3)*(n*phi+phi-slip)
        nu = advance(nu, n+1, 0, 0)
        photon = advance(photon, n+1, 0, 0, fluid=True)
        assert 3*f*nu[2] == slip
        result.append(y-v)
    return result


if __name__ == "__main__":
    for f in (F(0), F(41, 100), F(1)):
        terms = series(f, 32)
        print("f", str(f), "I_2", terms[1], "I(1) at orders 8/16/32",
              [float(sum(terms[:n//2+1])) for n in (8, 16, 32)])
