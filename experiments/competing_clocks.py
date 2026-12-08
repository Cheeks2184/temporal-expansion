"""Two rings with identical sampled records and different fastest-clock curvatures."""
from math import cos, exp, pi, sin

AMPLITUDE = 0.03
ASYMMETRY = 0.35


def common_profile(s):
    return AMPLITUDE*(1-sin(s)**2*(1+ASYMMETRY*cos(s)))


def example(stations):
    # A permanently marked clock at π/2 is present on every shifted grid.
    assert stations % 4 == 2
    epsilon = 0.01/stations**3
    positions = [(j+0.5)*2*pi/stations for j in range(stations)]
    assert min(abs(s-pi/2) for s in positions)<1e-12
    def perturb(s):
        return epsilon*cos(s)*(1+cos(stations*s))/2
    # Curvature in c² R units. The perturbation has the same second
    # derivative at the winning peak in each geometry.
    correction = -epsilon*(1+stations**2/2)
    height = AMPLITUDE+epsilon
    curvatures = [-2*exp(-2*height)*(-2*AMPLITUDE*(1+sign*ASYMMETRY)+correction)
                  for sign in (1, -1)]
    assert max(abs(2*perturb(s)) for s in positions)<1e-14
    assert abs(curvatures[0]-curvatures[1]-8*AMPLITUDE*ASYMMETRY*exp(-2*height))<1e-14
    for sign, peak in [(1, 0), (-1, pi)]:
        assert abs(common_profile(peak)+sign*perturb(peak)-height)<1e-15
    return 2*pi/stations, epsilon, curvatures


if __name__ == "__main__":
    for stations in (10, 42, 162, 642):
        print("stations", stations, "spacing, perturbation, two values of c²R", example(stations))
