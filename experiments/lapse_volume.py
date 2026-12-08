"""Seed calculations for the independent review of 8 December 2026.

Three small checks, all offline and standard-library only.

1. Lapse-volume lemma. Claim A1 says a homogeneous lapse is pure gauge when
   it is varied freely. This replay tests the converse: if the lapse is tied
   to the scale factor, N = a**m, the Hamiltonian constraint is lost and the
   conserved energy re-enters the Friedmann equation as a fluid with
   pressure/density ratio w = m/3. m = -3 is unimodular gravity (a
   cosmological constant), m = 0 is the projectable or mimetic case (dust).

2. Stability band. Barvinsky, Kolganov, Kurov and Nesterov (arXiv:1903.09897,
   Eqs. 2.4 and 6.51) give, for a lapse fixed as a function of the spatial
   volume element, w = 2 dlnN/dln(gamma), Omega = 1 + w + 2 dln(w)/dln(gamma)
   and scalar sound speed c_s^2 = w(1+w)/Omega, with no ghost and no gradient
   instability iff w/Omega > 0 and 1+w > 0. Rewritten with w' = dw/dln(a)
   and gamma = a**6 these become the bounds evaluated below. The independent
   derivation and the positive-density domain are recorded in note 101.

3. Expansion history of the scalar-only constant-disformal branch (claim D6).
   The same formulas that give material acceleration today bound the material
   Hubble rate at every earlier redshift.

Run with `python3 -m experiments.lapse_volume`.
"""
from math import log, sqrt


# ---------------------------------------------------------------------------
# 1. Fixed lapse in the minisuperspace Einstein action
# ---------------------------------------------------------------------------

