# LV2/P4 · Independent review of the finite acoustic band

I reviewed [534](../../research/534-acoustic-phase-band.md) and its [rational check](../../experiments/acoustic_phase_band.py) at `e32e96621c35f6799d636505a44ebace5e61ece8` against the [registration](../../predictions/acoustic-phase-band.md) at `838ffa0`. Assignment was GPT-6.3 Astra at high effort. I reconstructed the canonical map and phase bounds analytically, ran `python3 -B experiments/acoustic_phase_band.py` and checked supplementary inequalities with exact fractions in memory, using one numerical thread.

**Verdict.** Pass the conditional 1% certificate for the specified harmonic and both signs of the small coefficient. Accept the negative kinetic counterexample for that harmonic. Retain as a supporting proved-math corollary with a computed arithmetic check. LV2 and P4 remain open. A missing momentum shear, an uncontrolled accumulated phase or a failed endpoint inequality would have defeated the certificate. I found none. Below I give a stronger objection to the large budget for separate review.

## Canonical map and transfer

On the fixed metric, the connection terms in the covariant spatial acceleration cancel between the temporal and spatial parts of the convective derivative. Equivalently the lapse in the inverse clock slicing is 1+π̇ to first order. Thus aᵢ=∂ᵢπ̇. With [530](../../research/530-expanding-clock-hessian.md) and [423](../../research/423-clock-acceleration-matching.md), the mode action in σ has

    2Lπ = Z²[(1+r)π′² − (k²−3a²Ḣ)π²],
    Π = Z²(1+r)π′,      Z² = a² F/c.

After U=Zπ add the total derivative (lU²/2)′ to L. At a fixed endpoint the map is U=Zπ, p=Π/Z+lU, with determinant one and no β dependence in the map from (π,Π). It gives p−lU=(1+r)(U′−lU). Equal canonical data therefore need not give equal π̇. The Legendre transform subtracts r(p−lU)²/[2(1+r)] from the base Hamiltonian. No r′ term is missing in this first-order description. Since Z is proportional to a√(1−x), differentiation gives l=(aH/c)(1+3x) and l′+l²+3a²Ḣ reproduces P including the 6x contribution to the coefficient of Ḣ.

In y=(√k U,p/√k), s=k(σ−σ₁), put d=l/k, g=r/(1+r), h=P/k². The generator is J[I−h e₁e₁ᵀ−g vvᵀ], with J₁₂=1, J₂₁=−1, zero diagonal and v=(−d,1)ᵀ. Removing the free rotation preserves the Euclidean operator norm. The residual norm is at most |h|+|g|(1+d²). Ordered integration proves the stated exponential estimate on every prefix. For a unit input, every output stays in a disk of radius ε<0.008071 about the free unit vector. Its radial error is at most ε and its continuously lifted phase error is at most arcsin ε radians. Continuity on all prefixes excludes hidden full turns. This gives no relative error guarantee for a single component near its zeros.

## Inequalities and replay

The endpoint checks on c, H and F work because both terms of H² decrease and √x(1−x) peaks at 1/3. In particular 31/800+0.69(285/923)>1/4. Writing u=−Ḣ/H², the Friedmann history gives u=3(1−xΩ_dark)/2. Thus

    1.5 + 18(x−1/3)² ≤ P/(aH/c)² ≤ 5−3x+18x² ≤ 20.

The last bound follows by convexity on [0,1]. The cancellation of one frequency factor in ∫|h|ds leaves 20∫(H/ω)d ln a. The other integral uses |d|≤4H/ω and |g|≤|r|/(1−|r|). The maximum physical momentum is k at a=1. The [533](../../research/533-clock-derivative-monopole.md) regular diagnostic obeys E₀⁴/H₀⁴ > 6·10¹²⁰(17/209)³ from ρ/c>2M²H₀² and M/H₀>10⁶⁰. It tests the stipulated base derivative channel, without recalculating scattering at nonzero β.

