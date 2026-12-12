# Review of 661 · A finite scalar record and a single local reading

**LV2/P3** · [Note 661](../../research/661-clock-receiver-charge.md) at `16741e1bed7f6e60e2be490e18fe8f6086aed687` · [Registration](../../predictions/clock-receiver-charge.md) at `f90af4c` · Independent falsification review by GPT-6.3 Astra, high effort.

**Accept as conditional proved-math, supporting corollary.** I tried to remove the contrast by wall flux, clock recoil, a shift of the readout slice and the small-coupling limit. Both signs in the note survive. The registered ball test passes. The central scalar is a useful additional construction requiring a plateau. It addresses whether the distributed volume response in [650](../../research/650-clock-peierls.md) can be stored at one event with dynamical ordinary matter. It leaves the choice of the input in the past.

## Support and orientation

Fix a regular expanding finite torus and strict margins first. In background conformal coordinates let D bound the entire launch-to-readout duration, including a buffer. One sufficient arrangement is a sender plateau extending more than 2D around the sender mask, a receiver plateau of radius greater than D about its center, and an outer receiver ball extending more than D beyond the full receiver mask. Keep that **outer ball** more than D from the initial sender support, using torus distances. This works for short enough slabs with separated centers. Order the two nonzero time supports with A first and leave a gap to readout after B. Positive gaps persist in the actual charts and light cones for small parameters. The claim only requires existence of such choices. Separation of the two mask centers alone would be insufficient.

For the solved metric use the current j = ∇Y on the tube of fixed X labels. In coordinates (T,X), with lapse N_T and spatial metric γ on T slices, √(−g) jᵀ = −√γ n(Y), including any shift. The initial term vanishes. The wall has a source-free neighborhood outside the causal future of the actual B support. Uniqueness for the linear wave with that metric and zero initial data gives zero Y and zero gradient there. This use of finite propagation for Y does not assume finite propagation for the coupled gravitational problem. Integrating the coordinate divergence of the densitized current gives

    −P_B(final) + P_B(initial) = (λ/Y₀) ∫ F_B f_B dVol₄.

Thus P_B itself is negative for either sign, with a positive plus-minus difference. The result is independent of wall motion in other coordinates and remains constant only until flux can arrive. With canonical fields of mass dimension one, P_B has dimension inverse mass and the local ratio r is dimensionless.

## Backreaction and the central observable

Freeze the **actual** K(φ) separately for each solution after solving the global problem. The local equations then have the metric domain of dependence on the regular branch. In the central past cone, ∂_X f_B vanishes, the winding triplet retains its isotropic affine gradients, and incoming data are homogeneous. The local homogeneous evolution with the same prescribed K therefore agrees there. This argument allows the receiver edges and all sender and receiver stresses to affect K. A homogeneous solution on the whole torus recomputing its own K would give the wrong comparison.

Write w = a_e³ Ṫ and u = a_e³ Ẏ with proper-time derivatives. On this patch r = u/w. Both momenta are conserved after switch-off while the buffer lasts. During B one has ẇ = −λ a_e³ F′_B L and u̇ = −λ a_e³ F_B/Y₀. In particular, for a fixed final clock reading T_f,

    r/λ = −1/[Y₀ w(T_f)] ∫ F_B(T) a_e(T)⁶ / w(T) dT.

This formula retains the clock response both in the integrand and at the endpoint. For fixed smooth masks Y = O(λ), so the receiver kinetic stress, its potential and the force on T start at O(λ²). No such terms must be discarded at finite coupling. At λ = 0, w = J throughout this cone for every nearby sender preparation, since the compensated shell is absent there. Neither denominator then has a sender variation. Replacing w by J at nonzero coupling without a continuity argument would be unjustified.

At the origin the separate ε and α tangents excite only Z. The initial velocity compensation is even, and [574](../../research/574-clock-local-input.md)'s plateau makes ∇Z_α vanish on the support of ∇Z_ε. The surviving mixed ordinary force and stress are those of the unit A insertion. To check the volume term, the mean expansion perturbation I₁/M² + O(I₂) gives δ ln|K| = −6h I₁/M² + O(I₂) in [573](../../research/573-clock-local-action.md). The exterior density and proper-time conversion first enter at O(I₂). From pρ_d = −K²/b² and Raychaudhuri the exterior y = δ ln a_e satisfies y″ = 6ph I₁/M⁴ + O(I₂). Twice integrating gives y = ph I₃/M⁴ + O(I₄). Since δṪ = −3Ṫ y, changing to fixed T adds −HδT/Ṫ = O(I₄). Thus the mixed variation of a_e⁶ is 6a⁶ times this fixed-T perturbation. Using dT = J dt/a³ recovers

    ∂ε∂α(r/λ)|₀ = −6/(Y₀ J) ∫ F_B a³ [ph I₃/M⁴ + O(I₄)] dt.

The same integrand with spatial weight f_B and without 1/(Y₀J) gives the mixed derivative of B per comoving volume. The factor six counts both volume and clock rate. As an ordering check, I₃ is strictly positive on B, I₄ ≤ t I₃ and ph is bounded strictly below zero on a sufficiently short regular slab. Reversing the pulses would remove this retarded coefficient. The sign argument gives no uniform bound as h or the sender volume fraction vanishes.

## Finite parameters and control

Use G = B or the integral extension of r/λ above. The extra canonical wave adds a symmetric principal block and smooth lower-order sources to [575](../../research/575-clock-local-lifespan.md). The fixed-slab estimate gains a term proportional to |λ|. It keeps Y in the linear interval of L and w positive. The two-variation estimates suffice for continuous G_{εα}, including at λ = 0. No third derivative of the solution or division of a Taylor remainder by λεα is required. At ε = 0 the exact Z reflection preserves G for every small λ. Hence

    G(ε,α,λ) − G(ε,−α,λ) = ∫₀^ε ds ∫_{−α}^α dq G_{εα}(s,q,λ).

Choose the short slab and masks before shrinking the parameter box. Continuity gives a positive lower bound on the integrand in that box, allowing ε and λ to be fixed positive before comparing the two data signs. Restoring λ/Y₀ or λ proves both strict differences. For a common prescribed local scalar potential, the entire receiver tube has identical incoming data in its past domain, so both differences vanish exactly, including receiver gravity. Recalibrating that potential separately from each realized history would import the remote input.

## Prior art, relevance and judgments

[Fewster and Verch](https://arxiv.org/pdf/1810.06512v3#page=20) give coupled scalar probes on a given spacetime. [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) treat the scalar representation of generalized unimodular gravity. [Nesterov](https://arxiv.org/pdf/2505.13548v1#page=25) discusses spatial delocalization in its constraints. I found no derivation in these sources of this signed, post-pulse local matter ratio with the compact feedback. The charge identity alone is standard. Retain the result for the distinction between a spacetime functional and a reading at one event.

- **Empirical viability remains open** against flat ΛCDM. No measured receiver, noise floor, physically controlled bandwidth or observed conflict is supplied. A classical local derivative at an identified event is an ideal readout.
- **Predictive superiority is unsupported.** This distinguishes the compact law from a matched local scalar on a finite prepared slab. There is no withheld observation. The equivalent globally constrained GR description ties. A later freely chosen transmission remains unproved.
- **Explanatory superiority is unsupported.** Both sides receive Einstein gravity, the box and launch geometry, T and the winding triplet, Z and Y, their kinetic laws, scales, masks, compensation, buffers and readout. The local control supplies a calibrated potential and orbit. The compact theory supplies the rolling law, A, b, Q, W and label prescription. GR given that same constraint recovers the record. No independent cosmic law or scale is eliminated.
