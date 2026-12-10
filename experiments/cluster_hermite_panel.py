"""Certified cubic Hermite mass-integral feasibility on the frozen file-order panel."""
import argparse
from functools import lru_cache
from pathlib import Path

from flint import arb, arb_series, ctx

from .cluster_mass_enclosure import draw_bounds, native_lenses, verified_constants
from .cluster_native_mass_tables import HOLDOUTS


def projection_series(x):
    t = x*x-1
    if t[0].contains(0):
        # D(t) = integral_0^1 v²/(1+t v²) dv. Bound each signed derivative
        # divided by j! on the whole constant-term ball, including t=0.
        denominator = arb(1).union(1+t[0])
        if not denominator > 0:
            raise ArithmeticError("Unresolved profile radius")
        increment = arb_series([0, *(t[j] for j in range(1, t.prec))])
        local = arb_series([0])
        for j in reversed(range(t.prec)):
            coefficient = (-1)**j / ((2*j+3)*denominator**(j+1))
            local = coefficient + increment*local
        h = 1-t*local
    else:
        positive = t[0] > 0
        root = (t if positive else -t).sqrt()
        if positive:
            h = root.atan()/root
        else:
            if not root[0] < 1:
                raise ArithmeticError("Sub-unit profile interval reaches the logarithmic endpoint")
            h = ((1+root).log()-(1-root).log())/(2*root)
        local = (1-h)/t
    return local, 4*((x/2).log()+h)/(x*x)-2*local


def gaussian_moments(left, right, center, scatter, order):
    """Truncated normal integrals of u^j, u=(t-left)/(right-left)."""
    width = right-left
    z0, z1 = (left-center)/scatter, (right-center)/scatter
    root2 = arb(2).sqrt()
    if z0 > 0:
        prob = ((z0/root2).erfc()-(z1/root2).erfc())/2
    else:
        prob = ((-z1/root2).erfc()-(-z0/root2).erfc())/2
    moments = [prob.nonnegative_part()]
    unit_mean, unit_sigma = (center-left)/width, scatter/width
    norm = (2*arb.pi()).sqrt()
    p0, p1 = (-z0*z0/2).exp()/norm, (-z1*z1/2).exp()/norm
    for j in range(1, order+1):
        value = unit_mean*moments[-1]-unit_sigma*p1
        if j == 1:
            value += unit_sigma*p0
        else:
            value += (j-1)*unit_sigma**2*moments[-2]
        moments.append(value.intersection(arb(0).union(moments[0])))
    return moments


def hermite_integral(left, right, f0, df0, f1, df1, fourth, center, scatter):
    width = right-left
    m0, m1, m2, m3 = gaussian_moments(left, right, center, scatter, 3)
    value = (f0*(m0-3*m2+2*m3) + f1*(3*m2-2*m3)
             + width*(df0*(m1-2*m2+m3)+df1*(-m2+m3)))
    # The pointwise remainder is f''''(xi) (t-l)^2(t-r)^2 / 24.
    return value + arb(0, (fourth.abs_upper()*width**4*m0/384).upper())


def pole_possible(left, right, moment_ratio):
    return any((1-moment_ratio*k0.union(k1)).contains(0)
               for (k0, _), (k1, _) in zip(left.lensing, right.lensing, strict=True))


def aperture_derivatives(response, jacobian, order):
    values = [response[0]]
    for _ in range(order):
        response = response.derivative()/jacobian
        values.append(response[0])
    if not all(v.is_finite() for v in values):
        raise ArithmeticError("Unbounded response derivative")
    return values


class HermiteBins:
    def prepare(self, density, radius_factor, exponent, aperture, xray, native_pi,
                observations, moments, normalizer, calibrations):
        beta, moment_ratio, sigma_crit = moments
        self.normalizer = normalizer
        self.moment_ratio = moment_ratio
        self.calibrations = calibrations
        self.evaluated = self.range_only = self.pole_candidates = 0
        self.crossing_radii = set()

        def derivatives(y, order):
            # Taylor series in log mass about every point in the input ball.
            # Repeated (1/J)d/dy gives derivatives in log aperture ratio.
            scale = radius_factor*(arb_series([y, 1], prec=order+1)*exponent).exp()
            x = aperture/scale
            mass_fn = (1+x).log()-x/(1+x)
            jac = exponent*(3-(x/(1+x))**2/mass_fn)
            if not jac[0] > 0:
                raise ArithmeticError("Unresolved inverse aperture derivative")
            chi = arb_series([0], prec=order+1)
            for r, obs, var in observations:
                local, shear = projection_series(r/scale)
                weight = scale*density/sigma_crit
                denominator = 1-moment_ratio*2*weight*local
                if denominator[0].contains(0):
                    raise ArithmeticError("Unresolved reduced shear")
                residual = obs-beta*weight*shear/denominator
                chi += residual**2/var
            response = (-chi/2).exp()/jac
            return aperture_derivatives(response, jac, order)

        self.derivatives = derivatives
        self.endpoint = lru_cache(maxsize=512)(lambda y: derivatives(arb(y), 1))

    def tighten(self, a, b, left, right, ranges):
        self.evaluated += 1
        if pole_possible(left, right, self.moment_ratio):
            for index, ((k0, _), (k1, _)) in enumerate(zip(left.lensing, right.lensing, strict=True)):
                if (1-self.moment_ratio*k0)*(1-self.moment_ratio*k1) < 0:
                    self.crossing_radii.add(index)
            self.pole_candidates += 1
            self.range_only += 1
            return ranges
        try:
            fourth = self.derivatives(arb(a).union(arb(b)), 4)[4]
            f0, df0 = self.endpoint(a)
            f1, df1 = self.endpoint(b)
        except (ArithmeticError, ValueError):
            self.range_only += 1
            return ranges
        result = []
        for (lo, hi), (mean, scatter) in zip(ranges, self.calibrations, strict=True):
            integral = self.normalizer*hermite_integral(
                left.ratio, right.ratio, f0, df0, f1, df1, fourth, mean, scatter)
            if integral.is_finite():
                lo = lo.max(integral.lower()).lower()
                hi = hi.min(integral.upper()).upper()
                if lo > hi:
                    raise ArithmeticError("Disjoint Hermite and independent range enclosures")
            result.append((lo, hi))
        return result


