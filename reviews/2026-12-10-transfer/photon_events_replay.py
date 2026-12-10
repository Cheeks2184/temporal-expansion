"""Independent event-readout replay with angular ordinates and perfect photons.

This standalone checker integrates the finite-start trajectory in the prediction
file.  Collisionless brightness is evolved at Gauss-Legendre angular nodes;
the comparison uses two identical perfect radiation fluids, which reduce to one
perfect fluid because their launch fractional densities and velocities agree.
Metric, radiation and brightness perturbations are stored divided by alpha0.
"""
from math import cos, exp, log, pi, sqrt


FNU = 0.4
N0 = -log(4.0)
NF = 0.0
DN = NF - N0


def legendre(n, x):
    if n == 0:
        return 1.0, 0.0
    p0, p1 = 1.0, x
    for ell in range(2, n + 1):
        p0, p1 = p1, ((2 * ell - 1) * x * p1 - (ell - 1) * p0) / ell
    dp = n * (x * p1 - p0) / (x * x - 1.0)
    return p1, dp


def gauss_legendre(n):
    nodes, weights = [], []
    for j in range(1, n + 1):
        x = cos(pi * (j - 0.25) / (n + 0.5))
        for _ in range(100):
            p, dp = legendre(n, x)
            dx = p / dp
            x -= dx
            if abs(dx) < 2e-16:
                break
        _, dp = legendre(n, x)
        nodes.append(x)
        weights.append(2.0 / ((1.0 - x * x) * dp * dp))
    pairs = sorted(zip(nodes, weights))
    return [pair[0] for pair in pairs], [pair[1] for pair in pairs]


def bg(N):
    a = exp(N)
    x = 1e-4 * a**6
    R = 1e-4 * a**4
    s = 1.0 / (1.0 + x)
    rad = 1.0 / (1.0 + R * sqrt(s))
    beta = 1.0 - rad
    ratio = rad * s**1.5
    alpha0 = 3.0 * R * x
    alpha = alpha0 * ratio
    e = 2.0 * beta - alpha / 2.0
    kr = 2.0 * a
    h2 = kr * kr * rad
    K = sqrt(h2)
    # H/H_i follows H = H_r/sqrt(rad), H_r proportional to a^-2.
    ai, _, radi = bg_at_start()
    Hrel = (a / ai) ** -2 * sqrt(radi / rad)
    return a, s, rad, ratio, alpha0, alpha, e, kr, h2, K, Hrel


def bg_at_start():
    a = exp(N0)
    x = 1e-4 * a**6
    R = 1e-4 * a**4
    s = 1.0 / (1.0 + x)
    rad = 1.0 / (1.0 + R * sqrt(s))
    return a, s, rad


def moments(A, B, mu, wt):
    f0 = f1 = f2 = f3 = 0.0
    for m, w, av, bv in zip(mu, wt, A, B):
        p2 = (3.0 * m * m - 1.0) / 2.0
        p3 = (5.0 * m * m * m - 3.0 * m) / 2.0
        q = w / 2.0
        f0 += q * av
        f1 -= q * m * bv
        f2 -= q * p2 * av
        f3 += q * p3 * bv
    return f0, f1, f2, f3


def rhs_angle(N, z, mu, wt):
    n = len(mu)
    a, s, rad, ratio, alpha0, alpha, e, kr, h2, K, Hrel = bg(N)
    d, v, pd, pv, phi = z[:5]
    A, B = z[5:5 + n], z[5 + n:5 + 2 * n]
    nu_d, nu_f1, nu_f2, _ = moments(A, B, mu, wt)
    sigma = nu_f2 / 2.0
    nu_v = 3.0 * nu_f1 / (4.0 * K)
    rad_v = (1.0 - FNU) * pv + FNU * nu_v
    shear_weight = 6.0 * FNU / (kr * kr)
    psi = phi - shear_weight * sigma
    # phi_rate is the physical Phi_N divided by alpha0; alpha0_N=10 alpha0.
    phi_rate = -psi + 2.0 * rad * rad_v + ratio * v / 2.0
    dA = [-10.0 * A[i] + K * mu[i] * B[i] + 4.0 * phi_rate for i in range(n)]
    dB = [-10.0 * B[i] - K * mu[i] * A[i] - 4.0 * K * mu[i] * psi for i in range(n)]
    zdot = -10.0 * z[-2] - h2 * pv / 3.0
    qdot = exp(10.0 * (N - N0)) * psi / Hrel
    return [
        -12.0 * s * d - (36.0 * s + h2) * v + 3.0 * alpha0 * phi_rate,
        (-2.0 + e + 3.0 * s) * v + s * d + alpha0 * psi,
        -10.0 * pd - 4.0 * h2 * pv / 3.0 + 4.0 * phi_rate,
        (-11.0 + e) * pv + pd / 4.0 + psi,
        phi_rate - 10.0 * phi,
    ] + dA + dB + [zdot, qdot]


