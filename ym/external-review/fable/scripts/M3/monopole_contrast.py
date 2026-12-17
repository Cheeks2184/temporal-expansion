#!/usr/bin/env python3
"""Flux protection in U(1) versus its absence in SU(2) (question 6 of track M3).

Static Dirac monopole of total flux 2 pi in the subgroup {exp(i theta s3)}:
spatial plaquette angle F_p = (solid angle subtended by p from the pole)/2,
pole at the centre of a spatial unit cube, repeated in the 4th direction with
identity 4-links.  Links are obtained in an axial gauge after adding a Dirac
string (a multiple of 2 pi, invisible to the action) so that the real 2-cochain
is exactly closed.

Lattice Bianchi for U(1): if all six principal angles of a cube are < pi/3 in
modulus their signed sum is 0.  The boundary of every spatial slice of the box
carries total principal flux 2 pi, so EVERY abelian filling has, in every slice,
a plaquette with |angle| >= pi/3, i.e. E >= (N+1) * (1 - cos(pi/3)) = (N+1)/2.
In SU(2) the loop exp(i theta s3) is contractible and nothing protects the
defect.  We cool (a) inside U(1) and (b) in SU(2) after a small non-abelian
kick, with the same tangential boundary links.

Usage: python3 monopole_contrast.py N sweeps
"""
import sys
import numpy as np
import su2lat as L


def solid_angle_rect(u0, u1, v0, v1, w):
    """Signed solid angle of the rectangle [u0,u1]x[v0,v1] at height w (w != 0)
    seen from the origin, positive when the flux of r/|r|^3 in the +w direction
    is positive."""
    def t(u, v):
        return np.arctan(u * v / (w * np.sqrt(u * u + v * v + w * w)))
    return t(u1, v1) - t(u0, v1) - t(u1, v0) + t(u0, v0)


def monopole_links_3d(N, pole):
    """Real link angles a[i][x,y,z] on {0..N}^3 with (da)_ij = F_ij + 2 pi * (string)."""
    F = {}
    g = np.arange(N + 1, dtype=float)
    X, Y, Z = np.meshgrid(g, g, g, indexing="ij")
    rel = [X - pole[0], Y - pole[1], Z - pole[2]]
    for (i, j) in ((0, 1), (0, 2), (1, 2)):
        k = 3 - i - j
        # orientation: flux of the unit-normal e_i x e_j = +e_k for (0,1),(1,2); -e_k for (0,2)
        sign = -1.0 if (i, j) == (0, 2) else 1.0
        F[(i, j)] = sign * 0.5 * solid_angle_rect(rel[i], rel[i] + 1, rel[j], rel[j] + 1, rel[k])
    # Dirac string along -z below the pole through the xy-plaquette containing the pole column
    px, py, pz = int(np.floor(pole[0])), int(np.floor(pole[1])), int(np.floor(pole[2]))
    F[(0, 1)][px, py, :pz + 1] += 2 * np.pi
    # closedness check on every unit cube (must vanish identically, pole cube included)
    c = (F[(0, 1)][:N, :N, 1:N + 1] - F[(0, 1)][:N, :N, :N]
         - (F[(0, 2)][:N, 1:N + 1, :N] - F[(0, 2)][:N, :N, :N])
         + F[(1, 2)][1:N + 1, :N, :N] - F[(1, 2)][:N, :N, :N])
    assert np.abs(c).max() < 1e-9, np.abs(c).max()
    a = np.zeros((3, N + 1, N + 1, N + 1))
    # axial gauge a_z = 0; base plane z=0: a_y = 0, a_x(x,y+1,0) = a_x(x,y,0) - F_xy(x,y,0)
    for y in range(N):
        a[0][:, y + 1, 0] = a[0][:, y, 0] - F[(0, 1)][:, y, 0]
    for z in range(N):
        a[0][:, :, z + 1] = a[0][:, :, z] - F[(0, 2)][:, :, z]
        a[1][:, :, z + 1] = a[1][:, :, z] - F[(1, 2)][:, :, z]
    return a


def build(N):
    pole = (N // 2 - 0.5, N // 2 - 0.5, N // 2 - 0.5)
    a = monopole_links_3d(N, pole)
    U = L.identity_field(N)
    for i in range(3):
        U[i] = L.qexp3(a[i])[..., None, :].repeat(N + 1, axis=3)
    return U


def slice_report(U, tag):
    N = U.shape[1] - 1
    tot, parts = L.energy(U, split=True)
    spatial = sum(v for (i, j), v in parts.items() if j < 3)
    # largest principal plaquette angle in each time slice (spatial plaquettes)
    mx = np.zeros(N + 1)
    for (i, j) in ((0, 1), (0, 2), (1, 2)):
        P = L.plaquette(U, i, j)
        ang = np.arccos(np.clip(P[..., 0], -1, 1))
        mx = np.maximum(mx, ang.reshape(-1, N + 1).max(0))
    print(f"  {tag}: E = {tot:.4f} (spatial {spatial:.4f}, mixed {tot - spatial:.4f});"
          f" min over slices of max plaquette angle = {mx.min():.4f} (pi/3 = {np.pi / 3:.4f})")
    return tot


def main():
    N = int(sys.argv[1]); sweeps = int(sys.argv[2])
    U0 = build(N)
    masks = L.make_masks(N)
    print(f"static monopole, box N={N}: flux-law lower bound for any U(1) filling = (N+1)/2 = {(N + 1) / 2}")
    slice_report(U0, "trial field (Coulomb)        ")
    # (a) U(1) cooling
    U = U0.copy()
    for k in range(sweeps):
        L.cool_sweep(U, masks, omega=1.0 if k < 5 else 1.8)
    assert float(np.abs(U[..., 1:3]).max()) == 0.0
    ea = slice_report(U, f"U(1) cooled, {sweeps} sweeps     ")
    # (a') U(1) cooling from random abelian interior
    rng = np.random.default_rng(3)
    U = U0.copy()
    for mu in range(4):
        fm = L.free_mask(N, mu)
        U[mu][fm] = L.qexp3(rng.uniform(-np.pi, np.pi, size=int(fm.sum())))
    for k in range(sweeps):
        L.cool_sweep(U, masks, omega=1.0 if k < 5 else 1.8)
    assert float(np.abs(U[..., 1:3]).max()) == 0.0
    slice_report(U, "U(1) cooled from random start")
    # (b) SU(2): small non-abelian kick on free links, then cool
    U = U0.copy()
    for mu in range(4):
        fm = L.free_mask(N, mu)
        kick = L.random_su2((int(fm.sum()),), rng)
        kick[:, 0] = 5.0
        kick /= np.sqrt((kick * kick).sum(-1))[:, None]
        U[mu][fm] = L.qmul(kick, U[mu][fm])
    for k in range(1, sweeps + 1):
        L.cool_sweep(U, masks, omega=1.0 if k <= 5 else 1.8)
        if k in (50, 200) or k == sweeps:
            slice_report(U, f"SU(2) cooled, {k:4d} sweeps    ")
    # (b') SU(2) from Haar-random interior
    U = U0.copy()
    for mu in range(4):
        fm = L.free_mask(N, mu)
        U[mu][fm] = L.random_su2((int(fm.sum()),), rng)
    for k in range(sweeps):
        L.cool_sweep(U, masks, omega=1.0 if k < 5 else 1.8)
    slice_report(U, "SU(2) cooled from Haar start ")


if __name__ == "__main__":
    main()
