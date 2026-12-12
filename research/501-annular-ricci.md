# 501 · A freely falling pressure contrast from two focusing measurements

**LV2/P3.** [Registration e27bd11](../predictions/annular-ricci.md). Can the [500](500-tidal-clock-compression.md) density contrast be isolated without subtracting the ordinary mass? Use pressureless dust, the rolling material, and Einstein gravity as in [499](499-expanding-compensated-annulus.md). Compare two marked dust geodesics at equal elapsed proper time τ from the initial slice. Assume ideal local curvature reconstruction, as in [Obukhov and Puetzfeld](https://arxiv.org/abs/1811.10474). This protocol requires a preparation and later exchange of records. It describes no currently calibrated astronomical estimator.

## Frame and time

For unit dust four-velocity U let J=Ric(U,U). Choose a spatial orthonormal triad eᵢ in its frame and take B to be the mean of Ric(k,k) over the six future null vectors k=U±eᵢ with −k·U=1. The relative acceleration trace is −J. In the twist-free optical equation D″=−[Ric(k,k)/2+|σ_opt|²]D, B/2 is the directional average of the Ricci coefficient. A finite beam with nonzero shear requires a separate optical treatment. Opposite directions remove the flux and the three axes take the spatial trace. Thus B=(4J+R)/3, where R is spacetime scalar curvature. Einstein gravity gives the exact identities

    ρ_U = M²(3B/2−J),      p_U = M²(J−B/2),

where p_U is a third of the spatial stress trace in the dust frame. In flat FLRW, J=−3(Ḣ+H²), B=−2Ḣ and the expressions recover 3M²H² and −M²(2Ḣ+3H²). The timelike trace alone mixes energy and pressure. Dust stress has exactly zero spatial trace in its own frame, regardless of the local density.

On the open plateau the spatial variation of ln N starts at order τ⁴. Thus the clock acceleration is O(τ⁴) on smooth interior neighborhoods, the dust tilt relative to the normal is O(τ⁵) and its coordinate drift in transported coordinates is O(τ⁶). The dark pressure boost is O(τ¹⁰). The difference in material clock values at equal dust proper time is O(τ⁵), since the inverse lapses first differ at fourth order. Consequently the uniform λ on common leaves contributes no difference before order five. No fixed coordinate synchronization is used away from the launch.

Write Z=ΔT τ⁴/12 with ΔT=6m₀²(R₁⁻⁶−R₂⁻⁶) nonzero. By 500, Δρd=Fd Z+O(τ⁵) and hence Δpd=c_d² Fd Z+O(τ⁵) at fixed leading multiplier. The geodesic dust has Δρb=ρ̄b Z+O(τ⁵) by its continuity law, since its relative flux divergence is O(τ⁵). Therefore

    lim Δ(J−B/2) / Δ(3B/2−J) = c_d² Fd / (ρ̄b+Fd).

The limit is a ratio of fourth derivatives. It is not the dark sound speed alone. The numerator vanishes exactly for dust plus a constant vacuum density. The denominator is nonzero at leading order for positive dust density and unequal tides. Additional cold dust at a different velocity has positive spatial trace in the chosen frame and can spoil the null.

## Scale and limits

At the two rounded rolling coordinates from [402](402-lensing-velocity-comparison.md), take ρ̄b/ρcrit=Ωm, c_d²=y₀ and Fd/ρcrit=(1−Ωm)(1−y₀). The [calculation](../experiments/annular_ricci.py) gives 0.244150 for the shared calibration and 0.132353 for the split calibration. The two constant-vacuum comparators give zero. These numbers divide two quantities vanishing as τ⁴. The absolute pressure differences are only 0.107441 and 0.046430 times ρcrit Z at leading order. Any differential ordinary stress of that size can imitate the numerator. A mismatch δτ of elapsed times contributes approximately ṗ δτ, which must be small compared with c_d² Fd |Z| for the rolling inference. Independent gradients at launch can dominate the fourth-order signal. Pressure calibration, velocity alignment and an expansion remainder bound are prerequisites for any finite experiment.

**Judgments.** Conditional proved-math with computed examples after [independent review](../reviews/2026-12-11-transfer/annular-ricci.md). This is a differential prediction at imposed initial data. It supplies no observed agreement, prospective win or additional explanatory reduction. Both models use the same preparation and measurement rules. GR with the same material reproduces the ratio. Test robustness against a separately conserved component with ordinary pressure and derive a finite-duration remainder before designing an observational comparison.
