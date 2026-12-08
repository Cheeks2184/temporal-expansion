"""Vacuum noise and front contrast for a compact chiral current receiver, c=hbar=1."""
import math


def midpoint_integral(function, low, high, bins):
    width = (high - low) / bins
    return width * math.fsum(function(low + (i + .5) * width) for i in range(bins))


def tent(x, half_width):
    return max(0., 1 - abs(x / half_width - 1))


def projection_norm(length, overlap, half_width):
    # Incoming source covers [overlap-length, overlap] in receiver coordinates.
    lo = overlap - length
    nodes = sorted({lo, overlap, *(p for p in (0., half_width, 2*half_width) if lo < p < overlap)})
    first, second = [], []
    for left, right in zip(nodes, nodes[1:]):
        x, y = tent(left, half_width), tent(right, half_width)
        first.append((right-left) * (x+y) / 2)
        second.append((right-left) * (x*x + x*y + y*y) / 3)
    return math.sqrt(max(0., math.fsum(second) - math.fsum(first)**2 / length))


def main():
    # The positive tail past K is bounded by 1/(2 K²) before dividing by pi.
    cutoff = 200 * math.pi
    integral = midpoint_integral(lambda u: math.sin(u)**4/u**3, 0., cutoff, 200000)
    variance = math.log(2) / math.pi
    assert abs(integral - math.log(2)) < 2e-6
    print(f'tent vacuum variance {variance:.9f}, finite Fourier integral / pi {integral/math.pi:.9f}')
    length, energy = 1., 1.
    for overlap in (0., .01, .04):
        fixed = projection_norm(length, overlap, .5)
        exact = math.sqrt(overlap**3 / (3*.5**2) - overlap**4 / (4*.5**2*length))
        assert math.isclose(fixed, exact, abs_tol=1e-14)
        tuned = projection_norm(length, overlap, overlap/2) if overlap else 0.
        assert math.isclose(tuned**2, overlap/3 - overlap**2/(4*length), abs_tol=1e-14)
        factor = math.sqrt(energy / (2*variance))
        print(f'overlap {overlap:.2f}, fixed tent contrast {math.erf(fixed*factor):.7f}, '
              f'width-matched contrast {math.erf(tuned*factor):.7f}')


if __name__ == '__main__':
    main()
