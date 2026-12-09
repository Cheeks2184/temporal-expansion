"""Initial wavelength response for the compact plane compression, in sample units."""
from math import cos, fsum, isclose, pi, sin, sqrt


def sinusoid(phase):
    return cos(phase), -sin(phase), -cos(phase)


def response(mode, count=1024, profile=sinusoid):
    # Fixed A=b=M=s_mean=1, radiation E=3 and Q/V=2.
    def mean(values):
        return fsum(values)/count

    q = float(mode)  # proper x period 2π
    phase = [2*pi*mode*i/count for i in range(count)]
    samples = [profile(x) for x in phase]
    s = [1+.12*value for value, _, _ in samples]
    lapse = [sqrt(1+v*v) for v in s]
    multiplier = -2/mean(n*n/v for n, v in zip(lapse, s))
    rho = [-multiplier*n/v for n, v in zip(lapse, s)]
    mean_density = mean(rho)
    hubble = sqrt((3+mean_density)/3)
    trace = [3*hubble + (r-mean_density)/(2*hubble) for r in rho]
    denom = mean(v*n*n for v, n in zip(s, lapse))
    rate = -2*mean(v*n*t for v, n, t in zip(s, lapse, trace))/denom
    direct, by_parts, total, momentum_xx = [], [], [], []
    for (_, first, second), v, n, r, t in zip(samples, s, lapse, rho, trace):
        ds = .12*q*first
        dds = .12*q*q*second
        grad = v*ds/n
        laplacian = ds*ds/n**3 + v*dds/n
        direct.append(2*v*n*laplacian)
        by_parts.append(-2*(v+n*n/v)*grad**2)
        pressure = multiplier*v/n
        normal_ricci = (r+3*pressure)/2 + 3
        eigen_x = t-2*hubble
        momentum_xx.append(t-eigen_x)
        assert isclose(3*hubble**2+2*hubble*(eigen_x-hubble), r+3)
        trace_dot = laplacian - n*(eigen_x**2+2*hubble**2+normal_ricci)
        n_dot = v*v*(n*rate+t)
        measure_rate = n*n*rate+2*n*t
        total.append(v*(measure_rate**2+(2*n*rate+2*t)*n_dot+2*n*trace_dot))

    # The only x derivative in the momentum constraint acts on this entry.
    # The xy and xz entries vanish identically for the diagonal data.
    assert all(isclose(value, 2*hubble, rel_tol=1e-13) for value in momentum_xx)
    assert isclose(mean(direct), mean(by_parts), rel_tol=1e-12)
    return mean(total), mean(by_parts), denom, rate


def main():
    base, gradient, denom, rate = response(1)
    for mode in (2, 3):
        total, _, denominator, other_rate = response(mode)
        assert isclose(denom, denominator) and isclose(rate, other_rate)
        difference = total-base
        assert isclose(difference, (mode**2-1)*gradient, rel_tol=1e-11)
        print("mode", mode, "minus fundamental, I''/V", difference,
              "required log-rate derivative difference", -difference/denom)


if __name__ == "__main__":
    main()
