# Independent review of 685 · Clock expansion scatter

GPT-6.3 Astra, high effort, 2026-12-12. I examined [685](../../research/685-clock-volume-scatter.md) and its [driver](../../experiments/clock_volume_scatter.py) at `c0976802aa638e27b56f3da782a9e258f32c85f6`. The [registration](../../predictions/clock-volume-scatter.md) is in its parent `1490c88`.

**Accept as a conditional computed supporting corollary for LV2/P2.** A sign error in the dark rest shift, a missing launch term or a failed registered comparison would defeat this use of [684](../../research/684-clock-volume-work.md). I found none. Retain the finite-band calculation. P2 remains open.

## Gauge and conservation checks

Use a passive conformal time change η → η+T, with a dot for d/dη and prime for d/d ln a. The scalar velocity divergence of the momentum shifts by −k²T and the fractional density by +3ℋhT. Thus T=t/k² sets dark momentum to zero and the rest density divided by h is U=d/h+3ℋT. This uses comoving k in inverse Mpc and the exported d_fld. The [patch](../../experiments/class-v3.3.4-lapse.patch) evolves d/h internally but sources d and t for the transfer output. The density requires precisely one division by h.

In Newtonian gauge √(−det g) u⁰=a³(1−3Φ) and √(−det g) uⁱ=a³vⁱ to first order. Taking the divergence yields δθ/H=t/ℋ−3Φ′−3Ψ. The scalar being shifted is 3H, giving −3ℋT (ln H)′ after division by H. Independently, the patched Euler equation implies Ṫ+ℋT=Ψ+gU. The rest lapse perturbation Ψ−Ṫ−ℋT therefore equals −gU. Multiplication by the background expansion adds −3gU to Z. There is no further time shift of a perturbed denominator.

On the clock slice (hU)′=−hZ−3δh with δh=2ghU. The h′U and 3δh terms each supply 6ghU, verifying the coefficient 12g and the sign. A spatially varying multiplier would invalidate this step. The compact-sector multiplier is spatially constant.

## Independent work check

Compare at equal V,W,Q on a regular expanding background. For v=(√h,√g), the first variation relative to the homogeneous reference is (g√h,−h√g)U. Its squared norm is ghU². Measure and energy-weight variations first enter beyond the quadratic chord term. Writing B=√(gh) U and using a background spatial mean,

    e₂ = ⟨B²⟩/2,
    B′ = −3(1+2g) B − √(gh) Z,
    e₂′ + 3gh(1+2g)⟨U²⟩ = −gh⟨UZ⟩.

This also follows from [561](../../research/561-clock-average-stress.md). The pressure magnitude deficit in units of ρ_b has coefficient gh(1+3g/2)⟨U²⟩. Adding g e₂ and multiplying by d ln V/dx=3 gives the same work term. The covariance uses δP/ρ_b=−ghU for P=−p.

In joint space and ensemble L², the damping is positive and √(gh)≤1/2. Integration gives ‖B_f‖≤‖B_i‖+∫‖Z‖dx/2, even through zeros of B. This verifies the looser registered inequality with its nonuniform launch term and agrees with the [stronger chord estimate](clock-volume-work.md). Substituting the fine Newtonian continuity integral gives about 1.6773×10⁻¹⁰ for the tighter quadratic estimate. The linear identity needs no exchange of nonlinear limits and Gaussian expectations. Its interpretation as an energy coefficient still assumes a differentiable regular lift.

## Replay and objections

I ran the requested module with Python `-B`, the supplied CLASS 3.3.4 executable and OMP, OpenBLAS, MKL and NumExpr each limited to one thread. The binary SHA-256 was `5d1c5ed64e620195068c38e94a03e6fc52f2bc2c16bd0e60a66566a95a5db727`, matching the [manifest](../../data/class-growth.json). Independent enumeration gave 132,940 signed modes. Each mode contributes 2π² times the dimensionless primordial power divided by (L k_h)³ before transfer weighting. No extra factor for conjugate partners is needed.

| Integration gauge and grid | Continuity 32 | Continuity 64 | Geometry 32 | Geometry 64 |
| --- | ---: | ---: | ---: | ---: |
| Newtonian coarse | 3.61434001e−5 | 3.61434069e−5 | 3.61477403e−5 | 3.61477414e−5 |
| Newtonian fine | 3.61433975e−5 | 3.61434043e−5 | 3.61477339e−5 | 3.61477349e−5 |
| Synchronous coarse | 3.61543996e−5 | 3.61543840e−5 | — | — |
| Synchronous fine | 3.61542932e−5 | 3.61542773e−5 | — | — |

The spread was 0.0003044023424. Fine Newtonian initial and final mean e₂ were 2.968587295×10⁻¹⁴ and 1.264792698×10⁻¹². The registered continuity estimate at 64 intervals was 6.620093384×10⁻¹⁰. Even pairing the largest launch norm with the largest integral across all routes gives less than 6.625×10⁻¹⁰. All registered numerical screens pass.

The geometric reconstruction avoids differencing U but shares the solution and lapse input. Both time grids use the same 65 outputs, with every second sample retained for the coarse check. Agreement of integrated norms can hide modewise discrepancies, including opposite signs. At the present upper band edge √g k/ℋ is about 550, so a free acoustic oscillation could advance nearly six radians per fine step. This establishes a sampling risk, without evidence for a large oscillatory component. A staggered, phase-resolving comparison of signed mode residuals would test this before claiming absolute accuracy. The replay verifies the sampled calculation only.

## Prior art and judgments

[Ma and Bertschinger, Eq. 27](https://arxiv.org/pdf/astro-ph/9506072) give the species gauge shifts. [Malik and Wands](https://arxiv.org/abs/0809.4944) discuss the slicing and expansion geometry. [Buchert](https://arxiv.org/abs/gr-qc/0102049v2) develops proper fluid averaging. [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) and [Nesterov](https://arxiv.org/abs/2505.13548v1) supply the constrained-fluid and spatially nonlocal context. I found no matching calibrated scatter integral in those sources. The useful increment over [560](../../research/560-clock-volume-spectrum.md) is a test along the interval with a second reconstruction. The endpoint coefficient already follows from 560 and 561.

- **Empirical viability remains open versus flat ΛCDM.** The synthetic band at a fixed training point tests a material contribution over z=1 to 0. It supplies no observed expansion residual, nonlinear remainder, out-of-band control or averaged Einstein evolution.
- **Predictive superiority is unestablished.** The registered thresholds concern internal consistency. No measurement was withheld and scored. A vacuum has no rolling stress fluctuation. The same constrained fluid in GR ties on this calculation.
- **Explanatory superiority is unsupported.** Give both formulations the Einstein equations, ordinary matter, primordial spectrum, box and averaging convention. GR supplied with the rolling sector, calibrated law, charge, winding and same growing initial data recovers the result by conservation. ΛCDM instead supplies a vacuum density and needs no such mode. The calculation derives neither the sector nor its scales.
