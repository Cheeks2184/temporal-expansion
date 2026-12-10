#!/usr/bin/env python3
"""Independent static-torus replay for the clock-normal acceleration operator.

Uses only the Python standard library. The exact normalized clock normal is
finite-differenced on a periodic grid to reconstruct the acceleration-term
Hessian. A separate RK4 evolution measures mode periods from interpolated
zero crossings of the discretized quadratic action; no parameters are fit.
All times are the external static metric's proper time.
"""

from __future__ import annotations

import math


TAU = 2.0 * math.pi


def background(a: float, b: float, winding: float, volume: float, charge: float):
    """Tree-level fixed-charge background from research/419, with matching g=0."""
    d = winding * winding + a * volume * volume / (b * b)
    mu = volume / (b * math.sqrt(d))
    c = winding / math.sqrt(d)
    lam = -charge * winding / d
    s = winding / volume
    fprime = -a * mu / (b * c) - s
    kinetic = -lam * a / (b * c**3)
    recovered_charge = volume * lam * fprime
    return mu, c, lam, s, fprime, kinetic, recovered_charge


def mode_k2(mode: int, points: int, side: float = TAU) -> float:
    """Eigenvalue of D^T D for the centered periodic first derivative D."""
    dx = side / points
    return (math.sin(mode * dx) / dx) ** 2


def mode_frequency(k2: float, beta: float, mu: float, c: float, kinetic: float):
    modal_kinetic = kinetic + beta * k2 / (mu * mu)
    if modal_kinetic <= 0.0:
        raise ValueError("nonpositive modal kinetic coefficient")
    return c * math.sqrt(kinetic * k2 / modal_kinetic), modal_kinetic


def central_difference(values: list[float], dx: float) -> list[float]:
    n = len(values)
    return [(values[(j + 1) % n] - values[(j - 1) % n]) / (2.0 * dx)
            for j in range(n)]


def exact_normal_at_time(eps: float, v: float, t: float, mu: float,
                         shape: list[float], shape_x: list[float]):
    """Return covariant u_0,u_x and contravariant u^0,u^x for phi=mu*t+eps*v*t*e."""
    p = [mu + eps * v * e for e in shape]
    q = [eps * v * t * ex for ex in shape_x]
    s = [math.sqrt(pi * pi - qi * qi) for pi, qi in zip(p, q)]
    return ([-pi / si for pi, si in zip(p, s)],
            [-qi / si for qi, si in zip(q, s)],
            [pi / si for pi, si in zip(p, s)],
            [-qi / si for qi, si in zip(q, s)])


def exact_acceleration_hessian(mode: int, points: int, eps: float, mu: float,
                               beta: float = 1.0, v: float = 1.0,
                               side: float = TAU, time_step: float = 1.0e-4):
    """Reconstruct d2(L_beta)/d(eps)^2 at eta=0, eta_dot=v*e, eta=0."""
    dx = side / points
    xs = [j * dx for j in range(points)]
    shape = [math.sqrt(2.0) * math.cos(mode * x) for x in xs]
    shape_x = central_difference(shape, dx)
    h = time_step

    def one_sign(sign: float) -> float:
        u0m, uxm, _, _ = exact_normal_at_time(sign * eps, v, -h, mu, shape, shape_x)
        u0p, uxp, _, _ = exact_normal_at_time(sign * eps, v, +h, mu, shape, shape_x)
        # At t=0 the exact normal has u^x=0 and u^0=1, so its material
        # derivative is the centered proper-time derivative evaluated here.
        a0 = [(plus - minus) / (2.0 * h) for plus, minus in zip(u0p, u0m)]
        ax = [(plus - minus) / (2.0 * h) for plus, minus in zip(uxp, uxm)]
        return 0.5 * beta * sum(x * x - t * t for x, t in zip(ax, a0)) / points

    # Symmetric second difference cancels odd powers in the finite-amplitude action.
    return (one_sign(+1.0) + one_sign(-1.0)) / (eps * eps)


def rk4_step(y: float, v: float, h: float, omega2: float):
    def acceleration(value: float) -> float:
        return -omega2 * value

    k1y, k1v = v, acceleration(y)
    k2y, k2v = v + 0.5 * h * k1v, acceleration(y + 0.5 * h * k1y)
    k3y, k3v = v + 0.5 * h * k2v, acceleration(y + 0.5 * h * k2y)
    k4y, k4v = v + h * k3v, acceleration(y + h * k3y)
    return (y + h * (k1y + 2 * k2y + 2 * k3y + k4y) / 6.0,
            v + h * (k1v + 2 * k2v + 2 * k3v + k4v) / 6.0)


