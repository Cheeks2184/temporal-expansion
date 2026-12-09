"""Check the finite-slab residual against dust and the positive soft frequency."""
from math import asin, isclose, pi, sin, sqrt
from experiments.microscopic_volume_clocks import oscillator_roots


def residual_root(density, initial, final, bins):
    # Integrate in sqrt(Vf - V) so the limiting endpoint square root is
    # integrable even as the final expansion rate becomes very small.
    widths_and_density = []
    span = final-initial
    for j in range(bins):
        z = (j+0.5)/bins
        widths_and_density.append((2*span*z/bins, density(final-span*z*z)))

    low = 0.
    high = density(final)
    for _ in range(54):
        trial = (low+high)/2
        residual = sum(weight*(rho-2*trial)/sqrt(rho-trial)
                       for weight, rho in widths_and_density)
        if residual > 0:
            low = trial
        else:
            high = trial
    return (low+high)/2


def dust_boundary_threshold(initial, final, bins):
    """Minimum c/J for strictly expanding constant-frequency clock slabs."""
    # At the final turning point, substitute V = Vf - span*z². The
    # resulting four-volume measure is proportional to sqrt(V) dz for dust.
    weighted_density = 0.
    weight_sum = 0.
    for j in range(bins):
        z = (j + 0.5) / bins
        volume = final - (final - initial) * z**2
        weight = sqrt(volume)
        weight_sum += weight
        weighted_density += weight / volume
    return 1 - 2 * weight_sum / (final * weighted_density)


def main():
    # One unit of dust energy; one soft shell with m=1, pinning 0.1,
    # J=10 and transition volume one in the oscillator comparison.
    initial = 1.
    for final in (2., 8., 32.):
        t = asin(sqrt(initial / final))
        exact_threshold = -sin(2 * t) / (pi - 2 * t)
        threshold = dust_boundary_threshold(initial, final, 8192)
        assert isclose(threshold, exact_threshold, abs_tol=1e-6)
        print(f"Vf={final:g} dust c/J threshold={threshold:.9f}")

        dust = residual_root(lambda v: 1/v, initial, final, 4096)
        assert isclose(dust, 1/(initial+final), rel_tol=1e-6)

        def density(v):
            return 10*oscillator_roots(1/v, 0.1)[0]/v

        coarse = residual_root(density, initial, final, 2048)
        refined = residual_root(density, initial, final, 4096)
        assert 0 < refined < density(final)
        assert isclose(refined, coarse, rel_tol=2e-6)
        print(f"Vf={final:g} dust={dust:.9f} soft={refined:.9f} "
              f"final density={density(final):.9f}")


if __name__ == "__main__":
    main()