def rhs_ideal(N, z):
    d, v, pd, pv, phi, zcont, q = z
    a, s, rad, ratio, alpha0, alpha, e, kr, h2, K, Hrel = bg(N)
    psi = phi
    phi_rate = -psi + 2.0 * rad * pv + ratio * v / 2.0
    zrate = -10.0 * zcont - h2 * pv / 3.0
    qrate = exp(10.0 * (N - N0)) * psi / Hrel
    return [
        -12.0 * s * d - (36.0 * s + h2) * v + 3.0 * alpha0 * phi_rate,
        (-2.0 + e + 3.0 * s) * v + s * d + alpha0 * psi,
        -10.0 * pd - 4.0 * h2 * pv / 3.0 + 4.0 * phi_rate,
        (-11.0 + e) * pv + pd / 4.0 + psi,
        phi_rate - 10.0 * phi,
        zrate,
        qrate,
    ]


def rhs_hierarchy(N, z, ell_max):
    d, v, pd, pv, phi = z[:5]
    F = z[5:5 + ell_max + 1]
    zcont, q = z[-2:]
    a, s, rad, ratio, alpha0, alpha, e, kr, h2, K, Hrel = bg(N)
    nu_d, nu_f1, nu_f2 = F[0], F[1], F[2]
    nu_v = 3.0 * nu_f1 / (4.0 * K)
    sigma = nu_f2 / 2.0
    rad_d = (1.0 - FNU) * pd + FNU * nu_d
    rad_v = (1.0 - FNU) * pv + FNU * nu_v
    psi = phi - (6.0 * FNU / (kr * kr)) * sigma
    phi_rate = -psi + 2.0 * rad * rad_v + ratio * v / 2.0
    Fdot = [-10.0 * F[0] - 4.0 * h2 * nu_v / 3.0 + 4.0 * phi_rate]
    Fdot.append(-10.0 * F[1] + K * (F[0] - 2.0 * F[2] + 4.0 * psi) / 3.0)
    for ell in range(2, ell_max + 1):
        upper = F[ell + 1] if ell < ell_max else 0.0
        Fdot.append(-10.0 * F[ell] + K * (ell * F[ell - 1] - (ell + 1) * upper) / (2 * ell + 1))
    zrate = -10.0 * zcont - h2 * pv / 3.0
    qrate = exp(10.0 * (N - N0)) * psi / Hrel
    return [
        -12.0 * s * d - (36.0 * s + h2) * v + 3.0 * alpha0 * phi_rate,
        (-2.0 + e + 3.0 * s) * v + s * d + alpha0 * psi,
        -10.0 * pd - 4.0 * h2 * pv / 3.0 + 4.0 * phi_rate,
        (-11.0 + e) * pv + pd / 4.0 + psi,
        phi_rate - 10.0 * phi,
    ] + Fdot + [zrate, qrate]


def rk4(f, N, z, h, *args):
    k1 = f(N, z, *args)
    z2 = [z[i] + 0.5 * h * k1[i] for i in range(len(z))]
    k2 = f(N + 0.5 * h, z2, *args)
    z3 = [z[i] + 0.5 * h * k2[i] for i in range(len(z))]
    k3 = f(N + 0.5 * h, z3, *args)
    z4 = [z[i] + h * k3[i] for i in range(len(z))]
    k4 = f(N + h, z4, *args)
    return [z[i] + h * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]) / 6.0 for i in range(len(z))]


def initial(column):
    v0, y0 = column
    d0 = y0 - 4.0 * v0
    a, s, rad = bg_at_start()
    ratio = rad * s**1.5
    rd0 = -ratio * d0 / (3.0 * rad)
    rv0 = -ratio * v0 / (4.0 * rad)
    return d0, v0, rd0, rv0


