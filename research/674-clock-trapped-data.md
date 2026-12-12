# 674 · Compact constraint data with a trapped region and a rolling clock

**LV2/P3.** [Registration 4b39d2d](../predictions/clock-trapped-data.md). Adapt [499](499-expanding-compensated-annulus.md) to nonuniform expansion and a nonuniform dark lapse. The spherical equations and null expansion test are standard [Misner–Sharp geometry](https://arxiv.org/abs/1601.05109). The issue is whether one can keep both full-slice integrals while approaching [673](673-clock-horizon-flow.md). We work on one regular clock leaf.

## Free data and radial constraints

Start with a homogeneous flat expanding torus at a=1, H>0, constant multiplier value K<0, sound speed √g strictly between zero and one, positive homogeneous comoving dust density ρ_b, and charges Q,W from this solution. Write M²=1/(8πG). In a ball smaller than the injectivity radius use areal R and specify

    γ=dR²/Γ²+R²dΩ²,    Kⁱ_j=−diag(U',U/R,U/R),
    Γ²=1+U²−2m/R,       ρ_total=2M²m'/R².

Here Kⁱ_j is extrinsic curvature, U=n(R) along the unit future normal, m is mass in length units and prime is a radial derivative. Both species are normal to the leaf. The radial momentum constraint vanishes because (U/R)'=(U'−U/R)/R. The spatial scalar curvature is 2[ R(1−Γ²)]'/R². The extrinsic contribution adds 2(RU²)'/R², proving the Hamiltonian equation. Outside use U=HR, m=H²R³/2 and Γ=1. For any smooth 0<c<1 take

    N=√A/√(1−c²),   s=Nc/b,   ρ_d=−K/(bc),   p_d=Kc/b.

The dust density is the positive residual to be checked. The null expansions for n±e_R are 2(U±Γ)/R.

## A small core, a transonic annulus and a compensating shell

Use r_s as a small length at fixed background. Put y=R/r_s and fix an interval [a,b₁] with 0<a<1 and b₁>1/g. On it use exactly the c of 673 at z=gy and set

    Γ_test=√[(1−g)/(1−c²)],     U=−Γ_test c/(g² y²).

These are the normal radial functions of the stationary test slice, with Γ_test²=1+U²−1/y. Smoothly extend c to a constant near zero and back to √g beyond a fixed larger y, keeping a compact range in (0,1). Choose a smooth nondecreasing core mass fraction B(y) equal to zero near zero and one already below a. With m_bg=H²R³/2, set

    m=m_bg+χ(R)[r_s B(y)/2 + ∫₀ᴿ (ρ_d(r)−ρ_d,bg) r² dr/(2M²)].

Here χ is one from the center to a fixed radius and zero beyond a larger fixed radius inside the ball. For small r_s the entire c profile is inside the unit plateau. The central rise of B adds only positive dust. On the transition of χ the excess inside brackets is constant O(r_s), so the ordinary density changes by O(r_s) there. Elsewhere the dust has its background value. In particular the entire annulus has positive dust and the scaled mass obeys 2m/R=1/y+O((Hr_s)²) with smooth scaled derivatives.

Choose the interior U negative where B rises, zero near the center, so that 1+U²−B/y stays strictly positive. Explicitly extend the test U slightly into the plateau of B below a. Increasing its magnitude preserves the strict inequality, so interpolate to a negative constant of magnitude greater than 1+max √(B/y) on that collar, keep it through the rise, then taper to zero where B=0. Outside b₁ interpolate to HR on a fixed scaled collar with 1−1/y bounded below by a positive constant. These choices yield regular center and Γ bounded away from zero for small r_s, including in the unscaled matching region where U=HR and the excess 2(m−m_bg)/R is at most 1/b₁+O(r_s²) in fixed units. Hence the scaled intrinsic geometry, extrinsic curvature multiplied by r_s, and clock lapse converge on the annulus to the test values. The function 1−2m/R has a simple outward zero at y=1+O((Hr_s)²) with U negative. The outgoing expansion vanishes there and both expansions are negative just inside. No statement about an event horizon follows.

## Restoring both charges exactly

Keep the same exterior torus. The defects in ∫s dV and ∫Nρ_d dV tend to zero. Indeed the scaled core has volume O(r_s³), while in the remaining fixed ball the volume densities are uniformly bounded and converge pointwise away from the origin. Reserve another fixed annulus outside the support of χ and inside the matching ball. Keep m fixed there and use two independent small smooth bump coefficients, varying U from HR and s from its background value s₀. The first changes volume by a nonzero amount since δ(1/Γ)=−HR δU at the background. The second changes only the integrands, absorbing the changed dark density in the dust, which stays positive. Exactly

    Q=−K ∫ [s+A/(b²s)] dV,     W=∫s dV.

The two columns of the integral Jacobian are proportional to (s₀,F(s₀)) and (1,F'(s₀)) in (W,Q) order, F(s)=−K[s+A/(b²s)]. They are independent since F−sF'=−2KA/(b²s)>0. The same fixed smooth inverse map in this annulus corrects any sufficiently small pair of defects, without an implicit-function argument at a singular core. The [positive volume lift](175-compact-scalar-lift.md) supplies a degree-one spatial labeling. The metric and matter stresses are exactly homogeneous outside the ball. A common choice of label names there is not needed.

An additional fixed proper volume V=V_bg would forbid this construction at fixed Q,W,K. Indeed W∫dV/s≥V² with equality only for constant s, while the two integrals fix the left side to V_bg². Our nonuniform clock necessarily gives V<V_bg. The total dust rest mass is not prescribed.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-trapped-data.md). The fixed-volume obstruction concerns this nonuniform profile, not trapped data in general. Neither nonzero fixed winding nor regular timelikeness forbids trapped constraint data. The family requires tuned infall, a dense shell and compensation. Curvature grows without bound along the small-radius sequence. No common effective cutoff, formation history, continuation through a singularity, observational agreement or explanatory advantage follows.
