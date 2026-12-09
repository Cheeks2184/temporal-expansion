"""Check the one-loop mass-spacing example of research note 264."""

from math import exp, fsum, pi, sqrt


def winding_sums(z, terms):
    """S and z S' for a half twist. Only odd winding numbers contribute."""
    energy = []
    slope = []
    for winding in range(1, 2 * terms, 2):
        x = winding * z
        weight = 2 * exp(-x) / winding**5
        energy.append(weight * (1 + x + x * x / 3))
        slope.append(-weight * x * x * (1 + x) / 3)
    return fsum(energy), fsum(slope)


def stationary_ratio(terms):
    """Bracket the unique minimum for three massive and two opposite units."""
    massless, _ = winding_sums(0, terms)

    def residual(z):
        energy, slope = winding_sums(z, terms)
        return energy - slope / 6 - 2 * massless / 3

    left, right = 0.0, 8.0
    assert residual(left) > 0 > residual(right)
    for _ in range(54):
        mid = (left + right) / 2
        if residual(mid) > 0:
            left = mid
        else:
            right = mid
    return (left + right) / 2


def proper_time_pair(mass, panels):
    """Direct Schwinger integral for both first windings, L=1, phase zero.

    Map proper time s to t=s/(1+s). Both endpoint limits vanish for m>0.
    The result is the magnitude per real bosonic polarization.
    """
    def integrand(t):
        s = t / (1 - t)
        return s**-3.5 * exp(-mass**2 * s - 1 / (4 * s)) / (1 - t)**2

    weighted = fsum((4 if i % 2 else 2) * integrand(i / panels)
                    for i in range(1, panels))
    return weighted / (3 * panels * 32 * pi**2 * sqrt(pi))


def main():
    mass = 0.7
    closed = 3 * (1 + mass + mass**2 / 3) * exp(-mass) / (4 * pi**2)
    direct = proper_time_pair(mass, 4096)
    assert abs(direct / closed - 1) < 1e-10
    z = stationary_ratio(256)
    assert abs(z - stationary_ratio(512)) < 1e-10

    # Read the potential before differentiating. Finite differences check the
    # response to varying just one of the three masses at the common minimum.
    massless, _ = winding_sums(0, 256)

    def potential(length, spectator):
        common, _ = winding_sums(length, 256)
        varied, _ = winding_sums(spectator * length, 256)
        return (2 * common + varied - 2 * massless) / length**6

    step = 1e-4
    def mass_slope(length):
        return (potential(length, 1 + step) - potential(length, 1 - step)) / (2 * step)

    minimum = potential(z, 1)
    hessian = (potential(z + step, 1) + potential(z - step, 1) - 2 * minimum) / step**2
    mixed = (mass_slope(z + step) - mass_slope(z - step)) / (2 * step)
    assert minimum < 0 and hessian > 0 and mass_slope(z) < 0 and mixed > 0
    print(f"First winding integral {direct:.12g}; relative error {direct / closed - 1:.2g}")
    print(f"mL = {z:.10f}, spacing in zero-mode mass units = {2*pi/z:.10f}")
    print(f"V/(C L0^2 m^6) = {minimum:.10g}")
    print(f"At m=L0=1 in input units (L=z): Vm/C = {mass_slope(z):.9g}, "
          f"V_Lm/C = {mixed:.9g}, V_LL/C = {hessian:.9g}")


if __name__ == "__main__":
    main()
