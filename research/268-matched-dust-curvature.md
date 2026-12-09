# Can radial curvature cancel in a compensated dust ball?

**LV1/D47.** The [dust-volume reviewer](../reviews/2026-12-09-transfer/reacting-sound-and-dust-volumes.md) proposed replacing the separate regions of [note 266](266-dust-volume-moments.md) with an exact curved interior smoothly joined to flat dust. Test the first early-time curvature coefficient with zero exterior curvature, allowing the interior curvature to change sign arbitrarily. A nonflat profile with zero coefficient would survive this necessary exact-history condition. The physical observable being compared is comoving proper volume versus dust age; observed photon distances are separate. [Exact Swiss-cheese construction](https://arxiv.org/abs/0708.3622) · [Exact LTB averages](https://arxiv.org/abs/1102.2663)

## A boundary condition fixes a sign

Take irrotational Lemaître–Tolman–Bondi dust with Λ=0 and simultaneous bang at t=0. Let μ=2GM denote the Misner–Sharp mass in length units, with c=1, and let E be the shell energy. Use the mass coordinate μ=q r³, q>0, a regular nonvacuum center, E=r²e(r) with bounded smooth e on [0,R_b], and 1+2E>0. Select the regular post-bang branch before the first shell crossing or focusing singularity with R_r>0. Impose E(R_b)=0, matching enclosed mass and bang time to the flat dust exterior at a comoving boundary; one can take e smoothly zero near the boundary for an explicitly smooth match. The sign proof uses only the vanishing boundary value. Fixed proper-volume weights are determined by the geometry:

    Ṙ²=μ/R+2E,     V_D=(4π/3) ∫₀ᴿᵇ ∂ᵣ(R³) dr / √(1+2E).

R/r solves the regional equation of note 266 with coefficients q and 2e(r). Its early expansion is analytic in t^(2/3) after the leading power. The inverse dust age integral has a convergent expansion near zero uniformly for bounded e, and its derivative with respect to e has the same property on a smaller common neighborhood. Bounded e′ therefore allows the radial derivative under the integral with a uniform remainder. With b_r=(9μ/4)^(1/3),

    R³ = (9μ/4)t² [1+(3/5)(2E b_r/μ)t^(2/3)+O(t^(4/3))].

The coefficient of t^(8/3) in V_D is a *positive* constant independent of the profile times I=∫ (μ^(1/3) E)′ dr/√(1+2E), where prime denotes ∂ᵣ. The leading t² coefficient is positive. Two integrations by parts evaluate the sign exactly. Define

    F(E) = ∫₀ᴱ s ds/(1+2s)^(3/2)
         = [√(1+2E)+1/√(1+2E)−2]/2 ≥ 0.

Both boundary terms vanish since E vanishes at each end. The first integration gives I=∫ μ^(1/3) E E′ dr/(1+2E)^(3/2). The second gives I=−∫ F(E) d(μ^(1/3)). Thus I<0 for every smooth profile nonzero anywhere in the interior. Radial gradients may change sign; increasing mass and the boundary determine the integrated sign. A flat exterior volume in a fixed comoving region adds only a t² term.

The flat restricted target with ordinary dust alone has V/t²=constant+O(t²) at its bang, while a curved matched ball has a strictly negative relative t^(2/3) coefficient. If the two volumes coincide on an open interval of this connected regular epoch, proper-time analyticity and positivity align their bang times as in note 266. At interior proper times, R/r and its radial derivative depend analytically on t uniformly over the compact parameter range away from a singularity; the regular acceleration equation also covers turnarounds. Thus a coefficient mismatch at the bang rules out exact equality on that interval. If E vanishes identically, V_D is proportional to t² and still fails the rolling target with positive dark charge. Independent dust masses or volume normalizations do not change the absent power.

**Judgments.** This rules out a geometric origin of the exact restricted dust-subfamily history from this class of compensated volumes. The local and averaged geometries, their foliation and the boundary are physically specified. Selection of the mass profile up to radial gauge, curvature function, bang-time law, observer congruence, zero vacuum and domain are common inputs in a fair GR comparison. Neither a new cosmological clock nor immunity to a matter vacuum threshold follows. The argument does not bound finite-redshift errors or the effect on null geodesics. A non-simultaneous bang, nonflat exterior, more general spacetime, or a different physical observer or volume prescription needs a separate calculation.

The [reviewer's boundary counterexample](../reviews/2026-12-09-transfer/lensed-candle-matched-dust-and-publication.md) is an open homogeneous dust patch with positive E continuing to its edge. Its first correction is positive. The vanishing shell energy at the matched boundary is indispensable to the signed conclusion.
