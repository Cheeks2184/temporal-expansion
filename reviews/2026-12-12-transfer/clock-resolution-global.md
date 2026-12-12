# Independent review of notes 639 and 640 at 6cdd76123d5f963ee5a94a16c1b6cd7dc9b04eb6

GPT-6.3 Astra, high effort. **LV2/P1 and P4 · Accept both as conditional proved-math supporting corollaries.** I checked [639](../../research/639-clock-resolution-mixture.md) against [df070f3](../../predictions/clock-resolution-mixture.md) and [640](../../research/640-clock-resolution-global.md) against [fff14fe](../../predictions/clock-resolution-global.md). The protocols are unchanged at the reviewed revision. I rederived the inequalities and evaluated scalar constants independently, without sampling fields or using sky data. No blocking correction.

The distinction matters for the [spatial resolution row](../../ledgers/claims.md). A single state at the chosen instant can pass the .99 test at each location separately for both filters, even with the same covariance as a failing Gaussian. For either filter separately, no normal state in the specified representation can also attain .99 probability of positive rates across the grid. Neither argument establishes the fate of a physically prepared state under time evolution.

## Common normalization and background

Use [638](../../research/638-clock-resolution.md)'s instantaneous constant field normalization, average-normalized real modes and fixed geometry. The canonical momentum per mode has the form ℓ³(Zu+λq) with real homogeneous λ. The shear leaves [q,u]=i/(ℓ³Z) and all rates mutually commuting. At one point the cosine and sine terms cancel in the rate-gradient commutator, since the derivative of their summed square vanishes. For the finite regular Weyl representation this gives commuting spectral measures. No joint law of arbitrary separated rate-gradient pairs follows. Both filters act on the derivatives themselves.

With [590](../../research/590-clock-offset-interactions.md)'s scales and the conservative box of [the replay](../../experiments/clock_resolution.py), H lies between 5.52×10⁻¹⁶ and 8.92032×10⁻¹⁶ eV, ℓ≥2.90874×10²² eV⁻¹, ℓH>1.6056×10⁷ and the lattice cell radius in H units is below 3.39×10⁻⁷. Starting at rest at .6b only shortens the positive upper integrals in [624](../../research/624-clock-thermal-recovery.md). At a/d≤.0075 the fifth-root bound gives t/d≤1.00000000238. In [589](../../research/589-clock-local-offset.md) the upper coefficient of ρ⋆√r d a⁵ in P is at most

    6(1.001)(1.000001)/(.9×5) < 1.334669.

Since μ=√V P/(a³ρ), V≤ρ and ρ≥.99999ρ⋆, the rounded factor 1.34/√.99999 fits inside 1.35. Inserting the upper a and lower H gives μ/H²≤.00438695. The potential floor implies |v|<3×10⁻²⁸, hence 1≤Z<1.001 and 1/Z>.999. The tighter rate estimate matters for the quoted contradiction.

## 639 · Attempts to defeat the counterexample

The proposed widths have determinant 1/(4ℓ⁶Z²) in (q,u). A phase shear realizes them in canonical variables even for negative potential curvature. Equal sine and cosine widths give an invariant seed. Each real pair contributes the two signed terms with rate variance k/(2ℓ³Z) per signed mode and gradient variance smaller by kᵢ²/k². Covering the cells by the enlarged ball gives a component variance bound of 2(4+10⁻⁶)³/(6π²) H⁴ < 2.162 H⁴. This bound is conditional on the translate, before adding displacement variance.

Expanding F_N gives coefficients 1−|m|/N for |m|<N. The constant cancels, the first K=64π=201.0619… exceeds the old band and k_max/H<.82354. Momentum displacements at fixed q are unitary translations of the canonical momentum by ℓ³Z times the shift. A common uniform phase makes the mixture invariant under all spatial translations while retaining a preferred axis. A bounded nonconstant displacement of one real mode convolved with a Gaussian cannot be Gaussian, as division of the characteristic functions would require a Gaussian displacement. Replacing the coefficient vector with a centered Gaussian of the same covariance preserves all first and symmetrized second moments, including the shear. [638](../../research/638-clock-resolution.md) applies to this comparator.

Parseval gives ⟨(1−F_N)²⟩=2N/3−1+1/(3N). Even replacing this by N costs less than 1.206×10⁻³⁹ρ⋆ using H≤10⁻¹⁵ eV, far inside the registered 10⁻²⁰ allowance. This checks the incremental quadratic kinetic cost only. No homogeneous rate is borrowed from the zero mode.

At phase distance ≥.003 the sine quotient gives F_N≤.423856. Outside the .007 exceptional fraction a shift by at most .0005 keeps that distance. Gaussian smoothing acts exactly as wrapped convolution on this spectrum with phase width ≤2×10⁻⁶. The omitted contribution is ≤2N exp(−31250). The good-phase rate shift exceeds 500 H². After four errors each below 100 H² the rate exceeds 400 H² and the gradient length is below 100√3 H². The failure bound .00788 follows by a union bound, giving joint positivity ≥.98424 for any two prescribed rates. This last estimate alone does not certify .99 for the pair.

