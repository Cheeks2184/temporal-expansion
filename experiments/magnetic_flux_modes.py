"""Finite-difference the covariant triad action at the stable accelerating example."""
import numpy as np


def action(electric, magnetic):
    # At b=1 choose the transition so (b/b_t)^3=2/3, hence w=-2/5.
    gram = magnetic.T @ magnetic - electric.T @ electric
    trace = np.trace(gram)
    shear = gram - np.eye(3) * trace / 3
    mixed = (electric.T @ magnetic + magnetic.T @ electric) / 2
    x = (trace / 3)**1.5 * (2 / 3)
    density = np.sqrt(x / (1 + x))
    h = np.sqrt(2 / 5) * (1 - 2 / 5) / 2
    shear_coupling = (14 / 5 - 1) * h / 8
    electric_coupling = (30 - 1) * h / 2
    return -density - shear_coupling * np.sum(shear**2) + electric_coupling * np.sum(mixed**2)


def hessian(function, dimension, step):
    basis = np.eye(dimension) * step
    result = np.empty((dimension, dimension))
    for i, a in enumerate(basis):
        for j, b in enumerate(basis[:i + 1]):
            difference = function(a + b) + function(-a - b) - function(a - b) - function(b - a)
            result[i, j] = result[j, i] = difference / (4 * step**2)
    return result


def squared_speeds(step):
    electric = hessian(lambda e: action(e.reshape(3, 3), np.eye(3)), 9, step)
    # Gauss eliminates the longitudinal electric row. The physical potential
    # has two transverse rows and its curl rotates them in their plane.
    kinetic = electric[:6, :6] - electric[:6, 6:] @ np.linalg.solve(electric[6:, 6:], electric[6:, :6])

    def magnetic_energy(potential):
        transverse = potential.reshape(2, 3)
        curl = np.zeros((3, 3))
        curl[0], curl[1] = -transverse[1], transverse[0]
        return -action(np.zeros((3, 3)), np.eye(3) + curl)

    stiffness = hessian(magnetic_energy, 6, step)
    root = np.linalg.cholesky(kinetic)
    left = np.linalg.solve(root, stiffness)
    symmetric = np.linalg.solve(root, left.T).T
    return np.linalg.eigvalsh(symmetric)


if __name__ == "__main__":
    expected = np.sort([1 / 15, 589 / 600, 589 / 600, 7 / 75, 7 / 75, 1 / 30])
    for step in (2e-4, 1e-4):
        values = squared_speeds(step)
        error = np.max(np.abs(values - expected))
        print(f"step={step:g}  squared speeds={values}  maximum error={error:.3g}")
        assert error < 1e-5
