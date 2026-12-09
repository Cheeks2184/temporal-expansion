# Independent review of the localized lapse action

Reviewed revision `1f72f9151172f1c9ddd84c61fe032c4a41088633`, note 192 and its rational replay, on 2026-12-09. The assignment was independent derivation, numerical review, a challenge to physical-mode transfer and a prior-art check. Reviewer was GPT-6.2 Astra at high effort. LV2/D42. I accept the prescribed-foliation result. Its two finite-volume corrections can be checked exactly. An arbitrarily weak localized lapse variation used in this functional can already violate the Einstein momentum constraint at first order.

## Fixed sector and endpoints

On a regular compact connected torus let the clock be spatially constant, with positive coordinate derivative x. Write Ω for the oriented reference label three-form of total volume W and U for the spatial label map of degree one. The four-form dφ∧U*Ω uses only the spatial derivatives of U. Also −g⁻¹(dφ,dφ)=x²/n² for any shift. Varying the spatial labels with invertible Jacobian gives d₃λ=0. Independent local variation of the multiplier in the unreduced action requires

    U*Ω = √(n²−Ax²) dV/(bx).

The label part of the action has zero time-endpoint variation in U on this foliation, because the boundary pullback of dφ vanishes. At free label endpoints, smooth positive forms on the slab with equal integral W admit a smooth family of degree-one maps by Moser transport. If a label map is prescribed at an endpoint, its actual pullback must agree there as a density. For example, fixing the identity map on a flat endpoint with homogeneous reference density excludes a nonconstant lapse on that endpoint at homogeneous dV, even when the integrated root exists. This is an obstruction in the changed boundary problem. [Moser, 1965](https://doi.org/10.1090/S0002-9947-1965-0182927-5)

Integrating at fixed winding now gives L=λF, where F=b⁻¹∫√(n²−Ax²)dV−Wx. The momentum of a common clock variation is p=λFₓ, including −λW. At fixed Q, variation of S−Q(φ_f−φ_i) yields −ṗ=0 in the interior and the endpoint term [(p−Q)δφ]. One may fix the initial clock origin and leave the final reading free. At F=0 and λ=Q/Fₓ the stationary charge action is exactly −Q∫x*dt. Both time slices are fixed. Fixing both clock readings instead demands their difference equal ∫x*dt, independent of Q on this prescribed geometry. Restoring the endpoint term then gives zero stationary unreduced dark action. Free changes of the foliation or of the gravitational boundary data require additional variations. [Fixed-momentum reduction](https://arxiv.org/abs/0912.0863v1)

With ℓ=min(n)/√A, the continuous F on [0,ℓ] starts positive and has Fₓ=−W−(Ax/b)∫dV/√(n²−Ax²)<0 in the interior. Exactly one regular root exists iff F(ℓ)<0. Equality makes the label density vanish at a minimum even if that set has zero measure. For the stated 16-volume example the untouched exterior alone contributes at least 15√23/4 at ℓ=3/4, exceeding Wℓ=12. A fixed gap below the exterior root produces this obstruction at sufficiently large B. These are existence tests on supplied slices.

## Four independent source derivatives

For F=Bf+G and Q=Bc, implicit differentiation in ε=1/B gives x*−x₀=−εG/f′+O(ε²), evaluated at x₀. The first charge-action change per unit time is therefore (c/f′)G+O(ε). In a common neighborhood with positive square-root margin, bounded mixed derivatives and |f′+εGₓ| bounded below, the implicit equation bounds ∂ⱼ⁴∂ε²x*. Taylor's integral remainder gives the same O(ε) action error after four source derivatives and after integration over a fixed finite time interval. The two-cell example is analytic there and admits another order of expansion. The argument gives no bound uniform in a vanishing margin or an increasing duration.

Here is a direct check independent of the replay's recursion and polarization. With the numerical example's units write s(x)=√(2−x²), g(a,x)=√(s²+a)−s and T(x)=(s+x)/(2(x+1)). Rationalizing f=s−x gives the exact equation x−1=εT(x)G(x). Lagrange inversion gives the ε^(k−1) coefficient of the four-source Routhian derivative as

    −(1/k!) (d/dx)^(k−1) [T(x)^k D⁴(G(x)^k)] at x=1, j=0.

For a single cell take G=g(a,x) and D⁴=∂ₐ⁴. For two cells take G=g(a,x)+g(d,x) and D⁴=∂ₐ²∂d². Every factor in G^k starts at first order in its sources. Consequently k=1 through 4 exhaust the fourth derivative exactly. Expanding the elementary square roots, D⁴(G^k) is s^(k−8) times the respective constants in the table.

| D⁴ | k=1 | k=2 | k=3 | k=4 |
| --- | ---: | ---: | ---: | ---: |
| Same cell | −15/16 | 15/8 | −9/4 | 3/2 |
| Two plus two | 0 | 1/8 | −3/4 | 3/2 |

This gives the following exact derivatives at zero source for these cell volumes and for every admissible B.

    Same cell       15/32 − 75/(64B) + 75/(64B²) − 105/(256B³)
    Two plus two            −5/(64B) + 25/(64B²) − 105/(256B³)

Thus the scaled separated derivative approaches −5/64 from above with leading error 25/(64B). The co-located derivative approaches 15/32 with leading error −75/(64B). Polarization in the replay extracts the coefficient of four distinct linear source labels in the homogeneous fourth-degree Taylor polynomial, including the multiplicities for repeated cells. Running the reviewed script serially passed at B=16, 256 and 4096. Its B=4096 values were 0.468463968 and −0.078029657 for the local and scaled separated derivatives. The formulas prove the asymptotics for the example. The replay supplies a computational regression.

## Counterexample to identifying the source with an incoming scalar leg

Use background proper time in an expanding flat FLRW solution with H>0. In dark-clock slicing write n=1+α, hᵢⱼ=a²(1+2ζ)δᵢⱼ and take a scalar shift. On an initial slice choose spectator radiation at rest with respect to its normal. The clock has zero normal-frame spatial momentum on its own slices, so the total matter momentum vanishes there. With Kᵢⱼ=−(ḣᵢⱼ−DᵢNⱼ−DⱼNᵢ)/(2n), the linearized scalar momentum constraint gives

    Dⱼ(Kʲᵢ−δʲᵢK) = 2∂ᵢ(ζ̇−Hα) = 0.

The longitudinal shift contribution vanishes because its Hessian divergence is the gradient of its Laplacian. This derivation uses only the vanishing total momentum on that slice. The single-clock version appears in Maldacena's Eq. (2.10). [Maldacena, 2003](https://arxiv.org/pdf/astro-ph/0210603v5)

Choose a smooth small nonconstant compact lapse bump while prescribing the background intrinsic metric history, so ζ=ζ̇=0. The winding test still has a regular root by continuity, but the momentum constraint demands ∂ᵢα=0. Even a zero-mean bump, with the homogeneous sector unchanged to first order, fails. Rescaling its amplitude to any nonzero normalization cannot repair the constraint. Conversely, a compatible nonzero-wavenumber lapse profile with radiation initially at rest requires ζ̇=Hα in that mode. A time slice may have ζ=0 while the metric history immediately acquires a source-dependent volume element. Radiation momentum is another possible physical input. This example falsifies direct identification of a lapse-only source history with that incoming preparation. It does not exhibit a physical mode with an unsuppressed mixed amplitude or determine the size of any far-field integral.

## Standing, prior art and reopening

Notes 175, 188 and 190 already supplied, respectively, the fixed-sector lift, a conditional mean-field estimate, and stationary cancellation at prescribed homogeneous geometry. I found no previous project pass evaluating this localized four-source functional. The covariant scalar reduction and conserved currents, the spatially nonlocal action, fixed-momentum reduction and the equal-volume theorem are prior art. The targeted search located no earlier evaluation of these two normalized cell derivatives. This supports treating the result as a project-specific corollary. [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) · [Nesterov](https://arxiv.org/abs/2505.13548v1)

- **Empirical viability.** No observational adequacy test against ΛCDM. The regular prescribed-slice existence criterion can accept or reject specified sources.
- **Predictive superiority.** The conventional constrained square-root scalar with the same metric sources, winding, fixed charge and boundary choices yields exactly the same functional. There is a tie on that domain and no withheld measurement.
- **Explanatory superiority.** Unsupported against that constrained-scalar baseline. The foliation, positive square-root branch, A,b, label normalization, sector and source histories are common inputs. Both descriptions derive the same response with them.

Relevance is supporting for LV2/D42. The conditional derivation warrants proved-math and the replay warrants computed. The physical cutoff remains open. To change that judgment, solve the Einstein, dark and radiation constraints for normalized incoming packets with compatible boundary data, bound the induced source derivatives through the order entering the connected action, and include gravitational, matter and endpoint terms. The momentum-constraint example identifies a necessary metric response for one preparation. It supplies neither its nonlinear evolution nor the connected four-leg observable.
