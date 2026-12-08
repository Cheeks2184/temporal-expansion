# Referee report: sampled proofs

Cell: Claude Fable 5.2. Revision examined: 7f86afd. Scope: notes 18, 19, 36, 51, 59, 68, 74, 84 (claims A4, A5, B9, B12, A12, B17, B19, B24). The cell was read-only, was told to be adversarial, and did not see the review's conclusions. The report is reproduced as returned. Its scripts are in [sampled-proof-scripts](sampled-proof-scripts/); they were run from a scratch directory and have not been rerun since being copied here.

**Bottom line:** no mathematical error in the eight sampled claims; every formula, exponent and constant tested held. Six of the eight are routine corollaries of classical theorems, only B24 looks new, and none bears on the charter questions.

## A. Notes 18–19 (A4, A5): SOUND, novelty LOW

- **Theorem:** in flat FLRW with one known compact comoving length L, the return map F (with 1+z = F′) fixes conformal time only up to X → f∘X with f(x+L) = f(x)+L. Two incommensurate known lengths remove the freedom. Even so, ä at an event is discontinuous in sup-log data error.
- **Checks:** ∫dt/ã integrated numerically for ã = t/(1+0.1 cos ln t). The return distance is 2π to 10 digits, 1+z = e^{2π}, and t²ä/ã = +1/11 and −1/9 by finite differences. J ∈ [0.8995, 1.1005], |J′| ≤ 1/9, and the DEC margins are positive. For A5, Newton inversion at n=100 gives sup errors 3.6e-6 and 5.9e-6 against stated bounds 4.06e-6 and 8.06e-6, with the gap fixed at 0.06. The slab argument is correct.
- **Classical source:** Abel/translation equation, Fine–Wilf, ill-posedness of differentiation.
- **Implication:** nothing on signal speed or time dilation; for acceleration, only a negative identifiability statement in a hypothetical compact universe with GR assumed.

## B. Note 36 (B9): SOUND, novelty NONE

- **Theorem:** u_n = A·J_{2|n|}(2Ωt) is positive on 0 < Ωt ≤ 1 and bounded by X^{2d}/(2d)!·e^{X²/(2d+1)}.
- **Checks:** RK4 integration of the chain matches the series to about 1e-12 relative. Sites ±4 register at threshold 1e-6; the site-4 crossing is 0.673649973, inside the note's bracket. The bound ratio is ≤ 0.16 up to X = 7.3.
- **Classical source:** small-argument Bessel series (Schrödinger 1914) plus a Lieb–Robinson-type factorial tail.
- **Implication:** nothing.

## C. Note 51 (B12): SOUND, novelty LOW

- **Theorem:** for a bounded translation-invariant finite-range generator with n channels, an exact cone r₀+vt on all channels holds iff det(λ−A(z)) is independent of z. Then e^{tA} lies in span{I,…,A^{n−1}}, with cage radius ≤ (n−1)R.
- **Checks:** the proof is complete (identity theorem, finite-dimensional span, Cayley–Hamilton). In exact rational Laurent arithmetic, H³ = 4J²H with ranges 1, and the perturbed coefficient is η^d for d ≤ 6. Conjugated Jordan examples with n = 2, 3, 4 never exceed (n−1)R, and n = 2 attains it.
- **Classical source:** all-bands-flat / Aharonov–Bohm caging (Vidal et al.), and the folklore that an exact Lieb–Robinson cone forces zero velocity.
- **Implication:** negative only: such lattices cannot give an exact maximum speed with transport.

## D. Note 68 (B17): SOUND, novelty LOW

- **Theorem:** for K ≥ 0, P(T) = 1 and mean excitation Ω, max over [a,b] of P is at least exp[−2πΩ(T−a)(T−b)/(b−a)].
- **Checks:** every step rederived, including the (T−b)/(T−a) exposure factor. Numerically y/ω(y) → 6.28318534 at y = 1e-4, matching π(T−a)(T−b)/(b−a). An adversarial LP over all energy distributions on a grid (the rank-one effect is extremal) found no violation.
- **Weakness:** at a=0, b=1, T=2, Ω=π the true minimum is about 8.6e-4, against a floor of 7.2e-18 and the note's example of 1/16. The bound is valid but about 14 orders loose; the note concedes a gap in the coefficient.
- **Classical source:** Hegerfeldt plus the Nevanlinna two-constants theorem.
- **Implication:** nothing beyond Hegerfeldt.

## E. Note 74 (B19): SOUND, novelty LOW

- **Theorem:** with ∫exp(aX/log^γ(e+X)) dν finite, γ ≤ 1 puts p₊−p₋ in a quasi-analytic class, so equality on an interval forces equality everywhere. For γ > 1 a compact coherent pulse is a counterexample.
- **Checks:** the derivative bound, moment estimate and subadditivity (compound-Poisson energy) are correct. Numerically M_n^{1/n}/(n log^γ n) tends to 0.74, 0.82 and 1.04 for γ = 0, 0.5, 1.
- **Classical source:** the threshold is the log-integral ∫dx/(x log^γ x), i.e. Denjoy–Carleman plus Ingham (1934) / Paley–Wiener / Levinson / Beurling.
- **Implication:** nothing; the counterexample assumes the light cone.

