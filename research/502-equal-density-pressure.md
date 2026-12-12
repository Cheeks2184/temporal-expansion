# 502 · Does ordinary pressure survive an equal-density comparison?

**LV2/P3.** [Registration 861007b](../predictions/annular-equal-density.md). The pressure statistic of [501](501-annular-ricci.md) responds to ordinary pressure as well as rolling stress. Use a different choice of comparison events. This is a local version of the familiar nonadiabatic pressure construction in [Malik and Wands](https://arxiv.org/abs/0809.4944), evaluated on the particular nonlinear initial data of [499](499-expanding-compensated-annulus.md).

Allow finitely many additional initially comoving barotropic perfect fluids, each separately conserved, initially spatially uniform, with positive enthalpy Fᵢ and smooth finite slope cᵢ²=dpᵢ/dρᵢ. Count dust among them with cᵢ²=0. Adjust H to include their uniform energy densities. Keep the calibrated rolling clock, positive expansion θ=3H and conserved dust markers. Include an optional constant vacuum term. Denote F=Fd+ΣFᵢ, y=−pd/ρd initially and Z=ΔT τ⁴/12 as in 501. Use the dust-frame density and pressure reconstructed from J,B, with Δ meaning first worldline minus second.

## Equal elapsed times

The fourth-order compression is common. In a dust proper-time frame, initial relative velocities and pressure gradients vanish throughout the annulus. Induct on orders through three. Spatial constancy of the density coefficients through order j implies pressure forces spatially zero through j for barotropes. Relative velocities then vanish through j+1. The clock lapse obeys the same spatial constancy through order three by [500](500-tidal-clock-compression.md). Continuity therefore reduces to the common expansion through the orders used. Raychaudhuri has uniform Ricci derivatives through order two and the nonuniform third expansion derivative −2ΔT. Hence at equal τ

    Δρ = F Z + O(τ⁵),       Δp = (y Fd + Σ cᵢ² Fᵢ) Z + O(τ⁵).

On the launch slice the time derivatives are ρ̇=−θF and ṗ=θ(3y Fd−Σ cᵢ² Fᵢ). The latter uses the physical winding constraint, not an independently specified pressure history. For uniform s,N,θ, [490](490-entropy-tangency.md) gives n ln|λ|=−2(1−y)θ. With pdρd=−λ²/b², n ln ρd=−(1−y)θ implies n pd=3y Fd θ. This difference between the time slope and rest pressure response is essential.

## Match events by local total density

For the first worldline at τ locate the second at τ+δτ with the same total energy density. This exists uniquely near launch because ρ̇≠0. Then δτ=Δρ/ρ̇+O(τ⁵)=−Z/θ+O(τ⁵). Evaluate the pressure at those events and normalize by the *original equal-time* density difference:

    Δp_equal = Δp − (ṗ/ρ̇) Δρ + O(τ⁵) = 4y Fd Z + O(τ⁵),
    lim Δp_equal / Δρ = 4y Fd/F.

All independent barotropic pressure contributions cancel in the numerator. Ordinary enthalpy dilutes the ratio. A constant vacuum with only such ordinary components has zero leading coefficient. This does not require pressures at equal density to agree exactly away from launch. With only dust and the cosmological component at the rounded 501 points the ratios are 0.976599 and 0.529412. The ratio compares different pairs of events and is not a characteristic speed.

**Failure tests.** At θ=0 this choice of density clock can fail. An event timing error η adds pressure error of leading magnitude |ṗη| where ṗ≠0. It must be small relative to |4y Fd Z|. More fundamentally, another material with independently evolving pressure can contribute (c_rest²−ṗᵢ/ρ̇ᵢ)Fᵢ to the coefficient if its equal-time response is c_rest²Fᵢ Z. An explicit degeneracy is the [local scalar with a prescribed multiplier history](175-compact-scalar-lift.md) chosen to agree with this solution. It reproduces both pressure slopes on the interval without predicting the global feedback. The construction therefore tests a class of stress laws, not the geometric origin of one law.

**Judgments.** Conditional proved-math supporting corollary after [independent review](../reviews/2026-12-11-transfer/equal-density-pressure.md). This is a short-time contrast in an ideal measurement protocol. It uses initial uniformity, a common slice and calibrated focusing, and supplies no actual likelihood or comparative win. No independent input is removed from the identical-material GR comparison. Check whether directional stress from a free-streaming population changes the leading pressure power or coefficient.

The reviewer gives a second degeneracy. A canonical scalar with initial velocity q, q²=Fd, potential value (ρd−pd)/2 and slope −2yθq gives the same equal-density ratio. Its equal-time pressure response at that fixed component partition differs by (1−y)Fd Z. This example supplies an adjustable slope.
