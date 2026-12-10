"""Massive-neutrino energy integrals for a lepton perturbation matched at zero mass."""

from math import exp, hypot, log, pi

# Apery's constant, used only in the independent analytic endpoint.
ZETA_THREE = 1.2020569031595943


def responses(mass_ratio, panels, upper):
    chemical = temperature = 0.0
    step = upper / panels
    for i in range(panels + 1):
        q = i * step
        t = exp(-q)
        occupation = t / (1 + t)
        slope = occupation * (1 - occupation)
        # Common factors (g T^4 / 2 pi^2) cancel. Simpson weights cover dq.
        weight = 1 if i in (0, panels) else (4 if i % 2 else 2)
        weight *= q**2 * hypot(q, mass_ratio) * step / 3
        chemical += weight * slope * (1 - 2 * occupation)
        temperature += weight * 2 * q * slope
    return chemical, temperature


def main():
    match = 15 / (14 * pi**2)
    late = 28 * pi**2 * log(2) / (135 * ZETA_THREE) - 1
    previous = -1.0
    for y in (0, 0.1, 1, 10, 100, 1000):
        values = []
        for panels, upper in ((4096, 45), (8192, 50)):
            chemical, temperature = responses(y, panels, upper)
            values.append(chemical / (match * temperature) - 1)
        excess = values[-1]
        print(f"m/T={y:g} excess={excess:+.10g} refinement={abs(values[1]-values[0]):.3g}")
        if abs(values[1] - values[0]) >= 1e-8 or excess <= previous:
            raise ArithmeticError("Registered integral refinement or ordering failed")
        if y == 0 and abs(excess) >= 1e-8:
            raise ArithmeticError("Relativistic energy mismatch")
        previous = excess
    if abs(previous - late) >= 1e-4:
        raise ArithmeticError("Massive limit failed")
    print(f"Analytic late excess={late:.10g}")


if __name__ == "__main__":
    main()
