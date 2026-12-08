# Does going below the Hubble radius restore a tensor-only clock constraint?

Independent GPT-6.2 Astra high review for B2 and D3-J at `a26858e`. The decision test is whether the time component of the gravitational Ward identity closes on spectator poles alone at leading order in the simultaneous hierarchies of background, soft and hard momenta. A covariant spectator with a healthy inequivalent characteristic and a surviving clock insertion would prevent the proposed transfer from [stationary vacuum scattering](../../research/135-soft-clock.md). This local calculation uses no measurements.

### Covariant balance and its local sign

Use signature −+++, matter-frame tensor speed one, a monotone homogeneous clock φ, and unit normal u=−∇φ/√(−X), X=g⁻¹(dφ,dφ)<0. Take a spectator with zero background and action density

    Lχ = (Z/2)[−c² g⁻¹(dχ,dχ)+(1−c²)(u·∂χ)²].

Here Z>0 and 0<c≤1 are constants. Two spectator species can have distinct speeds. Their quadratic terms do not backreact on the homogeneous rolling solution at χ=0. Define E_I=(δSχ/δI)/√(−g), and Tᵤᵥ=−2(δSχ/δgᵘᵛ)/√(−g). Vary all fields by their Lie derivatives for a compactly supported infinitesimal coordinate change. Integration by parts gives the exact local identity

    ∇ᵤ Tᵘ_ν = Eχ ∂νχ + Eφ ∂νφ.

This is the spectator contribution to the identity. The clock's own action contributes to its equation and stress. On the complete equations the total stress is conserved. In particular setting the separately computed Eφ from Sχ to zero is generally illegitimate. Choosing unitary gauge represents the same clock response through metric constraints.

In the local clock rest frame introduce a time displacement by φ=φ̄(t+π) with φ̄′>0. Because u uses the normalized gradient, the factor φ̄′ cancels. To first order u⁰=1 and uⁱ=−∂ᵢπ in a locally inertial frame. The interaction with two hard spectators is

    Lπχχ = −Z(1−c²) χ̇ ∂ᵢπ ∂ᵢχ,
    Eπ = Z(1−c²) ∂ᵢ(χ̇ ∂ᵢχ) ,       Eπ = φ̄′ Eφ at π=0.

At this leading local order there is no π̇ term in this variable. As a separate sign check, variation of lapse and shift gives T⁰⁰=Z(χ̇²+c²|∇χ|²)/2 and Tⁱ⁰=−Zχ̇∂ᵢχ. The free spectator equation gives ∂ₜT⁰⁰=Zc²∂ᵢ(χ̇∂ᵢχ); hence ∂ᵤTᵘ⁰=−Eπ, in agreement with raising the time index in the covariant identity. Spatial translations still have their usual conservation law. A time-label reparametrization changes Eφ and ∂νφ inversely; their product is invariant. Canonically rescaling π changes its vertex and its coordinate-shift transformation inversely.

### Why the compensating term survives

Let p=(E,**p**) be a positive-energy hard pole, E=c|**p**|, and q=(ω,**q**) the inserted momentum. Use a wave exp(−iEt+i**p**·**x**) and a conjugate hard leg with p′=p+q. The Fourier coefficient of Eπ is proportional to iZ(1−c²)**q**·(E**p′**+E′**p**). The two conjugate gradients add. With the initial hard leg on shell, the adjacent propagator has inverse

    Z[(E+ω)²−c²|p+q|²] = 2ZE(ω−v·q)+O(q²),       v=c²p/E,

where bold momenta in dot products are spatial. The clock insertion on this leg per hard amplitude is, up to the common amplitude phase and routing sign, (1−c²)(**p**·**q**)/(ω−**v**·**q**) at leading order. It has soft order zero at generic angles. Taking ω=|**q**| for the tensor gauge variation and 0<c<1 avoids a collinear zero of the denominator. Orthogonal directions can give zero. The original transverse radiative tensor amplitude can have order 1/|q|; its *longitudinal contraction* has order zero, exactly the order being compared. The inserted clock source is an operator in the Ward identity; it need not be a real outgoing clock quantum of tensor energy and momentum.

