"""Track C1: random-search sanity test (evidence, not proof) of two single-plaquette
facts used both by Eriksson (AIRR ARR-2026-1EK8XY3VEJ9J78K0 v1, Thm 1.2(1), Prop. 3.1)
and by the project (ym/reviews/lsi-claim.md section 4):

 (A) on the closed shell  B = {|theta_i| <= r, sum theta = 2 pi},  r = pi - pi/(n-2),
     sum cos theta_i <= n cos(2 pi/n), and on its boundary (some |theta_i| = r)
     sum cos theta_i <= (n-2) cos(pi/(n-2));           [barrier m_n]
 (B) partner cost: n cos a - sum cos theta_i >= d_+(min(gamma, delta)),
     gamma = max_i |wrap(theta_i - a)|, a = 2 pi/n, delta = r - a.

numpy only, fixed seed, single thread.
"""
import numpy as np

rng = np.random.default_rng(20261217)


def sample_polytope(n, r, m):
    """points with |theta_i| <= r and sum = 2 pi: mix of near-centre and wide samples"""
    out = []
    a = 2 * np.pi / n
    while len(out) < m:
        scale = rng.choice([0.05, 0.3, 1.0, 3.0])
        x = rng.normal(size=(4 * m, n)) * scale
        x -= x.mean(axis=1, keepdims=True)
        th = a + x
        ok = np.all(np.abs(th) <= r, axis=1)
        out.extend(th[ok])
    return np.array(out[:m])


def sample_boundary(n, r, m):
    out = []
    while len(out) < m:
        sign = rng.choice([1.0, -1.0], size=4 * m, p=[0.8, 0.2])
        rest_sum = 2 * np.pi - sign * r
        scale = rng.choice([0.02, 0.2, 1.0, 3.0])
        x = rng.normal(size=(4 * m, n - 1)) * scale
        x -= x.mean(axis=1, keepdims=True)
        th_rest = rest_sum[:, None] / (n - 1) + x
        ok = np.all(np.abs(th_rest) <= r, axis=1)
        th = np.concatenate([sign[:, None] * r, th_rest], axis=1)
        out.extend(th[ok])
    return np.array(out[:m])


for n in (5, 6, 7, 10, 16):
    a = 2 * np.pi / n
    r = np.pi - np.pi / (n - 2)
    delta = r - a
    m_n = n * np.cos(a) - (n - 2) * np.cos(np.pi / (n - 2))

    th = sample_polytope(n, r, 400000)
    exc = n * np.cos(a) - np.cos(th).sum(axis=1)
    d = th - a
    d = (d + np.pi) % (2 * np.pi) - np.pi
    gam = np.abs(d).max(axis=1)
    g = np.minimum(gam, delta)
    dplus = n * np.cos(a) - np.cos(a + g) - (n - 1) * np.cos(a - g / (n - 1))
    marginB = (exc - dplus).min()

    tb = sample_boundary(n, r, 400000)
    excb = n * np.cos(a) - np.cos(tb).sum(axis=1)
    print(f"n={n:2d}  m_n={m_n:.6f}  interior: min excess={exc.min():+.3e}  "
          f"min(excess - d_+)={marginB:+.3e}  boundary: min excess - m_n={excb.min() - m_n:+.3e}")