def controls():
    from .cluster_mass_enclosure import Edge
    left, right = arb(-1), arb(1)
    center, scatter = arb(0), arb(1)
    prob = (1/arb(2).sqrt()).erf()
    for value in (arb(1), arb(7)/5):
        got = hermite_integral(left, right, value, 0, value, 0, arb(0), center, scatter)
        if not got.overlaps(value*prob) or not got.rad() < arb('1e-24'):
            raise ArithmeticError("Constant Gaussian control")
    # On [-1,1] the cubic interpolant of t^4 is 2t²-1. The exact quartic
    # integral follows by two integrations by parts against a standard normal.
    density_at_one = (-arb(1)/2).exp()/(2*arb.pi()).sqrt()
    exact = 3*prob-8*density_at_one
    got = hermite_integral(left, right, 1, -4, 1, 4, arb(24), center, scatter)
    if not got.contains(exact):
        raise ArithmeticError("Quartic Hermite remainder control")
    x = arb_series([arb(1).union(arb('1.0001')), 1], prec=5)
    local, shear = projection_series(x)
    if not (local[0].contains(arb(1)/3) and local[1].contains(-arb(2)/5)
            and shear[0].contains(4*(1-arb(2).log())-arb(2)/3)
            and all(local[i].is_finite() and shear[i].is_finite() for i in range(5))):
        raise ArithmeticError("Unit-radius continuation control")
    # A strictly sub-unit bin exercises the logarithmic branch. Independent
    # scalar values and slopes follow from 2z D_z=1/(1+z)-3D.
    half = arb(1)/2
    subunit = arb_series([half.union(half+arb(1)/1024), 1], prec=5)
    sub_local, sub_shear = projection_series(subunit)
    for point in (half, half+arb(1)/1024):
        z = point**2-1
        root = (-z).sqrt()
        h = root.atanh()/root
        d = (1-h)/z
        slope = point*(1/(1+z)-3*d)/z
        shear = 4*((point/2).log()+h)/point**2-2*d
        if not (sub_local[0].contains(d) and sub_local[1].contains(slope)
                and sub_shear[0].contains(shear)):
            raise ArithmeticError("Strictly sub-unit profile control")
    if not all(sub_local[i].is_finite() and sub_shear[i].is_finite() for i in range(5)):
        raise ArithmeticError("Unbounded sub-unit profile derivatives")
    # Nonlinear coordinate change: t=exp(y) and f(t)=t^4. A point-valued
    # Taylor series exercises the divisions by J at all four derivative orders.
    t = arb_series([arb(0), 1], prec=5).exp()
    jet = aperture_derivatives(t**4, t, 4)
    if any(not got.contains(expected) or not got.rad() < arb('1e-24')
           for got, expected in zip(jet, (1, 4, 12, 24, 24), strict=True)):
        raise ArithmeticError("Inverse aperture derivative control")
    edges = [Edge(arb(0), arb(1), [(k, arb(1))], []) for k in (arb(1)/2, arb(2))]
    if not pole_possible(*edges, arb(1)) or pole_possible(edges[0], edges[0], arb(1)):
        raise ArithmeticError("Denominator-crossing control")
    print("Synthetic constant, quartic, unit-radius and pole controls passed.", flush=True)


def run(release, binary):
    constants = verified_constants(release)
    passed = True
    for endpoint in ("vacuum", "induced"):
        widths = [[] for _ in HOLDOUTS]
        work = [0, 0, 0, 0]
        for name, obs, moments, cal, draws in native_lenses(release, binary, endpoint):
            method = HermiteBins()
            values, _ = draw_bounds(draws[0], obs, cal, moments, constants,
                                    refinement=method, splits=120)
            for records, (lo, hi) in zip(widths, values, strict=True):
                width = (hi/lo).log().upper() if lo > 0 else arb.pos_inf()
                records.append((name, width))
            work = [a+b for a, b in zip(work, (method.evaluated, method.range_only,
                                               method.pole_candidates, len(method.crossing_radii)), strict=True)]
        for holdout, records in zip(HOLDOUTS, widths, strict=True):
            count = sum(bool(width < arb('0.01')/12) for _, width in records)
            name, worst = max(records, key=lambda pair: float(pair[1]))
            print(endpoint, holdout, "passed", count, "/12; worst", name, worst,
                  "bin evaluations, range-only, possible-pole, distinct crossing radii", *work, flush=True)
            passed &= count == len(records)
    return passed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release", type=Path, nargs="?")
    parser.add_argument("native", type=Path, nargs="?")
    args = parser.parse_args()
    if (args.release is None) != (args.native is None):
        parser.error("supply both release and native paths for the panel")
    ctx.prec = 112
    ctx.cap = 6
    controls()
    if args.release is not None:
        raise SystemExit(0 if run(args.release, args.native) else 1)