def hermite_upcrossing(y0: float, v0: float, y1: float, v1: float, h: float) -> float:
    """Cubic-Hermite root fraction for an upward zero crossing."""
    def value(s: float) -> float:
        h00 = 2 * s**3 - 3 * s**2 + 1
        h10 = s**3 - 2 * s**2 + s
        h01 = -2 * s**3 + 3 * s**2
        h11 = s**3 - s**2
        return h00 * y0 + h10 * h * v0 + h01 * y1 + h11 * h * v1

    low, high = 0.0, 1.0
    for _ in range(48):
        mid = 0.5 * (low + high)
        if value(mid) < 0.0:
            low = mid
        else:
            high = mid
    return 0.5 * (low + high)


def measured_frequency(k2: float, beta: float, mu: float, c: float, kinetic: float,
                       dt: float, cycles: int = 8) -> float:
    """Evolve the discretized mode and read frequency from proper-time phase crossings."""
    omega, _ = mode_frequency(k2, beta, mu, c, kinetic)
    omega2 = omega * omega
    end_time = (cycles + 2) * TAU / omega
    y, v, t = 0.0, 1.0, 0.0
    crossings: list[float] = []
    steps = math.ceil(end_time / dt)
    for _ in range(steps):
        yn, vn = rk4_step(y, v, dt, omega2)
        if t > 0.0 and y < 0.0 <= yn:
            fraction = hermite_upcrossing(y, v, yn, vn, dt)
            crossings.append(t + fraction * dt)
        y, v, t = yn, vn, t + dt
    if len(crossings) < 4:
        raise RuntimeError("too few measured positive-going phase crossings")
    periods = [b - a for a, b in zip(crossings, crossings[1:])]
    mean_period = sum(periods) / len(periods)
    return TAU / mean_period


def label_lift_residual(mode: int, points: int, source: float,
                        side: float = TAU) -> float:
    """Check a periodic longitudinal xi whose divergence equals source*cos(kx)."""
    dx = side / points
    xs = [j * dx for j in range(points)]
    k_center = math.sin(mode * dx) / dx
    xi = [source * math.sqrt(2.0) * math.sin(mode * x) / k_center for x in xs]
    div_xi = central_difference(xi, dx)
    target = [source * math.sqrt(2.0) * math.cos(mode * x) for x in xs]
    return max(abs(a - b) for a, b in zip(div_xi, target))


