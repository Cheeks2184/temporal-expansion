"""Continue given low-redshift scalar coordinates through the ideal radiation benchmark."""
import argparse

import numpy as np
from scipy.integrate import solve_ivp

EPOCHS = np.array([1e-4, 1e-9])


def continuation(matter, slope, speed, radiation, tolerance):
    potential0 = 1-matter-radiation-speed**2
    if potential0 <= 0:
        raise ValueError("Initial potential must be positive")

    def rhs(u, state):
        # Use conserved comoving momentum for the free field and scale E by a^3
        # before squaring it. No subtraction of nearly equal Friedmann terms.
        a = np.exp(-u)
        momentum, log_v = state
        scaled_v = np.exp(log_v-6*u)
        scaled_h = np.sqrt(momentum**2 + matter*a**3 + radiation*a**2 + scaled_v)
        return (-np.sqrt(1.5)*slope*scaled_v/scaled_h,
                np.sqrt(6)*slope*momentum/scaled_h)

    grid = -np.log(EPOCHS)
    sol = solve_ivp(rhs, (0, grid[-1]), (speed, np.log(potential0)), method="DOP853",
                    rtol=tolerance, atol=tolerance*1e-4, t_eval=grid)
    if not sol.success:
        raise RuntimeError(sol.message)
    momentum, log_v = sol.y
    ratio = (momentum**2/EPOCHS**2 + np.exp(log_v)*EPOCHS**4)/radiation

    # For earlier a, |d ln V/d ln a| <= sqrt(6)*lambda and E >= sqrt(Or)/a^2.
    # These bound the entire residual impulse from 0 to the first test epoch.
    exponent = np.sqrt(6)*slope
    if exponent >= 5:
        raise ValueError("The registered impulse check needs slope below 5/sqrt(6)")
    a = EPOCHS[0]
    impulse = np.sqrt(1.5)*slope*np.exp(log_v[0])*a**5/((5-exponent)*np.sqrt(radiation))
    p = momentum[0]
    lower = max(-p, p-impulse, 0.)
    return ratio, momentum, lower**2/(radiation*EPOCHS**2)


def report(matter, slope, speed, restricted_matter, restricted_y, vacuum_matter):
    for radiation in (0.00009, 0.00006, 0.00012):
        for sign in (-1, 1):
            test_speed = sign*.2
            exact = (test_speed**2/EPOCHS**2
                     + (1-matter-radiation-test_speed**2)*EPOCHS**4)/radiation
            ratio, momentum, _ = continuation(matter, 0., test_speed, radiation, 1e-10)
            np.testing.assert_allclose(ratio, exact, rtol=1e-11)
            np.testing.assert_allclose(momentum, test_speed, rtol=1e-11)
        coarse = continuation(matter, slope, speed, radiation, 1e-9)
        ratios, momenta, bounds = continuation(matter, slope, speed, radiation, 1e-12)
        np.testing.assert_allclose([ratios, momenta, bounds], coarse, rtol=1e-5, atol=1e-14)
        restricted = ((1-restricted_matter-radiation)*EPOCHS**4 /
                      (radiation*np.sqrt(restricted_y+(1-restricted_y)*EPOCHS**6)))
        vacuum = (1-vacuum_matter-radiation)*EPOCHS**4/radiation
        print("Omega_r", radiation, "scalar/radiation", ratios, "comoving momentum", momenta,
              "kinetic lower bounds", bounds, "restricted/radiation", restricted,
              "vacuum/radiation", vacuum)
        # A positive lower bound exceeding one throughout rules out any interior crossing.
        if bounds[0] > 1:
            print("Above unit ratio throughout the registered interval.")
        else:
            print("The bound does not decide crossings; inspect the full trajectory.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("matter", "slope", "speed", "restricted_matter", "restricted_y", "vacuum_matter"):
        parser.add_argument(name, type=float)
    report(**vars(parser.parse_args()))
