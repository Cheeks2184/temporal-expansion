# Independent review of note 596 at d27f2d7de89110c97176758a78510fd0d95263aa

GPT-6.3 Astra, high effort. **LV2/P1 and P3 · Accept as a conditional computed supporting corollary.** I checked [596](../../research/596-clock-offset-timelike.md) against the [registration at 450919c](../../predictions/clock-offset-timelike.md). A larger admissible speed, a missing Fourier factor of two or an incorrect lapse correction could invalidate the one-point obstruction. All three checks pass. At 9 MeV the probability of a timelike gradient everywhere at launch is below .96833. At 6 MeV this test cannot decide the .99 requirement.

## Physical speed and metric

On the bounded branch of [589](../../research/589-clock-local-offset.md), P=a³ρv starts at zero. With C=ρ⋆√r, its derivative can be factored as

    P_a = 6 C a⁴ t √g [H_b(t)t²/Hᵣ] [Hᵣ/(Ha²)] [V²/(ρρ⋆)].

The last ratio is at most one since ρ≥V and V≤ρ⋆. Up to aᵢ, t/d≤(1+3.02/200⁴)^(1/5)<1.000001. Integrating a⁴ and dividing by aᵢ³ρᵢ gives a coefficient at most 1.2×1.001×1.000001/.99999 < 1.201214 in vᵢ/(√r d aᵢ²). Hence √Vᵢ vᵢ is bounded by 5.28967411×10⁻³⁴ eV² using the looser 1.202 and the [590 inputs](../../research/590-clock-offset-interactions.md) ρ⋆=2.72×10⁻¹¹ eV⁴ and r=.178. These values are essential to the numerical verdict. The full range of r in 589 is wider.

The [591 variable](../../research/591-clock-offset-forcing.md) H U is the perturbation of n·∂Y. Setting Uᵢ=0 fixes the normal derivative of Y, allowing the coordinate derivative perturbation vᵢΨᵢ. There is no further lapse factor. For the prescribed slice the invariant norm is

    (∂Y)² = −vᵢ² + |∇δqᵢ|²/[Vᵢ aᵢ²(1−2Φᵢ)].

Here √Vᵢ in δqᵢ=√Vᵢ δYᵢ is spatially constant. This uses the norm of the supplied linear Cauchy variables. It does not specify a second-order completion or set the perturbation of the normal derivative of the nonlinear canonical field to zero.

I recover curvature rms 5.375804319×10⁻⁵. Its factor in Φᵢ is (1+.4f)/(1.5+.4f)≤14/19 for 0≤f≤1. The [compensated independent field](../../research/594-clock-offset-noise.md) adds zero to Φᵢ. At the test point, |Φᵢ|≤.001 allows at most √1.002 on the speed side, attained at negative Φᵢ. The discarded probability is below 1.91×10⁻⁷⁵ with the looser rms 5.38×10⁻⁵. A union bound requires neither independence from the gradient nor a bound on Φ everywhere.

## Independent normalization and replay

I ran the [driver](../../experiments/clock_offset_timelike.py) and the box and reheating replays serially with one numerical thread using `/home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python -B -m experiments.clock_offset_timelike` for 596. The driver prints the result without threshold assertions. I checked it separately as follows.

I enumerated integer triples n lexicographically above zero in [−33,33]³, keeping .05≤2π|n|/1000≤.2. There are 66,470 conjugate pairs. For unit dimensionless power, each real cosine and sine coefficient has variance twice the signed complex variance, giving 1/(2π|n|³) per real coefficient. At any point sin²+cos²=1. With h=.6716280741178966 from the [refined rolling fit](../../data/induced-primary-fits.json), put Q=2πh×6.39493×10⁻³⁰/(1000 aᵢ) eV. Direct summation gives

    Q² Σ_pairs nⱼ nₗ/(2π|n|³) = 1.152817717053473×10⁻⁴¹ eV² δⱼₗ.

Reflections and permutations suffice for this identity. Gaussianity then gives independent components at one point. Multiplying the square root by H_I/(2π), with H_I=3Γ from [595](../../research/595-clock-offset-reheating.md), reproduces the component rms. I integrated √(2/π) x² exp(−x²/2) from z to 20 as a check on the CDF. The omitted upper tail is below 3×10⁻⁸⁶.

| T_RH (MeV) | H_I (eV) | σ (eV²) | z | One-point upper bound including metric tail, rounded up |
| --- | --- | --- | --- | --- |
| 6 | 1.465772666×10⁻¹³ | 7.920763959×10⁻³⁵ | 6.684912174 | .999999998923 |
| 9 | 3.297988498×10⁻¹³ | 1.782171891×10⁻³⁴ | 2.971072077 | .968322188 |

Everywhere success implies success at this fixed point. The table supplies no lower bound on everywhere success. In particular the 6 MeV row cannot certify a clock. At 9 MeV let E denote passing the simultaneous excursion test and A timelikeness everywhere at launch. Using the 595 bound gives Pr(E ∩ Aᶜ) ≥ 1−.968322188−2.89×10⁻¹⁰ > .03167781. Thus failures persist within the small-excursion ensemble without assuming independence or interpreting the upper bound as the actual box probability.

## Prior art, relevance and judgments

[Babichev, Mukhanov and Vikman, Eqs. (2.4)–(2.5)](https://arxiv.org/pdf/0708.0561v1#page=4) give the effective metric criterion. For w=∂Y the determinant of the displayed principal inverse metric is det(g⁻¹)/(1+w²). Scaling w continuously from zero preserves signature for 1+w²>0, including w²=0. [Corollary 1.6 in the Einstein–massless-scalar problem](https://arxiv.org/pdf/2104.03771v2#page=7) gives a different example of regular evolution losing a timelike scalar gradient. [Gaussian peak statistics](https://arxiv.org/pdf/1301.7437#page=9) already use a three-degree chi-square law for the squared gradient. Retain 596 for applying these distinctions to the registered finite lattice with zero incoming normal velocity perturbation. No general obstruction to the local scalar or the compact action follows.

**Empirical viability.** The 9 MeV preparation fails a synthetic clock requirement. The prescribed band, noise transfer and rate ratio have no measured joint likelihood here. Neither an observed exclusion nor an absolute thermal-history comparison with flat ΛCDM follows.

**Predictive superiority.** GR with the identical local scalar and data ties on this calculation. There is no held-out observation or advantage over flat ΛCDM, which requires no rolling dark clock.

**Explanatory superiority.** Unsupported. Both local descriptions supply Einstein gravity, minimally coupled dust and radiation, the reconstructed potential and scales, displaced bounded branch, periodic band, compensated Gaussian launch and H_I/Γ. Either derives the same probability limit. No input is eliminated. A physical preparation and control of nonlinear initial constraints would be needed to carry the conclusion beyond this diagnostic.
