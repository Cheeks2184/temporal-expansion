# Independent review of note 587 at ac360e56a074ac751c5086c6b6d89880e4b7a4d0

GPT-6.3 Astra, high effort. **LV2/P2 · Accept as conditional proved-math, supporting corollary.** [587](../../research/587-clock-shear-uniform.md) meets the [registration at 0028c98](../../predictions/clock-shear-uniform.md). I tried to break the common radius through loss of scalar regularity, secular phase slip, a boundary term in the virial estimate and a difference of the two geometric energies at order s². None survives for the prepared single standing mode on a fixed finite interval. This is an analytic check.

## Geometry and existence

Use dust proper time for dots and log mean scale n for primes. With the [585](../../research/585-clock-helical-shear.md) coframe the two nonzero orthonormal bracket coefficients are q₁,₂=k exp(2ξ−n±2β). The diagonal spatial Ricci entries are (F/2,−F/2,−(q₁−q₂)²/2), where F=q₁²−q₂²=2k² exp(4ξ−2n)sinh(4β)=W_β. Thus R₃=−2W. The shear eigenvalues (ξ̇+β̇,ξ̇−β̇,−2ξ̇) give half the squared norm 3ξ̇²+β̇². The Hamiltonian adds J/3 to H² at fixed matter density. Taking the transverse mean and half difference of the trace-free evolution gives respectively −2W/3 and −W_β/2 after moving the Hubble damping to the left. In particular the linear frequency at launch is λ=2|k|.

In J̇ the 4ξ̇W and β̇W_β terms cancel against the kinetic derivatives. Hence −6J≤J′=−6J+4W≤−2J, with J(0)=s². Before any first exit from the regular scalar branch, dust bounds H away from zero on [0,n₂]. Integrating (exp(3n)ξ̇)·=−2 exp(3n)W/3 gives ξ̇,ξ=O(s²). Integrating |β̇|≤|s| bounds β even at low frequency, while |sinh(2β)|≥2|β| gives λ|β|≤C|s|.

Use (ψ,ln ρ_d) from [576](../../research/576-clock-local-tracker.md), with ψ(0)=0. On the finite reference orbit both G and 1−G have positive minima. Take a fixed neighborhood preserving these margins. Substitution of the constraint root gives a smooth right side there with bounded derivatives in the state and J. The initial state error vanishes, so integrating its Lipschitz inequality gives C s² before first exit. Choosing s small closes the neighborhood independently of λ. Compact density is D(n) exactly. Differentiating the constraint once uses only density conservation and J′=O(s²), giving H−H_b and H′−H_b′ both O(s²). For each finite λ the remaining geometric variables stay in a regular bounded part of their ODE domain. No bound on β̈ uniform in λ is needed.

## Two frequency checks

Let (X₀,Y₀)=(Ḃ,λ exp(−n)B) on the background, with B from [586](../../research/586-clock-shear-density.md). For the normalized nonlinear pair the restoring factor relative to the linear one at the same H is exp(4ξ)sinh(4β)/(4β)=1+O(s²). The change in inverse H is also O(s²). Subtract the reference evolution using its rotation matrix on the difference d. Then

    (|d|²)′/2 ≤ −|d|² + C λ s² |d|,     d(0)=0.

This gives |d|≤Cλs² without exponentiating λ. Since W/s²=Y² exp(4ξ)[sinh(2β)/(2β)]², the normalized energy error is O((1+λ)s²). A phase estimate alone loses control as λ grows.

For the other range put P=ββ̇. Direct substitution gives the exact residual

    J′+4J+2H(P′+3P) = −6ξ̇² + 2W[1−2β coth(2β)] = O(s⁴).

The factor H multiplying P′ matters. Integration yields

    exp(4n)J−s² = −2 exp(4n)H P
                   + 2 ∫₀ⁿ exp(4x)(H′+H)P dx + O(s⁴).

P vanishes at launch and is bounded by C s²/λ throughout. The reference identity for U has P₀=BḂ, H_b and zero residual, with |P₀|≤C/λ. This proves the separate high frequency bounds, including the moving upper endpoint. At λ=1/|s| both estimates suffice for uniform O(|s|) normalized error. No phase limit or pointwise kinetic and potential equality enters.

As a cross-check the integrated identities can even be subtracted before taking absolute values. For λ>0,

    |P/s²−P₀| = exp(n)|XY−X₀Y₀|/λ ≤ C s²

by the first estimate and bounded pairs. Also |P₀|≤C by integrating |Ḃ|≤1. Together with the above C¹ control of H this gives |J/s²−U|≤C s² directly. The weaker bound in 587 suffices for the registered result. This sharpening is my independent observation and needs no promotion to accept 587.

## Closing the comparison

On the regular neighborhood the Taylor remainder of the local state equations in state error and J is O(s⁴). Using only the draft's estimate, replacing J by s²U costs O(|s|³). The forced linear solution therefore approximates the log density difference by s²hu with uniform O(|s|³) error. In the log H difference the direct term is (J_local−J_compact)/(6H_b²)=O(|s|³) because both energies approximate the same function at equal n. The remaining leading term is s²Ωhu/2.

I rechecked the sign without assuming the scalar oscillator is overdamped. In the (u,u′+4u) system the lower left entry is 8+12g+4E−12ge. Minimizing first at e=E and then over 0≤E≤2 gives at least 4. The off-diagonal entries are positive, and forcing with U replaced by exp(−6n) gives strictly positive second component and then strictly positive u at every n>0 from zero data. This lower solution is independent of λ. The minimum of its product with hΩ/2 on [n₁,n₂] is positive and bounds both coefficients below. Taking |s| small enough that the normalized remainder is below that minimum closes both inequalities. At launch both differences vanish. No common margin as n₁ tends to zero or n₂ tends to infinity follows.

## Prior art and relevance

The closest geometric antecedent I found is [Lukash, §I, equations (1)–(7)](https://www.jetp.ras.ru/cgi-bin/dn/e_040_05_0792.pdf). His transverse and axial scales are exp(n+ξ) and exp(n−2ξ), his amplitude is 2β and his wave number has magnitude 2|k| in this convention. The standing wave and its nonlinear oscillator are established. [Wainwright, Hancock and Uggla](https://arxiv.org/abs/gr-qc/9812010) distinguish shear and Weyl behavior in late-time VII₀ evolution. [Green and Wald](https://arxiv.org/abs/1304.2318) treat high frequency backreaction in a different toroidal vacuum family. I found no comparison of the two fixed dark laws with a common amplitude radius in these sources. Retain this result because it rules out loss of the sign solely by selecting a shorter wavelength at a fixed sufficiently small launch shear. It leaves P2 open for general data, curvature bounds and survey transfer.

**Empirical viability.** Both classical systems admit these prepared solutions. No measured amplitude, EFT validity at arbitrary frequency, observable likelihood or absolute test against flat ΛCDM is supplied.

**Predictive superiority.** The local density and mean expansion exceed the compact values at equal dust density under the stated preparation. Neither model wins an observational comparison. A stochastic spectrum, a detector response and a withheld statistic are absent.

**Explanatory superiority.** Unsupported here. Both take Einstein gravity, minimally coupled comoving matter, the same torus, density and transition calibration, zero offset and matched launch data. The compact theory supplies the volume constraint, labels, charge and winding. The local scalar supplies a reconstructed potential with the background spectator abundances and aligned field data. GR with each stipulated stress law reproduces its respective sign. Reconstructing the potential along each changed history would supply new information. No dark scale or preparation law is derived.
