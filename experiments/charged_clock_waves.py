"""Compare the rotating-frame linear dynamics with the finite-k growth criterion."""

import numpy as np


def compare(amplitude, wave_number):
    # Dimensionless units: mediator mass and background carrier density are one.
    pinning = 0.25
    coupling = 1.0
    density = 1.0
    mixing = coupling * density
    mass = np.array([[pinning**2, pinning * mixing],
                     [pinning * mixing, 1.0 + mixing**2]])
    mass_prime = np.array([[0.0, pinning * coupling],
                           [pinning * coupling, 2.0 * mixing * coupling]])
    mass_second = np.diag([0.0, 2.0 * coupling**2])
    eigenvalues, eigenvectors = np.linalg.eigh(mass)
    frequency = np.sqrt(eigenvalues[0])
    orbit = amplitude * eigenvectors[:, 0]
    response = mass_prime @ orbit
    # e(n)=n+n²/4 has positive enthalpy and subluminal sound speed.
    chemical_potential = 1.0 + density / 2.0 + orbit @ response
    curvature = 0.5 + orbit @ mass_second @ orbit
    diagonal = wave_number**2 + eigenvalues - eigenvalues[0]
    projected = eigenvectors.T @ response

    def secular(squared_rate):
        denominator = diagonal + squared_rate
        denominator += 4 * frequency**2 * squared_rate / denominator
        return (chemical_potential * squared_rate / (density * wave_number**2)
                + curvature - 2 * np.sum(projected**2 / denominator))

    rate = 0.0
    if secular(0.0) < 0.0:
        upper = 1.0
        while secular(upper) < 0.0:
            upper *= 2
        lower = 0.0
        for _ in range(70):
            midpoint = (lower + upper) / 2
            if secular(midpoint) < 0.0:
                lower = midpoint
            else:
                upper = midpoint
        rate = np.sqrt((lower + upper) / 2)

    # Evolve the two complex coordinates and the carrier density without
    # eliminating either quadrature. Positions precede all five velocities.
    identity = np.eye(2)
    stiffness = np.zeros((5, 5))
    stiffness[:2, :2] = stiffness[2:4, 2:4] = (
        mass + (wave_number**2 - frequency**2) * identity)
    stiffness[:2, 4] = response
    inertia_factor = density * wave_number**2 / chemical_potential
    stiffness[4, :2] = 2 * inertia_factor * response
    stiffness[4, 4] = inertia_factor * curvature
    rotation = np.zeros((5, 5))
    rotation[:2, 2:4] = -2 * frequency * identity
    rotation[2:4, :2] = 2 * frequency * identity
    generator = np.block([[np.zeros((5, 5)), np.eye(5)], [-stiffness, rotation]])
    roots = np.linalg.eigvals(generator)
    real_rates = roots.real[np.abs(roots.imag) < 1e-9]
    observed = max([0.0, *real_rates])
    np.testing.assert_allclose(observed, rate, rtol=2e-8, atol=1e-9)
    if secular(0.0) > 0.0:
        # The conserved positive energy also rules out oscillatory growth.
        assert np.max(roots.real) < 1e-9
    return secular(0.0), rate, observed


if __name__ == "__main__":
    print("amplitude  k       F(0,k)          secular rate    matrix rate")
    for amplitude in (0.0, 0.5, 1.0):
        for wave_number in (0.01, 0.05, 0.2, 1.0):
            value, rate, observed = compare(amplitude, wave_number)
            print(f"{amplitude:9.2f}  {wave_number:4.2f}  {value:14.8f}  "
                  f"{rate:14.8f}  {observed:14.8f}")
