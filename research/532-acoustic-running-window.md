# 532 · Can the growing bulk logarithm invalidate the late derivative window?

**LV2/P4.** [Registration 2d18816](../predictions/acoustic-running-window.md). Use spatially flat tree GR with separately conserved radiation, dust and the rolling component of [530](530-expanding-clock-hessian.md), no additional vacuum, H>0. Use the [531](531-acoustic-lapse-variation.md) projected local scale derivative only. Compare with the frozen quadrupole convention of [165](165-restricted-early-interactions.md), E₂⁴=30πρ c⁵ for rolling density ρ. This is a conditional check on the coexistence of two diagnostics. The hierarchy H/E₂≤0.01 is supplied. It does not establish weak coupling in every channel.

Write prime for d/d ln a, x=c², u=1+6x, v=5−3x+18x², n=−Ḣ/H², L=v−nu. Let r be the radiation fraction and z=(1−r)y the rolling fraction. Treat x,r,y as independent on the closed unit cube, enclosing all the stated histories. For the mean and variance of component equations of state,

    w=r/3−zx,     V=r/9+zx²−w²,
    n=3(1+w)/2,    n′=−9V/2−3zx′/2,    x′=−6x(1−x).

Indeed each fraction has derivative three times that fraction times the difference between mean and component w. The moving rolling equation of state contributes −zx′ to w′. From the lapse variation the unit-coefficient density in H⁴/c³ units is

    C=3L²/2−(12−9x−3n)uL−6x′L−uL′,
    L′=(36x−3−6n)x′−un′.

The magnitude of the local density change per unit natural log scale, divided by ρ, is therefore

    |C| H⁴/(16π²c³ρ) = 30 |xC| (H/E₂)⁴/(16π).

In particular the negative powers of sound speed in the raw stress are compensated when measured at a fixed fraction of this interaction diagnostic.

## Uniform certificate

The [exact rational replay](../experiments/acoustic_running_window.py) expands xC with degrees (5,2,2) in (x,r,y). For degree d in one variable t, the monomial tⁱ has Bernstein coefficients binom(j,i)/binom(d,i) at indices j=0,…,d by the binomial factorial moment identity. Form products in the three variables. Each basis weight is nonnegative and the weights sum to one. The 54 resulting coefficients have minimum −549/20 and maximum 2601/10. These are enclosing bounds, not fitted extrema. The two controls give C=180 in the radiation limit and −63/8 in the dust limit. Run python -m experiments.acoustic_running_window.

The registered ratio is at most **1.553 × 10⁻⁶** inside the stated hierarchy, below 0.01. In the formal late dust regime E₂ falls as a^(−9/2) while H falls as a^(−3/2). Thus H/E₂ grows as a³ and the assumed hierarchy eventually fails. The extrapolated divergence in 531 cannot by itself establish a large running correction while this hierarchy holds.

**Judgments.** Conditional proved-math supporting corollary with exact arithmetic replay. The input action and state still need a demonstrated band. This result controls neither independent finite matching terms nor other loops, nonlocal stress, state excitations or an arbitrary range of scales. No physical observable should depend on a freely chosen subtraction scale. ΛCDM has no rolling channel and a matched scalar has the same projected coefficient. Neither observation nor explanatory economy is established. The next obstruction is the actual short-wave window when the sound speed becomes small.
