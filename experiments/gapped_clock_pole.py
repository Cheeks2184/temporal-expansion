"""Frozen clock poles: canonical pencils and independent Hamilton evolution matrices."""
import numpy as np
from scipy.linalg import eigvals


def bounds(s, gap, q):
    # Rationalized roots preserve accuracy in the low-momentum limit.
    m2, q2 = gap**2, q**2
    lower = 2*s*m2*q2/(m2+q2+np.sqrt((m2+q2)**2-4*s*m2*q2))
    upper = 2*q2*(s*m2+q2)/(m2+2*q2+np.sqrt(m2**2+4*m2*(1-s)*q2))
    return lower, upper


def two_fields(s, q, gradient, gap=1.0):
    bare_mass2 = s*gap**2/gradient[0, 0]
    gyro = np.sqrt(max(0., gap**2-bare_mass2))
    skew = np.array([[0., gyro], [-gyro, 0.]])
    stiffness = np.diag([0., bare_mass2]) + q**2*gradient
    evolution = np.block([[np.zeros((2, 2)), np.eye(2)], [-stiffness, -skew]])
    roots = eigvals(evolution)
    assert np.max(abs(roots.real)) < 1e-10
    return min(roots.imag**2)


def main():
    rng = np.random.default_rng(456)
    count = 0
    for _ in range(180):
        rotation, _ = np.linalg.qr(rng.normal(size=(2, 2)))
        gradient = (rotation*rng.uniform(.01, .99, 2)) @ rotation.T
        s = rng.uniform(.001, gradient[0, 0])
        for q in (.02, .3, .99):
            lower, upper = bounds(s, 1., q)
            pole = two_fields(s, q, gradient)
            assert lower-2e-12 <= pole <= upper+2e-12
            coefficient = np.linalg.det(gradient-s*np.eye(2))
            assert abs((pole-s*q*q) - q**4*np.linalg.det(gradient-pole/q**2*np.eye(2))) < 1e-12
            assert -s*(1-s)-1e-12 <= coefficient <= (1-s)**2+1e-12
            count += 1
    for s in (.03, .5, .99):
        projector = np.outer(np.sqrt([s, 1-s]), np.sqrt([s, 1-s]))
        for q in (.02, .3, .99):
            observed = [two_fields(s, q, g) for g in (projector, np.eye(2))]
            np.testing.assert_allclose(observed, bounds(s, 1., q), rtol=1e-12, atol=1e-14)
    print(count, "two-field propagation checks and 18 extremal pole checks passed")
    for size in (3, 5, 8):
        for _ in range(60):
            rotation, _ = np.linalg.qr(rng.normal(size=(size, size)))
            gradient = (rotation*rng.uniform(0., 1., size)) @ rotation.T
            mass2 = np.diag(np.r_[0., 1., rng.uniform(1., 9., size-2)])
            s, q = gradient[0, 0], rng.uniform(.01, .99)
            light = np.linalg.eigvalsh(mass2 + q*q*gradient)[0]
            assert bounds(s, 1., q)[0]-1e-12 <= light <= s*q*q+1e-12
    print("180 time-even multimode pencils passed")


if __name__ == "__main__":
    main()