This leg calculation does not require each amplitude to have a nonzero sum. For example, to test the sum, permit a local weak χ⁴ hard interaction on the same background. Its contact contains no π at fixed g. In an elastic center-of-momentum process with initial antipodal momenta along **q** and final antipodal momenta perpendicular to **q**, the final pair contributes zero to the leading clock-leg expression. The antipodal initial pair has terms with opposite numerators and distinct denominators ω∓c|**q**|; their sum is nonzero. Crossing flips the sign of both initial contributions together. The soft direction and scattering angle may be perturbed continuously. The resulting source supplies the compensating variation of the clock background, regardless of which parametrization exposes the vertex. Spectator inverse-propagator terms or contact terms should be retained in an off-shell Ward calculation; they cannot be counted as an additional physical tensor polarization.

Take the frequencies and physical wave numbers of the legs well inside the Hubble radius, below the scattering cutoff, with the soft scale still much smaller than the hard one. Slow background changes and mixing can then be separated from this local principal calculation where a weakly coupled WKB regime exists. Taking q strictly to zero at fixed cosmology eventually exits that regime. This is not a global FLRW S matrix or a new cosmological squeezed theorem. The time-clock insertion survives already in the flat-frame expansion at fixed clock direction, so improving H/frequency does not establish the additional tensor-only hypothesis. The spectator cones have positive kinetic and gradient terms in the rest frame. A local measurement comparing arrival times using a common ruler and readout clock could distinguish them; its detailed source and coupling remain inputs.

### Independent finite-time shape check

In the [power-law example](cosmo-soft.md) take ε=1/2, so a=A(−η)⁻² and ν=5/2. The positive-frequency mode is proportional, up to constant phase and the plane wave, to (1+3i/x−3/x²) with x=−ckη. Its absolute square is 1+3/x²+9/x⁴. Dividing the field power by its η→0⁻ limit multiplies this expression by x⁴/9, giving exactly 1+x²/3+x⁴/9. At a shared finite epoch the normalized k² shape coefficient is c²η²/3. The ratio of two such coefficients identifies c₁²/c₂² while canceling the unknown common time scale and each constant normalization. This uses the same positive-frequency state, exponent, no extra transfer and a common Fourier ruler. Arbitrary state-dependent spectra or species-dependent calibration can erase that identification. It offers an explicit finite-time discriminator beyond the equal *late* spectra, independently of a local scattering interpretation.

### Prior art and disposition

Senatore and Zaldarriaga explicitly derive independent spectator sound speeds and the associated spatial Goldstone–spectator cubic in multifield inflation. Green, Huang and Shen study the broken-boost soft theorem with matter and explain the role of matter poles and the ordering of on-shell and soft limits. These are close precedents for the compensation mechanism. The present comparison uses a gravitational diffeomorphism identity for the explicit normalized-gradient model. It does not equate physical Goldstone and graviton emissions. [Multifield EFT, section 3](https://arxiv.org/pdf/1009.2093) · [Inflationary Adler conditions, section 3.3](https://arxiv.org/pdf/2208.14544) · [Stationary-vacuum premise](https://arxiv.org/pdf/1704.05071v2)

**Verdict.** Decisive for this proposed route from a rolling local patch to the specific tensor-only Ward premise, conditional on the stated operators and scales, and a corollary of established symmetry and EFT results. GR coupled to the same preferred medium gives the same identity and cone freedom with identical inputs. No empirical or predictive superiority follows. The local counterexample leaves the stationary-vacuum derivation intact. A new symmetry excluding the independent clock-normal kinetic coefficients, or an independent dynamical condition that cancels the clock insertion for every admissible hard process, would reopen the common-cone claim.