def fixed_lapse_fluid(m, excess=0.7, a_end=6.0, step=1e-4):
    """Integrate a(t) for the lapse law N = a**m and measure the extra fluid.

    Units 8*pi*G/3 = 1 and dust density rho = a**-3. The Lagrangian per unit
    coordinate volume is L = -a*adot**2/N - N*a**3*rho. With N varied freely
    its equation is the Friedmann constraint H**2 = rho. With N = a**m imposed
    before variation only the a-equation survives; it is integrated here from
    initial data that deliberately violate the constraint by `excess`.

    Returns (fitted w of the extra density, largest relative drift of the
    conserved energy E = N*a**3*(rho - H**2)).
    """
    lapse = lambda a: a**m
    dlapse = lambda a: m*a**(m-1)
    rho = lambda a: a**-3
    dpotential = lambda a: m*a**(m-1)      # d/da of N*a**3*rho = a**m

    def acceleration(a, v):
        # Euler-Lagrange equation d/dt(-2 a v/N) = dL/da solved for dv/dt.
        n, dn = lapse(a), dlapse(a)
        return (-(v*v)/n + a*v*v*dn/n**2 + dpotential(a))*n/(2*a)

    def energy(a, v):
        hubble = v/(lapse(a)*a)             # rate in proper time N dt
        return lapse(a)*a**3*(rho(a) - hubble**2)

    a = 1.0
    v = sqrt(rho(a) + excess)*lapse(a)*a
    e0, drift, track = energy(a, v), 0.0, []
    while a < a_end:
        # Classical fourth-order Runge-Kutta step in coordinate time.
        k1a, k1v = v, acceleration(a, v)
        k2a, k2v = v+step*k1v/2, acceleration(a+step*k1a/2, v+step*k1v/2)
        k3a, k3v = v+step*k2v/2, acceleration(a+step*k2a/2, v+step*k2v/2)
        k4a, k4v = v+step*k3v, acceleration(a+step*k3a, v+step*k3v)
        a += step*(k1a+2*k2a+2*k3a+k4a)/6
        v += step*(k1v+2*k2v+2*k3v+k4v)/6
        hubble = v/(lapse(a)*a)
        track.append((a, hubble**2 - rho(a)))
        drift = max(drift, abs(energy(a, v)/e0 - 1))
    (a1, d1), (a2, d2) = track[len(track)//4], track[-1]
    slope = log(d2/d1)/log(a2/a1)           # extra density scales as a**slope
    return -1 - slope/3, drift


# ---------------------------------------------------------------------------
# 2. Admissible equation-of-state histories for a lapse-volume law
# ---------------------------------------------------------------------------

def omega(w, w_prime):
    """Omega = 1 + w + 2 dln(w)/dln(gamma), using gamma = a**6."""
    return 1 + w + w_prime/(3*w)


def sound_speed_squared(w, w_prime):
    return w*(1+w)/omega(w, w_prime)


def is_stable(w, w_prime):
    """Published no-ghost and no-gradient-instability conditions."""
    return w/omega(w, w_prime) > 0 and 1+w > 0


def minimum_slope(w):
    """Lower bounds on w' = dw/dln(a) for a dark-energy-like state -1 < w < 0.

    First value: stability needs Omega < 0, hence w' > 3|w|(1+w).
    Second value: sound no faster than light needs w' >= 3|w|(1+w)(1+|w|).
    Canonical thawing quintessence instead has w' < 3(1+w), so for w near -1
    the subluminal band lies entirely above the quintessence band.
    """
    assert -1 < w < 0
    return -3*w*(1+w), -3*w*(1+w)*(1-w)


def logistic_family(a, a_t, kappa):
    """Closed family w = -1/(1+(a/a_t)**(3 kappa)).

    It solves w' = -3 kappa w (1+w), so Omega = (1+w)(1-kappa) and
    c_s^2 = |w|/(kappa-1): stable iff kappa > 1, subluminal at all epochs iff
    kappa >= 2. Its density is proportional to (1+(a/a_t)**(3 kappa))**(-1/kappa):
    a cosmological constant early and pressureless matter late. Acceleration
    in this family is therefore transient.
    """
    x = (a/a_t)**(3*kappa)
    w = -1/(1+x)
    return w, -3*kappa*w*(1+w), (1+x)**(-1/kappa)


# ---------------------------------------------------------------------------
# 3. Expansion history implied by claim D6's accelerating branch
# ---------------------------------------------------------------------------

def disformal_hubble_ratio(z, s_now):
    """H_material(z)/H_material(0) on the flat scalar-only branch of note 11.

    There H_E scales as (1+z)**3 and the clock factor is b = sqrt(1-s) with
    s = s_now*(1+z)**6, so H_material = H_E/b. Material acceleration today
    needs s_now < -2.
    """
    assert s_now < -2
    return (1+z)**3*sqrt(1-s_now)/sqrt(1-s_now*(1+z)**6)


if __name__ == "__main__":
    print("lapse law N = a^m: fitted w of the extra fluid, w = m/3, energy drift")
    for m in (-3.0, -2.0, -1.0, 0.0, 0.5, 1.0):
        w, drift = fixed_lapse_fluid(m)
        assert abs(w - m/3) < 1e-5 and drift < 1e-9
        print(f"  m={m:+.1f}  w={w:+.6f}  m/3={m/3:+.6f}  drift={drift:.1e}")

    print("stability band for a lapse-volume law, as bounds on w' = dw/dln a")
    for w in (-0.95, -0.9, -0.803, -0.7):
        stable, subluminal = minimum_slope(w)
        assert not is_stable(w, 0.99*stable) and is_stable(w, 1.01*stable)
        assert sound_speed_squared(w, 1.01*subluminal) < 1 < sound_speed_squared(w, 0.99*subluminal)
        print(f"  w={w:+.3f}  stable if w'>{stable:.4f}  subluminal if w'>={subluminal:.4f}"
              f"  canonical thawing has w'<{3*(1+w):.4f}")

    # A constant w between -1 and 0 has w' = 0 and is never stable.
    assert not any(is_stable(w, 0.0) for w in (-0.9, -0.5, -0.1))

    print("logistic family at w = -0.803 today: kappa, w', c_s^2")
    for kappa in (1.2, 1.52, 1.803, 2.0, 3.0):
        a_t = (0.803/0.197)**(1/(3*kappa))  # places w(a=1) at -0.803
        w, w_prime, _ = logistic_family(1.0, a_t, kappa)
        cs2 = sound_speed_squared(w, w_prime)
        assert abs(w + 0.803) < 1e-12 and abs(cs2 - 0.803/(kappa-1)) < 1e-9
        print(f"  kappa={kappa:.3f}  w'={w_prime:.4f}  c_s^2={cs2:.4f}")

    print("scalar-only disformal branch: H_material(z)/H_0 at the weakest allowed split")
    ceiling = sqrt(1.5)
    for z in (0.51, 1.0, 2.33, 1100.0):
        ratio = disformal_hubble_ratio(z, -2.000001)
        assert 1 < ratio < ceiling
        print(f"  z={z:<7}  H/H_0={ratio:.5f}  (ceiling {ceiling:.5f})")
    spread = disformal_hubble_ratio(2.33, -2.000001)/disformal_hubble_ratio(0.51, -2.000001)
    print(f"  largest H(2.33)/H(0.51) on the branch: {spread:.5f}")
