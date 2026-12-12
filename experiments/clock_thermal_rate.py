"""Reference plasma expansion on the scalar preparation interval."""
import numpy as np
from scipy.optimize import brentq
from experiments.lepton_weak_freezeout import plasma, GN, START


def history(order):
    t0 = 2.7255*8.617333262e-11  # MeV
    entropy = 4*np.pi**2/45*t0**3
    nu = 3*7*np.pi**2/120
    a_dec = (entropy/plasma(START,order)[1])**(1/3)
    coupled = entropy + 4*nu/3*(a_dec*START)**3
    rows = []
    for x in (.3, 1., 1.2, 1.5, 1e4):
        a = x*1e-10
        if a < a_dec:
            t = brentq(lambda t: (plasma(t,order)[1]+4*nu/3*t**3)*a**3/coupled-1, START, 20)
            tn = t
        else:
            t = brentq(lambda t: plasma(t,order)[1]*a**3/entropy-1, 1e-6, START, xtol=1e-17)
            tn = a_dec*START/a
        rho = plasma(t,order)[0] + nu*tn**4
        h = 1e6*np.sqrt(8*np.pi*GN*rho/3)*a*a/1.38e-35
        rows.append([x,t,tn,h])
    print('order, decoupling x', order, a_dec/1e-10, np.array(rows))
    return np.array(rows)


def check():
    a,b = history(96),history(192)
    print('maximum change',abs(a/b-1).max())
    assert abs(a/b-1).max() < 1e-5
    def decisions(r):
        h = r[:,3]
        return h[0]>=.99, h[1]>=.9, np.all((h>=.85)&(h<=1.05))
    assert decisions(a) == decisions(b) == (False, True, True)
    for order, rows in ((96,a),(192,b)):
        hot,cold = limits(order)
        assert .90 < hot < rows[0,3] and .997 < rows[-1,3] < 1 and cold < 1
    # Relax the early lapse only. Keep the 617 initial scale condition.
    p = 3.4
    rhs = 2.30012*.99/.85 + 2.75e-9 + .23704*p**(2/3)
    threshold = p/2*.412190+.001527
    cost = .000284 + 5.518e-6/(np.sqrt(2/np.pi)-threshold)**2
    print(decisions(b),rhs,threshold,cost)
    assert rhs < p and threshold < np.sqrt(2/np.pi) and cost < .01


def limits(order):
    # Comoving temperatures at the two limits of this idealized bath.
    t0 = 2.7255*8.617333262e-11
    nu = 3*7*np.pi**2/120
    photons = np.pi**2/15
    early = np.pi**2*10.75/30
    tnu = START*(4*photons*t0**3/3/plasma(START,order)[1])**(1/3)
    hot = ((photons*t0**3+nu*tnu**3)/early)**(1/3)
    density = np.array([early*hot**4, photons*t0**4+nu*tnu**4])
    return 1e6*np.sqrt(8*np.pi*GN*density/3)/1.38e-35


if __name__ == '__main__':
    check()
    print('limiting radiation rates', limits(96), limits(192))
