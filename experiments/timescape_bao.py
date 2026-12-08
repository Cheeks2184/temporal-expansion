"""Wall-observer timescape distance from Wiltshire's radial null-matching integral."""
import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import brentq, minimize_scalar

from experiments.mixed_bao import DistanceFit


def tracker(z, fraction, order=32):
    """Return H0 D_M/c and H0 D_H/c, including continuous tracker limits."""
    def mix(x):
        return 1 - fraction + fraction * x

    def wall_lapse(x):
        return 1 + 0.5 * fraction*x/mix(x)

    def redshift_factor(x):
        return wall_lapse(x)/(wall_lapse(1) * x**(2/3) * mix(x)**(1/3))

    x = np.array([brentq(lambda x: redshift_factor(x) - (1 + redshift), 1e-10, 1)
                  for redshift in z])
    f = fraction*x/mix(x)
    present_rate = (4*fraction**2 + fraction + 4)/6
    dh = present_rate * 6*x/(4*f**2 + f + 4)
    # Eq. 37: the wall fraction cancels before the f0 -> 1 limit.
    # u=(t/t0)^(1/3) removes the fractional power from the integration measure.
    nodes, weights = np.polynomial.legendre.leggauss(order)
    lower = np.cbrt(x)
    u = lower[:,None] + (1-lower[:,None])*(1+nodes)/2
    integral = 1.5*(1-lower)*((1/wall_lapse(u**3)) @ weights)
    dm = present_rate * wall_lapse(x)/(wall_lapse(1) * np.cbrt(mix(x))) * integral
    return dm, dh


if __name__ == "__main__":
    data = DistanceFit()
    def evaluate(fraction, order=32):
        dm, dh = tracker(data.z,fraction,order)
        dv = np.cbrt(data.z*dm**2*dh)
        pred = np.select([data.kind=="DM_over_rs",data.kind=="DH_over_rs"],[dm,dh],default=dv)
        shape = solve_triangular(data.chol,pred,lower=True)
        scale = shape @ data.measured/(shape @ shape)
        residual = data.measured - scale*shape
        return residual @ residual,scale

    z = data.z
    for f, dm, dh in ((0,2*(1-1/np.sqrt(1+z)),(1+z)**(-1.5)),
                      (1,3*(np.cbrt(1+z)-1),1/(1+z))):
        actual = tracker(z,f)
        np.testing.assert_allclose(actual,[dm,dh],atol=1e-10)
    grid = np.linspace(0,1,101)
    scores = np.array([evaluate(f)[0] for f in grid])
    candidates = [0.,1.]
    for i in range(1,len(grid)-1):
        if scores[i] <= min(scores[i-1],scores[i+1]):
            result = minimize_scalar(lambda f:evaluate(f)[0],bounds=(grid[i-1],grid[i+1]),
                                     method="bounded",options={"xatol":1e-12})
            candidates.append(result.x)
    best = min(candidates,key=lambda f:evaluate(f)[0])
    chi,scale = evaluate(best)
    assert abs(evaluate(best,64)[0]-chi)<1e-8
    print(f"f_v0={best:.8f}, chi2={chi:.8f}, c/(H0*r_d)={scale:.8f}, endpoint chi2={scores[[0,-1]]}")


    # Retrospective diagnostic: independent bin amplitudes project out
    # between-redshift ruler coherence, retaining within-bin AP shape.
    pairs = [(np.flatnonzero((data.z==z0) & (data.kind=="DM_over_rs"))[0],
              np.flatnonzero((data.z==z0) & (data.kind=="DH_over_rs"))[0])
             for z0 in np.unique(data.z[data.kind=="DM_over_rs"])]
    def ap_chi(fraction):
        dm,dh = tracker(data.z,fraction)
        contrasts = np.zeros((len(pairs),len(data.z)))
        for row,(transverse,radial) in enumerate(pairs):
            contrasts[row,transverse] = 1
            contrasts[row,radial] = -dm[transverse]/dh[radial]
        projection = contrasts @ data.chol
        difference = projection @ data.measured
        return difference @ np.linalg.solve(projection @ projection.T,difference)
    ap_best = minimize_scalar(ap_chi,bounds=(0,1),method="bounded")
    print(f"AP-only diagnostic: f_v0={ap_best.x:.7f}, chi2={ap_best.fun:.7f} on {len(pairs)} contrasts")
