"""Five-bin radio drift design, with fixed errors and explicit flat-vacuum witnesses."""
import json
from math import sqrt

from experiments.restricted_redshift_drift import (
    FITS, OMEGA_NU, OMEGA_RAD, VELOCITY_SCALE, velocity,
)

HALF_YEAR_SCALE = VELOCITY_SCALE / 40
REDSHIFTS = tuple(i / 10 for i in range(1, 6))
H_RANGE = (0.50, 0.90)
MATTER_RANGE = (0.15, 0.50)


def flat_drift(h, matter, z, radiation=OMEGA_RAD):
    ratio = 1 + z
    rate_squared = h*h * (1 + matter * (ratio**3 - 1)) + radiation * (ratio**4 - 1)
    return HALF_YEAR_SCALE * (h - sqrt(rate_squared) / ratio)


def separation(signal, comparator, errors, free_offset):
    differences = [x - y for x, y in zip(signal, comparator, strict=True)]
    weights = [1 / s**2 for s in errors]
    shift = sum(w*d for w, d in zip(weights, differences)) / sum(weights) if free_offset else 0
    return sqrt(sum(w * (d - shift)**2 for w, d in zip(weights, differences))), shift


def witness(signal, errors, free_offset):
    """Every evaluated point is admissible. Its score bounds the global minimum above."""
    def evaluate(h, matter):
        other = [flat_drift(h, matter, z) for z in REDSHIFTS]
        distance, shift = separation(signal, other, errors, free_offset)
        return distance, h, matter, shift

    best = min(evaluate(0.50 + i / 100, 0.15 + j / 100)
               for i in range(41) for j in range(36))
    step = 0.01
    for _ in range(14):
        _, h, matter, _ = best
        step /= 2
        best = min(evaluate(max(H_RANGE[0], min(H_RANGE[1], h + i*step)),
                            max(MATTER_RANGE[0], min(MATTER_RANGE[1], matter + j*step)))
                   for i in range(-2, 3) for j in range(-2, 3))
    return best


def certify_absolute(signal, errors, target=1.40):
    """Cover the whole parameter rectangle using monotone drift bounds in each bin."""
    boxes = [(*H_RANGE, *MATTER_RANGE)]
    leaves = 0
    # Pad bin endpoints and input shifts well beyond double precision in cm/s.
    pad = 1e-10
    while boxes:
        h0, h1, m0, m1 = boxes.pop()
        lower_square = 0.
        for z, predicted, error in zip(REDSHIFTS, signal, errors):
            lo = flat_drift(h0, m1, z) - pad
            hi = flat_drift(h1, m0, z) + pad
            gap = max(0., lo - predicted - pad, predicted - pad - hi)
            lower_square += (gap / (error + pad))**2
        if lower_square > target**2 + pad:
            leaves += 1
            continue
        if max(h1-h0, m1-m0) < 1e-8:
            raise ArithmeticError("The requested lower bound was not certified.")
        hmid, mmid = (h0+h1)/2, (m0+m1)/2
        for left, right in ((h0, hmid), (hmid, h1)):
            for bottom, top in ((m0, mmid), (mmid, m1)):
                boxes.append((left, right, bottom, top))
    return leaves


def main():
    models = json.loads(FITS.read_text())["sets"]["refined"]["models"]
    vacuum, induced = (models[name]["params"] for name in ("vacuum", "induced"))
    errors = [0.02*i * flat_drift(0.7, 0.3, z, radiation=0)
              for i, z in enumerate(REDSHIFTS, start=1)]
    signal = [velocity(induced, induced[6], z)/40 for z in REDSHIFTS]
    reference = [velocity(vacuum, 1, z)/40 for z in REDSHIFTS]
    matter = (vacuum[1] + vacuum[2] + OMEGA_NU) / vacuum[0]**2
    assert max(abs(flat_drift(vacuum[0], matter, z) - v)
               for z, v in zip(REDSHIFTS, reference)) < 1e-13
    print("z, trained vacuum, trained induced, difference, error (cm/s)")
    for z, base, value, error in zip(REDSHIFTS, reference, signal, errors):
        print(f"{z:.1f} {base:.9f} {value:.9f} {value-base:.9f} {error:.9f}")
    print("Absolute distance exceeds 1.40 on terminal boxes:", certify_absolute(signal, errors))
    near_training = [flat_drift(vacuum[0], 0.3305, z) for z in REDSHIFTS]
    print("Trained h, matter 0.3305, free offset:", separation(signal, near_training, errors, True))
    for free_offset in (False, True):
        fixed = separation(signal, reference, errors, free_offset)
        best = witness(signal, errors, free_offset)
        print(f"Free offset {free_offset}, fixed (distance, offset) {fixed}")
        print(f"Witness (distance, h, total matter fraction, offset) {best}")


if __name__ == "__main__":
    main()
