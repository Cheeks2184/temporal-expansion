"""Compare published products at matched ordinal epochs."""
from pathlib import Path

import matplotlib.pyplot as plt
from experiments.bc214_products import load


def main():
    dates, table, _, figure, _, _ = load()
    x = [d-dates[0] for d in dates]
    fig, ax = plt.subplots(figsize=(8.5, 3.7), layout="constrained")
    ax.vlines(x, [float(min(a,b)) for a,b in zip(table,figure)],
              [float(max(a,b)) for a,b in zip(table,figure)], color='#777777', lw=1.7)
    ax.plot(x, list(map(float, table)), 'o', color='#126878', ms=7, label='Table 1 · A / B')
    ax.plot(x, list(map(float, figure)), 'x', color='#ad452b', ms=8, mew=1.8,
            label='Figure 5 · plotted center')
    ax.set(xlabel='Days since 24 September 2012 on the printed table dates',
           ylabel='Radio image flux ratio A / B', title='Two published reductions of the same sixteen radio epochs')
    ax.spines[['top', 'right']].set_visible(False)
    ax.legend(frameon=False, ncol=2, loc='upper left')
    ax.grid(axis='y', alpha=.2)
    fig.savefig(Path(__file__).resolve().parents[1] / 'research' / 'bc214-products.png', dpi=150)


if __name__ == '__main__':
    main()
