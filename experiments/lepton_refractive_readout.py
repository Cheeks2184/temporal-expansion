"""Refraction of a fixed mass-diagonal perturbation in a static charge-symmetric plasma."""

import numpy as np
from scipy.special import expit

from experiments.lepton_energy_amplitude import cost
from experiments.lepton_weak_freezeout import HBAR, ME, Q, P_END, plasma, quadrature, rates, weak_scale


WEIGHTS = np.array([.69*.9776, .310*.9776, .0224])
ELECTRON = np.sqrt(WEIGHTS)
PROJECTOR = np.outer(ELECTRON, ELECTRON)
MODE = np.roll(WEIGHTS, -1) - np.roll(WEIGHTS, -2)
DM2 = np.array([0., 7.39e-5, 2.525e-3])*1e-12    # MeV²
GF, MW, WINDOW = 1.1663787e-11, 80379., .001


def hamiltonian(p, electron_density):
    diagonal = DM2/(2*p[..., None])
    potential = -8*np.sqrt(2)*GF*p*electron_density/(3*MW**2)
    return diagonal[..., None, :]*np.eye(3) + potential[..., None, None]*PROJECTOR


def projection(h, window):
    eigen, rot = np.linalg.eigh(h)
    e = ELECTRON @ rot
    rotated = (rot.swapaxes(-1, -2) * MODE) @ rot
    gaps = eigen[..., :, None] - eigen[..., None, :]
    # The initial density and the detector are real in this basis, so only
    # the cosine transform of the time weight survives in the rate average.
    damping = np.eye(3) if np.isinf(window) else 1/(1+(gaps*(window/HBAR))**2)
    return np.sum(e[..., :, None]*rotated*e[..., None, :]*damping, axis=(-2, -1))


def resolvent_projection(h):
    # Column-major vectorization of (Id + i tau [H,.]/hbar) rho_bar = rho_initial.
    commutator = np.kron(np.eye(3), h) - np.kron(h.T, np.eye(3))
    evolved = np.linalg.solve(np.eye(9) + 1j*(WINDOW/HBAR)*commutator,
                              np.diag(MODE).ravel(order="F")).reshape((3, 3), order="F")
    return float((ELECTRON @ evolved @ ELECTRON).real)


def rate_derivative(t, electron_density, order, window):
    xi = .1
    ratio = (1+cost(xi**2))**(-.25)
    def perturb(enu):
        q = enu/t
        shape = .5*(expit(xi-q/ratio)+expit(-xi-q/ratio))-expit(-q)
        return shape*projection(hamiltonian(enu, electron_density), window)
    pl, wl = quadrature(0, P_END, order)
    ph, wh = quadrature(P_END, P_END+55*t, order)
    p, w = np.r_[pl, ph], np.r_[wl, wh]
    e = np.hypot(ME, p)
    a = np.abs(e-Q)
    # Below the decay endpoint the forward reaction blocks an antineutrino;
    # above it the same charged branch captures an electron neutrino.
    signed = np.sign(e-Q) * a**2 * perturb(a)
    positron = (e+Q)**2 * perturb(e+Q)
    down = expit(e/t)*signed - expit(-e/t)*positron
    up = -expit(-e/t)*signed + expit(e/t)*positron
    measure = weak_scale(order)*w*p**2
    return np.array([measure @ down, measure @ up]) / rates(t, t, 0., order)


def run():
    results = {}
    for order in (64, 128):
        for t in (3., 1., .7):
            rho = plasma(t, order)[0] - np.pi**2/15*t**4
            for q in (1., 3., 6.):
                h = hamiltonian(np.asarray(t*q), rho)
                finite = projection(h, WINDOW)
                independent = resolvent_projection(h)
                assert abs(independent-finite) < 1e-10
                if order == 128:
                    print("T, q, finite-time projection, fully dephased", t, q, finite,
                          projection(h, np.inf))
            for window in (WINDOW, np.inf):
                derivative = rate_derivative(t, rho, order, window)
                vacuum = rate_derivative(t, 0., order, window)
                assert np.max(abs(vacuum)) < 1e-14
                if order == 128:
                    difference = abs(derivative-results[t, window])
                    assert np.all(difference < np.maximum(.02*abs(derivative), 1e-11))
                    print("T, window, down/up fractional derivatives, refinement", t, window,
                          derivative, difference)
                results[t, window] = derivative
    print("Finite-window sensitivity screen",
          any(max(abs(value)) > 1e-9 for (t, w), value in results.items() if w == WINDOW))


if __name__ == "__main__":
    run()
