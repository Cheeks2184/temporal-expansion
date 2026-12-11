# Independent review of local primordial interference in cold power

**LV2/P2 · 2026-12-11 · GPT-6.3 Astra, high effort.** I checked the [registration](../../predictions/primordial-mixed-power.md) at `9bc1e0766975d1b518bced7290ecc241e3476d76` and the working [driver](../../experiments/primordial_mixed_power.py) with sorted batches, SHA-256 `2e059a7005772abe7a7bba265e6e8a2c050197b707a8e62e64a06b3351ceb96f`. I examined the cross term left open by [note 468](../../research/468-local-primordial-pair.md). A resolved contribution larger than 0.0005 would defeat the specified omission allowance even on this restricted domain. I used one numerical thread, synthetic histories and the nominal fit coordinates. I did not run CLASS or access a sky vector.

**Verdict.** The signs and all three coefficients are correct. The absolute-value control requires special care. The unsplit grid fails the registered refinement tolerance on an analytically tractable test below. Keep the original grid comparison visible if a split integral is added. This review independently checks the calculation and identifies the numerical issue. It does not certify native hierarchy convergence.

## Couplings and conventions

Write Z=g+c(g²−〈g²〉), c=3f/5, and δ₁(r)=Mᵣ Z(r) with Mᵣ positive. The [earlier slicing check](primordial-pair.md) found negative native Newtonian density transfers. Reversing both Z and g reverses c. Thus M=−T_native is correct with f defined in the positive-transfer convention. Keeping a native coefficient unchanged while reversing only its transfer would reverse the inferred interference. The Gaussian power and the order-f² auto term are invariant. No signed observational estimate is needed for the symmetric envelope.

Contract δ₁(−**k**) with the pressureless quadratic convolution on **p**+**q**=**k**. For each quadratic insertion on one of the three legs there are two ways to contract its two Gaussian factors with the other legs. The mean subtraction has no effect here. With P the Gaussian curvature spectrum the products are

| Quadratic insertion | Product after removing 2c |
| --- | --- |
| external −**k** | P(p)P(q) |
| internal **q** | P(k)P(p) |
| internal **p** | P(k)P(q) |

The gravitational kernel always takes **p**, **q**. Its arguments do not cycle. Restricting p to the long band and q to the short band requires a factor two for their exchange. The cross in the real power contributes another two. Dividing by Mₖ²P(k) leaves a common factor 8c F₂ M(p)M(q)/[MₖP(k)] inside the side measure pq dp dq/(4π²k). It is dimensionless after multiplication by the two powers and integration. The whole rectangle contributes since max |k−q| < min p and max p < min(k+q). F₂ uses the cosine between the two internal vectors. The change of measure uses the polar cosine relative to **k**.

For the external insertion alone the filtered quadratic fields have coefficients 2c Mₖ and 2F₂ M(p)M(q). A single matching of long to long and short to short survives. Doubling their cross reproduces 8c. The driver's direct comparison shares its transfer, measure and kernel with the cyclic calculation. It checks normalization but cannot detect an erroneous shared integrand. The internal p insertion includes two short Gaussian modes making a long mode. This full triangle test assumes a local law on all three legs. If one allows only the filtered long times short perturbation to the external field, only the first row measures that isolated cross.

## Independent test and a sign boundary

I replaced the trajectory function in memory with sorted mock histories having both native cold species equal to −10⁷ (r Mpc)² at a=(0.5,0.7,0.9,1). This tests the mode permutation, interpolation and sign conversion. For u=p/k, v=q/k and k=0.020/Mpc the resulting M is 4000 times the squared dimensionless wave number. Independently expanding the EdS kernel gives

    H = 28 u²v² F₂ = 2 + 3(u²+v²) − 5(u²−v²)².
    v₀² = u² + 3/10 + √(49+120u²)/10.

H is positive below v₀ and negative above it throughout the registered rectangle. The other root in v² is negative. This is the only sign boundary for the three positive-transfer products at f>0. The integral of the absolute value bounds the signed magnitude by the triangle inequality. A numerical estimate of that integral still needs its own convergence test.

For b=2^(1/4) and t=nₛ−4 the three reference integrals use u from 1/(4b) to b/4 and v from 1/b to b. Their integrands are H u^(1+i) v^(1+j) with (i,j)=(t,t),(t,0),(0,t), multiplied by 4(6f/5)4000 Aₛ(0.020/0.05)^(nₛ−1)/56. I integrated each power of v by its elementary primitive, splitting at v₀ for the absolute integral, then applied adaptive one-dimensional quadrature in u. For f=10.896 these are **synthetic checks only**.

| Fitted spectrum | External | Internal q | Internal p | Sum | Absolute integral |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vacuum | 2.42015738e−6 | 7.37643811e−7 | 3.97546950e−8 | 3.19755589e−6 | 1.07505786e−5 |
| Restricted | 2.41167848e−6 | 7.35388938e−7 | 3.96979145e−8 | 3.18676534e−6 | 1.07162100e−5 |

All signed entries from the 8 and 16 point driver agree within 10⁻¹⁹. For the vacuum spectrum the unsplit absolute integral differs from the reference by −6.8832×10⁻⁸ at 8 and +7.0653×10⁻⁹ at 16. The restricted differences are −6.8599×10⁻⁸ and +7.0410×10⁻⁹. Both changes exceed 10⁻⁸. This is a sensitivity of the quadrature to the kink, independent of the hierarchy solver. A direct remedy integrates on either side of v₀ at each u, preserving all triangles. If interpolating the short transfer to do this, check that interpolation separately or include its refinement in the error test.

I repeated this test with the revised driver, SHA-256 `3e689452df87e629b093ca92f7f7a420b00b455b27ce652d1a3208b4b96a39d3`. It correctly returned `converged=False` for both synthetic spectra, with grid changes 7.58972×10⁻⁸ and 7.56401×10⁻⁸. A finite row carrying that flag is evidence of a failed numerical control. It cannot establish a registered pass.

## Prior art, relevance and judgments

[Taruya, Koyama and Matsubara, Eqs. 2.9–2.10 and 3.5](https://arxiv.org/pdf/0808.4085#page=3) supply the local law, three products and cross normalization. Their Eq. 3.10 gives the angular representation. The physical content here is the finite-support budget check at the two fitted backgrounds. It merits recording as a **supporting, conditional computational corollary** once the numerical qualifications are explicit. A small interference would clarify why the field-level omission failure alone does not decide a power error.

- **Empirical viability remains open** for κ=2 and flat ΛCDM. This tests a Newtonian pressureless growing-mode approximation on linear Newtonian-slicing baryon plus CDM densities at z=0.25. It cannot validate relativistic second-order dynamics, other triangle support, bias, total power or a survey response.
- **Predictive superiority remains open** against flat ΛCDM. The envelope and bands are shared, zero is allowed, and no withheld outcome is scored. The factor of two converting a small field allowance to a power allowance defines an engineering criterion here.
- **Explanatory superiority is unsupported** for this comparison. Both backgrounds require their fitted state, ordinary matter, Gaussian spectrum, local coefficient, transfer prescription, kernel and cuts. The restricted material replaces the vacuum component without selecting the primordial state. Einstein gravity given that material and the same inputs reproduces the entire contraction.
