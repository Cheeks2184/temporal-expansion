"""Challenge the finite-slope envelope in the original Friedmann variables."""
from math import isclose, sqrt

from experiments.log_slope_gap import crossing, stiff_change
from experiments.potential_cones import evaluate


def main():
    checked = 0
    for m in (0.2, 1.0, 1.8, 2.0):
        for slope in (0., 1., 30., 1e4):
            root = crossing(stiff_change, m, slope) if slope else m / 3
            d = root * 1.001
            b = sqrt(1 + d)
            potential = d * (3 * (4 + d) / (4 * (1 + m)) - 1)
            qe, qm, spread = evaluate(-1, sqrt(d), b*d/2, 1, potential, slope*potential,
                                      check_derivative=slope <= 30)
            assert isclose(qe, m) and qm < 0 and isclose(spread**2, 1+d)
            print(f"m={m:.1f} slope={slope:g} threshold={root:.8f}")
        # Use the background equations to score a deterministic set of off-corner states.
        for sign in (-1, 1):
            for t in (.001, .03, .18, .4):
                b2 = 1 - sign*t
                for z in (.001, .02, .1, .2):
                    for w in (.05, .5, .95, 1.):
                        rho = 1.5*(t+z*(1+b2*w))/(1+m)
                        potential = rho-t/2-z
                        if potential <= 0:
                            continue
                        qe, qm, spread = evaluate(sign, sqrt(t), sqrt(b2)*z, w,
                                                   potential, -sign*30*potential)
                        gap = spread**2-1
                        if gap <= m/3:
                            assert isclose(qe, m)
                            assert qe-qm <= stiff_change(gap, m, 30) + 1e-12
                            checked += 1
    print("Off-corner background checks:", checked)
    limit = sqrt(8/sqrt(3))
    for slope in (1e4, 1e6, 1e8):
        print("Endpoint scaled threshold", sqrt(slope)*crossing(stiff_change, 2, slope), "limit", limit)


if __name__ == "__main__":
    main()
