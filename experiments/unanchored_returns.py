"""Clock offsets and nearly periodic conformal rates on a common launch window."""
from math import exp, pi, sin, sqrt


def shifted_return(t, length, shift):
    return shift + exp(length) * (t - shift)


def ripple(n, a, b, amplitude):
    # S(u)=amplitude*(cos(k*u)-1)/k^3. Its third derivative has fixed
    # sup norm; its shift by a is zero and the b-step amplitude is exact.
    k = 2*pi*n/a
    residual = 2*amplitude*abs(sin(pi*(n*b/a - round(n*b/a))))/k**3
    acceleration = amplitude/k
    return residual, acceleration


def main():
    a, b = 1., (1+sqrt(5))/2
    shift, t = .2, 1.
    for length in (a, b):
        end = shifted_return(t, length, shift)
        assert abs((end-shift)/(t-shift) - exp(length)) < 1e-14
        print(f"path {length:.6f}: receipt offset {end-exp(length)*t:.6f}, redshift factor {exp(length):.6f}")
    ab = shifted_return(shifted_return(t, a, shift), b, shift)
    ba = shifted_return(shifted_return(t, b, shift), a, shift)
    assert abs(ab - ba) < 1e-13
    for n in (13, 55, 233, 987):
        error, acceleration = ripple(n, a, b, .1)
        print(f"n={n}, max log redshift error {error:.8g}, |acceleration| {acceleration:.8g}, "
              f"ratio to fourth root {acceleration/error**.25:.8f}")


if __name__ == "__main__":
    main()
