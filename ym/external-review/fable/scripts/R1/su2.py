"""Minimal SU(2) lattice helpers for the R1 adversarial checks (numpy only).

An SU(2) element u0 + i(u1 s1 + u2 s2 + u3 s3) is stored as the unit quaternion
(u0,u1,u2,u3).  With the fundamental representation (d = 2):

    r(U)^2 = |1-U|_HS^2 / d = 2 - 2 u0,     s(U) = 1 - Re Tr U / d = 1 - u0.

su(2) elements i x.sigma are stored as real 3-vectors x; the normalised inner
product <X,Y> = Re Tr(X^* Y)/d is then the Euclidean dot product, and the
orthogonal projection of U to the algebra is its vector part (u1,u2,u3).
"""
import numpy as np


def qmul(a, b):
    a0, av = a[..., :1], a[..., 1:]
    b0, bv = b[..., :1], b[..., 1:]
    c0 = a0 * b0 - np.sum(av * bv, axis=-1, keepdims=True)
    cv = a0 * bv + b0 * av - np.cross(av, bv)
    return np.concatenate([c0, cv], axis=-1)


def qconj(a):
    c = a.copy()
    c[..., 1:] *= -1
    return c


def qexp(x):
    """exp(i x.sigma) for real 3-vectors x."""
    n = np.linalg.norm(x, axis=-1, keepdims=True)
    with np.errstate(invalid="ignore", divide="ignore"):
        sinc = np.where(n > 1e-12, np.sin(n) / np.where(n > 0, n, 1.0), 1.0 - n * n / 6.0)
    return np.concatenate([np.cos(n), sinc * x], axis=-1)


def haar(rng, shape):
    q = rng.normal(size=tuple(shape) + (4,))
    return q / np.linalg.norm(q, axis=-1, keepdims=True)


def ad(U, x):
    """Ad_U applied to the algebra element i x.sigma:  U (i x.sigma) U^dagger."""
    X = np.concatenate([np.zeros(x.shape[:-1] + (1,)), x], axis=-1)
    return qmul(qmul(U, X), qconj(U))[..., 1:]


def shift(a, mu, k=1):
    """a(x + k mu) as a function of x (periodic array)."""
    return np.roll(a, -k, axis=mu)


def plaquette(U, mu, nu):
    """U_{mu nu}(x) = U_mu(x) U_nu(x+mu) U_mu(x+nu)^-1 U_nu(x)^-1 ; U has shape (4,L,L,L,L,4)."""
    return qmul(qmul(U[mu], shift(U[nu], mu)), qmul(qconj(shift(U[mu], nu)), qconj(U[nu])))


def energy_density(U):
    """dict (mu,nu)-> s(U_{mu nu}(x)) on a periodic lattice."""
    return {(mu, nu): 1.0 - plaquette(U, mu, nu)[..., 0]
            for mu in range(4) for nu in range(mu + 1, 4)}
