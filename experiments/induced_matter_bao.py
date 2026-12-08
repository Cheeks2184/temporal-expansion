"""DESI shape screen with photons, clocks and conserved dust on the induced metric."""
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import chi2

from experiments.mixed_bao import DistanceFit


def induced_score(bao, fraction):
    def radial(z):
        return (1 + fraction * ((1 + z)**6 - 1))**(-0.25)

    return bao.score_distances(radial(bao.z), bao.z * (radial(bao.nodes) @ bao.weights))


def minimum_on_interval(score):
    # Include limiting histories and refine each bracketed interior minimum.
    grid = np.linspace(0., 2/3, 513)
    values = np.array([score(s)[0] for s in grid])
    candidates = [grid[0], grid[-1]]
    for idx in range(1, len(grid) - 1):
        if values[idx] <= min(values[idx - 1], values[idx + 1]):
            fit = minimize_scalar(lambda s: score(s)[0], bounds=grid[[idx-1, idx+1]],
                                  method="bounded", options={"xatol": 1e-12})
            if not fit.success:
                raise RuntimeError(fit.message)
            candidates.append(fit.x)
    point = min(candidates, key=lambda s: score(s)[0])
    return point, *score(point)


def main():
    previous = None
    for order in (48, 96):
        bao = DistanceFit(order=order)
        rows = []
        for name, score in [("induced matter", lambda s: induced_score(bao, s)),
                            ("flat vacuum", lambda m: bao.evaluate("vacuum", [m]))]:
            point, total, ruler = minimum_on_interval(score)
            rows.append([point, total, ruler])
            dof = 13 if point in (0., 2/3) else 11
            print(name, f"order={order} shape={point:.10f} ruler={ruler:.8f} chi2={total:.10f}",
                  f"lower={chi2.cdf(total,dof):.10g} upper={chi2.sf(total,dof):.10g}",
                  f"endpoint scores={score(0.)[0]:.6f}, {score(2/3)[0]:.6f}")
        if previous is not None:
            np.testing.assert_allclose(rows, previous, rtol=0, atol=1e-6)
        previous = rows


if __name__ == "__main__":
    main()
