# 734 · A collision law that redistributes momentum in the entropy estimate

**LV2/P1.** Complete [8977f70](../predictions/clock-curvature-kinetic.md) with an example for [733](733-clock-kinetic-projection.md). Consider one massless fermion species with f=1/(1+exp y), m=f(1−f), and isotropic two-body elastic scattering in the center-of-momentum frame. This specifies the entire radiation content for this test. For background on quantum Boltzmann linearization compare [Bae, Jang and Yun](https://arxiv.org/abs/2012.14213). We use only the equilibrium form and give the massless argument separately.

## Measure and linearization

Set p_i=(y_i,y_i n_i) in common temperature units. Use the nonnegative invariant measure

    dΓ = δ⁴(p₁+p₂−p₃−p₄) s^r ∏ᵢ d³p_i/(2y_i),
    s=2y₁y₂(1−n₁·n₂),    r=1 or 2.

Here the exponent r is a fixed integer choice. Absorb constant factors, the physical temperature power and rate per log scale factor into a common locally integrable nonnegative λ. Equivalently these are squared amplitudes proportional to s or s² in physical units with scale and units restored in λ. They are controls, without a claimed microscopic identification. The transition weight

    dW=f₁ f₂ (1−f₃)(1−f₄) dΓ

is symmetric in the two pairs and under initial-final reversal, by f/(1−f)=exp(−y) and energy conservation. A perturbation m g changes log odds by g. Therefore the loss-minus-gain derivative carries the factor Tg=g₁+g₂−g₃−g₄. Testing against a second function and averaging the four equivalent leg contributions gives the positive form

    𝔞(h,g)=(1/4)∫ (Th)* Tg dW.

The Hilbert-space measure for g is proportional to m d³p, as in 733. In a coordinate-time collision equation one divides the invariant collision integral by the external energy. That factor converts the external d³p in the pairing to the invariant external measure up to the constant absorbed above. Both y and each Cartesian momentum component annihilate T. The linearized generator is the negative of the operator of the form, with the overall λ. Rotational symmetry preserves the scalar angular sector.

## Domain and a nonzero energy transfer

For s>0 the integral over the two outgoing invariant legs with their delta function is π/2. In the center-of-momentum frame it is ∫dΩ dp δ(√s−2p)/4. Parallel incoming pairs have zero measure. Dropping the final blocking factors and bounding s≤4y₁y₂ bounds the first marginal by a constant times y₁^(r−1) f₁ d³p₁. The remaining thermal radial integral is finite. Since f≤2m, reversal gives the same absolute continuity for every leg. In particular smooth compact momentum tests and polynomials lie in the finite-form domain. The r=1 form is bounded. No boundedness estimate is needed for r=2.

Define T on the maximal domain with Tg square integrable for W. This is a closed operator. If g_n converges in the entropy space and Tg_n converges in L²(W), pass to subsequences with almost everywhere convergence in both spaces. Absolute continuity of each marginal identifies the second limit with Tg. The dense closed form thus defines a nonnegative self-adjoint operator T* T/4. Energy and momentum belong to the kernel and so does particle number. The orthogonal complement of the two removed scalar directions reduces the operator by self-adjointness. This realizes exactly the fixed-operator rate hypothesis in 733. No inverse or positive gap is required.

Take incoming unit energies at right angles. Outgoing energies in the original frame are 1±cos θ/√2 for center-of-momentum angle θ to the boost. For g=y² the incoming-minus-outgoing sum is −cos²θ. It stays nonzero on an open set including variation of the incoming momenta. Subtracting its projection onto y leaves the same T. Thus even a radial perturbation orthogonal to total energy dissipates strictly for positive rate. This cannot result from damping only angular moments ℓ≥2.

## Limits

Massive particles have streaming speed y/√(y²+(m_phys/T)²) and energy weight √(y²+(m_phys/T)²). Even the monopole-to-dipole and dipole-to-quadrupole projections must then be recomputed. A changing background temperature ratio or evolving occupations differentiate the entropy weight and the removed subspace. In a time-dependent norm the collision sign alone does not bound the additional metric derivative term. The example therefore establishes redistribution with fixed comoving equilibrium only. It does not describe pair disappearance or thermally evolving weak rates.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-kinetic-projection.md). A prescribed scattering amplitude, normalization, equilibrium, kinetic selection and gravity are common inputs to the GR comparison. The rolling clock is additional. The fixed-rate shape and number conservation do not derive the physical launch, and a cosmological calibration has not been made. No empirical, predictive or explanatory advantage follows.
