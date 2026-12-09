"""Exact initial winding derivatives from dark energy conservation and the Einstein trace."""
from fractions import Fraction as F
from math import cos, expm1, fsum, log1p, tau


def volume_jet(theta, k_prime, shear_norm_squared=0):
    # Choose b=M_Pl=1, A=9, N=5. Initial s=4, K=-1 and rho=5/4.
    # Reconstruct s from the energy density rather than evolving the winding equation.
    lapse, coefficient, density = F(5), F(-1), F(5, 4)
    pressure = -coefficient**2/density
    expansion0 = F(3)
    k = -2*9*expansion0/lapse
    coefficient_dot = k*coefficient
    coefficient_ddot = (k_prime+k**2)*coefficient
    # Use the normal-frame Hamiltonian constraint and the radiation's zero trace.
    radiation_energy = theta**2/3 - F(1, 2)*shear_norm_squared - density
    ricci_normal = (density+3*pressure)/2 + radiation_energy
    theta_dot = -lapse*(theta**2/3 + shear_norm_squared + ricci_normal)
    density_dot = -lapse*theta*(density+pressure)
    pressure_dot = pressure*(2*k-density_dot/density)

    # N = sqrt(A)*rho/sqrt(Y) and s = sqrt(A)*|K|/sqrt(Y) in these units.
    y = density**2-coefficient**2
    y_dot = 2*(density*density_dot-coefficient*coefficient_dot)
    lapse_dot = lapse*(density_dot/density-y_dot/(2*y))
    density_ddot = (-(lapse_dot*theta+lapse*theta_dot)*(density+pressure)
                    -lapse*theta*(density_dot+pressure_dot))
    y_ddot = 2*(density_dot**2+density*density_ddot
                -coefficient_dot**2-coefficient*coefficient_ddot)
    log_measure_dot = k-y_dot/(2*y)+lapse*theta
    log_measure_ddot = (k_prime-(y_ddot/y-(y_dot/y)**2)/2
                        +lapse_dot*theta+lapse*theta_dot)
    return 4*log_measure_dot, 4*(log_measure_ddot+log_measure_dot**2)


def curved_entropy_difference(amplitude, z):
    """Integrate (S-S0)/S0 for at-rest radiation on one conformal period."""
    points = [cos(tau*i/256) for i in range(256)]
    normalization = (fsum((1+amplitude*c)**6 for c in points)/len(points))**(-1/6)
    terms = []
    for c in points:
        psi = normalization*(1+amplitude*c)
        # M² R/(2 E0) follows from the conformal Laplacian of psi.
        energy_contrast = 4*z*normalization*amplitude*c/psi**5
        terms.append(psi**6*expm1(0.75*log1p(energy_contrast)))
    return fsum(terms)/len(terms)


def main():
    # These periodic quadrature samples integrate the first two moments of ε cos(x)
    # exactly, including the squared norm of a transverse cosine shear.
    amplitude = F(1, 8)
    samples = [amplitude, F(0), -amplitude, F(0)]
    variance = sum(x*x for x in samples)/len(samples)
    # Only differences from the homogeneous control enter, for any common k'.
    common_k_prime = F(7, 3)
    control = volume_jet(F(3), common_k_prime)
    rates = [volume_jet(3+x, common_k_prime) for x in samples]
    first, second = [sum(row[i] for row in rates)/len(rates)-control[i] for i in (0, 1)]
    coefficient = F(14, 3)*25-18
    assert first == 0 and second == 4*coefficient*variance
    shift = -F(9, 25)*coefficient*variance
    adjusted = [volume_jet(3+x, common_k_prime+shift)[1] for x in samples]
    assert sum(adjusted)/len(adjusted) == control[1]
    # Each ratio is the squared shear norm divided by the squared trace perturbation.
    # Test vanishing initial energy difference and vanishing winding response separately.
    for shear_ratio in (F(2, 3), coefficient/25):
        sheared = [volume_jet(3+x, common_k_prime, shear_ratio*x*x) for x in samples]
        excess = sum(row[1] for row in sheared)/len(samples)-control[1]
        energy_excess = (F(1, 3)-shear_ratio/2)*variance
        assert excess == 4*((4*25-18)*variance+50*energy_excess)
        if shear_ratio == F(2, 3):
            assert energy_excess == 0 and excess > 0
        else:
            assert excess == 0 and energy_excess < 0
    print("Excess winding derivatives per proper volume:", first, second)
    print("Compensating change in multiplier log-rate derivative:", shift)
    # Equal entropy lies between these signs. Test the expansion against the
    # full nonlinear integral, independently of the rational flat-slice checks.
    epsilon = 0.001
    for z in (1, 3):
        scaled = curved_entropy_difference(epsilon, z)/epsilon**2
        expected = 0.75*z*(2-z)
        assert abs(scaled-expected) < 0.001
        print("Curved slice z, entropy contrast divided by amplitude squared:", z, scaled)


if __name__ == "__main__":
    main()
