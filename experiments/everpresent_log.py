"""Held-out Model 1 test for the pinned Simon log-grid discretization."""
import argparse
from collections import Counter
from math import pi, sqrt

import numpy as np

MATTER = 0.14
RADIATION = 4.15e-5
START = 1e-4
CELLS = 1999
SOLID = 4 * pi / 3


def initial_moments(matter):
    """Endpoint-age moments of the release's deterministic prehistory quadrature."""
    loga = np.linspace(np.log(1e-10), np.log(START), 20000)
    a = np.exp(loga)
    dt = (loga[1] - loga[0]) / np.sqrt(matter / a[:-1]**3 + RADIATION / a[:-1]**4)
    eta = np.r_[0., np.cumsum(0.5 * (1 / a[:-1] + 1 / a[1:]) * dt)]
    age = eta[-1] - eta
    moments = []
    for k in range(4):
        weight = a**3 * age**k
        moments.append(np.dot(dt, (weight[:-1] + weight[1:]) / 2))
    return moments


def kicks(labels, refined):
    rows = []
    for seed in labels:
        z = np.random.Generator(np.random.PCG64(int(seed))).standard_normal(CELLS)
        if refined:
            rng = np.random.Generator(np.random.PCG64([int(seed), 1]))
            bridge = rng.standard_normal(CELLS)
            z = np.column_stack((z + bridge, z - bridge)).ravel() / sqrt(2)
        rows.append(z)
    return np.asarray(rows).T.copy()


def histories(labels, refined=False, alpha=.01, matter=MATTER):
    """Return redshifts, H/H100, and the sticky endpoint survival flag for each label."""
    noise = kicks(labels, refined)
    loga = np.linspace(np.log(START), 0., len(noise) + 1)
    a = np.exp(loga)
    dl = loga[1] - loga[0]
    moments = [np.full(len(labels), q) for q in initial_moments(matter)]
    q0, q1, q2, q3 = moments
    action = np.zeros(len(labels))
    alive = np.ones(len(labels), dtype=bool)
    h = np.ones((len(a), len(labels)))
    h[0] = np.sqrt(matter / a[0]**3 + RADIATION / a[0]**4)

    for i, normal in enumerate(noise):
        # Inactive columns use dummy finite steps and can never re-enter the sample.
        dt = dl / h[i]
        t = dt / a[i]
        left_weight = dt * a[i]**3 / 2
        right_weight = dt * a[i + 1]**3 / 2
        # Translate existing moments to the new vertex; the right endpoint has zero age.
        dq3 = t * (3*q2 + t*(3*q1 + t*(q0 + left_weight)))
        q3 += dq3
        q2 += t * (2*q1 + t*(q0 + left_weight))
        q1 += t * (q0 + left_weight)
        q0 += left_weight + right_weight
        if not np.all(np.isfinite(dq3) & (dq3 > 0)):
            raise ArithmeticError("invalid cone-volume increment")
        action += 8*pi*alpha * np.sqrt(SOLID*dq3) * normal
        h2 = matter/a[i+1]**3 + RADIATION/a[i+1]**4 + action/(3*SOLID*q3)
        if not np.all(np.isfinite(h2)):
            raise ArithmeticError("nonfinite Friedmann value")
        alive &= h2 > 0
        h[i+1] = np.sqrt(np.where(alive, h2, 1.))
    return (1/a - 1)[::-1], h[::-1], alive


def distance_rows(z, h, fit):
    """At each released redshift integrate a piecewise-linear Hubble distance."""
    inv = 1 / h
    dz = np.diff(z)[:, None]
    integral = np.vstack((np.zeros(h.shape[1]), np.cumsum((inv[:-1]+inv[1:])*dz/2, axis=0)))
    index = np.searchsorted(z, fit.z, side='right') - 1
    offset = (fit.z - z[index])[:, None]
    radial = inv[index] + offset * (inv[index+1]-inv[index]) / dz[index]
    transverse = integral[index] + offset * (inv[index]+radial)/2
    volume = np.cbrt(fit.z[:, None] * radial * transverse**2)
    return np.select([fit.kind[:, None] == k for k in ('DH_over_rs','DM_over_rs','DV_over_rs')],
                     [radial, transverse, volume], default=np.nan)


def profile(rows, fit):
    from scipy.linalg import solve_triangular
    whitened = solve_triangular(fit.chol, rows, lower=True)
    scale = np.maximum(0., (fit.measured @ whitened) / np.sum(whitened**2, axis=0))
    return np.sum((fit.measured[:, None] - scale * whitened)**2, axis=0)


def anchor():
    # Published SN-selected history is a release checksum only.
    _, selected, completed = histories([52987], alpha=.010384905811846165,
                                       matter=.19797107858028154)
    selected_h = selected[0, 0]
    print(f"Selected 52987: h={selected_h:.13f}")
    if not completed[0] or abs(selected_h - .7333698299750407) > 1e-9:
        return False
    endpoints = []
    for first in range(0, 2000, 200):
        _, h, alive = histories(range(first, first+200))
        endpoints.extend(h[0, alive] * 100)
    survival = len(endpoints) / 2000
    mean = np.mean(endpoints)
    print(f"Simon anchor: {len(endpoints)}/2000; mean H0 {mean:.8f}")
    return f"{survival:.1%}" == "38.0%" and f"{mean:.1f}" == "40.2"


def score():
    from experiments.mixed_bao import DistanceFit
    fit = DistanceFit()
    _, baseline, _ = fit.fit('vacuum')
    paired = Counter()
    best = [float("inf"), float("inf")]
    for first in range(100000, 104096, 256):
        states = []
        for refined in (False, True):
            z, h, alive = histories(range(first, first+256), refined)
            state = np.where(alive, 1, 0)
            chi = profile(distance_rows(z, h[:, alive], fit), fit)
            best[refined] = min(best[refined], float(chi.min(initial=np.inf)))
            state[alive] += chi <= baseline + 6
            states.append(state)
        paired.update(zip(*states))
    print(f"vacuum chi2 {baseline:.9f}; best survivor chi2 coarse/fine {best}")
    print("rows coarse, columns refined; ordered crash, survive/fail, pass")
    for i in range(3):
        print([paired[i, j] for j in range(3)])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--score', action='store_true')
    args = parser.parse_args()
    if not anchor():
        raise SystemExit("Published ensemble gate failed")
    if args.score:
        score()
