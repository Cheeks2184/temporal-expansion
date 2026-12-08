"""Feasibility of an exact symmetric radial acoustic pair for the D45 histories."""
from collections import Counter

import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import minimize_scalar

from experiments.everpresent_log import anchor, histories
from experiments.mixed_bao import DistanceFit, hubble_distance

CEILING = 16.271041003
# Numerical padding is small compared with chi-square differences in this test.
PAD = 1e-8


class PairGeometry:
    def __init__(self, grid, h):
        self.grid = grid
        self.inv = 1 / h
        self.slope = np.diff(self.inv) / np.diff(grid)
        self.distance = np.r_[0., np.cumsum(np.diff(grid)*(self.inv[:-1]+self.inv[1:])/2)]

    def dm(self, z):
        i = np.clip(np.searchsorted(self.grid, z, side="right") - 1, 0, len(self.grid)-2)
        dz = z-self.grid[i]
        return self.distance[i] + dz*(self.inv[i] + dz*self.slope[i]/2)

    def radial(self, centers, scale):
        # Positive 1/H makes the symmetric comoving span strictly increasing in width.
        lo = np.zeros_like(centers)
        hi = 2*np.minimum(centers, self.grid[-1]-centers)
        for _ in range(46):
            mid = (lo+hi)/2
            too_short = scale*(self.dm(centers+mid/2)-self.dm(centers-mid/2)) < 1
            lo, hi = np.where(too_short, mid, lo), np.where(too_short, hi, mid)
        return 2/(lo+hi)


class PairScreen:
    def __init__(self, fit):
        subset = fit.kind != 'DV_over_rs'
        self.radial = fit.kind[subset] == 'DH_over_rs'
        self.z = fit.z[subset]
        self.centers = self.z[self.radial]
        covariance = (fit.chol @ fit.chol.T)[np.ix_(subset, subset)]
        self.observed = (fit.chol @ fit.measured)[subset]
        lower = cholesky(covariance, lower=True)
        self.whiten = solve_triangular(lower, np.eye(len(lower)), lower=True)
        t = ~self.radial
        self.lower_t = cholesky(covariance[np.ix_(t, t)], lower=True)
        self.y_t = solve_triangular(self.lower_t, self.observed[t], lower=True)

    def prediction(self, geo, scale):
        vector = np.empty(len(self.z))
        vector[~self.radial] = scale * geo.dm(self.z[~self.radial])
        vector[self.radial] = geo.radial(self.centers, scale)
        return vector

    def score(self, vector):
        return np.sum((self.whiten @ (vector-self.observed))**2)

    def classify(self, geo):
        # In one dimension the transverse cost is chi_min + norm*(A-A_best)^2.
        transverse = solve_triangular(self.lower_t, geo.dm(self.z[~self.radial]), lower=True)
        norm = transverse @ transverse
        scale = (transverse @ self.y_t) / norm
        excess = CEILING - np.sum((self.y_t - scale*transverse)**2)
        if excess < -PAD:
            return "transverse"
        width = np.sqrt(max(0., excess+PAD) / norm)
        halfspan = np.minimum(self.centers, geo.grid[-1]-self.centers)
        max_span = geo.dm(self.centers+halfspan)-geo.dm(self.centers-halfspan)
        low, high = max(scale-width, np.max(1/max_span)), scale+width
        if low > high:
            return "domain"

        def inspect(a, b, left, right, depth):
            if min(self.score(left), self.score(right)) < CEILING-PAD:
                return "witness"
            # Each coordinate increases with A. Propagate its range through the
            # whitening matrix, allowing independent extrema for a conservative box.
            center = self.whiten @ ((left+right)/2-self.observed)
            radius = np.abs(self.whiten) @ ((right-left)/2 + 1e-10)
            if np.sum(np.maximum(0., np.abs(center)-radius)**2) > CEILING+PAD:
                return "radial"
            if depth == 24:
                return "unresolved"
            middle = (a+b)/2
            pred = self.prediction(geo, middle)
            first = inspect(a, middle, left, pred, depth+1)
            if first == "witness":
                return first
            second = inspect(middle, b, pred, right, depth+1)
            if "witness" in (first, second):
                return "witness"
            return "unresolved" if "unresolved" in (first, second) else "radial"

        return inspect(low, high, self.prediction(geo, low), self.prediction(geo, high), 0)


def replay():
    fit = DistanceFit()
    params, _, vacuum_scale = fit.fit('vacuum')
    screen = PairScreen(fit)
    z = np.linspace(0, 5, 5001)
    vacuum = PairGeometry(z, 1/hubble_distance(z, 'vacuum', params))
    cost = lambda a: screen.score(screen.prediction(vacuum, a))
    opt = minimize_scalar(cost, bounds=(.9*vacuum_scale, 1.1*vacuum_scale), method='bounded')
    print(f"Vacuum finite-pair chi2: {cost(vacuum_scale):.8f} at original ruler, "
          f"{opt.fun:.8f} with reprofiled ruler. Decision ceiling {CEILING}.")
    for refined in (False, True):
        counts = Counter()
        for first in range(100000, 104096, 256):
            z, h, alive = histories(range(first, first+256), refined)
            counts["crash"] += np.count_nonzero(~alive)
            for column in h[:, alive].T:
                counts[screen.classify(PairGeometry(z, column))] += 1
        print("refined" if refined else "coarse", dict(counts))


if __name__ == "__main__":
    if not anchor():
        raise SystemExit("Release gates failed")
    replay()
