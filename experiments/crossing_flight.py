"""Exact lag floor for ordered arrivals at a common-cone photon reception."""
from decimal import Decimal as D, localcontext
import json
from pathlib import Path

from experiments.propagation import LIGHT_M_S, MPC_M


def lag_fraction(log_redshift, margin):
    """Minimum source lag in units of angular diameter light travel time."""
    with localcontext() as ctx:
        ctx.prec = 55
        b, m = log_redshift, margin
        if b <= 0 or m <= 0 or m*b >= 1:
            raise ValueError("Need a positive redshift and a finite reachable tensor path")
        emitting_span = -(1-m*b).ln()/m
        return (1-(b-emitting_span).exp())/b


def main():
    with localcontext() as ctx:
        ctx.prec = 55
        manifest = Path(__file__).resolve().parents[1] / "data" / "ngc4993.json"
        data = json.loads(manifest.read_text(), parse_float=D)["inputs"]
        z = data["host_flow_corrected_redshift"]
        b = (1+z).ln()
        distance_seconds = data["sbf_luminosity_distance_mpc"]*D(str(MPC_M))/D(LIGHT_M_S)/(1+z)**2
        # Solve for the threshold margin in each distinct hypothetical endpoint transfer.
        for lag in (D(10), D("31557610")):
            allowed = lag/distance_seconds
            lo, hi = D(0), D(1)
            for _ in range(135):
                mid = (lo+hi)/2
                if lag_fraction(b, mid) <= allowed:
                    lo = mid
                else:
                    hi = mid
            print(f"lag {lag} s, largest margin {hi:.8g}")
        floor = lag_fraction(b, D(".5"))
        print(f"m=0.5 fraction {floor:.9g}, minimum lag {floor*distance_seconds/D(31557600):.9g} years")
        # Integrals of the saturating kernels, evaluated at the predicted emission span.
        for b, m in [(D(".01"), D(".5")), (D(".3"), D("1.5")), (D("1"), D(".99"))]:
            s = -(1-m*b).ln()/m
            assert abs((1-(-m*s).exp())/m - b) < D("1e-50")
            assert abs((1-(b-s).exp())/b-lag_fraction(b,m)) < D("1e-50")


if __name__ == "__main__":
    main()
