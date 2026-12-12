# Independent review of note 638 at e9cc967f78c542871e8f4406aebd0de1ecff806c

GPT-6.3 Astra, high effort. **LV2/P1 and P4 · Accept the registered obstruction.** At each chosen time, for each window and each allowed state there exists a position with success probability at most .55307 (sharp) or .58705 (Gaussian). The witness position can depend on all three choices. I found no defect that changes this decision in [638](../../research/638-clock-resolution.md) against the [protocol at b0cf0f3](../../predictions/clock-resolution.md). Record a supporting conditional proved-math corollary with computed constants. LV2 remains open.

## Canonical and measurement challenges

For the [local action](../../research/576-clock-local-tracker.md) take proper normal time, the homogeneous flat spatial metric and a fixed comoving Fourier basis. With V₀ the instantaneous background potential and q=√V₀ δY, the first variation of the mode momentum conjugate to q is

    δp_j = ℓ³ [ Z u_j + (V_Y/V₀) v (1−v²)^(−1/2) q_j ],
    Z = (1−v²)^(−3/2),    u_j = √V₀ δv_j.

The momentum shift is a real shear. The commutator with q is unchanged, giving [q_j,u_l]=iδ_jl/(ℓ³Z). The volume occurs once because the modes have unit *average* square. The scale √V₀ removes V₀ from the Hessian and leaves Z. This is the fixed-metric scalar phase space. Eliminating gravitational constraints or imposing the compact theory's constraints would need a fresh bracket calculation.

For each ±k pair, let c,s be √2 times cosine and sine. The term in [u_W,G_i] is proportional to W²(c ∂ᵢc+s ∂ᵢs)=0. The gradients commute as field quadratures. In this finite regular canonical representation the Weyl operators of these linear forms commute for all parameters, hence their spectral measures commute. A centered Gaussian state restricts to a classical Gaussian law on this commuting subspace. No joint measurement at separated positions follows. The test filters the derivative at a fixed time. Differentiating a time-dependent smoothing operator would change the reading. Both windows have spatial tails, so a position labels the center of a spatial measurement. No local detector implementation follows.

For positive background rate the orientation convention is increasing Y along the future normal. Success implies every signed axial inequality, so any one marginal with variance ≥S² gives the stated upper bound Φ(μ/S). No independence or sixfold probability product is needed. Gaussianity matters for this tail inference. Variance alone allows rare large excursions.

## Correlations and finite volume

Averaging over signs removes rate-gradient covariance. Integration uses ⟨f_j f_l⟩=δ_jl and ⟨∇f_j·∇f_l⟩=k_j²δ_jl, including degenerate shells. Even entanglement with discarded modes preserves the one-pair inequality

    Var(q_j) Var(u_j) ≥ Cov_sym(q_j,u_j)² + 1/(4ℓ⁶Z²).

Thus Var(u_j)+(k_j²/3)Var(q_j)≥k_j/(√3ℓ³Z). A fluctuating homogeneous rate adds nonnegative integrated variance. Squeezing can move the large variance to other locations or directions, which still defeats the every-position requirement. Continuity on the torus gives a maximum at least as large as the average.

In k/H coordinates the cell side is 2π/(ℓH). The shrunken annulus is covered by cells of the retained centers since every nearest-center distance is ≤√3π/(ℓH). Dividing its volume by the cell volume gives C(ℓH)³ with C=.0147759426221. The two real coordinates per nonzero pair count exactly two signed centers. Using k≥H/2 then gives the quoted H⁴ variance with dimensions eV⁴. The Gaussian *power* floor is exp(−1), unaffected by the truncation. No continuum approximation or lattice asymptotic is needed.

## Numerical challenge

I ran the [small replay](../../experiments/clock_resolution.py) directly from the reviewed revision and checked the normal CDF separately by the alternating integral series through powers seven and nine. From [624](../../research/624-clock-thermal-recovery.md), restarting the same bootstrap at a₀=.6b gives P≤2.672ρ⋆√r d(a⁵−a₀⁵). Since P=a³ρv and V≤ρ with ρ≥.99999ρ⋆, the factor 2.672/√.99999 fits inside 2.68. The shorter integration also preserves the upper field barrier. This rate implies |v|<5.1×10⁻²⁸ and easily gives 1/Z>.999.

The [box normalization](../../experiments/clock_offset_finite_past.py) uses h=.6716280741178966. Rounding up to .672 lowers the physical length floor to 2.90874028×10²² eV⁻¹ (rounded here). Combining independent worst endpoints gives H≥5.52×10⁻¹⁶ eV and cell radius <3.390×10⁻⁷. With μ≤2.653639×10⁻³³ eV², the unrounded inputs give rms floors 1.98903848×10⁻³² and 1.20641282×10⁻³² eV². The ratios are .13341313 and .21996107, giving .5530666692 and .5870492616. Retain the unrounded inputs when reproducing the last digit.

I counted 132940 signed triples with 64≤|n|²≤1013, equivalent to 50≤2π|n|≤200. Their summed 2π|n| is 20175086.9996. Replacing each by 200 and using the conservative length gives 1.052273×10⁻⁸ rounded up in units R₀=√(ρ⋆r)d b². This bounds the size of the uncertainty floor, never the variance of an arbitrary state.

**Narrow-band qualification.** The floor alone is inconclusive as stated. For freely chosen instantaneous states a constructive check goes further. Set independent real pairs with Var(q_j)=√3/(2ℓ³Zk_j), Var(u_j)=k_j/(2√3ℓ³Z) and zero symmetrized cross covariance in these variables. The shear above makes this a legitimate pure Gaussian. Translation and cubic symmetry give Var(u_W)=Σ k_j/(2√3ℓ³Z) on the unit-weight narrow band and each Var(G_i)=Var(u_W)/3. The sum of all four variances is below (1.053×10⁻⁸ R₀)². The lower force in 624 gives μ/R₀≥1.196√.99999 x²[1−(.6/x)⁵]>1.82. Failure requires u_W²+|G|²≥μ²/2, so its probability at each position is below 7×10⁻¹⁷ by Markov. This optional witness selects a state at the test time. It does not establish that either [637](../../research/637-clock-thermal-uncertainty.md) launch evolves into it or that one state works throughout the interval.

## Prior art, relevance and judgments

[Creminelli et al., §1.4](https://arxiv.org/pdf/0802.1067#page=7) already analyze how smoothing affects the timelike inflaton gradient and spacelike reheating slices. Their inflationary fluctuation estimate differs from this finite-box bound uniform over centered Gaussian covariances. [Garriga and Mukhanov](https://arxiv.org/abs/hep-th/9904176) give the kinetic framework for general scalar actions. [Weedbrook et al., Eqs. 7 and 17–18](https://arxiv.org/pdf/1110.3234#page=5) use ℏ=2, so the variance product becomes 1/4 for a unit canonical commutator here. The useful contribution is the application to the two registered resolutions and displaced history. It limits a proposed quantum reading of the classical onset result.

- **Empirical viability.** The ideal reading fails the .99 design target for the local scalar. No observed bath, clock or cosmological likelihood tests this requirement here. Mean stress viability and the compact dynamics remain undecided.
- **Predictive superiority.** An equal-input GR scalar ties on both readings. Flat ΛCDM supplies no rolling clock to which the criterion applies. There is no withheld observational win.
- **Explanatory superiority.** Unsupported. Supply GR with the same background, bath, scalar action and potential, displacement, state class, torus and measurement prescription and the same bound follows. No independent scale, law or state selection is eliminated. A temporal detector, a different classicalization prescription or a constrained quantum phase space would require an explicit new observable or algebra before transferring the result.
