"""Two translated frequency words in a synthetic, exactly anchored FLRW history."""
from math import log
from .coordinated_returns import A, B, PERIOD, phase


def history(y):
    # P(y)=B_clock(y)-y has a calibrated cubic germ and vanishes at each
    # fixed anchor. Its derivative determines g=1+P'. A small factor keeps g>0.
    v = (y - A) * (y - B) * (y - PERIOD)
    dv = (y - B) * (y - PERIOD) + (y - A) * (y - PERIOD) + (y - A) * (y - B)
    return y + .002 * y**3 * v, 1 + .002 * (3 * y*y * v + y**3 * dv)


def true_edge(e, length):
    target = history(e)[0] + length
    low, high = e, PERIOD
    for _ in range(54):
        mid = (low + high) / 2
        if history(mid)[0] < target:
            low = mid
        else:
            high = mid
    y = (low + high) / 2
    shift = y - e - length
    f = shift + log(history(e)[1]) - log(history(y)[1])
    correction = shift - log(history(y)[1]) + log(history(e + length)[1])
    return f, correction, shift


def main():
    g_second = -.012 * A * B * PERIOD
    for q in (21, 144):
        path = [phase(i) for i in range(q + 1)]
        eta = path[-1]
        k = (PERIOD - max(path)) / 2
        assert 0 < eta < .1 and k > 0
        terms = []
        largest_shift = 0.
        for x, y in zip(path, path[1:]):
            e, length, sign = (x, A, 1) if x < y else (y, B, -1)
            f0, j0, d0 = true_edge(e, length)
            f1, j1, d1 = true_edge(e + k, length)
            terms.append(sign * ((j1 - j0) - (f1 - f0)))
            largest_shift = max(largest_shift, abs(d0), abs(d1))
        # The correction is computed here ONLY to audit the analytic identity.
        mix = log(history(eta + k)[1]) - log(history(eta)[1]) - log(history(k)[1])
        assert abs(sum(terms) - mix) < 2e-13
        print(f"q={q}, shift={k:.8f}, displacement={eta:.8f}, "
              f"mixed slope={mix/(eta*k):.8f}, event g''={g_second:.8f}, "
              f"largest unobserved reception shift={largest_shift:.6f}")


if __name__ == "__main__":
    main()