def output(N, z, model, mu=None, wt=None, ell_max=None):
    a, s, rad, ratio, alpha0, alpha, e, kr, h2, K, Hrel = bg(N)
    d, v, pd, pv, phi = z[:5]
    if model == "angle":
        n = len(mu)
        nu_d, nu_f1, nu_f2, _ = moments(z[5:5 + n], z[5 + n:5 + 2 * n], mu, wt)
        nu_v = 3.0 * nu_f1 / (4.0 * K)
        sigma = nu_f2 / 2.0
        rad_d = (1.0 - FNU) * pd + FNU * nu_d
        rad_v = (1.0 - FNU) * pv + FNU * nu_v
        psi = phi - (6.0 * FNU / (kr * kr)) * sigma
        zcont, q = z[-2:]
    elif model == "hierarchy":
        F = z[5:5 + ell_max + 1]
        nu_d, nu_f1, nu_f2 = F[0], F[1], F[2]
        nu_v = 3.0 * nu_f1 / (4.0 * K)
        sigma = nu_f2 / 2.0
        rad_d = (1.0 - FNU) * pd + FNU * nu_d
        rad_v = (1.0 - FNU) * pv + FNU * nu_v
        psi = phi - (6.0 * FNU / (kr * kr)) * sigma
        zcont, q = z[-2:]
    else:
        rad_d, rad_v, psi = pd, pv, phi
        zcont, q = z[-2:]
    phi_h = -1.5 * (rad * (rad_d + 4.0 * rad_v) + ratio * (d / 3.0 + v)) / h2
    dN = N - N0
    # q = H_i int exp(10 dN) psi/H dN; the two shifted endpoints are explicit.
    proper = pd / 4.0 - Hrel * exp(-10.0 * dN) * pd_initial / 4.0 + Hrel * exp(-10.0 * dN) * q
    return {
        "a": a,
        "Z": pd / 4.0 - phi,
        "Z_cont": zcont,
        "proper": proper,
        "phi_residual": phi - phi_h,
        "psi": psi,
        "phi": phi,
        "pd": pd,
        "Hrel": Hrel,
        "dN": dN,
        "q": q,
        "e": e,
    }


pd_initial = 0.0


def solve_angle(column, nang, steps):
    global pd_initial
    d0, v0, pd0, pv0 = initial(column)
    pd_initial = pd0
    mu, wt = gauss_legendre(nang)
    _, _, _, _, _, _, _, _, _, K0, _ = bg(N0)
    A = [pd0 for _ in mu]
    B = [-4.0 * K0 * pv0 * m for m in mu]
    z0 = [d0, v0, pd0, pv0, 0.0] + A + B + [pd0 / 4.0, 0.0]
    h = DN / steps
    stride = steps // 256
    points = []
    z = z0
    for index in range(steps + 1):
        N = N0 + index * h
        if index % stride == 0:
            points.append(output(N, z, "angle", mu, wt))
        if index < steps:
            z = rk4(rhs_angle, N, z, h, mu, wt)
    return points


def solve_ideal(column, steps):
    global pd_initial
    d0, v0, pd0, pv0 = initial(column)
    pd_initial = pd0
    z = [d0, v0, pd0, pv0, 0.0, pd0 / 4.0, 0.0]
    h = DN / steps
    stride = steps // 256
    points = []
    for index in range(steps + 1):
        N = N0 + index * h
        if index % stride == 0:
            points.append(output(N, z, "ideal"))
        if index < steps:
            z = rk4(rhs_ideal, N, z, h)
    return points


def solve_hierarchy(column, ell_max, steps):
    global pd_initial
    d0, v0, pd0, pv0 = initial(column)
    pd_initial = pd0
    _, _, _, _, _, _, _, _, _, K0, _ = bg(N0)
    F = [pd0, 4.0 * K0 * pv0 / 3.0] + [0.0] * (ell_max - 1)
    z = [d0, v0, pd0, pv0, 0.0] + F + [pd0 / 4.0, 0.0]
    h = DN / steps
    stride = steps // 256
    points = []
    for index in range(steps + 1):
        N = N0 + index * h
        if index % stride == 0:
            points.append(output(N, z, "hierarchy", ell_max=ell_max))
        if index < steps:
            z = rk4(rhs_hierarchy, N, z, h, ell_max)
    return points


def maxdiff(first, second, key):
    return max(abs(x[key] - y[key]) for x, y in zip(first, second))


def maxrow(angle1, ideal1, angle2, ideal2, key):
    values = [sqrt((a1[key] - r1[key]) ** 2 + (a2[key] - r2[key]) ** 2)
              for a1, r1, a2, r2 in zip(angle1, ideal1, angle2, ideal2)]
    index = max(range(len(values)), key=values.__getitem__)
    return values[index], angle1[index]["a"], index