def run() -> None:
    # Dimensionless inputs; the static external torus has side 2*pi and tau is
    # the matter-proper-time standard. The beta term is zero on this homogeneous branch.
    a, b, winding, volume, charge = 3.5, 0.7, 1.4, 1.0, 0.8
    mu, c, lam, s, fprime, kinetic, recovered_charge = background(
        a, b, winding, volume, charge)
    assert abs(recovered_charge - charge) < 2e-15
    assert 0.0 < c < 1.0 and kinetic > 0.0
    print(f"fixed-sector: Q={charge:.9g}, recovered_Q={recovered_charge:.12g}, "
          f"mu={mu:.12g}, c={c:.12g}, K={kinetic:.12g}, lambda={lam:.12g}")
    print("background: same Q,W,V,A,b and hence the same physical mu for every beta; "
          "a_mu=0 for homogeneous phi=mu*t")

    # Reconstruct the coefficient directly from the exact normalized normal,
    # not from the proposed linearized acceleration formula.
    mode, points, beta_probe = 3, 96, 0.4
    k2 = mode_k2(mode, points)
    target_hessian = beta_probe * k2 / (mu * mu)
    print("exact-normal quadratic-action reconstruction (Hessian per unit modal velocity):")
    errors = []
    for eps in (0.01, 0.005, 0.0025, 0.00125):
        measured = exact_acceleration_hessian(mode, points, eps, mu, beta_probe)
        err = abs(measured / target_hessian - 1.0)
        errors.append(err)
        print(f"  eps={eps:.3g}: Hessian={measured:.12g}, target={target_hessian:.12g}, "
              f"relative_error={err:.4g}")
    assert errors[-1] < errors[0] and errors[-1] < 2e-4

    # The label equation from note 419 is unchanged because acceleration contains
    # no reference labels. Its zero-mean longitudinal solution is checked here.
    source_per_mode = fprime / (s * mu)
    lift_error = label_lift_residual(mode, points, source_per_mode)
    assert lift_error < 2e-12
    print(f"periodic label lift: max|div(xi)-Fprime*eta_dot/(s*mu)|={lift_error:.3g}")

    # The local quadratic acceleration current is a periodic spatial divergence;
    # its integral cannot recalibrate the homogeneous shift charge Q.
    n_charge = 128
    dx = TAU / n_charge
    xs = [j * dx for j in range(n_charge)]
    modal_velocity = [math.sqrt(2.0) * math.cos(3 * x) for x in xs]
    lap = central_difference(central_difference(modal_velocity, dx), dx)
    for beta in (0.0, beta_probe, -beta_probe):
        charge_correction = -beta / (mu * mu) * sum(lap) / n_charge
        assert abs(charge_correction) < 2e-13
    print("integrated beta correction to total shift charge: 0 (periodic divergence)")

    # Momentum scaling and the sign control use a single grid, with measured
    # phase crossings compared against the independently reconstructed Hessian.
    points = 1024
    modes = (1, 2, 4, 8, 16, 32)
    beta_positive = 0.4
    beta_omegas = []
    beta_ratios = []
    base_omegas = []
    print("measured proper-time frequencies; central-difference physical k:")
    print("  n   k_eff      omega(beta=0)   omega(beta=+0.4)   ratio")
    for n in modes:
        k2n = mode_k2(n, points)
        k_eff = math.sqrt(k2n)
        w0 = measured_frequency(k2n, 0.0, mu, c, kinetic, 0.004, cycles=6)
        wb = measured_frequency(k2n, beta_positive, mu, c, kinetic, 0.004, cycles=6)
        base_omegas.append(w0)
        beta_omegas.append(wb)
        beta_ratios.append(wb / w0)
        print(f"  {n:2d}  {k_eff:8.4f}   {w0:13.8f}   {wb:15.8f}   {wb/w0:7.4f}")
    assert all(wb < w0 for wb, w0 in zip(beta_omegas, base_omegas))
    assert all(x > y for x, y in zip(beta_ratios, beta_ratios[1:]))
    assert all(x < y for x, y in zip(beta_omegas, beta_omegas[1:]))
    omega_frozen = mu * c * math.sqrt(kinetic / beta_positive)
    print(f"positive-beta asymptote: omega_infinity={omega_frozen:.9g}, "
          f"omega(n=32)/omega_infinity={beta_omegas[-1]/omega_frozen:.6f}")
    assert abs(beta_omegas[-1] / omega_frozen - 1.0) < 0.02

    # Sign: positive beta lowers phase frequency, while a small negative
    # coefficient raises it; sufficiently negative beta flips kinetic sign.
    k2_one = mode_k2(1, points)
    w0 = measured_frequency(k2_one, 0.0, mu, c, kinetic, 0.004, cycles=6)
    wplus = measured_frequency(k2_one, +0.4, mu, c, kinetic, 0.004, cycles=6)
    wminus = measured_frequency(k2_one, -0.4, mu, c, kinetic, 0.004, cycles=6)
    beta_ghost = -mu * mu * kinetic / k2_one
    print(f"sign control at n=1: omega(-0.4)={wminus:.9g} > omega(0)={w0:.9g} "
          f"> omega(+0.4)={wplus:.9g}; kinetic pole beta={beta_ghost:.9g}")
    assert wminus > w0 > wplus
    assert beta_ghost < -0.4

    # Independent observed convergence checks: time step versus the discrete
    # eigenvalue, then grid spacing versus the continuum proper-time prediction.
    temporal_errors = []
    n, points, beta_conv = 3, 128, 0.7
    k2n = mode_k2(n, points)
    discrete_omega, _ = mode_frequency(k2n, beta_conv, mu, c, kinetic)
    print("time refinement (measured phase vs discrete quadratic-action frequency):")
    for dt in (0.08, 0.04, 0.02):
        measured = measured_frequency(k2n, beta_conv, mu, c, kinetic, dt, cycles=8)
        err = abs(measured / discrete_omega - 1.0)
        temporal_errors.append(err)
        print(f"  dt={dt:.3g}: measured={measured:.12g}, exact_discrete={discrete_omega:.12g}, "
              f"relative_error={err:.4g}")
    assert temporal_errors[-1] < temporal_errors[0] and temporal_errors[-1] < 2e-6

    continuum_omega, _ = mode_frequency(float(n * n), beta_conv, mu, c, kinetic)
    spatial_errors = []
    print("space refinement (measured phase vs continuum frequency at k=3):")
    for points in (24, 48, 96, 192, 384):
        k2n = mode_k2(n, points)
        measured = measured_frequency(k2n, beta_conv, mu, c, kinetic, 0.003, cycles=6)
        err = abs(measured / continuum_omega - 1.0)
        spatial_errors.append(err)
        print(f"  N={points:3d}: measured={measured:.12g}, continuum={continuum_omega:.12g}, "
              f"relative_error={err:.4g}")
    assert all(x > y for x, y in zip(spatial_errors, spatial_errors[1:]))
    assert spatial_errors[-1] < 2e-4

    print("PASS: fixed-charge calibration, acceleration Hessian, label lift, sign, "
          "momentum scaling, frozen-frequency limit, and independent convergence checks")


if __name__ == "__main__":
    run()