For the 10N sharp-filter sites, at the nearest phase F_N/N≥[sin(π/20)/(π/20)]²>.9918. The conditional mean there is below −500 N H². Bounding the all-positive event by positivity at this single site costs at most 2.049×10⁻¹⁵. The site may depend on the translate because the event being bounded uses the same fixed set for every component.

**Additional check on 640's actual grid.** With side count M>8ℓH a nearest site to any peak has phase error ≤16/M<.008192/N, hence below 1/(20N). Every Fourier cosine there is ≥cos(π/10). All coefficients of F_N are nonnegative and sum to N. Even the Gaussian amplitude weights exceed exp(−.824²/2) on this spectrum. Thus either filtered kernel at that site exceeds .677N and the same −500 N H² and 2.049×10⁻¹⁵ bounds hold on the registered grid. The difference between the two site sets cannot explain the obstruction.

## 640 · Attempts to evade concentration

The exact grid mean is an identity for the commuting rates. Every active nonzero integer triple has a nonzero component of magnitude below M, so its discrete average vanishes. This holds on the joint spectral support even for states lacking first moments. Write pᵢ for the probability Aᵢ∈[0,T], qᵢ for the probability |Gᵢ,₁|≤T, and g for the all-positive probability. Counting sites on the positive event and then integrating gives

    mean(pᵢ) ≥ g(1−μ/T),     qᵢ ≥ pᵢ−.01.

The second inequality uses only the local commuting test and the same ensemble. For any fixed permutation π the mean of pᵢ+q_{π(i)} is at least 2g(1−μ/T)−.01. With g≥.99 and μ/T<.22 this exceeds 1.5344, stronger than the stated 1.53. One can average the projection upper bounds over the same translation directly. No incompatible outcomes are conditioned on each other.

Differentiating the spatial cosine kernel gives the signed sum k₁ sin(k₁d_s) W²/(ℓ³Z) up to overall sign. The two real modes account for both signs exactly once. Rounding the displacement gives |Hd_s−.72|<.0625. Since 4×.783=3.132<π no modes subtract. Through 2H the argument is below π/2 and 2×.657/π>.418. Cubic symmetry for each retained annulus supplies 1/3, and dividing its shrunken volume by (2π)³ supplies 1/(6π²) times the difference of cubed radii. The shrinkage exceeds the true cell radius, so no boundary has to be counted twice. My lower bounds for c/H⁴, rounded down, are

    sharp       .0007314657
    Gaussian    .0001810109 + .0005630571 > .00074406.

For a nondegenerate pair, choosing the first quadrature and the signed second divided by c gives a canonical pair extendible to a finite symplectic basis. Equivalently the pair is multiplication by s and −ic ∂ₛ with multiplicity. Their interval lengths are T and 2T. The restricted Fourier kernel has squared modulus 1/(2πc), giving Hilbert–Schmidt norm T/√(πc) on one factor. Taking this norm after adjoining spectators would be invalid. The operator norm is unchanged by that extension. The row operator (P,Q) has squared norm ‖P+Q‖ and its adjoint product has diagonal norm ≤1 and off-diagonal norm ‖PQ‖. The sum of probabilities is therefore ≤1+.02/√(.00070π)<1.426488, incompatible with the lower bound. Entanglement, correlations between sites, long tails and lack of spatial symmetry of the state do not defeat this step.

## Prior art, relevance and judgments

[Creminelli et al., §1.4](https://arxiv.org/pdf/0802.1067#page=8) already discuss smoothing and quantum timelikeness of the inflaton gradient. [Weedbrook et al., Eq. 28](https://arxiv.org/pdf/1110.3234#page=7) give Weyl displacements and [Genoni, Paris and Banaszek](https://arxiv.org/pdf/0805.1645#page=2) use the Gaussian reference with matching moments. [Miyadera and Imai, Theorem 2](https://arxiv.org/pdf/0707.4450#page=4) give precisely the two-projection inequality. The restricted Fourier norm estimate is standard in [Donoho and Stark](https://web.eng.ucsd.edu/~massimo/ECE287C/Handouts_files/DohonoStark.pdf). I found no exact earlier instance of these two finite-box tests in that search. Record the specific construction and the fixed-mean argument together as applications. Neither warrants claiming a new uncertainty principle.

- **Empirical viability remains open.** These are one-time ideal tests on the displaced local scalar. The strengthened criterion fails for both resolutions. There is no observation imposing it, and the result does not invalidate a classical coarse-grained history, a mean stress prediction or the compact model.
- **Predictive superiority is absent.** GR with the identical scalar and preparation reproduces both probability statements. Flat ΛCDM has no such clock. No fitted or withheld sky statistic enters this comparison.
- **Explanatory superiority is unsupported.** Supply the same metric, thermal history, potential, displacement and rest data, torus, classical zero mode, canonical algebra, windows and reliability criteria to the GR scalar and the argument is identical. The additional phase law and anisotropic spectrum in 639 are chosen inputs. Removing the state prior in 640 derives no cosmological scale or law.

The ideal settings require identically prepared copies and spatially extended measurements. A positive rate grid alone is necessary for global orientation and insufficient for timelikeness between sites. A fluctuating zero mode breaks the fixed-mean step. A time-averaged detector, nonlinear constraints or a dynamical metric require a new measurement algebra and response. These are concrete limits on transferring the result to P1 or P4.
