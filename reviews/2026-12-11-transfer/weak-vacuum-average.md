# Independent challenge of the first weak insertion in vacuum

**LV2/P1 · 2026-12-11 · GPT-6.3 Astra, high effort.** Accept the signed limit, phase-independent mass readout and the two inconclusive envelope tests in [484](../../research/484-weak-vacuum-average.md). The stated ceilings also cover the continuous reconstruction on [0,65]. The distinction matters. In a retrospective integration of that reconstruction the actual errors are below 10% at both phases. Simply evaluating the oscillations on the 256 QR nodes gives an apparent 10.82% error at phase 1000. Neither procedure establishes a physical breakdown of vacuum averaging.

I examined the [registration at 112fb6b](../../predictions/weak-vacuum-average.md), [483](../../research/483-frozen-weak-galerkin.md) and working files. SHA-256 prefixes were `c30200fdc440ba58` and `7766e40989ca8318` for the [assembly](../../experiments/frozen_weak_galerkin.py) and its [table](../../data/frozen-weak-galerkin.csv), `7696a6cfe764c0a3` then `f83be7d380db9024` for the [averaging driver](../../experiments/weak_vacuum_average.py), `8d07484815d426ee` for the [four rows](../../data/weak-vacuum-average.csv) and `7bc75802bb8c697c` for the draft. Both driver versions reproduced all four rows byte for byte with one numerical thread, NumPy 2.5.5, SciPy 1.18.1 and FortEPiaNO 6cac851. The revised maximum over the two y norms is appropriate. I used the same collision matrices and independently checked the propagation, reconstruction and readout. The [483 review](frozen-weak-galerkin.md) separately evaluated the collision integrals. No survey input entered.

## Signed response

Put P = √w √wᵀ, V = diag(w × (1,1,1)), Q = I−P and E = V−QVQ. Direct matrix construction gives v = (0.280656, −0.652144, 0.371488), E = PV+VP and E₃₃/v₃ = 0.0448. The incoming matrix commutes with the vacuum Hamiltonian. The first variation in the collision multiplier is therefore the free propagation of a constant source integrated over remaining times from zero to the full duration. The V part has zero electron trace at all times. For the E part the diagonal electron trace divided by v₃ is A = 0.366056252928. The three paired coefficients 2PᵢⱼEᵢⱼ/v₃ are approximately −0.40884921, +0.05305020 and −0.01025724. Their sum is exactly −A by Tr(PE) = 0. Uniform time averaging gives sin(x)/x for each real pair. Reversing the frequency sign leaves this result invariant.

At order 24 the X and E number slopes are +0.1052803541 and +0.2145947032 per frozen e-fold. Thus the **difference is positive**, the electron reading goes from zero to +0.04001520103 in the infinite-phase limit, and the mass-three slope is +0.11017763694 at every phase since its projector commutes with free propagation. This agrees with [481](../../research/481-electron-pair-continuum.md). The constant and initial shape are represented at both dimensions. Dimension agreement of the two limiting readings tests no oscillatory quadrature. The largest zero residual is below 2×10⁻¹⁷ and the fast limit changes by less than 5×10⁻¹² over all rows.

## Continuum norm check

The positive QR metric gives ‖y‖ = 4.767471857067741 versus 4.767471857067842 on the full Fermi half-line. Combining |sinc(αr/y)| ≤ y/|αr| with Cauchy–Schwarz gives the stated error bound. Its factor before ‖d‖/|α| is 1.958053626667. QR orthogonality by itself only controls the discrete norm.

For an independent check I fixed the computed binary64 inverse triangular matrix R⁻¹ and coefficients d = (e−x)/(one·h) as inputs. I evaluated the analytic trial functions times R⁻¹d in the continuous measure y² exp(−y)/(1+exp(−y))² dy. The shifted Fermi shape uses exact ξ = 0.1 and its analytic scale. I integrated the reconstructed initial and X shapes as well. The ratio of discrete to reconstructed initial number lies between 0.99999999999987 and 0.99999999999991. Applying that ratio changes none of the quoted decisions.

| Order / dimension | Continuous ‖d‖ with driver normalization | Upper bound on absolute phase times error |
| --- | ---: | ---: |
| 16 / 8 | 23.295838761046 | 45.61450158 |
| 16 / 12 | 23.296423358039 | 45.61564625 |
| 24 / 8 | 23.295838756127 | 45.61450157 |
| 24 / 12 | 23.296423358910 | 45.61564625 |

The analytic norms are slightly smaller than the QR values here. Evaluating the small shifted Fermi difference with a rounded scale can reverse that tiny discrepancy. Use **0.45616 and 0.045616** as outward ceilings. Both exceed the 0.00400152 allowance. The continuous mass and fast readings differ from the tabulated values by less than 3×10⁻¹¹. This check bounds integration of the fixed reconstruction. Errors of the collision quadrature, radial truncation and upstream floating point assembly are outside it.

