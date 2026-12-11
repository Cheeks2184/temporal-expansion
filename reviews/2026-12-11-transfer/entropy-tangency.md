# Independent review of entropy-gradient tangency

**LV2/P1–P3 · 2026-12-11 · GPT-6.3 Astra, high effort.** I examined the working [note 490](../../research/490-entropy-tangency.md), SHA-256 `d1c35997d5a187b5f195398794326108ec50cffd1a3e26728608c6c447cc572d`, against `2292e2e363c4598ec62cc9e896eec8b57c2847fc`, including [471](../../research/471-curvature-and-entropy.md) and [187](../../research/187-plane-dark-compression.md). The working note was outside that revision. The question is whether shift, shear or fluid dynamics can preserve the proposed equality for the nonuniform expanding data of 471.

**Verdict.** Accept the failure of exact persistence as conditional proved-math, supporting, corollary. The sign and factor are correct. The result concerns a necessary first derivative of any smooth development. It neither constructs a development nor selects a primordial state. Keep the clock-slice definition of the covector. Specify separate radiation stress conservation for the Euler check and qualify the sentence about initial tilt as below.

## Physical and constraint checks

Use the positive lapse and regular rolling branch with fixed positive A,b,W,Q on the compact boundaryless slice. Here X is proper volume per label. At fixed time, λ is uniform, B²=AX²+b², N=B/X, ρd=|λ|B/b² and pd=−|λ|/B. Thus

    D ln ρd = (A/N²) D ln X,       (ρd+pd)/ρd = A/N²,
    D ln N = −c_d² D ln X,         c_d² = b²/B².

For ideal radiation pᵣ=ρᵣ/3 and ρᵣ=Cσ^(4/3) with constant C, so the radiation term is D ln σ. Independent composition gradients, dissipative entropy production and a collisionless hierarchy are outside this closure. The initial radiation of 471 has σ proportional to X. The uniform radiation of 187 generally does **not** satisfy that matching. Only its dark identities and winding argument are needed.

Let ∂ₜ=Nn+β and T=∂ₜ−£β on spatial fields. If uᵣ=Γ(n+v), with v spatial, entropy conservation in divergence form gives

    T ln σ = −Nθ − T ln Γ − Dᵢ(NσΓvⁱ)/(σΓ).

Coincidence on the **whole leaf** sets v and its spatial derivative to zero. Normalization then gives TΓ=0 even with nonzero relative acceleration. Coincidence at a single point would be insufficient. For general initial tilt both the Lorentz factor derivative and the flux matter. Stating only a flux divergence could obscure the former. Radiation Euler acceleration additionally uses separate momentum conservation, as follows for minimally coupled Einstein gravity with separately conserved dark stress and only these two components. Entropy conservation alone would allow a transverse force.

Dark energy conservation gives κλ+(A/N²)T ln X=−(A/N²)Nθ. Using T dV=Nθ dV and integrating Lie derivatives of volume forms to zero gives

    0 = ∂ₜW = ∫s[2Nθ+(N²/A)κλ] dV,
    ∂ₜI = −(κλ/A)∫XN² dV = −κλ(I+b²W/A),     I=∫X dV.

The latter equation preserves Q=|λ|(AI+b²W)/b² identically. Fixing charge introduces no second competing value for κλ. The factor two in the first line arises because both s and the volume element contribute the expansion with the same sign.

## Covariance, signs and shear

Spatial exterior differentiation commutes with T. On this untilted leaf T ln(σ/X)=N²κλ/A, so

    T E = (κλ/A) D(N²) = −2κλ(N²−A) D ln X/A.

The projected £ₙE equals T E/N for the spatial covector extended to annihilate n. At E=0 throughout the leaf also £βE=0. Frame transport and the difference between Lie and projected covariant derivatives multiply E and vanish there. One must retain the lapse gradient when commuting normal evolution with D. For f=ln(σ/X), D(nf)+(nf)D ln N gives the full answer, whereas D(nf) alone loses half. A time relabeling preserving the leaves cannot change vanishing of the proper derivative. The formulas with fixed A,b and calibrated λ use the original clock normalization.

