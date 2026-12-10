"""Bound the full analytic mass integral at the registered native lens geometries."""
import argparse
from dataclasses import dataclass
import heapq
import math
from pathlib import Path

from flint import arb, ctx

from .cluster_native_mass_tables import HOLDOUTS, native_output
from .cluster_reference_likelihood import release_reader, trained_background


def native_values(lines, tag, count):
    name, *fields = next(lines).split()
    if name != tag or len(fields) != count:
        raise ValueError(f"Malformed native {tag} row")
    # Seventeen-digit exports round-trip to the exact native binary64 inputs.
    numbers = [float(field) for field in fields]
    if not all(map(math.isfinite, numbers)):
        raise ArithmeticError(f"Nonfinite native {tag} value")
    return list(map(arb, numbers))


def projections(x):
    t = (x-1)*(x+1)
    if t.abs_upper() < arb("1/1024"):
        # D = sum (-t)^k/(2k+3). Its omitted terms have a geometric majorant.
        term = arb(1)
        local = arb(0)
        for k in range(12):
            local += term/(2*k+3)
            term *= -t
        local += arb(0, (abs(term)/(27*(1-abs(t)))).upper())
        h = 1-t*local
    else:
        root = abs(t).sqrt()
        h = (root.atan() if t > 0 else root.atanh())/root
        local = (1-h)/t
    return local, 4*((x/2).log()+h)/x**2-2*local


def gaussian_tail(z, sqrt_two, far_tail):
    # Store the complementary tail on the nearer side. Even a tail too small
    # to affect the gate contributes a positive upper bound to its mass bin.
    negative = z.mid() < 0
    distance = -z if negative else z
    if distance > 14:
        tail = far_tail
    else:
        tail = (distance/sqrt_two).erfc()/2
    return negative, tail


def gaussian_bin(left, right):
    neg_l, tail_l = left
    neg_r, tail_r = right
    if neg_l == neg_r:
        delta = tail_r-tail_l if neg_l else tail_l-tail_r
    else:
        # Integrate separately from each endpoint to the mean.
        delta = (arb(1)/2-tail_l) + (arb(1)/2-tail_r)
    return delta.nonnegative_part()


@dataclass
class Edge:
    ratio: arb
    jacobian: arb
    lensing: list
    tails: list


def shear_bounds(left, right, observations, beta, moment_ratio):
    min_chi = arb(0)
    max_chi = arb(0)
    has_pole = False
    for (k0, g0), (k1, g1), (_, obs, variance) in zip(
            left.lensing, right.lensing, observations, strict=True):
        # Both positive projected profiles increase with scale radius. Preserve
        # both signs of the reduced-shear denominator wherever it excludes zero.
        denominator = 1-moment_ratio*k0.union(k1)
        if denominator.contains(0):
            has_pole = True
            continue
        residual = obs-beta*g0.union(g1)/denominator
        min_chi += residual.abs_lower()**2/variance
        max_chi += residual.abs_upper()**2/variance
    return (arb(0) if has_pole else (-max_chi/2).exp(), (-min_chi/2).exp())


def draw_bounds(fields, observations, cal, moments, constants, *, refinement=None,
                splits=12, stop_width=None):
    critical, c200, c500, aperture, xray, check_t, check_chi = fields
    beta, moment_ratio, sigma_crit = moments
    native_pi, exponent, sqrt_two, normalizer, far_tail = constants
    if not all(v > 0 for v in fields[:5]):
        raise ValueError("Unphysical native draw")
    density = critical*(arb(200)/3)*c200**3/(c200.log1p()-c200/(1+c200))
    radius_factor = (3/(4*native_pi*500*critical))**exponent/c500
    if refinement is not None:
        refinement.prepare(density, radius_factor, exponent, aperture, xray, native_pi,
                           observations, moments, normalizer, cal)
    cache = {}

    def edge(y):
        if y in cache:
            return cache[y]
        scale = radius_factor*(exponent*y).exp()
        x = aperture/scale
        mass_fn = x.log1p()-x/(1+x)
        ratio = (4*native_pi*density*scale**3*mass_fn/xray).log()
        jac = exponent*(3-(x/(1+x))**2/mass_fn)
        if not jac > 0:
            raise ArithmeticError("Unresolved monotone aperture derivative")
        weight = scale*density/sigma_crit
        lensing = []
        for r, _, _ in observations:
            local, shear = projections(r/scale)
            lensing.append((2*weight*local, weight*shear))
        tails = [gaussian_tail((ratio-mean)/scatter, sqrt_two, far_tail)
                 for mean, scatter in cal]
        cache[y] = Edge(ratio, jac, lensing, tails)
        return cache[y]

    test = edge(34.5)
    chi = sum((obs-beta*g/(1-moment_ratio*k))**2/var
              for (_, obs, var), (k, g) in zip(observations, test.lensing, strict=True))
    errors = (abs(test.ratio-check_t).upper(), abs(chi-check_chi).upper())
    if not all(error < arb("1e-6") for error in errors):
        raise ArithmeticError(f"Native center failed {errors}")

    def bin_bounds(a, b):
        left, right = edge(a), edge(b)
        if not left.ratio < right.ratio:
            raise ArithmeticError("Unresolved or reversed aperture endpoints")
        s_low, s_high = shear_bounds(left, right, observations, beta, moment_ratio)
        low_factor = normalizer*s_low/left.jacobian
        high_factor = normalizer*s_high/right.jacobian
        bounds = []
        for t0, t1 in zip(left.tails, right.tails, strict=True):
            p = gaussian_bin(t0, t1)
            bounds.append(((p*low_factor).lower().max(0), (p*high_factor).upper()))
        if refinement is not None:
            bounds = refinement.tighten(a, b, left, right, bounds)
        # Binary64 affects only the choice of the next bisection.
        priority = max(float(hi-lo) for lo, hi in bounds)
        return -priority, a, b, bounds

    bins = [bin_bounds(30+9*i/8, 30+9*(i+1)/8) for i in range(8)]
    heapq.heapify(bins)
    def totals():
        return [(sum(b[3][i][0] for b in bins), sum(b[3][i][1] for b in bins))
                for i in range(len(cal))]

    for iteration in range(1, splits+1):
        _, a, b, _ = heapq.heappop(bins)
        mid = (a+b)/2
        for lo, hi in ((a, mid), (mid, b)):
            heapq.heappush(bins, bin_bounds(lo, hi))
        if stop_width is not None and iteration % 8 == 0:
            bounds = totals()
            if all(lo > 0 and (hi/lo).log() < stop_width for lo, hi in bounds):
                return bounds, errors
    return totals(), errors