I recover 1/2100, curvature 0.006666666667, kinetic 0.0013387549425, total error ceiling 0.0080700255663 (rounded up) and large negative r(1)=−6.15942029. The script's total<1/101 is exactly sufficient for total/(1−total)<0.01. It checks the numerical substitutions. The continuum inequalities and canonical derivation are analytical, with no formal proof implied. Loss of positivity in the truncated model is stronger than failure of a sufficient bound, and extrapolation to a physical ghost remains unwarranted.

## Reviewer extension · Can another k cover the whole larger budget?

This additional argument is my own and needs independent checking before promotion. Within the same isolated quadratic model, **every** k passing H/ω≤0.01 admits a **positive** β≤10⁻⁸M² for which even the final transfer fails 1%. The offending β may depend on k. This addresses a common k for the entire interval of coefficients.

Write K=k/H₀. At a=2, H/H₀>0.5 and c<0.29 imply K>340. Choose β*/M²=0.003·0.3105/(0.85 K²)<10⁻⁸, so r(1)=0.003. Exactly r(a)=0.003(c₀/c)a⁻⁸ for this choice. On [1,1.1], c>0.87 and s spans at least 0.87 K/11>26, since ds=K c da/[a²(H/H₀)]. There g>0.00139 by r≥0.003/1.1⁸. Throughout the full interval |d|≤0.04 and h>0.

Launch y=e₁ and write y=R(cos θ,−sin θ) with θ(0)=0 and R>0. The generator above gives the exact phase delay δ=s−θ,

    dδ/ds = h cos²θ + g(sin θ+d cos θ)².

For all β between zero and β* the delay is nondecreasing in s. If at β* the final delay were ≤0.011, then on the first 26 units |sin²θ−sin²s|≤0.011, and the cross term in the square is ≥−0.04. Since ∫₀²⁶ sin²s ds≥12.5, the delay would already exceed 0.00139[12.5−26(0.011+0.04)]=0.01553186. This contradicts the assumed ceiling.

At β=0 the final delay is at most 20·0.01 ln 2<0.14. If it is already ≥0.011, a sufficiently small positive β retains a delay strictly between 0.0105 and 0.15 by continuity. Otherwise some β in (0,β*) gives exactly 0.011 by continuity. In either case the distance from the free unit vector to the output ray is at least sin(0.0105)>0.01, regardless of amplitude. This avoids any ambiguity from phase wrapping at β*. The failure concerns uniform precision relative to free rotation, even with positive kinetic energy. It says nothing about a separately selected k for each β or about observational adequacy.

## Prior art, relevance and judgments

[Khoury and Piazza, Eqs. 2.1–2.4](https://arxiv.org/pdf/0811.3633v4) use sound-horizon time and a canonical pump field for a curvature mode. The inverse clock here has an additional 3a²Ḣ term. [Blas, Pujolàs and Sibiryakov, Eq. 6](https://arxiv.org/pdf/0909.3525v1) identify the lapse gradient with normal acceleration. [Baake and Schlägel, Theorem 1](https://arxiv.org/pdf/1011.1775v3) give the ordered-integral exponential majorant. The useful specialization is a signed finite-time certificate across the illustrative end of acceleration. Its relevance is supporting because an instantaneous hierarchy alone gives no accumulated transfer guarantee.

- **Empirical viability remains open.** The prescribed dust and rolling background, external metric, coefficient range and cutoff are inputs. No measured growth or expansion residual against flat ΛCDM enters.
- **Predictive superiority is unestablished.** The regular harmonic has a bounded canonical error relative to the free oscillator. A scalar with identical reduced action and initial data ties it exactly. Flat ΛCDM has no corresponding dark oscillator or shared observed phase here.
- **Explanatory superiority is unsupported for this result.** Given the same geometry, time standard, mode and boundary preparation, the volume premise and charges supply c and F. A scalar supplied those same functions and acceleration coefficient reproduces the calculation. Neither route fixes the matching budget, the physical cutoff or the omitted operators. A matched coefficient range and remainder bound in the gravitating matter system would change the assessment of control.
