"""Synthetic labelled optical rings, in units c = Q = 1."""
from math import cos, pi, sin


def echo(x, arc, mode, delta, epsilon):
    # The signed shift cancels on the retraced arc.
    optical_length = arc + epsilon*(sin(mode*(x+arc)) - sin(mode*x))/mode
    return 2*(1+delta*cos(x))*optical_length


def max_rate_curvature(mode, delta, epsilon, step=1e-5):
    # Differentiate in the labelled coordinate, retaining the optical Jacobian.
    def optical_log_gradient(x):
        return -delta*sin(x)/((1+delta*cos(x))*(1+epsilon*cos(mode*x)))
    slope = (optical_log_gradient(step)-optical_log_gradient(-step))/(2*step)
    return -2*slope/((1+delta)**2*(1+epsilon))


if __name__ == "__main__":
    delta, epsilon = 0.25, 0.5
    reference = max_rate_curvature(1, delta, 0)
    for mode in (1, 8, 64):
        largest = 0
        for j in range(32):
            x = 2*pi*j/32
            for arc in (0.03, 0.17, 1.25, 2*pi/mode, 2*pi):
                difference = abs(echo(x, arc, mode, delta, epsilon)
                                 - echo(x, arc, mode, delta, 0))
                if arc in (2*pi/mode, 2*pi):
                    assert difference < 1e-13
                largest = max(largest, difference)
        bound = 4*(1+delta)*epsilon/mode
        ratio = max_rate_curvature(mode, delta, epsilon)/reference
        assert largest <= bound + 1e-13
        assert abs(ratio - (1+epsilon)**-2) < 1e-7
        print(f"mode {mode}, all-arc error bound {bound:.6f}, curvature ratio {ratio:.7f}")
