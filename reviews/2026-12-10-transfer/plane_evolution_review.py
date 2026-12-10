"""Review replay for 415. Run from repo root with NumPy and one numerical thread."""
from math import pi, sqrt
import numpy as np


H_INITIAL = sqrt((3 + sqrt(2)) / 3)
CLOCK_END = 1 / (sqrt(2) * H_INITIAL)


def replay(points, packet=True, *, raychaudhuri_only=False):
    x = np.arange(points) * 2*pi/points
    modes = np.arange(points // 2 + 1)
    modes[-1] = 0  # real even-grid derivative convention

    def dx(value):
        return np.fft.irfft(1j * modes * np.fft.rfft(value), n=points)

    # Differentiate the prescribed primitive and V spectrally on the initial flat leaf.
    profile = dx(np.sin(x) * ((1 + np.cos(x))/2)**4) * packet
    s = 1 + 0.08*profile
    v = H_INITIAL * (1 + 0.02*profile)
    u = (3*H_INITIAL**2/v - v)/2
    rho = 2*np.hypot(1, s) / (s*np.mean(s + 1/s))
    state = np.array([np.ones_like(x), np.ones_like(x), u + 2*v, u - v,
                      s, 3*H_INITIAL**2 - rho, 2*dx(v)])

    def evaluate(y, sample=False):
        a, b, theta, shear, labels, density, momentum = y
        volume = a*b*b
        s = labels/volume
        n = np.hypot(1, s)
        energy = density/volume
        flux = momentum/(a*volume)
        if not np.all(np.isfinite(y)) or np.min([a, b, s, energy - abs(flux)]) <= 0:
            raise ArithmeticError("Lost regular timelike branch")
        # Rationalized positive pressure root and vanishing radiation trace.
        pr = (energy**2 - flux**2)/(np.sqrt(4*energy**2 - 3*flux**2) + energy)
        sx = energy - 2*pr
        lam = -2/np.mean(volume*(s + 1/s))
        rho, p = -lam*n/s, lam*s/n
        v = (theta - shear)/3
        u = v + shear
        q = dx(b)/(b*a)
        dq = dx(q)/a
        h = -2*dq - 3*q*q + 2*u*v + v*v - energy - rho
        if sample:
            tide = -1.5*(v*v - q*q - pr - rho/3)/H_INITIAL**2
            m = 2*(dx(v)/a - q*shear) - flux
            geometric_tide = (-dq + v*shear - (sx-pr)/2)/H_INITIAL**2
            friedmann = np.sqrt((3*volume**(-4/3) + 2/np.hypot(1, volume))/3)
            flrw = max(np.max(abs(u/friedmann-1)), np.max(abs(v/friedmann-1)),
                       np.max(abs(energy*volume**(4/3)/3-1)))
            return [np.min(1/s), np.max(1/s), volume.min(), volume.max(),
                    np.max(abs(flux)/energy), tide.min(), tide.max(),
                    np.max(abs(h))/H_INITIAL**2, np.max(abs(m))/H_INITIAL**2,
                    abs(labels.mean()-1), n.min(), n.max(), np.max(abs(tide-geometric_tide)),
                    theta.max()/theta.min(), flrw]
        dn = dx(n)/a
        ddn = dx(dn)/a
        mean_exp = np.mean(labels*n*theta)/np.mean(labels*n*n)
        # Raychaudhuri eliminates the spatial scalar curvature via the Hamiltonian constraint.
        dtheta = ddn + 2*q*dn - n*(u*u + 2*v*v + (rho + 3*p)/2 + energy)
        # The unconstrained trace differs off the constraint surface. Keeping this term
        # restores the ADM propagation sign for numerical constraint violations.
        if not raychaudhuri_only:
            dtheta -= 2*n*h
        dshear = ddn - q*dn + n*(dq - theta*shear + sx-pr)
        de = -dx(b*b*n*flux) - volume*(n*(u*sx + 2*v*pr) + flux*dn)
        dj = -dx(volume*n*sx) + volume*(n*(sx*dx(a)/a + 2*pr*dx(b)/b) - energy*dx(n))
        return np.array([a*n*u, b*n*v, dtheta, dshear, 2*labels*n*(theta-n*mean_exp), de, dj])

    rows = []
    steps = max(2, points // 32)
    dt = CLOCK_END/(64*steps)
    for output in range(65):
        rows.append(evaluate(state, True))
        if output == 64:
            break
        for _ in range(steps):
            k1 = evaluate(state)
            k2 = evaluate(state + dt*k1/2)
            k3 = evaluate(state + dt*k2/2)
            k4 = evaluate(state + dt*k3)
            state += dt/6*(k1 + 2*k2 + 2*k3 + k4)
    return np.asarray(rows)


if __name__ == "__main__":
    np.set_printoptions(precision=10)
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--raychaudhuri-only", action="store_true")
    args = parser.parse_args()
    for size in (64, 128, 256):
        rows = replay(size, raychaudhuri_only=args.raychaudhuri_only)
        print(size, "last observables", rows[-1, :7], rows[-1, 10:12])
        print("max H/M/winding; tides identity; expansion ratio",
              rows[:, 7:10].max(axis=0), rows[:, 12:14].max(axis=0))
        failed = np.flatnonzero(rows[:, 7] >= 1e-4)
        print("first Hamiltonian threshold failure", failed[:1].tolist())
        control = replay(size, False, raychaudhuri_only=args.raychaudhuri_only)
        print("max homogeneous error", control[:, -1].max())
