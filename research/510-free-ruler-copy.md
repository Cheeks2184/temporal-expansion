# 510 · A canonical scalar can copy all positive-redshift distance shapes above a gap

**LV3/O1.** [Question 181c3aa](../predictions/annular-ruler-degeneracy.md). On the ideal late flat dust model of [508](508-annular-canonical-transfer.md), let 0<b<B be finite. Require identical radial and transverse BAO functions throughout [b,B] and both local launch ratios. This is stronger than matching the 13 effective distances of [509](509-canonical-bao.md). Compare [dark fluid degeneracy](https://arxiv.org/abs/0908.3197) and [low-redshift transitions](https://arxiv.org/abs/2002.11707). Here the potential is reconstructed, smooth, and allowed to be negative. No bound on its derivatives is assumed.

## The two conditions

Write U=1+z, D=(1−m)/√(y+d U⁻⁶), E²=mU³+D and L²=m*/m>1. Choose the scalar model's dimensionless ruler amplitude A*=LA. Above b require E*=LE. Then m*U³ cancels the rescaled dust and the required scalar density is R=L²D. It is positive with strictly positive derivative on any finite interval. The transverse condition reduces to one integral

    ∫₀ᵇ [(m*U³+ρφ)^(−1/2) − (m*U³+R)^(−1/2)] dz = 0.

Local matching requires ρφ(0)=1−m*, below R(0) by L²−1. Merely interpolating from below cannot give the integral equality.

## Constructive existence

Near zero use r=E²−m*U³. Its derivative is positive by 508. For sufficiently small δ<b/4 use r to δ, then interpolate to R on [δ,2δ] by ρ₀=(1−s)r+sR with s a smooth monotone cutoff flat at both ends. Use R thereafter. Since R−r=(L²−1)E²>0, both the convex derivative terms and the cutoff term preserve strict increase. The integral is strictly positive and O(δ) since the discrepancy has support in [0,2δ] and both Hubble rates are bounded away from zero.

Choose a smooth nonzero nonnegative bump f supported inside (b/2,b). For some fixed η>0, R′>η|f′| throughout its support by compactness. Add α f to ρ₀ with 0≤α≤η. This preserves positive derivative and makes a strictly decreasing contribution to the integral, independent of δ. At η this contribution is strictly negative, so for sufficiently small δ the combined integral has a unique zero in α. This gives ρφ. Take q²=Uρφ′/3 and reconstruct φ and V as in 509. The field is smooth and monotone on the compact interval. All launch derivatives agree with the local copy. Above b the radial distances agree in ruler units and integrating adds no offset. The volume distances consequently agree too. This works for any fixed positive b, not one common history for every b tending to zero.

For an identical dimensionless ruler, radial equality instead forces E*=E throughout the band. Any open subinterval above the threshold redshift in 508 is then impossible. This argument about continuous functions alone does not exclude matching isolated points.

## Physical cost

The thin transition can have large pressure. Somewhere below b,

    max(q²) ≥ [R(b)−(1−m*)]/[3 ln(1+b)] > (L²−1)/[3 ln(1+b)]

by integrating conservation. In particular V≥0 requires ρφ′≤6ρφ/U, hence (1+b)⁶≥R(b)/(1−m*). These bounds apply to this chosen rescaling. A smooth finite potential on a compact field interval can be extended outside it, but stability, cutoff, growth and calibration through that transition need separate tests. Rapid evolution may invalidate an effective-redshift interpretation if the survey window reaches into the transition.

**Judgments.** Conditional proved-math supporting corollary. The [independent review](../reviews/2026-12-11-transfer/positive-gap.md) also gives a discrete fixed-amplitude obstruction. At z=2.33 the required scalar densities would be −0.17131 and 0.59354, below their respective present values 0.66738 and 0.69562. Conservation forbids this even at that one radial point. With the chosen free ruler, the compressed likelihood is identical to the rolling one at corresponding scales. Predictive scores tie on that domain by construction. This is an existence result requiring dust redistribution, free calibration, a gap, a chosen cutoff and bump, and exact tuning of one integral in a reconstructed function. It offers no explanatory saving over the constrained clock with its geometric law and scales. It does not establish a physical sound horizon, identical early transfers, or a locally viable field.
