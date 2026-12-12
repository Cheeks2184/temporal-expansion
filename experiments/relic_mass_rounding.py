"""Instantaneous thermal launch in units of the common temperature."""
import mpmath as mp


def compute(digits):
    with mp.workdps(digits):
        mu = mp.mpf('0.06') / 3000000

        def f(x):
            return 1/(1+mp.exp(x))

        def energy(x):
            return mp.sqrt(x*x+mu*mu)

        def shift(power):
            def weight(x):
                return x*x*energy(x)**power

            # The difference is tiny. Integrate it before normalizing.
            grid = [0, mu, mp.sqrt(mu), 1, 10, mp.inf]
            diff = mp.quad(lambda x: weight(x)*(f(energy(x))-f(x)), grid)
            base = mp.quad(lambda x: weight(x)*f(x), grid)
            return diff/base

        number, rho = shift(0), shift(1)
        leading = [-mu**2*mp.log(2)/(3*mp.zeta(3)), -10*mu**2/(7*mp.pi**2)]
        for actual, expected in zip([number, rho], leading):
            if abs(actual/expected-1) > mp.mpf('1e-12'):
                raise ArithmeticError("leading mass correction mismatch")
        return number, rho, (rho-number)/(1+number), mp.expm1(mu)/2


if __name__ == "__main__":
    with mp.workdps(60):
        low, high = compute(40), compute(60)
        for a, b in zip(low, high):
            print(mp.nstr(b, 22))
            if abs(a/b-1) > mp.mpf('1e-20'):
                raise ArithmeticError("precision mismatch")