For reproducibility I used mpmath 1.3.0 interval arithmetic at 75 digits on 130 half-unit panels with 40-point Gauss–Legendre integration per panel. Bracket each 100-digit Legendre root estimate by ±10⁻⁶⁰, check disjoint brackets and opposite polynomial signs by interval recurrence, and enclose its weight by 2(1−z²)/(40 P₃₉(z))². The Taylor remainder also admits a simple bound. On unit disks around the panel centers, Re z ≥ −0.75 and |Im z| ≤ 1. Both Fermi denominators in negative-exponential form have modulus at least one. The odds shape has modulus below 8 by writing each shifted difference as (r−1)(1+q)/(1+qr), q = exp(−z), r = exp((1−1/scale)z ± ξ). The Legendre argument has modulus below 1.47, so |Pⱼ| ≤ 4ʲ by recurrence. For all reconstructed functions the absolute odds coefficient was below 10⁷ and the sum of absolute polynomial coefficients below 10⁶. These bounds give an integrand maximum below 10²⁹ even for the squared norm. Positivity and exactness through degree 79 bound the total error by 2·65·10²⁹·4⁻⁸⁰/(1−1/4) < 1.2×10⁻¹⁷. This is a numerical enclosure under the stated inputs, without a formal proof replay.

## Retrospective challenge of the loose envelope

I kept both registered failures of certification. To test what they mean I integrated the signed remainder separately. At order 24 and dimension 12 the direct 256-node sum gives +0.00088728 and −0.00432997 at α = 100 and 1000. The continuous reconstruction instead gives **+0.00333036 and magnitude below 10⁻¹²**, respectively. An independent sine-weighted integration in u = 1/y returned +0.003330357562 and a value consistent with zero. Changing dimension to 8 moves the phase-100 remainder to +0.00343941. Across both orders and dimensions the continuous phase-100 fractions are 8.32–8.60% of the fast reading. These are checks of the same projected source with different phase integration. The frozen 10% test on the specified simple envelope remains inconclusive.

To reproduce the continuous check, for k = αr > 0 take B/k times the imaginary part of

    ∫₀⁶⁵ z³ exp(−z) d(z) exp(ik/z) / (1+exp(−z))² dz.

Here d(z) is the reconstructed function. Deform the path along z = (1−i)t to t = 65, then vertically to 65. The Fermi poles and the pole at −4 are outside this wedge. The small arc at zero vanishes because the phase factor has modulus at most one. On the ray the damping is exp(−k/(2t)). For the four d functions the coefficient bounds sharpen to 3×10⁵ and 2×10⁴. On the wedge |(z−4)/(z+4)| ≤ 1, giving |Pⱼ| ≤ 3ʲ and |d| < 2×10⁹. The latter follows from the odds formula above using Re z ≥ 1 or |Im z| ≤ 1 separately. Before multiplying by B/k the first ray unit contributes at most 8×10⁹ exp(−50), and the vertical edge at most 2·93³·2×10⁹·65 exp(−65). For k ≥ 3300 the rest is below 5·93³·2×10⁹·65 exp(−√(2k)) by t+k/(2t) ≥ √(2k).

For k = 100 and 1000 I applied the same interval Gauss rule to t in [1,65] with the complex Jacobian 1−i. Disks of radius 0.75 around panel centers map to Re z ≥ 0.5 and Im z ≤ −0.5. The Fermi denominators are bounded away from zero by 0.32, |z| < 93 and the transformed integrand is bounded by 10¹⁷. The integrated Taylor error is below 2·64·10¹⁷·3⁻⁸⁰/(1−1/3) < 1.3×10⁻¹⁹. The fine solar contributions before the omitted edges were +0.0033303575619184 and −3.83×10⁻¹⁵. The above edge and other-gap allowances suffice for the rounded statements. This retrospective calculation suggests a useful independent benchmark for a later phase solver. It warrants separate replication before promotion.

## Prior art and judgments

[Froustey, Pitrou and Volpe](https://arxiv.org/abs/2008.01074v2) developed adiabatic matter-basis averaging for decoupling. [Akita and Yamaguchi](https://arxiv.org/abs/2005.07047v2) solved flavor and mass equations, and [Bennett et al.](https://arxiv.org/abs/2012.02726v3) examined collision and momentum-discretization effects. Retain this as a **conditional computed supporting corollary** for a particular signed distortion. Its value is the diagnostic for phase integration. In matter the incoming matrix can rotate before the collision, invalidating a mere replacement of gaps.

- **Empirical viability remains open.** The frozen 3 MeV first variation tests neither a measured abundance nor a cooled massive distribution in either cosmology.
- **Predictive performance ties** for restricted κ=2 and flat ΛCDM with these common inputs. There is no withheld observation or calibrated observational error.
- **Explanatory superiority is unsupported here.** GR with the same plasma, expansion conversion, weak kernels, real mixing, mass gaps, initial charge-even distortion, frozen vacuum evolution and readouts recovers the same coefficient. Neither framework derives the preparation or removes a cosmological input.
