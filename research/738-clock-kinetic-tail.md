# 738 · When can free streaming replace a fading collision rate?

**LV2/P1.** [Protocol 80b0efb](../predictions/clock-kinetic-tail.md). Use [733](733-clock-kinetic-projection.md)'s massless equilibrium, entropy projection and passive clock. In radiation domination with fixed thermal content, a physical rate proportional to T⁵ divided by H scales as a⁻³. This motivates the exponent only. [Oldengott, Rampf and Wong](https://arxiv.org/abs/1409.1577) derive momentum-dependent scattering hierarchies. No weak-interaction normalization is inferred here.

Let u be the launch value of x=kη, 0<u≤7·10⁻⁶. Compare the normalized regular collisionless solution with either the reset of 733 or its regular solution for arbitrary admissible earlier dissipation. From u onwards impose −λA, 0≤λ≤(u/x)³ per log expansion. A is nonnegative self-adjoint on Q space. Require ‖Av‖≤‖v‖ on the entire thermal subspace of higher multipoles (included in the domain), with no bound elsewhere. This makes rate normalization explicit. All differences below subtract the collisionless reference.

## Past uncertainty

Set Y=√(9/8) H/x² and h=Φ−Z. Up to .001 the regular solutions of 733 have |Z+1|≤.2x², |Z′|≤.264x² and L=‖(h,Y)‖≤.355. Improve this by centering at (1/4,0). For radius R about this center and p=h−1/4, skew cancellation and dissipation give

    (R²)′/2 ≤ −2R²−|p|²+(.25+.464x²)|p|+√1.6 R/4.

The last term comes from the quadrupole forced by the center. On R=.2 the right side is negative even replacing the two p terms by (.250001)²/4. This bounds the regular branch by .2. For example the same inequality on the whole region R≥.2 is bounded above by a negative constant, incompatible with boundedness into the past if this region were reached.

For the collisionless reference the stationary center at x=0 has h₀=1/3.8 and ‖Y₀‖=√.4/3.8 by [732](732-clock-curvature-substitution.md). Its distance from (1/4,0) is below .168. The actual pair is within .12x of this stationary center through .001 by that note's damped estimate. In particular ‖Y‖<.167 there. At launch the difference norm X=‖(x²ΔΦ,x²ΔY)‖ thus satisfies X(u)<.369u², including |ΔZ(u)|≤.4u². For the reset use h=Y=0 directly against the reference, giving less than .313u². In both cases |ΔV|,|ΔI|≤2u² initially by [731](731-clock-curvature-opacity.md).

## The cost of changing the operator

The collisionless H remains purely thermal in ℓ≥2 by projected streaming from E₂. In the difference equation keep −λA on the difference and treat −λA H_ref as a source. This split is important when the collision operator is unbounded. Spectral truncation as in 733 preserves the bound on that source. Thus

    D⁺X ≤ 2.37 x² |ΔZ| + λ x² ‖Y_ref‖.

On the full interval through one, L_ref≤.7. Indeed at this bootstrap value integration gives sup |Z|≤1+(sup |Z|+√2.6·.7)/12<1.20 after solving, and |Z′|<.39. At the L face the energy derivative divided by two is bounded by −2(.7)²+1.59²/4<0. Hence the total extra cost integrated in log x is below

    u³[.167/u+.7/.001] ≤ .1719u².

With U=(7·10⁻⁶)² bootstrap X≤.55u²+4Ux². Integrating Z as in [729](729-clock-curvature-streaming.md) gives

    sup |ΔZ| ≤ [.4+.27(.55·11.88+2)]U < 2.71U.

Since .369+.1719<.55 and 2.37·2.71/2<4 the bound closes. The dark rows have forcing below 1.23U and 7.27U respectively, by x²|Δw|≤x²|ΔZ|+X. The box |ΔV|,|ΔI|≤6U is invariant. Throughout 10000u≤x≤1 both potential errors are below √2.6(.55·10⁻⁸+4U)<9.19·10⁻⁹, velocity error below 5.84·10⁻⁹ and both dark errors below 3·10⁻¹⁰ per unit seed.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-kinetic-tail.md). A different earlier law need not spoil linear transfer if the subsequent thermal forcing falls sufficiently fast. The persistent g=2 law still gives 732's failure. This does not calibrate decoupling, describe entropy release or prove nonlinear matching. GR with identical radiation reproduces the metric result, and identical passive matter reproduces the dark readings. No empirical validation, predictive gain or explanatory economy follows.