Trace-free extrinsic curvature drops out of the volume derivative. Perfect stresses have no anisotropic contraction with shear in their respective energy equations. Shear can affect subsequent expansion and compatibility with growing data. Holding the expansion fixed, it cannot cancel this first derivative. For θ=3H>0, κλ<0, so the derivative points along D ln X wherever nonzero. The homogeneous coefficient in proper time is +4θ c_d². A zero weighted expansion makes this first test inconclusive. Euler gives aᵣ−a_d=(c_d²−1/3)D ln X on the matched leaf. At the sound-speed crossing the linear acceleration difference vanishes while the density-gradient source remains. No thermodynamic entropy production is involved.

## Cheapest additional test performed analytically

Check the first nonzero gradient coefficient of the regular ideal-radiation solution in [443](../../research/443-adiabatic-clock-margin.md) using the conservation equations of [409](../../research/409-finite-abundance-matching.md). Use a nonzero scalar harmonic, Φᵢ=1, K=k/(aHᵣ), prime d/d ln a, no slip and the leading radiation limit of the rolling branch. Write dⱼ=δρⱼ/(ρⱼ+pⱼ), vⱼ=ℋθⱼ/k² with θⱼ the velocity divergence, and Δ=dᵣ−d_d. Both densities acquire the same additive gauge shift by separate background conservation. On the clock leaf Eᵢ=ikᵢΔ at linear order. Direct subtraction gives

    Δ′ = 12 c_d² (d_d+3v_d) − [k/(aH)]²(vᵣ−v_d).

The dark rest term tests the sign independently. The background pressure derivative is −3c_d², giving an intrinsic pressure difference of 4c_d² times the rest density perturbation. For Φ=1−K²/30+O(K⁴), the radiation Einstein constraints give δᵣ=−2(Φ+Φ′)−2K²Φ/3 and vᵣ=(Φ+Φ′)/2. Substituting in the dark momentum and energy equations gives, through K²,

    dᵣ = −3/2 − 7K²/20,       vᵣ = 1/2 − K²/20,
    d_d = −3/2 + K²/100,      v_d = 1/2 − 7K²/300,
    Δ = −9K²/25,              vᵣ−v_d = −2K²/75.

Indeed d_d+3v_d=−3K²/50, so Δ′=−18K²/25+O(K⁴), with velocity divergence contributing only at fourth order. Thus the regular mode has a relative gradient of order (k/a)K² in a proper frame even though Δ vanishes in the long-wave limit. The mode also has nonzero clock-normal shear at finite k. In longitudinal gauge the constant-time normals are shear-free, but the dark velocity contributes a trace-free velocity gradient proportional to (kⁱkⱼ/k²−δⁱⱼ/3)H K²v_d at leading order. The exactly shear-free and comoving slice of 471 cannot simply be identified with this growing solution. This calculation takes the rolling limit from positive enthalpy. It gives no regularity theorem at finite amplitude or physical prescription at an EFT cutoff. A cheap next extension is to retain the independent potentials in [450](../../research/450-collisionless-clock-margin.md) and compare the **ideal photon** gradient with the clock while varying the free-streaming fraction.

## Prior art and judgments

[Langlois and Vernizzi, Eqs. 72 and 78](https://arxiv.org/pdf/astro-ph/0601271v3#page=14) give nonlinear relative covectors and sources. On the expanding common-velocity leaf separate conservation yields the stated enthalpy normalization. Extending their definition through relative motion can change the time derivative, so the direct clock-slice calculation matters. [Malik and Wands, Eq. 3.30](https://arxiv.org/pdf/astro-ph/0411703#page=12) already describe intrinsic pressure and velocity sources at linear order. [Weinberg](https://arxiv.org/abs/astro-ph/0302326v1) establishes long-wavelength adiabatic solutions. [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) and [Nesterov](https://arxiv.org/abs/2505.13548v1) supply the fluid and spatial constraint context. The useful specialization is the definite sign fixed by winding for 471. There is no general obstruction to adiabatic growing modes here.

- **Empirical viability remains open** against flat ΛCDM for growth and lensing. No measured state, uncertainties or transfer to a likelihood enter.
- **Predictive superiority remains open** against flat ΛCDM. No withheld test or physical distribution of initial conditions follows. GR with the identical constrained material and data ties on this derivative.
- **Explanatory superiority is unsupported** for this selection rule. Common Einstein dynamics, minimal coupling, radiation law and entropy, plus the same clock, constitutive law, calibration, charge, winding and initial geometry in GR reproduce the result. Flat ΛCDM lacks the rolling clock. Neither description derives primordial statistics from the proposed equality.
