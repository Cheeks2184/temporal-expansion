# Does IMB's independent clock tighten the dispersion constraint?

**Retrospective test.** Retain the [source and detector model](46-burst-window.md) and W=13 s, add the eight IMB candidates from the same supernova, and allow one global omission as a separate sensitivity test. The baseline uses separate unknown clock zeros. A wider or tighter upper endpoint when changing clock precision or incident-energy reconstruction would identify which calibration supplies information. The two IMB reductions refer to the same triggers. Report each separately. The experiment and the historical reconstructions already identify the intersite timing problem. [Bionta et al.](https://doi.org/10.1103/PhysRevLett.58.1494) · [Bratton et al.](https://doi.org/10.1103/PhysRevD.37.3361) · [Kolb et al., Tables 1–2](https://lss.fnal.gov/archive/1987/pub/fermilab-pub-87-074-a.pdf)

## Eliminate a clock offset once

Take each detector's times relative to its first trigger and shift all IMB arrivals by r to put both sets on the Kamiokande clock. For fixed k, each event gives a corrected interval [Lᵢ,Uᵢ]. The window-start interval allowed by a detector d is J_d=[A_d,B_d]=[max Lᵢ−W,min Uᵢ]. Each J must be nonempty. A shared window exists exactly when r belongs to

    [A_K−B_I, B_K−A_I] ∩ [r_min,r_max].

With a free r only the two within-detector conditions survive. With finite calibration limits, impose every within-group ordered-pair inequality and add both cross-group directions, using +r_max for K-left/I-right and −r_min for I-left/K-right in the upper bound on k(lⱼ−hᵢ). This is exact because the allowable r set at each k is one interval. Treating each IMB event as having an independently adjustable minute would destroy its relative timing.

Bionta et al. report better than millisecond relative timing with ±0.05 s absolute time. Kamiokande's reported first time is 07:35:35 UT ±1 minute. The old IMB first time was 07:35:41.37 UT, later refined to 41.374 seconds. Use nominal difference c=6.37 or 6.374 s and the conservative illustrative interval c±60.05 s. These are clock readings, not an emission delay. The benchmark neglects the roughly 0.007 s site-to-site geometric arrival difference. An analysis that infers a subsecond alignment from a model of the burst reuses its event times and imports source physics. [Published time comparison and source-fit assumptions](https://doi.org/10.1140/epjc/s10052-026-16527-w)

## The result changes in the wide energy boxes

Use the original Kamiokande hit cut and inverse-beta reconstructions. For IMB use either Kolb et al. Table 1 incident energies or Bratton et al. Table I antineutrino energies. Their measured charged-particle and inferred incident energies are separate columns. The exact pair constraints give the following upper k in s MeV² for the **published timing allowances**. With floating clocks, the corresponding three-error rows are both unbounded. [Two timestamp and energy versions](../data/sn1987a-imb.json) · [Rational replay](../experiments/burst_network.py)

| Energy treatment | Earlier IMB, all | Earlier IMB, one omission | Revised IMB, all | Revised IMB, one omission |
| --- | ---: | ---: | ---: | ---: |
| Central energies | 270.11 | 709.02 | 270.11 | 709.02 |
| One-error boxes | 1648.61 | 2674.71 | 1648.61 | 2674.71 |
| Three-error boxes | unbounded | unbounded | 30659.56 | 49777.48 |

The first two rows reproduce the Kamiokande-only endpoints. For example, at the all-member one-error endpoint the earlier IMB timestamps need r between −12.803 and −1.789 s. A clock calibration centered on 6.37 s must have halfwidth below 8.159 s to tighten that endpoint. For central energies the crossover is 1.671 s. Artificially fixing both clocks to their nominal UTC values gives 233.02 and 120.38 respectively. This control shows how a spurious improvement could arise.

At three errors the revised IMB and Kamiokande each admit equal energies *within* the individual detector. For a bounded r and finite W, arbitrarily large k also requires a common inverse-energy coordinate across the two detectors. This follows by dividing the pair inequalities by k. Conversely, choosing a common energy suffices here because the k=0 arrival record already fits W for an allowed r. Revised IMB event 4 cannot go below 21 MeV while Kamiokande event 3 cannot exceed 15.05 MeV. These two rows set the finite ceiling. When Kamiokande 3 is omitted, event 12 with upper energy 16.15 MeV takes its place. The earlier, larger IMB energy errors permit overlap. This is conditional identification under hard boxes, with no claimed confidence level.

Bratton et al. quote an additional ±10% scale systematic for the **measured** energy column. As a sensitivity calculation, multiply all *inferred* IMB energies and their box endpoints by one shared gain g in [0.9,1.1]. In the three-error case the cross bounds from the cited IMB high-energy and Kamiokande low-energy rows weaken as g decreases. At g=0.9 the replay gives all-member ceiling 40754.23, or 75369.87 under the most favorable single omission. Finiteness survives because multiple revised IMB lower edges remain above the low-energy Kamiokande upper edges even at this gain. This proxy is not an event reconstruction with the true light-yield, angular response and cross-event covariance. A full calibration likelihood, independently constrained source feature or calibrated interaction channels would change the test. [Bratton Table I facsimile, footnotes b–d](https://indico-sk.icrr.u-tokyo.ac.jp/event/2935/contributions/5249/attachments/5642/6463/02-Svoboda_IMB.pdf#page=20)

The Lean kernel checks the existence of a common window exactly when every ordered pair of nonempty corrected intervals satisfies the crossing inequality. It also checks the algebraic rearrangement used for the dispersion parameter. The independent-box mapping from measured events, the two-clock elimination, coefficient computation and physical interpretation remain separate written or computational results. [Formal theorem](../formalization/Burst.lean)
