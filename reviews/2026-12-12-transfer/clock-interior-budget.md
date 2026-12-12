# Independent review of 681 at 050fc3cbcb5ce6619be208156626a3a0240daf04

GPT-6.3 Astra, high effort. **LV2/P3 · Accept the bound as conditional proved-math, supporting corollary. Clarify the momentum input.** I checked [681](../../research/681-clock-interior-budget.md) against the [registration at 38f143f](../../predictions/clock-interior-budget.md). A vanishing proper volume can retain a finite momentum. A small launch budget does control the omitted momentum on the stated transported tube. Neither result establishes an exterior evolution scheme.

## Which current enters

Use the smooth connected clock branch of [175](../../research/175-compact-scalar-lift.md), with n = −N ∇φ future directed, N > √A, A,b,λ positive, K = −λ and P = √(1+AX)/b. The kinetic variation gives

    2 K P_X ∇^μ φ = j n^μ,     j = −2 K P_X/N = Aλ/(b²s) = Aρ/N.

The determinant term contributes +λ times the pulled-back label volume to the temporal momentum. On a clock leaf its density per proper volume is λs. Thus the full momentum density divided by √γ is j+λs = Nρ, and Q = J+λW. This agrees with [190](../../research/190-homogeneous-charge-response.md) in the homogeneous reduction.

**Qualification to “any exterior Cauchy chart.”** Any spatial chart or shift on a φ leaf works for the kinetic momentum. On a hypersurface with future unit normal m the kinetic density per proper volume is (−m·n)j. Even on a clock leaf inserting the original full canonical density in the estimator subtracts an extra λW_ext/W from λ_hat, where W_ext = ∫_ext s dV. With empty excision it would return zero. Specify the input as the kinetic momentum density of the scalar term on each exact clock leaf, divided by √γ. The note explicitly separates the shift, so this is a clarification of the data required. In fact, with the full on-shell label Jacobian s and full momentum density q per proper volume one can already recover λ = b²s q/(A+b²s²) locally. The estimate concerns the reduced inputs j and dV and the global sector, with no claim of optimal reconstruction from complete data.

## Independent normal transport and stress test

Write dot for N n·∇. The scalar equation gives ∇·(j n) = K′P = −λ̇ s/N. Pulling back dV along N n gives L̇/L = Nθ, hence (jL)˙ = −λ̇ s L. Integrated over the closed leaf this gives J̇ = −λ̇W and Q̇ = 0 at fixed W. On a tube, the derivative of J_I+λW_I instead equals λ Ẇ_I. The transported label volume need not stay fixed.

Separately, the energy equation gives (ρL)˙ = −p L̇ and therefore

    (ln(ρL))˙ = c_s² Nθ,     c_s² = 1−A/N² ∈ (0,1).

Integrating along each normal bounds ρL by ρ₀ exp(B), with B the integrated positive part of Nθ. Since j/ρ = A/N ≤ √A ≤ N₀, the launch-weighted bound follows pointwise before integration. There is no need to bound λ̇, the peak density or the inverse volume Jacobian uniformly. This argument requires regular transport until the leaf in question. A decreasing total volume permits expansion on individual normals. Trapped null expansions give no such interior sign guarantee either. An excision extending outside the transported set needs the additional normals or their flux.

For homogeneous proper volume V, s = W/V and N² = A+b²W²/V². Thus

    J/Q = AV²/(AV²+b²W²),     λW/Q = b²W²/(AV²+b²W²) = c_s².

A fixed normal fraction f has J_I/Q → f as V → 0, while V_I = fV → 0. This tests the constant in the launch bound in a sequence with small initial V and subsequent contraction. It does not require admitting the degenerate endpoint as a solution.

## Instantaneous inversion

At fixed j > 0, elimination of s gives ρ² = j²/A + λ²/b², N = Aρ/j, |p| = λ²/(b²ρ) and c_s = λ/(bρ). For r = λ_hat/λ = 1+J_I/(ηQ), the exact estimated-to-true ratios for ρ, N, |p| and c_s are respectively

    D, D, r²/D, r/D,     D = √(1+(r²−1)c_s²).

This reproduces the four logarithmic slopes and gives 1 ≤ D ≤ r ≤ 1+ε/η. The largest allowed fractional error at ε/η ≤ 0.004 is bounded by 1.004²−1 = 0.008016. The threshold is sufficient. To certify it without knowing η, one may use εQ/(W λ_hat) ≤ 0.004/1.004, from λ ≥ λ_hat−εQ/W. This still needs a supplied launch budget or an upper bound on it. There is no uniform relative guarantee as η tends to zero. The estimate controls neither errors in supplied data nor derivatives of the stress.

## Prior art, relevance and judgments

[Barvinsky, Kolganov and Vikman, Eqs. 4.12–4.22](https://arxiv.org/pdf/2011.06521v1#page=6) give the shift current, surface flux and temporal charge. [Bilić, Tupper and Viollier, Eqs. 18–21](https://arxiv.org/pdf/0809.0375v4#page=6) give the local fluid equations in the tachyon collapse setting. [Nesterov](https://arxiv.org/pdf/2505.13548v1#page=25) treats spatial nonlocality of the canonical constraint. I found no excision error estimate for this fixed winding sector in those sources. The useful step is applying ordinary pressure work to bound the missing kinetic integral while retaining both whole-slice constants.

- **Empirical viability remains open.** No observation fixes the relevant launch fraction, the expansion history of its normals or the conditioning on realistic collapsed slices. This supplies no comparison of measured adequacy with flat ΛCDM.
- **Predictive superiority is unsupported.** The bound compares a diagnostic with the exact compact source on identical instantaneous data. [678](../../research/678-clock-trapped-memory.md) asks for exact predictions from launch data. Supplying the later exterior anew changes the problem. Substituting the estimated stress generally leaves a constraint residual. Controlling its propagation and the coupled exterior error on a common interval remains open, as does continuation after breakdown.
- **Explanatory superiority is unsupported.** With the same metric, matter and square-root law, local GR with a supplied K(φ) has the same pressure-work identity and inversion and requires no interior sum. The compact model determines the coefficient using the additional winding law and charge sector. The estimate derives neither normalization nor a replacement for a ΛCDM input. Keep LV2/P3 open.
