"""Independent ordinary curvature event and weighted evolution margins."""
from math import exp, pi, sqrt
from experiments.boss_primary_growth import inputs
from experiments.cold_crossing_risk import lattice, L


def check():
    p = inputs("induced")
    kh, count = lattice()
    power = 2*pi*pi*p["A_s"]*(kh*p["H0"]/100/.05)**(p["n_s"]-1)/(L*kh)**3
    var = count@power
    risk = 8*(count@(power**2))/var**2
    norm = sqrt(count.sum()*1.5*var)*exp(.05)
    k = 6.23e-6
    initial = exp(2*norm)*(4*k**2*norm+2*(k*norm)**2)/6
    final = (initial+1e-80+1e-10/9)*(.3**-9)
    print(risk, norm, initial, final)
    assert risk < .000221 and norm < .026 and initial < 7.5e-13 and final < 1e-6


if __name__ == '__main__':
    check()
