"""Local moving-ion dispersion test and shared optical-anchor sensitivity."""
import json
from math import hypot, sqrt
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "data/lithium-beam.json"


def absorption_ratio(ratio, beta, direction_cosine, recoil):
    """Moving/rest absorption energy, recoil = h*nu_rest/(2*M_j*c_i^2)."""
    if ratio <= abs(beta) or abs(direction_cosine) > 1 or recoil < 0:
        raise ValueError("Require a timelike ion, physical direction and nonnegative recoil")
    t = (1-beta*direction_cosine) / sqrt(1-(beta/ratio)**2)
    k = (1-ratio**2)*recoil
    # Rationalized root is continuous at equal cones and at negligible recoil.
    discriminant = t*t + 4*k*(1+k)
    if t <= 0 or 1+k <= 0 or discriminant < 0:
        raise ValueError("No regular low-energy absorption branch in this domain")
    return 2*(1+k)/(t + sqrt(discriminant))


def residual(parallel, antiparallel, low, high):
    return sqrt((parallel/low)*(antiparallel/high)) - 1


def calibration(beam, anchor, intervals):
    a, err_a = anchor
    p, err_p = intervals["P"]
    s, err_s = intervals["S"]
    low, high = a-p, a-p+s
    vp, ep = beam["parallel"]
    va, ea = beam["antiparallel"]
    mean = 1 + residual(vp, va, low, high)
    # Both A and P change BOTH rest legs. S changes only the upper leg.
    shared = (1/low + 1/high)/2
    sigma = mean*hypot(ep/(2*vp), ea/(2*va), shared*err_a,
                       shared*err_p, err_s/(2*high))
    return (mean-1)*1e9, sigma*1e9


def rows(data):
    b, c = data["beam"], data["calibrations"]
    return {name: calibration(b, c[key]["anchor"], c[interval])
            for name, key, interval in [("Riis, historical intervals", "riis", "historical"),
                                        ("Riis, 2025 intervals", "riis", "guan"),
                                        ("Rong, 2025 intervals", "rong", "guan"),
                                        ("Zhou, 2025 intervals", "zhou", "guan")]}


def transfer(beta):
    return beta**2/(1-beta**2)


def two_speed_result(tsr):
    low, err_low = tsr["low_mean_khz"]
    high, err_high = tsr["high_mean_khz"]
    gain = transfer(tsr["beta_high"])-transfer(tsr["beta_low"])
    # Same transition at each boost cancels its absolute rest frequency.
    value = ((high-low)/low)/gain
    sigma = hypot(err_high/low, (high/low)*(err_low/low))/gain
    max_sigma = (err_high/low + (high/low)*(err_low/low))/gain
    return value, sigma, max_sigma


if __name__ == "__main__":
    data = json.loads(SOURCE.read_text())
    b, c = data["beam"], data["calibrations"]
    rounded = residual(*(b[key][0] for key in ("parallel","antiparallel","lower_rest","higher_rest")))
    print(f"Published Table I central replay: {rounded*1e9:.4f} ppb")
    for name, (value, err) in rows(data).items():
        print(f"{name}: {value:+.4f} ppb; illustrative sigma {err:.4f} ppb")
    gain = transfer(b["beta_nominal"]) - (c["riis"]["anchor"][0]/2 *
           (1/b["lower_rest"][0]+1/b["higher_rest"][0])) * transfer(c["riis"]["beta_approx"])
    value, err = b["published_epsilon_ppb"]
    print(f"Historical transfer derivative: {gain:.8f}")
    print(f"Published residual transferred to (ion/photon speed - 1): ({value/gain:.2f} +/- {err/gain:.2f})e-9")
    print("TSR split, independent sigma, maximum correlated sigma:", two_speed_result(data["tsr"]))
