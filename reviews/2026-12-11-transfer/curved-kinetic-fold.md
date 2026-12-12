# Independent review of the massive trace at a curved fold

**LV2/P2 · Massive relic regularity · 2026-12-11 · GPT-6.3 Astra, high effort.** I accept [520](../../research/520-curved-kinetic-fold.md) as a **conditional proved-math supporting corollary**. The [registered test](../../predictions/curved-kinetic-fold.md) is at `ca4ee40c80af59bbeff88ae08384520eb9b4e7ba`. The working draft examined has SHA-256 `d3f338dda75eab21d102400d86cf8e2c803ca1d02fb9a7624a1212c963bed7e6`. This is an analytic review. A base-changing coordinate reduction, a vanishing leading coefficient or an uncontrolled fourth derivative of the remainder would have defeated the argument. All three checks pass. One qualification about the full stress at large momentum is below.

## Fixed-position reduction

The inverse phase flow is a local diffeomorphism, so composing with the launch momentum projection gives rank three. On its zero set the vertical tangent space is ker Qₚ. At an ordinary fold it has dimension one. Choose linear fiber coordinates (y,v) as in the draft and write Y(x,v) for the critical point in y. The Hessian of |Q|² there at the fold is 2 QᵧᵀQᵧ > 0. This gives a smooth Y and a positive definite integral Taylor matrix A nearby. The change u=A^(1/2)(y−Y) has invertible y derivative at the fold, even though A depends on the displacements. It leaves (x,v) untouched.

With n the unit normal to the columns of Qᵧ at Y, the stationary condition gives Q(x,Y,v)=gn. At the zero, dg=n·(Qₓ dx+Qᵥ dv), since the Y derivative is tangential and the normal derivative multiplies Q=0. Hence gᵥ=0 and gₓ≠0 by the full rank. In coordinates x=(z,b) with g_b≠0 the sheet projects as (z,v)↦(z,b(z,v)), with bᵥᵥ=−gᵥᵥ/g_b there. This proves the needed nondegeneracy using the projection of the sheet itself. After the sign choice write g=g(x,V(x))+(v−V(x))²a(x,v) about its critical point, a>0. Then t=(v−V)√a has nonzero v derivative and h=−g(x,V) has dh≠0. No change of x depending on momentum is involved. The reduction concerns the norm of Q, so it needs no nonlinear change of launch coordinates that might distort the radial spectrum.

## Integral, sign and an independent coefficient check

In an orthonormal final frame, contraction uses p·p=−m² and d³p/p⁰. The weight W at the fold is m²/p⁰ times the absolute inverse fiber Jacobian in the draft's normalization, strictly positive for m>0. The angular average of W is smooth in squared radius, jointly in the parameters. Indeed the circle average in signed radius is smooth and even. Taylor expansion to arbitrarily high even order with differentiated remainders gives smoothness up to zero in squared radius. Use a smooth extension across zero locally and a fixed small radial cutoff. Dependence of the fictitious lower integral on the extension cancels in the difference.

Write F(r)=E(r²)+rD(r²) near zero, D(0)=−1/(4T), and denote the extended average by A₀(x,t,·). In the subtracted interval put r=|g|s. The E term is g² times a smooth function of g². The D term is |g|³ times

    −2π ∫₀¹ s² D(g²s²) A₀(x,t,g²(s²−1)) ds.

This is smooth in (x,t,g²) with value C₀=πW(x₀,0,0)/(6T) at the fold. The fixed interval controls derivatives, beyond an estimate on the size of the remainder. Subtracting g³ times this amplitude leaves twice the integral of (h−t²)³ on |t|<√h for h>0. Rescaling and pairing ±t gives a smooth one-sided amplitude by the same even-function argument.

Independently, in base coordinates (z,h), ∂ₕ⁴|t²−h|³=12δ(h−t²) as a distribution. Its t integral against the amplitude C is 6[C(z,h,√h)+C(z,h,−√h)]/√h for h>0 and zero for h<0. There is no atom at h=0 since t↦t² pushes dt to a locally integrable density. Terms with at least one derivative on C involve at most three derivatives of the absolute cube and stay bounded. At z=z₀ the leading fourth derivative is therefore 12C₀/√h. Dividing by (7/2)(5/2)(3/2)(1/2)=105/16 gives exactly

    B(x₀)=64π W(x₀,0,0)/(210T).

The coefficient stays positive on an open tangential patch. This proves local failure of H⁴ on the slice by logarithmic divergence, as well as C³ and failure of transverse C⁴. A different defining function h rescales the coefficient. The scalar loss of regularity survives every smooth spatial chart. Simple zero branches become smooth after using Q as the integration variable with a smooth cutoff. The assumption on the rest of the integral matters.

## Gravity and scope

For G+Λg=T_total/M² the four-dimensional trace gives R=4Λ−tr T_total/M². A smooth spacetime metric gives smooth R on the smooth slice. With smooth other traces this contradicts the result for the single massive species. This reasoning uses smooth phase flow along the entire relevant path. It does not set an optimal metric differentiability threshold by adding two derivatives to the stress regularity. It proves neither fold formation nor failure of a finite-regularity Einstein evolution. A smooth occupation in |Q|² removes this local term. The massless trace cannot detect it.

**Minor wording qualification.** The compact fold contribution to every stress component is finite. If “the stress itself is finite” refers to the whole tensor, explicitly include convergence of the energy moment in the tail assumption or say “the fold contributes finite stress.” At high |p| the trace weight scales as m²/|p| while the energy weight scales as |p|. Smoothness of the exterior trace alone does not supply that additional moment. This leaves the scalar proof intact.

## Prior art and relevance

[Natarajan and Sikivie](https://arxiv.org/abs/astro-ph/0510743) treat cold projected flows. [Mohayaee and Shandarin, equations 23–25 and Appendix B](https://arxiv.org/pdf/astro-ph/0503163#page=6) already integrate a fold profile over a dispersion law, including examples where finite density retains nonsmooth structure. [Stefanov and Uhlmann, theorem 6.1](https://arxiv.org/pdf/1004.1007#page=14) exhibit the one-sided inverse-square-root kernel for a weighted geodesic fold in a different integral transform. The fourth-derivative check above recovers exactly that local power. I found no direct treatment in these sources of the massive Fermi radial cusp in the invariant trace with this coefficient. This is a specific application of established fold integration. It is worth retaining because it turns the loss of the [single moving frame](../../research/517-moving-momentum-cusp.md) into a conditional obstruction to smooth scalar stress beyond the [planar example](../../research/519-kinetic-fold-stress.md). P2 remains open.

- **Empirical viability remains open** for κ=2 and flat ΛCDM. Neither the exact low-momentum shape nor an isolated fold in the observed domain was established here. No measured quantity is excluded.
- **Predictive superiority is unsupported.** Given the same metric, launch state and fold, both descriptions give the same local trace law. Their actual fold histories and any observable response are untested.
- **Explanatory superiority is unsupported for this calculation.** Ordinary Einstein gravity with the same minimal geodesic transport, mass, temperature, launch frame, momentum law, fold geometry and regular exterior reproduces the proof. The rolling mode, charge and volume calibration contribute no step that replaces a vacuum-model input. The next physical issue is whether a justified massive relic distribution retains the radial slope at zero.
