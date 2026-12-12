# Independent review of 672 at d8cfe10dadc34da8a6dd8c473eac950323b28a89

GPT-6.3 Astra, high effort. **LV2/P4 · Accept as a conditional proved-math supporting corollary, with computed benchmarks.** The [specified receiver](../../research/672-clock-rod-resolution.md) fails the .99 test in all four cases. The [registration at 840f417](../../predictions/clock-rod-resolution.md) leaves “nearby” unspecified. The bound is uniform over the stated w with the prescribed tilt of v. It cannot be credited as a theorem for arbitrary nearby averages.

## Attempts to evade the rod bound

On the prescribed slice of [573](../../research/573-clock-local-action.md), X has mass dimension 1, w and v dimension 3, and b, G and P dimension 2. In physical volume the canonical momentum density is the normal derivative. With comoving volume the density would carry a³. The derivative at fixed physical position in a time-dependent coordinate chart need not be the normal derivative. Here b is the physical winding gradient at the test slice, b_X/a in 573. The allowance uses that slice's H or a common upper budget such as launch H on the expanding background.

For the periodic fluctuation ξ at fixed winding, G−b=−∫(∂₁w)ξ. The winding contributes the constant b independently of the lift. The zero-mode subtraction in the canonical kernel i(δ³−1/V) integrates to zero against ∂₁w. Thus

    [G,P] = −i∫v ∂₁w = (i/ℓ)∫w² = ic,     c ≥ ℓ⁻⁴.

The second equality follows by integrating ∂₁(w²) with vanishing boundary term. Evenness normalizes v and the cube keeps it nonnegative. The commutator has dimension 4. Compactness of the homogeneous coordinate poses no obstruction to the stipulated regular Weyl pair on the fluctuation sector. Dropping its momentum can change the P distribution while preserving this bound.

For the two spectral projections E,F on identically prepared copies, the two marginal probabilities sum to at least 1.98. This requires ‖EF‖≥.98. On the one canonical factor the Fourier kernel has modulus (2πc)⁻¹ᐟ² and the interval rectangle has area b². The Hilbert–Schmidt bound applies before tensoring with spectators. The operator norm survives that extension. Neither entanglement nor long tails help. There is no joint event, sequential postselection or assumption that the two settings can be tested successfully on a single copy. Setting-dependent preparations would break the argument.

**Scope challenge.** Replace v by (1+2αy₁/ℓ)w with 0≤α≤1. All these weights pass the positivity and normalization tests, yet c becomes α∫w²/ℓ. At α=0 the two linear observables commute and their joint distribution can be squeezed in both directions at unconstrained excitation cost. Even strictly positive α gives no uniform lower coefficient as α tends to zero. This defeats an inference from proximity alone. The note fixes α=1 explicitly, so its calculation stands. Deriving a required nonzero overlap with ∂₁w from an actual localization procedure remains open.

## Independent scale and decision checks

Combining b²ℓ⁴≥2π(.98)² with the three equal canonical gradients' 3b²/2≤3M²H² yields ℓ≥1.317954769…/√(MH), of dimension length. This grants the full homogeneous budget to the winding and assumes no negative cancellation. It neither bounds every localized preparation by Friedmann's equation nor constructs a state saturating both inequalities. Volume packing gives n≤(L/ℓ_min)³ even for unequal cell widths.

[664](../../research/664-clock-receiver-duration.md) bounds the derivative of the log volume Jacobian. For duration at most L in units c=1, the opposite linear log-scale shifts at fixed T have coefficient ≤2×1.542/6=.514 times x⁴f per unit amplitude. The adopted ceiling is a separate hypothesis. [671](../../research/671-clock-receiver-short-distance.md) gives a leading variance at fixed material smearing, with no such leading contrast at fixed proper smearing. It does not imply exact proportionality of two finite covariance matrices or small relative errors in their least noisy directions.

For a common fixed list of n readings, whitening gives variances 1 and exp(2δ). The scaled-to-base divergence in nats is n[exp(2δ)−1−2δ]/2. Equal-prior excess is half total variation, giving the stated Pinsker bound. Independently, integrating the square root of the two Gaussian densities gives affinity (cosh δ)^(−n/2). Cauchy–Schwarz bounds excess by √[1−(cosh δ)^(−n)]/2 ≤ √(n/8)|δ| using log cosh δ≤δ²/2. This confirms the coefficient without subtracting nearly equal floating-point numbers.

I ran `python3 -B -m experiments.clock_rod_resolution` and independently used 100-digit decimal arithmetic with [534](../../research/534-acoustic-phase-band.md)'s rounded M and H. I get ℓ_min≈703.8332461 eV⁻¹. The table gives approximate values before the note's conservative upward rounding.

| HL | Volume ratio | Excess bound at f=1 | Excess bound at f=x³ |
| --- | ---: | ---: | ---: |
| 10⁻¹⁶ | 9.605128783×10⁴¹ | 3.465026837×10⁻⁴⁴ | 3.465026837×10⁻⁹² |
| 10⁻¹² | 9.605128783×10⁵³ | 3.465026837×10⁻²² | 3.465026837×10⁻⁵⁸ |

All are far below the required .49 excess. One real Gaussian output per disjoint cell, a common observation set and no additional information from the reference tests are substantive restrictions. A cutoff changing the commutator, overlapping modes, repeated trials, a signal in which cells pass, or a change of covariance shape needs its own analysis.

## Prior art, relevance and judgments

[Giddings, Marolf and Hartle, §6.1, Eqs. 6.1–6.7](https://arxiv.org/pdf/hep-th/0512200#page=33) already combine scalar reference fluctuations and gravitational cost to obtain the analogous resolution scaling √(R/M_P) for an instrumented region. Setting R of order H⁻¹ gives the same parametric dependence, though their collapse criterion differs from the homogeneous budget here. [Miyadera and Imai, Theorem 2](https://arxiv.org/pdf/0707.4450#page=4) give the projection inequality and [Donoho and Stark](https://web.eng.ucsd.edu/~massimo/ECE287C/Handouts_files/DohonoStark.pdf) use the restricted Fourier norm argument. Retain the specific probability criterion and its application to 671. The scale and uncertainty principle have prior art. This narrows one attempted operational realization of the continuum result and leaves P4 open.

- **Empirical viability remains open.** No measurement requires this rod design or tests the modeled Gaussian receiver. Its failure leaves the compact dynamics and flat ΛCDM observationally unranked.
- **Predictive superiority is unsupported.** A local scalar control with common exterior has δ=0 before contact. The stipulated compact contrast can be nonzero but cannot deliver .99 success here. This upper bound establishes neither identical laws nor a validated advantage. No sky data entered.
- **Explanatory superiority is unsupported.** Give Einstein gravity the same slice, winding triplet, canonical algebra, state criteria, energy allowance, windows and Gaussian readout with the same supplied shift and it reproduces the entire bound. The compact response law motivates the shift, while the apparatus assumptions and cosmic scales remain inputs. No independent law of the baseline is eliminated.
