"""Exact initial winding derivatives from dark energy conservation and the Einstein trace."""
from fractions import Fraction as F


def volume_jet(theta, k_prime):
    # Choose b=M_Pl=1, A=9, N=5. Initial s=4, K=-1 and rho=5/4.
    # Reconstruct s from the energy density rather than evolving the winding equation.
    lapse, coefficient, density = F(5), F(-1), F(5, 4)
    pressure = -coefficient**2/density
    expansion0 = F(3)
    k = -2*9*expansion0/lapse
    coefficient_dot = k*coefficient
    coefficient_ddot = (k_prime+k**2)*coefficient
    theta_dot = lapse*(-2*theta**2/3 + (density-3*pressure)/2)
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


def main():
    # These periodic quadrature samples integrate the first two moments of ε cos(x)
    # exactly. All time derivatives in this initial-data comparison depend only on θ.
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
    print("Excess winding derivatives per proper volume:", first, second)
    print("Compensating change in multiplier log-rate derivative:", shift)


if __name__ == "__main__":
    main()
