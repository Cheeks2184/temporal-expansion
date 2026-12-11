# LV2/P1 · Finite-start challenge to the compensated density replay

**Accept the registered grid as computed, conditional, supporting, corollary.** I independently reviewed the working [implementation](../../experiments/gravitating_reset_replay.py) and [table](../../data/gravitating-reset-replay.csv) against the [controls](../../predictions/gravitating-reset-replay.md) at `c202e373812bea53286c9a704516425b769f7e3a` and working notes [493](../../research/493-gravitating-gradient-reset.md), [494](../../research/494-collisionless-reset.md) and [495](../../research/495-gravitating-growing-mode.md). Assignment was numerical falsification and constraint review by GPT-6.3 Astra at high effort. No external data entered. The script and table SHA-256 values were respectively

    e4fcdd99593041a352b1c67d8c873c182af38e9ed175d83b36a0feb109229c67
    2e0ca6eab5ecc3f7bdbbf923fce820c33593934ee8a42d41dff6b8f4c055085c

## Registered replay

One numerical thread with Python 3.12.3, NumPy 2.5.5 and SciPy 1.18.1 reproduced all 24 rows byte for byte. Each of the 12 pairs uses the specified joint change of start, step cap and last retained multipole. The absent species at either endpoint has zero weight. The shear remains active for f=1. Entry means t=1 in the radiation coordinate.

| Coefficient | Minimum | Maximum | Largest absolute paired change |
| --- | ---: | ---: | ---: |
| E(u)/u² | −0.455998642 | −0.356794961 | 6.981×10⁻⁸ |
| ΔI(1)/u⁵ | 0.064618282 | 0.097348046 | 1.488×10⁻⁸ |
| ΔW(1)/(α₀(1)u⁵) | −0.005653842 | −0.004138567 | 8.642×10⁻¹⁰ |

The relative changes also stay below 1.54×10⁻⁷. All bounds pass, including the narrower ideal clock interval in 493. The sign of the sampled Weyl transfer is descriptive. The largest sampled growing and reset residuals were 1.682×10⁻⁹ and 5.441×10⁻¹⁵ in the registered units, below 10⁻⁷. The growing residual is one maximum per trajectory, repeated across four launches.

## Why the earlier start can show a larger residual

Write r=1−β, α=α₀rs³ᐟ², m=2rwᵣ+αv/2 and C=2K²Φ+6m+αd+3rδᵣ. At the finite start, m=r+α/4 and d=−3/2. The α terms cancel, giving the common δ=−2−2t²Φ/3 exactly. Setting just δ=−2 would leave a growing constraint error. In the difference, Δδ=−αD/(3r) and Δm=0, with no shear change. This gives C=0 and the stated denominator for D. Dividing Δδ by α₀D gives −s³ᐟ²/3 at launch. At entry I=d+3v and W=Φ−3fT₂/2, explaining both output factors D/u² after the code's time scaling.

Differentiating C using the conservation and momentum equations gives C′=(1−2e)C, since r′=−2er and (K²)′=2(1−e)K². The shear cancels via the slip constraint regardless of the upper closure. Thus C/(tr) is constant in exact evolution. In reset units the residual has logarithmic rate −6−2e. Growing-state rounding errors injected early can instead amplify by nearly t/tᵢ. In all six runs the largest growing residual occurred at 0.5. The three coarse maxima were 3.94–4.50×10⁻¹¹ and the earlier starts gave 1.14–1.69×10⁻⁹. I also checked the four interpolated launch states. Tightening both solver tolerances tenfold moved the largest growing residual to 1.196×10⁻⁹ and changed no coefficient by more than 8.06×10⁻⁸. Changing only the BLAS kernel to Haswell moved the maximum reset residual to 5.357×10⁻¹⁵. Compare against the registered tolerances across environments. Residuals need not decrease monotonically.

## Independent challenge

I used 35-digit Python Decimal arithmetic and classical RK4 in ln t, recoding the rows of 495 in (y,v,Φ,Bγ,Bν,wγ,wν,T₂,…), B=δ−4Φ. At tᵢ take y=v=wγ=wν=1/2, Φ=1+2f/5, T₂=2/15, higher moments zero and the common density above. Advance in increasing u. Divide dark differences by D and ordinary and metric differences by the **constant** 3×10⁻⁸D. This changes the metric source coefficient α to α/(3×10⁻⁸) and multiplies dark metric forcing by 3×10⁻⁸. Start y=1, Bγ=Bν=−u¹⁰s³ᐟ²/3 and all other differences zero. Recover the two endpoint coefficients by multiplying y−v and Φ−3fT₂/2 by D/u⁵. Use ceil(m ln(b/a)) equal steps per segment [a,b], checking the constraint at step endpoints and dividing the constant-scaled reset residual by u³t⁷.

| Steps per unit ln t, m | Maximum growing residual | Maximum reset residual |
| ---: | ---: | ---: |
| 128 | 7.657×10⁻¹¹ | 1.063×10⁻⁷ |
| 256 | 4.860×10⁻¹² | 6.469×10⁻⁹ |
| 512 | 3.044×10⁻¹³ | 3.995×10⁻¹⁰ |

**Failed auxiliary grid retained.** All 24 reset runs at m=128 missed 10⁻⁷, ranging from 1.046 to 1.063×10⁻⁷. Both refinements passed with approximately fourth-order decay. From 256 to 512 the three coefficients moved by at most (4.27×10⁻¹¹, 7.16×10⁻¹⁰, 9.45×10⁻¹²). Maximum discrepancies at 512 against the CSV were (7.18×10⁻⁸, 1.53×10⁻⁸, 8.88×10⁻¹⁰). As a negative control I added 10⁻¹²/3 to each initial radiation contrast at f=0.41, tᵢ=10⁻⁶, ℓ=16. The measured C followed 10⁻¹²rt/tᵢ to within 2.55×10⁻¹³ through 0.5 at m=512. The resulting endpoint defect is about 5×10⁻⁷ and would fail the control.

## Prior art and relevance

The offline literature check through [450](../../research/450-collisionless-clock-margin.md) and the [earlier angular replay](../2026-12-10-transfer/compensated-neutrino-replay.md) identifies the [Ma–Bertschinger constraints and hierarchy](https://arxiv.org/abs/astro-ph/9506072v1) and [Bucher–Moodley–Turok compensated modes](https://arxiv.org/abs/astro-ph/9904231v2). The specific value here is a reproducible check of the rolling material's matched column. Joint refinement cannot isolate angular closure error or prove uniformity, exact regularity at the past endpoint, or physical selection of this launch. Keep the analytic arguments separate.

**Empirical viability** against flat ΛCDM remains open. This is a synthetic linear massless-radiation corner without a likelihood, massive transport or established EFT start. **Predictive superiority** over flat ΛCDM is untested. Equal-input GR ties the transfer. **Explanatory superiority** is unsupported. GR with the same rolling law, scales, couplings, radiation composition, mode normalization and density-only preparation reproduces the calculation. The constraints fix compensation but leave the choice of velocities and incoming moments independent.
