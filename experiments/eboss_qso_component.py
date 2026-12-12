"""DR16 configuration-only diagnostic. Inputs and conventions in data/eboss-qso-transfer.md."""
from itertools import product
import numpy as np


def scores(residual, covariance):
    y = np.linalg.solve(np.linalg.cholesky(covariance), residual)
    d, cross = covariance[:2, :2], covariance[:2, 2]
    b = np.linalg.solve(d, cross)
    conditional = (residual[2] - b @ residual[:2])**2 / (covariance[2, 2] - b @ cross)
    distance = residual[:2] @ np.linalg.solve(d, residual[:2])
    np.testing.assert_allclose([y @ y, y[2]**2], [distance + conditional, conditional],
                               rtol=0, atol=1e-11)
    return np.array([y @ y, y[2]**2])


def bounds(r, cov):
    # Relative spectral error after whitening. Bound the full and distance
    # forms separately, subtract enclosing intervals to bound the last pull.
    dr = np.array([.005005, .005005, .0005005])
    dc = np.array([[5e-5, 5e-6, 5e-6], [5e-6, 5e-5, 5e-7], [5e-6, 5e-7, 5e-7]])
    intervals = []
    for n in (3, 2):
        w = np.linalg.inv(np.linalg.cholesky(cov[:n, :n]))
        eps = np.linalg.norm(abs(w) @ dc[:n, :n] @ abs(w.T), 2)
        shift = max(np.linalg.norm(w @ (dr[:n]*v)) for v in product((-1, 1), repeat=n))
        q = np.linalg.norm(w @ r[:n])
        assert eps < 1
        intervals.append(np.array([max(0, q-shift)**2/(1+eps), (q+shift)**2/(1-eps)]))
    full, distance = intervals
    return np.array([full, full-distance[::-1]])


def run():
    # 581 and 582 refined predictions as printed. Radius first, then total / cb.
    for model, dm, dh, growth in (
        ('rolling', 29.95936, 12.89462, [.368621, .370231, .366742, .368343]),
        ('vacuum', 30.00300, 12.90982, [.374863, .376496, .368640, .370244]),
    ):
        for j, f in enumerate(growth):
            obs, b, c, v = ((.439, .01750, -.006204, .002308) if j < 2
                            else (.435, .01733, -.006145, .002227))
            cov = np.array([[.7709, -.05656, b], [-.05656, .2640, c], [b, c, v]])
            r = np.array([dm-30.66, dh-13.11, f-obs])
            q = scores(r, cov)
            window = bounds(r, cov)
            print(model, j, q, window.ravel())
            assert np.all((window[:, 0] <= q) & (q <= window[:, 1]))


if __name__ == '__main__':
    run()