def native_lenses(release, binary, endpoint, *, rows=None):
    if rows is None:
        rows = native_output(binary, release, trained_background(endpoint), "--lens-geometry", [])
    lines = iter(rows)
    names = next(lines).split()
    if len(set(names)) != 12 or len(names) != 12:
        raise ValueError("Expected twelve catalog lenses")
    for index, name in enumerate(names):
        tag, number, count, radii, *rest = next(lines).split()
        count, radii = int(count), int(radii)
        if tag != "lens" or int(number) != index or min(count, radii) <= 0:
            raise ValueError("Invalid lens header")
        beta, beta2, critical, center = map(float, rest)
        if not all(math.isfinite(x) and x > 0 for x in (beta, beta2, critical)):
            raise ValueError("Invalid source moments")
        moments = (arb(beta), arb(beta2)/arb(beta), arb(critical))
        cal = [(arb(center+offset), arb(scatter)) for offset, scatter in HOLDOUTS]
        observations = [native_values(lines, "radius", 3) for _ in range(radii)]
        if not all(r > 0 and variance > 0 for r, _, variance in observations):
            raise ValueError("Invalid shear radius or variance")
        yield name, observations, moments, cal, [native_values(lines, "draw", 7) for _ in range(count)]
    if next(lines, None) is not None:
        raise ValueError("Unexpected remaining native data")


def verified_constants(release):
    manifest, read = release_reader(release)
    for path in manifest:
        read(path)
    # Distinguish binary64 constants in the native mass map from the exact pi
    # in the integral of the unnormalized Gaussian calibration density.
    normalizer = (2*arb.pi()).sqrt()/9
    mills = arb(-98).exp()/(14*(2*arb.pi()).sqrt())
    return (arb(math.pi), arb(.33333), arb(2).sqrt(), normalizer, arb(0).union(mills))


def run(release, binary):
    ctx.prec = 112
    constants = verified_constants(release)
    passed = True
    for endpoint in ("vacuum", "induced"):
        totals = [[arb(0), arb(0)] for _ in HOLDOUTS]
        worst = [0., 0.]
        for name, observations, moments, cal, draws in native_lenses(release, binary, endpoint):
            count = len(draws)
            sums = [[arb(0), arb(0)] for _ in HOLDOUTS]
            for fields in draws:
                bounds, errors = draw_bounds(fields, observations,
                                             cal, moments, constants)
                worst = [max(v, float(e)) for v, e in zip(worst, errors, strict=True)]
                for acc, (lo, hi) in zip(sums, bounds, strict=True):
                    acc[0] += lo
                    acc[1] += hi
            for acc, (lo, hi) in zip(totals, sums, strict=True):
                if not lo > 0 or not hi.is_finite():
                    raise ArithmeticError(f"Unbounded lens log at {name}")
                acc[0] += (lo/count).log()
                acc[1] += (hi/count).log()
            print(endpoint, name, count, "draws", flush=True)
        for holdout, (lo, hi) in zip(HOLDOUTS, totals, strict=True):
            width = hi-lo
            # Explicit directed decimal rounding makes the printed intervals
            # reusable without treating a nearest decimal as a bound.
            lower = int((lo.lower()*10**6).floor().unique_fmpz())
            upper = int((hi.upper()*10**6).ceil().unique_fmpz())
            print(endpoint, holdout, "joint log in millionths", lower, upper,
                  "width at most", upper-lower, flush=True)
            passed &= bool(width < arb(".01"))
        print("largest central discrepancies (log ratio, chi2)", worst, flush=True)
    return passed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release", type=Path)
    parser.add_argument("native", type=Path)
    args = parser.parse_args()
    raise SystemExit(0 if run(args.release, args.native) else 1)