def gauge_check(points):
    """Apply t~ = t + T with T=(alpha0/H) T_hat and verify both readouts."""
    max_z = max_tau = 0.0
    for point in points:
        x = point["dN"]
        N = N0 + x
        # A smooth, nonzero shift at both endpoints makes the endpoint test nontrivial.
        that = 0.03 * x / DN + 0.02 * (1.0 - cos(pi * x / DN))
        that0 = 0.0
        ptilde = point["pd"] + 4.0 * that
        phitilde = point["phi"] + that
        ztilde = ptilde / 4.0 - phitilde
        # d(e^(10x) T_hat/Hrel)/dN is the normalized lapse change.
        qtilde = point["q"] - (exp(10.0 * x) * that / point["Hrel"] - that0)
        ttilde = ptilde / 4.0 - point["Hrel"] * exp(-10.0 * x) * ptilde_initial / 4.0 + point["Hrel"] * exp(-10.0 * x) * qtilde
        max_z = max(max_z, abs(ztilde - point["Z"]))
        max_tau = max(max_tau, abs(ttilde - point["proper"]))
    return max_z, max_tau


ptilde_initial = 0.0


def run():
    global pd_initial, ptilde_initial
    columns = ((1.0, 0.0), (0.0, 1.0))
    results = {}
    for col_index, column in enumerate(columns):
        _, _, pd0, _ = initial(column)
        pd_initial = pd0
        ptilde_initial = pd0
        ideal = solve_ideal(column, 2048)
        ang32 = solve_angle(column, 32, 2048)
        ang64 = solve_angle(column, 64, 2048)
        hier8 = solve_hierarchy(column, 8, 2048)
        hier12 = solve_hierarchy(column, 12, 2048)
        results[column] = (ideal, ang32, ang64, hier8, hier12)
        for name, series in (("ideal", ideal), ("angle64", ang64), ("hierarchy8", hier8), ("hierarchy12", hier12)):
            max_res = max(abs(p["phi_residual"]) for p in series)
            max_cont = max(abs(p["Z"] - p["Z_cont"]) for p in series)
            print(f"column={column} model={name} max_constraint={max_res:.12g} max_continuity_Z={max_cont:.12g} launch_proper={series[0]['proper']:.12g}")
        for model, series in (("angle64", ang64), ("ideal", ideal)):
            vals = [p["proper"] for p in series]
            g = gauge_check(series)
            print(f"column={column} model={model} proper_endpoint={vals[-1]:.12g} gauge_drift=(Z={g[0]:.4g}, proper={g[1]:.4g})")

    for key, label in (("Z", "Z"), ("proper", "H_delta_tau")):
        per_col = []
        for column in columns:
            ideal, _, angle, _, _ = results[column]
            diffs = [a[key] - r[key] for a, r in zip(angle, ideal)]
            i = max(range(257), key=lambda j: abs(diffs[j]))
            per_col.append((max(abs(v) for v in diffs), angle[i]["a"], diffs[-1], diffs[i]))
            print(f"readout={label} column={column} max={per_col[-1][0]:.12g} at_a={per_col[-1][1]:.12g} signed_at_max={per_col[-1][3]:.12g} endpoint={per_col[-1][2]:.12g}")
        row, at_a, _ = maxrow(results[columns[0]][2], results[columns[0]][0],
                              results[columns[1]][2], results[columns[1]][0], key)
        print(f"readout={label} max_row_norm={row:.12g} at_a={at_a:.12g} threshold=0.002")

    for column in columns:
        ideal, ang32, ang64, hier8, hier12 = results[column]
        print(f"refine column={column} angle32_to64 Z={maxdiff(ang32,ang64,'Z'):.12g} proper={maxdiff(ang32,ang64,'proper'):.12g}")
        print(f"refine column={column} ell8_to12 Z={maxdiff(hier8,hier12,'Z'):.12g} proper={maxdiff(hier8,hier12,'proper'):.12g}")
        print(f"cross column={column} angle64_vs_ell12 Z={maxdiff(ang64,hier12,'Z'):.12g} proper={maxdiff(ang64,hier12,'proper'):.12g}")
        # Time refinement for all three independently evolved systems.
        for name, solver, args in (("angle64", solve_angle, (64,)), ("ideal", solve_ideal, ()), ("ell12", solve_hierarchy, (12,))):
            coarse = solver(column, *args, 1024) if args else solver(column, 1024)
            fine = results[column][2] if name == "angle64" else (results[column][0] if name == "ideal" else results[column][4])
            print(f"refine column={column} time1024_to2048 model={name} Z={maxdiff(coarse,fine,'Z'):.12g} proper={maxdiff(coarse,fine,'proper'):.12g}")


if __name__ == "__main__":
    run()
