# 652 · Cost of keeping the first four spatial harmonics nearly unchanged

**LV2/P3.** [Protocol c69cb94](../predictions/clock-causal-transfer.md). Project [651](651-clock-causal-transfer.md)'s normalized real kernel onto the first circle, θ=2πx₁/period. Keep the name T for the pushforward. Write T_n=T[exp(−inθ)]. Assume support |θ|≤a=π/10, T₀=1 and |T_n|≤.1 for n=1 through 4. These are corrections in units of the compact versus local driven homogeneous difference. They do not measure fractional changes in each mode's own amplitude.

Use p=(1−cos θ)⁴. Its Fourier constant is 35/8, and the absolute sum of the other coefficients is 16−35/8 since their signs alternate. Therefore

    T[p] ≥ 35/8−.1(16−35/8)=3.2125.

For a signed measure this already requires total variation ≥3.2125/p(a)>550000. For a general distribution we can require a large response at some **integer** harmonic, without assuming positivity or a measure representation.

For a<b<π/2 set q_b(θ)=p(min(|θ|,b)) on the principal circle. It agrees with p near the support. Its first derivative increases inside (−b,b) since p″≥0 there and has jumps at the boundaries. Its distributional second derivative has total variation 4p′(b). For Fourier coefficients normalized by 2π,

    |q̂_b(n)| ≤ min(p(b), 2p′(b)/(π n²))     for n≠0.

If M=sup_{n≥5}|T_n| is infinite the conclusion is immediate. Otherwise mollify q_b by a nonnegative unit-integral smooth periodic approximate identity supported in a shrinking interval. The pairing tends to T[p] by smooth local convergence on an open neighborhood of the support. The Fourier coefficients are dominated by the same summable bounds, so no action of an arbitrary distribution on a nonsmooth test is assumed. Reality covers negative n. Thus on letting b decrease to a,

    3.2125 ≤ 1.8 p(a) + (4/π) p′(a) M [π²/6−Σ_{n=1}⁴ 1/n²].

The first factor counts the constant term and eight bounded coefficients. Substitution gives M>78000. For outward bounds use p(a)<.00000574, p′(a)<.000145, π>3.14 and the bracket <.222. Hence some n≥5 has a correction exceeding 78000 times |Δ|. This argument imposes no universal upper wave number for that violation. A cutoff theory must specify what support requirement it imposes on smoothed observables before using the result.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-causal-transfer.md). The cost concerns the driven, time-smeared difference, which may itself be extremely small. Even a large ratio need not imply a measurable change, instability or large cosmological transfer. The compact and local prescriptions each drop one premise of the test. There is no measured preference over either or explanatory saving.
