"""One extra Gaussian channel for a common calibration displacement."""
from math import sqrt
from statistics import NormalDist

import numpy as np
from numpy.linalg import norm

from experiments.clock_planck_invariant import grid


def threshold(block):
    contrast = block[0, 1] - block[1, 1]
    distance = norm(contrast)
    d = np.r_[contrast/distance, 0.]
    shifts = (block[:, [0, 2]] - block[:, 1:2]).reshape(4, 9)
    parallel = shifts @ d[:-1]
    perpendicular = shifts - np.outer(parallel, d[:-1])

    # Each movement cap yields a necessary lower bound on the added response.
    target = 1/sqrt(2)
    required = np.maximum(abs(parallel)-.05/target, 0.)**2
    squared = required - (perpendicular**2).sum(axis=1)
    active = np.argmax(squared)
    response = sqrt(squared[active])
    augmented = np.column_stack((shifts, [-response,response]*2))
    axis = augmented[active] * np.sign(parallel[active])
    orthogonal = axis - (axis @ d)*d
    row = target*(d - orthogonal/norm(orthogonal))
    costs = abs(augmented @ row)
    assert abs(norm(row)-1)<1e-12 and abs(row @ d-target)<1e-12
    assert abs(costs.max()-.05)<1e-12 and costs[active]>=.05-1e-12

    # More accurate channels can always be degraded with independent noise.
    sigma = .01/response
    separation = distance*target
    normal = NormalDist()
    power = normal.cdf(.5/separation - separation/2 - normal.inv_cdf(.95))
    return active, sigma, costs, separation, power


if __name__ == '__main__':
    for block in grid():
        active, sigma, costs, separation, power = threshold(block)
        print(active, sigma, costs, separation, power)
        assert .005 < sigma < .02 and power < .8
