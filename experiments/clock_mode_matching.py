"""Evaluate the note 419 mode shift from the canonical momentum map."""

from math import hypot, log, sqrt


def canonical_mode(volume, charge, winding, clock_scale, form_scale, coupling):
    """Return clock rate and unit-wavenumber frequency at stationary multiplier."""
    lo, hi = -charge / winding, 0.0
    for _ in range(70):
        multiplier = (lo + hi) / 2
        momentum = charge + multiplier * winding
        bare_energy = hypot(momentum / sqrt(clock_scale), multiplier * volume / form_scale)
        slope = (winding * momentum / clock_scale
                 + multiplier * (volume / form_scale) ** 2) / bare_energy
        if slope + 2 * volume * coupling * multiplier > 0:
            hi = multiplier
        else:
            lo = multiplier
    multiplier = (lo + hi) / 2
    momentum = charge + multiplier * winding
    bare_energy = hypot(momentum / sqrt(clock_scale), multiplier * volume / form_scale)
    # Components of the normalized energy vector give the rate and sound speed
    # without subtracting nearly equal squares near the fast-clock endpoint.
    return momentum / (clock_scale * bare_energy), -multiplier * volume / (form_scale * bare_energy)


def main():
    charge, winding, clock_scale, form_scale = 0.8, 1.4, 3.5, 0.7
    for volume in (0.3, 1.0, 4.0):
        inputs = (volume, charge, winding, clock_scale, form_scale)
        rate, speed = canonical_mode(*inputs, 0.0)
        d = winding**2 + clock_scale * (volume / form_scale) ** 2
        expected = -2 * clock_scale * charge * volume**2 / (form_scale * d**1.5)
        last_rate, last_speed = rate, speed
        for coupling in (0.000001, 0.0001, 0.01, 1.0):
            new_rate, new_speed = canonical_mode(*inputs, coupling)
            assert last_rate < new_rate and 0 < new_speed < last_speed
            assert abs(new_speed**2 + clock_scale * new_rate**2 - 1) < 1e-14
            last_rate, last_speed = new_rate, new_speed
            slope = log(new_speed / speed) / coupling
            if coupling == 0.000001:
                assert abs(slope / expected - 1) < 3e-6
            print(f"V={volume:g}, g={coupling:g}, speed={new_speed:.9g}, "
                  f"log-frequency slope={slope:.9g}, tree slope={expected:.9g}")


if __name__ == "__main__":
    main()
