# What mass scale does a one-loop compact vacuum actually select?

**LV1/D47–D49.** The [single-threshold response](261-twisted-circle-threshold.md) grants a stabilizing sector. Replace it with explicit spectra. The constructive target is a regular minimum whose Kaluza–Klein spacing in units of a physical particle mass follows without a fitted length. Test the sign of its vacuum energy before identifying either scale with a dark calibration. Massive Casimir stabilization and negative minima have extensive prior art. The following uniqueness and sign test concerns the stated free circle spectrum. [Pontón and Poppitz, section 2.4](https://arxiv.org/abs/hep-ph/0105021v3) · [Dudas and Quirós](https://arxiv.org/abs/hep-th/0503157v3)

## One common proper mass and an opposing massless contribution

Use the unwarped circle of note 261, a fixed nontrivial twist, the two-derivative Einstein normalization and the leading one-loop vacuum of free towers. Work conditional on vanishing local metric vacuum terms. Include N equal-mass copies of the boson-twisted spectrum of note 261. Grant the common proper mass m>0 as a microscopic input; exact flavor symmetry can impose equality. The massless sector supplies a net opposite coefficient equivalent to d copies with the same twist kernel and the opposite statistics assignment. An untwisted spectator used as a mass reference must have its vacuum contribution counted or canceled in a matched multiplet. A reference from the massive sector itself is the periodic fermion's zero-mode rest mass m. Field content, boundary phases and spectrum of the entire massless sector, including gravity in a gravitational completion, determine d. The count is the *net* signed polarization count in units of one hypermultiplet. The calculation below assumes this spectrum, without asserting a UV completion for every pair of integers.

With S(z)=Σⱼ(1−cos 2πjω)F(jz)/j⁵, F(x)=(1+x+x²/3)e⁻ˣ, z=mL, and C the single-multiplet coefficient, the potential is

    V = C L₀² L⁻⁶ [N S(z)−d S(0)].
    ∂V/∂L = 6C L₀² L⁻⁷ [d S(0)−N G(z)],     G=S−zS′/6.

At each nonzero winding the sign of G′ is the sign of 5F′(x)−xF″(x)=−x(4+4x+x²)e⁻ˣ/3. Summing with nonnegative weights gives strict decrease for z>0. G(0⁺)=S(0) and G(∞)=0 by dominated convergence, since F and xF′ are bounded. Hence exactly when 0<d<N there is a unique finite stationary radius. Its second derivative is strictly positive. It is the global radial minimum of this leading potential on the open half-line: V decreases below it and increases above it. Interchanging *all* statistics signs changes the stationary point to a maximum. Equality at d=0 or d=N gives no finite minimum.

At the minimum z=z* is fixed solely by d/N and the twist. The mass-spacing ratio and the sign of the vacuum follow without solving the root numerically:

    (geometric KK spacing)/(periodic zero-mode mass) = 2π/z*,
    Vmin = C L₀² Lmin⁻⁶ N z* S′(z*)/6 < 0.

Thus a common change of the mass m keeps that dimensionless spacing ratio fixed. A separate ordinary reference mass μ fixed independently gives 2πm/(z*μ); relating the gap to ordinary masses still requires an input. The curvature in ordinary proper units is Rproper=(L/L₀)4Vmin/M₄², proportional to m⁵/M₅³ at the minimum. With fixed multiplicities and twist its magnitude times L² is of order (m/M₅)³ with a fixed dimensionless coefficient. Small m/M₅ permits a weakly curved background at this order. Only the radial second variation is tested. Backreaction, other moduli, local matching, higher loops, and possible changes of the particle content remain separate requirements.

**Judgments.** The dimensionless tower relation is derived within this prescribed spectrum and accessible to Einstein gravity with the identical spectrum. It is a conditional partial explanation of a mass ratio. There is no derived ordinary-sector ratio, induced-volume action, conserved dark charge, or relation to the rolling cosmology. In the vacuum-only test the unique stable stationary point has negative curvature. Empirical adequacy of a cosmology containing other material has not been assessed. There is no new held-out prediction superior to ΛCDM. A new vacuum mechanism would need an independently specified additional spectral or local contribution, an accounting of its parameters, and a repeated threshold test.

The [offline calculation](../experiments/compact_vacuum_scale.py) uses a half twist and d/N=2/3. It integrates one proper-time winding directly, checks the stationary ratio at two series truncations, and varies one of the three masses independently as a finite-difference test of the single-threshold result.

Dudas and Quirós give the corresponding massless count in equation (5.7) and report the same count inequality and negative minimum for a related orbifold just before equation (5.16). The strict monotonicity test above addresses uniqueness for the specified free circle kernel. [Primary paper](https://arxiv.org/pdf/hep-th/0503157v3) · [Independent review](../reviews/2026-12-09-transfer/moving-acoustic-and-compact-scale.md)
