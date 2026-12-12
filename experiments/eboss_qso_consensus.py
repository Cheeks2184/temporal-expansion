"""A fixed-direction witness against covariance ordering for DR16 total errors."""
from fractions import Fraction as F


def quadratic(entries):
    # Upper triangle by rows. Double each off-diagonal.
    x, y = F(9, 100), F(12, 100)
    return sum(w*F(c) for w, c in zip((x*x, 2*x*y, 2*x, y*y, 2*y, 1),
                                       entries.split(), strict=True))


def run():
    for radius, config, combined in [
        (8, '.7709 -.05656 .01750 .2640 -.006204 .002308',
         '.62274104 .01424418 .0225684 .21952648 -.00731532 .00201957'),
        (12, '.7709 -.05656 .01733 .2640 -.006145 .002227',
         '.6227 .01424 .02235 .2195 -.007246 .001958'),
    ]:
        # Conservatively round even the more precise consensus to the
        # same half-unit allowances as the configuration estimate.
        error = 2*quadratic('.00005 .000005 .000005 .00005 .0000005 .0000005')
        a, b = quadratic(config), quadratic(combined)
        print(radius, float(a), float(b), float(a-b), float(error), float(a-b+error))
        assert a-b+error < 0


if __name__ == '__main__':
    run()
