# 499 · Expanding initial data with a spherical tidal annulus

**LV2/P2–P3.** The [McVittie test](498-mcvittie-exterior.md) restricts the geometry over an open spacetime region. Can we instead realize a nonzero local mass with an expanding, constraint-compatible rolling clock on one whole torus? Require positive dust, regular labels, prescribed Q,W and a positive initial expansion selected by the densities. Test the first invariant departure from shear-free evolution. The geometry is related to [spherical dust data](389-curved-dust-holes.md) and [matched spherical constructions](https://arxiv.org/abs/0901.4566), with a second material and global charge retained.

Replace a ball strictly within a flat spatial torus by the smooth metric

    h=dR²/F+R²dΩ²,    F=1−2m(R)/R>0.

Take m smooth, zero near the center and outer edge, with a positive constant plateau m₀ on an open annulus between a rising core and falling compensation shell. Thus R is areal radius and the metric matches smoothly without a layer. A core containing a regular center with m/R³ smooth in R² also works. Take uniform Kⁱⱼ=−Hδⁱⱼ, H>0. Let V be the resulting proper volume. Keep any prescribed Q,W>0 and choose the constant label density s=W/V. A degree-one lift follows from [175](175-compact-scalar-lift.md). The rolling lapse and energy are spatially uniform with N=√(A+b²s²), ρd=Q/(NV). Matter is initially comoving pressureless dust, separately conserved with no initial velocity relative to the clock. Set

    ρb(R)=ρ̄b + 2M² m′(R)/R²,      3M²H²=ρ̄b+ρd.

Here M²=1/(8πG). Outside the ball take ρb=ρ̄b>0. Since the scalar curvature is 4m′/R², the Hamiltonian and momentum constraints hold. Any fixed smooth profile with sufficiently small positive overall amplitude preserves F and ρb positivity. The construction permits adjusting the outer flat box size to keep total V fixed if required, with the ball metric fixed and ample clearance. This is not a fixed total proper dust mass comparison. Integrating m′ gives zero while the proper integral weights it by F^(−1/2). On the initial leaf normal differentiation of the angular metric gives n(R)=HR. The Misner–Sharp mass in length units is R[1−F+H²R²]/2=m+H²R³/2. Thus m₀ measures an excess relative to the homogeneous mass at the same areal radius.

## The first tidal departure

On the plateau the intrinsic Ricci eigenvalues in the radial and two angular directions are (−2,1,1)m₀/R³. These follow from −F′/R and (1−F−RF′/2)/R². At launch the shear vanishes, the lapse Hessian vanishes and both spatial stresses are isotropic. The trace-free ADM equation in a normal-transported frame therefore gives the proper derivative of the expansion shear σⁱⱼ=−(Kⁱⱼ)ᵀᶠ as −(Ricⁱⱼ)ᵀᶠ. The same electric Weyl tensor sets the initially comoving geodesic deviation after subtracting the isotropic part. In particular

    (∇ₙσ)ⁱⱼ(∇ₙσ)ʲᵢ = 6m₀²/R⁶.

This is the initial rate of shear from tidal relative acceleration. The gradient of the normal four-acceleration vanishes at launch. It does not demand an exactly stationary well. A weak exterior tide has the usual radial stretching and transverse compression at fixed quasi-local excess. The initial shear derivative prevents shear-free continuation along this congruence.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-11-transfer/annular-clock-compression.md). These data require an imposed dust distribution, velocities, expansion branch, calibrated charge and winding and do not construct a long-lived star or a post-Newtonian metric. At matched m₀ the initial trace-free tide is identical for constant vacuum energy. No empirical discrimination or explanatory advantage is obtained. Next compute whether its squared norm forces a rolling-density difference between radii at higher order in time.

The reviewer sharpened the mass distinction. Put y=√F. Then m=R(1−y²)/2. Integrating m′/y by parts using y=1 at the ends gives G∫(ρb−ρ̄b)dV=∫(y−1)²/(2y)dR>0 on any nontrivial profile. Holding the volume fixed does not simultaneously hold the dust rest mass fixed at fixed ρ̄b.
