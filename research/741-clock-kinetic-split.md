# 741 · The tilted data leave a radiation entropy perturbation

**LV2/P1 and P2.** [Protocol](../predictions/clock-kinetic-split.md). Differentiate [735](735-clock-curvature-brightness.md)'s launch in the curvature seed at zero clock noise in [728](728-clock-curvature-transient.md)'s linear passive limit. This does not differentiate a finite dark preparation through the entire thermal epoch. The general compensated neutrino density mode has prior art in [Bucher, Moodley and Turok](https://arxiv.org/abs/astro-ph/9904231).

## Which mode is reset?

At launch the scalar time shift to longitudinal gauge vanishes as in 728. The fluid and free population have zero velocity and shear. With unit seed the constraint fixes total radiation contrast c=2u²/3. The initial directional temperature of the free gas is uniform, so its contrast is zero and the fluid has c/(1−f) for f=.40. The difference in fractional densities is invariant under a common time shift since both backgrounds redshift as a⁻⁴. Thus the variable d in [729](729-clock-curvature-streaming.md) is −√(f/(1−f))u²/6 rather than zero. This is an initial condition, without a new fitted amplitude.

Use [733](733-clock-kinetic-projection.md)'s joint entropy norm. In fractional energy coordinates the species weights are f and 1−f by the radial normalization of e. Subtracting the equal temperature reset gives the monopole (−c,fc/(1−f)) with zero total energy and weighted norm √(9/8) c√(f/(1−f))=u²/√3. All other differences vanish. A perfect fluid is represented by keeping only its thermal monopole and dipole and orthogonally compressing streaming onto these plus the full gas space. This gives the perfect Euler rows with no shear. It preserves the common energy and dipole basis and reduces the norm of the quadrupole source and readout. The cross terms still cancel because the same projection occurs in both. In particular the regular estimates of 733 apply to this compression. For the generalization allow collisions satisfying 733 on the retained space and preserving angular order, common to both histories being compared.

## Why the entire entropy norm is too crude

For differences against either the regular branch or the thermal reset write X as in 733. Let J be the same norm with projected monopole and dipole omitted but retaining x²ΔΦ. Bounds for Ψ and Z′ use J since only the quadrupole contributes to slip. At launch X≤.94u² and J≤.36u² by the triangle inequality and 733's L bound. The other differences satisfy |ΔZ|≤.3u² and |ΔV|,|ΔI|≤u². In logarithmic time,

    D⁺X ≤ 2.37 x² |ΔZ|,     D⁺J ≤ 2.37 x² |ΔZ|+xX.

The last term bounds streaming into the high angular space by the full norm. No collision leakage is allowed across that split. The same estimates hold by spectral truncation when the angular subspaces reduce the unbounded operator. For an arbitrary extra complementary monopole of weighted size m u² one may replace .94 by .36+m in the launch estimate only at launch. For arbitrary m compare to the thermal reset alone and multiply its m=1 difference by m by linearity. The independent review gives explicit scaled estimates. The fixed constants below concern only the stated split.

## Error on the growth shell

For U=(7·10⁻⁶)² bootstrap X≤.94u²+7Ux². Using X to bound the metric terms first gives

    |ΔZ|≤[.3+.27(.94·11.88+3.5)]U < 4.27U.

The X derivative integrates to a coefficient at most 2.37·4.27/2<5.07 on Ux², closing the estimate. The full X bound on its own is insufficient for Ψ. Instead

    J≤.36u²+5.07Ux²+.94u²x+(7/3)Ux³.

For 10000u≤x≤1 this gives J/x²≤.36·10⁻⁸+7.41U+.94·7·10⁻¹⁰<4.63·10⁻⁹. Thus both potentials differ by less than 7.47·10⁻⁹, and w by less than 4.85·10⁻⁹. Over the entire interval from launch the dark forcing is bounded by √2.6·7.94U/6 and (4.27+7.94)U. The [729](729-clock-curvature-streaming.md) dark rows point inward at |ΔV|,|ΔI|≤8U since 16>8+2.14 and 72>56+12.21. Both errors remain below 4·10⁻¹⁰.

For the actual free gas plus perfect fluid the relative mode is not erased. Against the thermal reset consider D,d of 729 up to x=10000u≤.07. Then sup |ΔD|≤sup |Δd|+.211 sup X and |Δd−Δd(u)|≤x² sup |ΔD|/6. For this comparison replace U by u² in the bootstrap on that prefix, since ln(10000)<11.88. Thus X≤.975u² there and sup |ΔD|<.35u². The change in d is below .00029u², compared with its initial magnitude above .136u².

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-kinetic-split.md). The actual partition passes the linear diagnostic despite retained relative entropy. This does not control the finite-amplitude departure from the linear solution, a changing plasma or the radiation perturbations of a specific early production model. The radiation calculation is shared with GR and the same passive field reproduces the dark variables. Neither empirical validation, a predictive advantage nor a derivation of the initial partition follows.
