"""Fourier replay of the initial constraints in note 202, in proper torus units."""

import numpy as np


def constraint_solution(y, projector):
    # Units give x=1, rho_dark,hom=1, M=1 and uniform radiation density 2.
    rho = np.sqrt(2.0) * np.sqrt(1.0 + y**-2) / (1.0 + np.mean(1.0 / y))
    hubble = np.sqrt((2.0 + rho.mean()) / 3.0)
    contrast = rho - rho.mean()
    trace = -contrast / (2.0 * hubble)
    for _ in range(40):
        spectrum = np.fft.fftn(trace)
        hessian_norm = np.zeros_like(y)
        for i, j, symbol in projector:
            component = np.fft.ifftn(symbol * spectrum).real
            hessian_norm += (1 if i == j else 2) * component**2
        quadratic = (trace**2 - hessian_norm) / 2.0
        residual = -2.0 * hubble * trace + quadratic - contrast
        if np.max(np.abs(residual)) < 3e-15:
            return rho.mean(), -trace, contrast
        trace += residual / (2.0 * hubble)
        trace -= trace.mean()
    raise ArithmeticError("Hamiltonian constraint did not converge")


def replay(size):
    grid = np.indices((size,) * 3) * (2.0 * np.pi / size)
    wave = np.array(np.meshgrid(*(3 * [np.fft.fftfreq(size) * size]), indexing="ij"))
    norm = np.sum(wave**2, axis=0)
    norm[0, 0, 0] = 1.0
    projector = [(i, j, wave[i] * wave[j] / norm) for i in range(3) for j in range(i, 3)]
    first = np.cos(grid[0])
    step = 0.001
    for direction in ((2, 0, 0), (0, 1, 0), (1, 1, 1)):
        second = np.cos(np.einsum("i,i...->...", direction, grid))
        mixed = np.zeros_like(first)
        for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            profile = a * first + b * second
            mean, expansion, density = constraint_solution(1 + step * profile, projector)
            # The symmetric smooth profiles approach the predicted quadratic energy.
            assert mean > 1
            assert abs((mean - 1) / step**2 - np.mean(profile**2) / 8) < 0.001
            mixed += a * b * (2 * expansion - density) / (4 * step**2)
        weight = 1 - direction[0] ** 2 / np.dot(direction, direction)
        expected = -first * second * weight / 16
        error = np.max(np.abs(mixed - expected))
        assert error < 2e-6
        print(f"grid={size}^3 direction={direction} angular weight={weight:.6f} error={error:.3g}")


if __name__ == "__main__":
    for grid_size in (17, 25):
        replay(grid_size)
