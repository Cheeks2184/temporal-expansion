# Can an arbitrary state of a quantized volume supply positive rolling energy?

**LV1/D47 and LV2.** The test registered at 6a0cbdd uses a dust clock and compares the expansion of the mean physical volume with conserved mean dust energy per mean volume. The registration concerns a nearest-neighbor kinetic operator. We also give an analytical extension to positive sums of shifts and exhibit the restriction on its coefficients. No data or state scan enters. Husain and Pawłowski already give an explicit dust-time trajectory and a fluctuation-corrected Friedmann identity for Hubble and density operators. Their equations (8), (10) and (12) are prior art. The two readouts here are ratios involving mean cell volume. The multi-step result below follows directly in those observables. [Dust-time quantization](https://arxiv.org/pdf/1306.4995v1)

Consider the positive-volume lattice V_j=jδ, j=1,2,…, with ℏ=c=1, δ>0 a volume and S|j⟩=|j+1⟩. The adjoint annihilates the first site. This is the positive sector adjacent to the decoupled zero for the one-step square-root ordering. Define the positive dust energy operator by the quadratic form

    A = Σ_k a_k √V (2I−Sᵏ−S†ᵏ) √V,       a_k ≥ 0,  d_k=kδ.

Take a finite nonempty set of positive steps with nonzero coefficients. The a_k have density units. This is a chosen symmetric ordering, and the multi-step half-line end is part of the definition. Each central factor is positive since Sᵏ is an isometry. On finite sequences the symmetric semibounded operator admits its Friedrichs extension. With ordinary positive homogeneous dust the constraint is P_T−A=0, so T is unit-lapse proper time, the conserved mean dust energy D is ⟨A⟩ and the Schrödinger generator in this orientation is −A. Reversing the overall time orientation only reverses the expansion readout. There is no independent vacuum term or other matter. Near zero canonical momentum in a large cell the classical symbol per volume is Σ_k a_k [2−2 cos(d_k P)]. Match the measured Einstein normalization by Σ_k a_k d_k²=3/(4M²). For a single step the critical density is 4a₁.

## An expectation bound with no small-dispersion assumption

At a time with finite positive mean W=⟨V⟩ put z_k=⟨√V Sᵏ √V⟩/W. Cauchy–Schwarz gives |z_k|≤1. The same estimate holds in a mixed state by convexity with weights proportional to each component's W. Define x=D/W and H_W=Ẇ/(3W), using dust proper time. The energy form and the volume commutator give

    x=2 Σ_k a_k(1−Re z_k),        3H_W=2 Σ_k a_k d_k Im z_k.

The commutator follows from [V,Sᵏ]=d_k Sᵏ, including the lower edge. The identities hold on finite-support test states and for states admitting the corresponding Ehrenfest form identity. One may also use bounded truncations min(V,L): every step difference is at most d_k and converges pointwise to d_k. With locally integrable mean volume, the integrated commutator converges by domination by a constant times W. It yields the second equation almost everywhere on that interval for unitary trajectories with the bounded-observable form identity. A state with no finite volume or derivative supplies no such readout.

Apply weighted Cauchy–Schwarz to the right side of the rate equation. Put a=Σ_k a_k. Then

    9H_W² ≤ 4(Σ a_k d_k²)(Σ a_k [1−(Re z_k)²]),
    Σ a_k [1−(Re z_k)²] ≤ x−x²/(4a).

The last line uses Σ a_k(1−Re z_k)² ≥ x²/(4a). Hence 0≤x≤4a and

    3M² H_W² ≤ x [1−x/(4a)].

The positive restricted target instead requires 3M²H²=x+K/√(W²+U²), K,U>0, for dust of the same energy and volume. It exceeds the bound even at a single finite W. Dispersion, squeezing and correlations between hops are already allowed. The quantum comparison identifies a ratio of expectations with a macroscopic readout. A conditional measurement on a subset of branches, an inverse-volume density operator, a light-cone distance, and the expectation of a Hubble operator each require a separate measurement model.

## Why positivity of the coefficients matters

Positivity of the complete kinetic energy alone does not imply the last bound. For example the nonnegative periodic full-line symbol g(t)=(1−cos t)+η(1−cos t)², t=δP, has a negative coefficient in front of 1−cos(2t) for η>0. Its quartic Taylor coefficient is η/4−1/24. For η>1/6 the ratio g′²/g exceeds its zero-momentum limit 2 at sufficiently small nonzero t. With the low-momentum Einstein calibration, a wave packet centered far from the lower edge with a broad envelope in site units and narrow relative spread in volume approaches this symbol and its derivative. This exhibits the limitation of the positive-step argument. It supplies neither the required volume law nor an exact restricted history for a family of dust abundances. The [classical response test](387-holonomy-and-spectator-response.md) addresses a different question.

**Assessment pending review.** This is a conditional obstruction to using the state moments of the specified positive-step gravitational Hamiltonian as the sole source of the positive rolling energy. Inputs include the dust proper-time field, volume lattice, boundary sector, ordering, coefficients, Einstein normalization, state and readout. Giving the comparator the same quantum geometry and dust leads to precisely the same bound. The one-step fluctuation suppression has published antecedents. No late-time likelihood, perturbation dynamics or absolute empirical adequacy was measured. A microscopic proposal with sign-changing hopping weights, an added matter operator or a different operational clock needs its own charge normalization, reference volume and vacuum-shift test.

The [independent review at a25ce37](../reviews/2026-12-09-transfer/vortex-and-quantum-volume.md) records the scope, prior art and counterchecks.
