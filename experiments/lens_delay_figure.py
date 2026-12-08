"""Plot the measured ratios and the certified delay components."""
import json
from datetime import date
import matplotlib.pyplot as plt

from experiments.lens_delay_set import feasible_regions
from experiments.ptb_clock import DATA


if __name__ == '__main__':
    rows = json.loads((DATA / 'b0218-vlba.json').read_text())['rows']
    dates = [date.fromisoformat(r[0]) for r in rows]
    days = [(d-dates[0]).days for d in dates]
    fig, (obs, feasible) = plt.subplots(2, 1, figsize=(8, 4.8), layout='constrained',
                                        gridspec_kw={'height_ratios': [1.4, 1]})
    obs.scatter(days, [r[1]/r[3] for r in rows], color='#254b60', s=26)
    obs.set(xlabel='Observing day since 24 September 2012', ylabel='A/B flux ratio',
            title='Resolved 22 GHz fluxes of B0218+357')
    feasible.set(title='Compatible delays at the minimum log-flux rate',
                 xlabel='Image delay (observer days)', xlim=(0, 50), ylim=(-.5, .8),
                 yticks=[], xticks=[0, 10, 20, 30, 40, 50])
    for lower, upper in feasible_regions()[1]:
        right = min(upper, 48)
        feasible.plot([lower, right], [0, 0], color='#267469', lw=9, solid_capstyle='butt')
    feasible.annotate('', (49.5, 0), (47, 0),
                      arrowprops={'arrowstyle': '-|>', 'color': '#267469', 'lw': 2})
    feasible.annotate('11.30 and 11.46 days', (11.38, .04), (14, .48), ha='left',
                      arrowprops={'arrowstyle': '->', 'color': '#475766'})
    feasible.annotate('37-day gap', (37, .04), (38, .42), ha='left',
                      arrowprops={'arrowstyle': '->', 'color': '#475766'})
    for ax in (obs, feasible):
        ax.spines[['top', 'right']].set_visible(False)
    feasible.spines['left'].set_visible(False)
    fig.savefig(DATA.parent / 'research' / 'lens-delay-set.png', dpi=150)
