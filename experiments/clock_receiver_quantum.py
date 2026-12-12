"""One-shot local momentum bound. Rounded benchmark inputs from note 534."""
from decimal import Decimal as D, localcontext


def excess(x, filling):
    # Report excess above chance before capping. Keep very small values.
    with localcontext() as ctx:
        ctx.prec = 60
        ratio = D('2.435e27') / D('1.44e-33')
        n = 3 * ratio**2 * x**4 / 2
        impulse = D('3.1') * D(6).sqrt() * ratio * x**6 * filling
        return impulse * (n.sqrt() + (n + 1 / D(2).sqrt()).sqrt()) / 2


if __name__ == '__main__':
    for x in (D('1e-16'), D('1e-12')):
        for filling in (D(1), x**3):
            e = excess(x, filling)
            print(x, filling, f'{e:.10E}', 'excludes .99' if e < D('.49') else 'inconclusive')
