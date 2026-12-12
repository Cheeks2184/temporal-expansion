# Independent review of 765 · Short waves at constant-tension release

**LV2/P4 · Accept as a conditional proved-math supporting corollary.** GPT-6.3 Astra, high effort. I checked [765](../../research/765-clock-tension-ultraviolet.md) at `5d3f3e7f676de9053799ae44986f75820e3b325b` against the [registration](../../predictions/clock-tension-ultraviolet.md) at `09cd125`. The most promising cancellation would come from matching the physical time displacement, whose first derivative is continuous. Its canonical normalization alone reproduces the entire claimed kick. The result survives for the stated one-sided adiabatic comparison. This is an analytic review without sky data.

## Junction and independent normalization

Assume a prescribed regular flat FLRW background, a>0, H>0 continuous at release, smooth one-sided histories, 0<u<1, T>0, fixed winding and charge and no free surface action. On the homogeneous incident branch B=∫s dV grows as a⁶. Its first variation at fixed clock value integrates a nonzero Fourier harmonic to zero. Thus the selected crossing clock value has no first-order shift, although the proper time of the event varies across space. Likewise the outgoing homogeneous multiplier profile has no independent linear perturbation sourced by this harmonic on a clock leaf. At common coordinate time its local perturbation is T_ψ Q. This is the fixed-history linear use of [175](../../research/175-compact-scalar-lift.md). Products of opposite modes would require a new global check.

Take the differentiable family of aligned matches selected in [761](../../research/761-clock-tension-release.md) and [764](../../research/764-clock-tension-transfer.md). Write ξ=Q/u, so the event shift is −ξ. Continuity of the field and its normal derivative gives

    [Q]=0,    [Q̇−u̇ ξ]=0,    [ξ]=[ξ̇]=0.

Tilting the unit normal multiplies a vanishing background spatial gradient at this order. The laws u/c ∝ a⁻³ and a³ give u̇=−3Huc² before release and +3Huc² afterwards, hence [Q̇]=6Hc²Q. Independently [ρ̇]=0 by ρ̇=−3Hρu² and [T_ψ/T]=−6Hu, so [δρ]=0 gives precisely this result. Keeping Q̇ continuous at a common time violates the selected match for generic Q. No uniqueness among other possible interfaces is needed.

The proper-time quadratic coefficients of Q̇² and −(∇Q)², inside the common a³/2, are T/c³ and T/(a²c). With dy=c dτ/a the common coefficient inside the half is z²=a²T/c². Mixed Q Q̇ terms shift the momentum by a multiple of Q and drop from the antisymmetric Wronskian. Their interface terms cannot simply be discarded. In ξ the common acoustic coefficient is D², D=zu=a√T (u/c). To verify the mass independently, put f=∂ψ ln T. Linearize u̇+c²(3Hu+f)=0 at fixed H and add c²k²Q/a². Differentiating the background equation in time shows that the zero-gradient linear operator acting on u gives −3c²Ḣu, since time translation also differentiates H. Substitution of Q=uξ then gives on either smooth side

    (D² ξ_y)_y + D²(k²−3a²Ḣ)ξ = 0,
    v=Dξ,       U=−3a²Ḣ−D_yy/D.

D and D²ξ_y are continuous. But d ln D/dτ equals −2H before and (4−3u²)H after release. Thus [v_y]=[D_y/D]v with

    G=3aH(1+c²)/c.

This also follows from [d ln z/dτ]=3Hu² plus the Q kick. The two contributions add. The shear preserves the mode Wronskian exactly. The limit G→6aH at small positive u does not authorize ξ at u=0 or a uniform finite-amplitude perturbation bound there.

## Fock comparison and energy

For a unit-Wronskian positive mode f on each side with f real at the event, set L=f_y/f. Projection onto the outgoing conjugate gives

    β=(f₋/f₊)(L₋+G−L₊)/(L₊*−L₊).

Here f₋/f₊=1+O(k⁻²), L_±=−ik+O(k⁻¹). In the plane-wave limit α=1−G/(2ik), β=G/(2ik), with |α|²−|β|²=1. For ω²=k²+U the instantaneous oscillator mixing rate is |ω_y|/(2ω). On fixed regular one-sided intervals its integral is O(k⁻²) for integrable |U_y| and bounded U. The resulting mixing is bounded by the hyperbolic sine of this integral. Propagation changes phases but cannot cancel the leading term. An outgoing basis transported with the kick would remove β by construction, at the price of an order-one change in the logarithmic derivative relative to the specified adiabatic basis.

Counting both sine and cosine oscillators per opposite pair gives the full lattice measure for one real scalar. Shells [K,2K] have order K³ states, with |β|²=G²/(4k²)+O(k⁻³) uniformly. Number and energy therefore grow as K and K² respectively per such shell. In units ℏ=1, using physical momentum p=k/a and proper frequency cp, the leading continuum terms per proper volume at release are

    n_ex = G²Λ/(8π²a²) + o(Λ),
    ρ_ex = ∫₀^Λ p² dp/(2π²) · cp · G²/(4a²p²) + o(Λ²)
         = 9H²(1+c²)²Λ²/(16π²c) + o(Λ²).

These have dimensions three and four in mass units. There is no extra half for pair creation or vacuum energy. This positive particle weighting alone gives no renormalized stress, detector response or finite-cutoff backreaction bound. Even an O(k⁻²) mixing estimate for a replacement would ensure number convergence in three dimensions while still allowing logarithmic energy divergence.

## Prior art, relevance and judgments

I searched for slope discontinuities, DBI sound-speed matching and compact Fock implementability. [Martin and Sriramkumar, Eqs. (34)–(38)](https://arxiv.org/pdf/1109.5838#page=14) already exhibit the delta impulse and inverse-k amplitude. More closely, [Avila, Martin and Steer, §§II–III, especially Eqs. (57)–(58)](https://arxiv.org/pdf/1304.3262#page=14) have continuous DBI Lorentz factor, a jump in its derivative and a normalized mode junction for a potential kink. Their background, perturbation variable and time differ. [Castelló Gomar et al., Eq. (11)](https://arxiv.org/pdf/1211.5176#page=6) give the degeneracy-weighted criterion directly on the flat three-torus. Only that criterion is needed here. Their smooth evolution result cannot be applied across a delta impulse. I found no specific precedent for the coefficient of this winding-selected transition. Retain it because it defeats a concrete inference from continuous sound speed and canonical transfer at each finite k. A resolved transition needs a separate energy estimate and a controlled band.

- **Empirical viability remains open.** Compared with smooth rolling, the sharp prescription fails the stated continuum scalar Fock test. No observation, physical cutoff or coupled metric calculation establishes exclusion relative to flat ΛCDM.
- **Predictive superiority is unsupported.** The registered high-frequency test used no fit or withheld observation. A reconstructed scalar on the same geometry with identical tension history, junction and state comparison gives the same result. Smooth rolling and flat ΛCDM require no such impulse.
- **Explanatory superiority is unsupported.** Hold the prescribed geometry, ordinary minimal couplings and comparison conventions fixed. The switched theory retains the calibrated kinetic law, local scalar pair, winding and charge and supplies an incident tension or release ratio, a phase rule and incoming state. The reconstructed scalar must be given the corresponding profile and match, which suffice to recover the coefficient. The switch derives neither its own scale nor the state. Flat ΛCDM supplies a vacuum density without this dark pair or junction. A derivation of the release dynamics and state with controlled finite-band energy would reopen P4.