## F. Note 84 (B24): SOUND-WITH-GAP, novelty MODERATE

- **Theorem:** with Tr ρe^{aX} ≤ M, W(ε) ≍ ε^η/[1+log(1/ε)]^{(1−η)/2}, where η is the harmonic measure of the slit.
- **Geometry:** η = 0.18364675 by elliptic integral and by direct Schwarz–Christoffel quadrature; walk-on-spheres gives 0.1844 ± 0.0009. The corner values (1, h, 1) and edge phase π are correct.
- **Upper bound:** the Hilbert-valued Fourier argument is correct. A dense FFT over all ξ gives √n·sup|I| → 16.78 (stationary-phase prediction 16.777). Without the zero of P the decay is only n^{−1/3}.
- **Lower bound:** I_n = ∫e^{ak}|Ĝ_n|²(1+k/N)²dk → 1.91, so it is bounded. W/[ε^η/log^{(1−η)/2}] stays in 0.85–0.95 for ε from 0.5 down to 1e-122, while W/ε^η falls from 0.68 to 0.09.
- **Gaps:** constants are untracked, and the van der Corput uniformity and edge limits are asserted rather than written out.
- **Replay defect:** `experiments/exponential_receiver.py` samples eight frequencies with ξ/(n·peak) in [0.25, 1.01] and reports 5.6–6.6. The supremum actually sits near 0.005, and the script only asserts agreement between two grid resolutions.
- **Classical source:** two-constants / three-lines on a slit strip (Trefethen 2020).
- **Implication:** nothing; no space enters the model.

## G. Note 59 (A12): SOUND, novelty LOW

- **Theorem:** with g bounded, |g′| ≤ K, |g‴| ≤ M and a bounded-type length ratio, worst-case acceleration error scales as δ_t^{1/5} or δ_z^{1/4} for primitive records, and 1/4 or 1/3 with all winding counts.
- **Checks:** the upper bounds (telescoping, third and second differences) and the DEC section verify by hand. Fitted slopes on the resonant family are −4.994 and −4.002. gap/δ_t^{1/5} = 0.093 and gap/δ_z^{1/4} = 0.096 are constant over n = 5…233. All-count errors scale as n⁻⁴ and n⁻³. The n=55 figures reproduce (2.279e-10, 1.685e-8, −2.403e-7).
- **Classical source:** small-divisor estimate for a two-frequency cohomological equation plus Landau–Kolmogorov interpolation.
- **Implication:** nothing on signal speed or time dilation; for acceleration, only the conditioning of a hypothetical measurement.

## S1. Single principle and the dichotomy

B–F all follow from one principle: a spectral condition gives analyticity in time.

- **Bounded generator:** matrix elements are entire, so the identity theorem applies (B, C).
- **H ≥ 0:** ⟨φ,e^{−iHt}ψ⟩ is an H^∞ boundary value, giving Hegerfeldt. The quantitative forms are Jensen / two-constants (D, F).
- **Energy tails:** uniqueness holds iff ∫log(1/tail)/(1+E²)dE diverges (Denjoy–Carleman, Ingham, Paley–Wiener; E).

The dichotomy has three cases:

- **Continuous-time lattice (theorem, short proof).** For bounded finite-range interactions, local observables are analytic elements (Bratteli–Robinson vol. 2, Thm 6.2.4), so t ↦ [τ_t(A),B] is real-analytic. An exact cone therefore forces [τ_t(A_x),B_y] = 0 for all t beyond r₀: no transport. Transporting systems have only Lieb–Robinson tails (Lieb–Robinson 1972; Nachtergaele–Sims; Hastings–Koma).
- **Discrete-time circuits / QCA.** Exact cones with transport are allowed (Schumacher–Werner 2004; Arrighi–Nesme–Werner). An index-nonzero shift (Gross–Nesme–Vogts–Werner 2012) is not the time-t map of any such local Hamiltonian.
- **Relativistic QFT.** Exact cones hold for commutators, but need unbounded local generators with infinitely many local degrees of freedom. Reeh–Schlieder and Hegerfeldt still forbid exact fronts for raw click probabilities; only differences are causal (Buchholz–Yngvason 1994).

## S2. Estimated survival of the "proved-math" label

| Criterion | Estimate | Basis |
| --- | --- | --- |
| Correct | about 85–90% | 8/8 in the sample; with n = 8 the 95% lower bound is about 69% |
| Correct and non-trivial | about 25% | B24, marginally A12 |
| Correct, non-trivial and new | about 5–10% | B24 only, and only as an unrefereed sketch |

These extrapolate from mathematical notes only. Complete-as-written proofs are fewer than "correct" (F is a sketch), and no empirical label was audited.

**Most serious problem:** the labels certify correctness, not content. Every sampled result is a classical uniqueness or ill-posedness theorem re-derived under hypotheses that already assume the physics: an FLRW metric, an imposed light cone, or no spatial structure at all. None implies anything about the origin of a maximum signal speed, time dilation or cosmic acceleration. The "computed" and "independently reviewed" layer did not test the claims it is cited for, the B24 replay being the clearest case. Correctness in this sample therefore comes from the underlying classical theorems, not from the review process.
