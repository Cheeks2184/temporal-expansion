# Track M2 — thermal state-counting, partition-function and purity criteria: independent audit

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (worktree unchanged; `git status` shows only `ym/external-review/`). One session on 17 Dec 2026, about 40 minutes wall clock. No web source was opened; every remark on prior work is from memory and marked so. No Lean build was run (not authorised for this track).

**Files read in full:** `BRIEF.md`; `ym/proofs/log-period.md`, `log-packing.md`, `thermal-fidelity.md`, `purity.md`, `local-entropy.md`; `ym/proofs/trial.md` (§1 line by line, §2 read once); `ym/formal/MassGap/Thermal.lean`; `ym/experiments/purity_threshold.py`, `thermal_fidelity.py`; reviews `log-period-audit.md`, `log-packing-audit.md`, `log-period-independent.md`, `purity-short-axis.md`, `purity-integrated.md`.

**Files read in part:** `ym/proofs/window.md` (lines 1–60: units, hierarchy, Theorems 1–2, statement of the point-word lemma; its proof was not read); `ym/LEDGER.md` (header and rows LP, TF, P, EV, NE); `ym/reviews/pressure-audit.md` (lines 36–71, because the LP and TF proofs cite it as a proof step); `log-period-packing.md` (1–60); `purity-improvement.md` (1–150 of 258); `bulk-comparison.md` (1–75); first 12–22 lines (verdict paragraphs) of `purity-aspect-audit.md`, `purity-cube.md`, reviews `thermal-fidelity.md`, `thermal-filter-audit.md`, `electric-test.md` (plus the start of its §4), `local-entropy-audit.md`, `nuclearity-edge.md`, `bulk-audit.md`; grep hits in `STATUS.md` and `ym/sources/replay.md`; the lead's `work/lean-replay.txt`. External tree (read only): `lean/YangMills/FiniteVolume.lean` (all 44 lines), `lean/YM/Next/UV_STRESS/Atom.lean` lines 1–60, `lean/YangMills/CorrelationHierarchy.lean` lines 100–150, a keyword grep of `lean/YangMills/Wightman.lean`.

**Protocol record.** Statement-first attempts and the hand check of every proof were completed and frozen in `work/M2-statement-first-notes.md` before any internal review other than the cited section of `pressure-audit.md` was opened.

## Summary table

| Ledger ID / result | Precise statement (1–2 lines) | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| **LP, lattice part** (`log-period.md` §2–4, `log-packing.md` §1–3) | On the isotropic periodic n⁴ Wilson torus, for a bounded local probe F and A = Π_j(1−τ_j)⁶F: limsup C_A(t) ≤ e^{−μt} limsup C_A(0), μ = 3(1−α)/c, whenever X_b = log Tr(T/λ₀)^b = O(L^α), α<1, b = ⌈c log L/a⌉ | CORRECT (every displayed step checked by hand; (3), (4) and the padded-difference bounds also tested numerically) | A | Real estimate. Not folklore as far as I know | High | None on the inequality itself |
| **LP, gap conclusion** | Under the same hypothesis every covered phase has no spectrum in (0, 3(1−α)/(cℓ₀)) | NO ERROR FOUND (passage §5 checked; the three imports it uses were not verified by me) | C, and deeper than the public interface: needs (i) bounded substitutes taken from *internal* declarations of the external Lean tree, (ii) Poincaré covariance of every phase, (iii) the point-word spectral lemma | Non-trivial given the hypothesis | Medium | False without boost covariance (the project's own control). Hypothesis is a uniform-in-(L,a) free-energy bound, physically "thermodynamic gap > 2/c with finite-size control" |
| **TF, slab bound** (`thermal-fidelity.md` (2)) | d_TV between the joint laws of two time slabs at two separations ≤ e^{Y/4}√(2(e^{Y/2}−1)), Y = log(Z_bZ_{2n−b}/Z_n²), all gaps ≥ b/2 | CORRECT | A | Short Cauchy–Schwarz argument; tidy, sharp up to a factor 2 | High | — |
| **TF, gap conclusion** | Y(b,n) ≤ L^{−γ+o(1)} at b = ⌈c log L/a⌉ ⇒ no spectrum in (0, γ/(cℓ₀)) in every covered phase | NO ERROR FOUND | C (bounded substitutes; no boost needed) | Low once the hypothesis is unpacked: for a thermally dominant simple vacuum the hypothesis *contains* a uniform finite-volume transfer gap ≥ γ/c − o(1) | Medium–high | Closest of the five to circular |
| **P, bootstrap** (`purity.md` §2–4) | For a permutation-symmetric array of ordinary traces: P(n) = Z(2n,2n,2n,2n)/Z(n,2n,2n,2n)² ≥ S > S_* = 0.942305523586…, n large ⇒ for every even cube L ≥ 2n_b: ρ₁ ≤ e^{−d}, Σ_{i>0}ρ_i^L ≤ e^{−Ld}, n·d ≥ γ(S) − o(1) | CORRECT (all steps and constants checked; exact-form inequality tested on two solvable models) | A | Genuine finite-size criterion. The single-box gap is elementary; the propagation to all larger boxes is the new step. Builds on 2026 prior work I could not open | High | The .943 threshold is asymptotic in n (explicit version needs n ≥ 10⁴); at small n only F ≤ 10⁻³ is covered |
| **P, gap conclusion** (`purity.md` §5) | Seed at bounded physical ℓ on the tuned trajectory ⇒ no spectrum in (0, γ(S)/ℓ) in every reconstructed phase; rates .0318/ℓ (asymptotic) and .01/ℓ (explicit, n ≥ 10⁴) at S = .943 | NO ERROR FOUND | C, public interface only (fixed-configuration convergence, phase mixture, point-word lemma) | Real | Medium–high | Seed needs the short side ≥ ~5.8 correlation lengths (free scalar), forces a single observable phase, and is a non-perturbative O(1) free-energy difference |
| **EV** (`trial.md` §1) | Trial ψ with Poincaré constant C and crossed electric error E: ⟨ψ,ρ_nψ⟩ ≥ 1 − CE; CE ≤ .028 ⇒ purity ≥ .972² = .944784 ⇒ P | NO ERROR FOUND (algebra checked; regularity of K(·,y)/ψ taken as stated) | A for the inequality, then as P | Routine exercise | High | Practically unattainable: since 1 − CE ≤ ⟨ψ,ρ_nψ⟩, it can hold only for a trial that already has fidelity ≥ 0.972 with the thermal state on a lattice with n → ∞; the project itself proves local trials give CE ≥ 1 − o(1) |
| **NE** (`local-entropy.md`) | In a Haag–Kastler net with ker H = ℂΩ and edge d: log Z_loc(b,R) ≥ c_a (R/b)³ b e^{−ab} for every a > d; so exponential suppression of the local heat pressure at rate m gives d ≥ m | NO ERROR FOUND (all displayed steps checked; domain statements checked only under the stated bounded-commutator assumption) | B for the theorem; D for any Yang–Mills use (no bounded local net is available) | The easy half of the nuclearity–spectrum relation; neat proof, known in spirit | Medium–high | Hypothesis is itself an infinite-volume, uniform-in-R statement |
| **Lean `Thermal.lean`** | `packed_trace`: the scalar interpolation behind `log-period.md` (3), with ‖G‖ replaced by the largest absolute Gram row sum | Faithful to (3); built by the lead, not by me | A | Routine formalisation of one inequality | High for correspondence | Formalises none of: the path-integral identities, repetition bound (4), spatial decay (5), any limit |

No counterexample to any statement was found. No step of any of the five proofs failed my check.

---

## Result-by-result

### LP — log thermal trace (`log-period.md`, `log-packing.md`)

**Statement as I understand it.** Fix the external construction's witnesses: integer periods P_p → ∞ and denominators D_N → ∞, mesh a = 1/D_N and side L = P_p in units of a fixed ℓ₀, n = L/a sites per direction, coupling β_{Np} never retuned. T is the one-step Wilson transfer on the n³ slice divided by its top eigenvalue, gauge projector included, Z_s = Tr T^s, X_s = log Z_s, b = ⌈c log L/a⌉. Hypothesis: there are c > 0, 0 ≤ α < 1 and C such that X_b ≤ C L^α on arbitrarily fine meshes for each period in an unbounded set. Further standing assumptions (§1, §5): bounded substitutes for the singular words, totality, covariance. Conclusion: in every phase χ of the reconstructed mixture, spec(H_χ) ∩ (0, 3(1−α)/(cℓ₀)) = ∅. Constants in the proof may depend on the sup norm and support of the bounded substitute, not on a, L, k, β.

**Statement-first attempt.** Z_b = Σ_i L^{−cE_i}, so the hypothesis bounds the number of states N(E) below energy E by e^{CL^α}L^{cE}; this is elementary. Since X_b ≤ −log Tr ρ_b² ≤ 2X_b (their (2)), the hypothesis is equivalent to "the Rényi-2 entropy of the Gibbs state on the L-cube at inverse temperature c log L is O(L^α)". A local excitation of energy E < μ can be translated to ~L³ places, and independent multi-excitations would give exp(L^{3−cE}) states, so too small a trace forbids small E. The naive count gives (3−α)/c; I expected a rigorous proof to lose part of this and to need a device for a number of insertions growing with L, because the continuum limit controls only words of fixed length. In a massive free gas X_b ≈ L³(m/2πβ)^{3/2}e^{−mβ} with β = c log L, i.e. α = 3 − cm, so the hypothesis needs cm > 2 and the claimed rate 3(1−α)/c = 3m − 6/c never exceeds m, with equality at c = 3/m. For photons X_b ~ L³/(c log L)³ and the hypothesis fails. I found no counterexample candidate with translation invariance and cubic symmetry.

**Step-by-step check.**

- §2 (3). With D_ij = Z_n⁻¹Σ_γ|(B_γ)_ij|², the two budgets D_ij ≤ JM²/Z_n and λ_j^W D_ij ≤ ‖G‖ (Bessel on the matrix unit |i⟩⟨j| in Hilbert–Schmidt space) interpolate with weights δ, 1−δ; δ = 2b/W makes the leftover power of λ_j equal to b. Correct. Zero eigenvalues are harmless because W − b > 0.
- §3 (4). n − d = n(1−1/k) + r/k; scalar Hölder with exponents k/(k−1), k in the T-eigenbasis, then |D_ii|² ≤ (DD*)_ii and Jensen for u ↦ u^{k/2}. Correct. The identification of the k-cell torus expectation with Tr (DD*)^{k/2}T^r uses the hypercubic symmetry (same T along axis 1) and the fact that reflection-with-conjugation of a slab operator is its adjoint. Correct.
- §3 (5). ‖T^v(1−T^h)‖ ≤ h/(ev) by the spectral theorem, so a padded spatial difference T^lBT^{l'+1/a} − T^{l+1/a}BT^{l'} has norm ≤ C/s when l, l' ≥ s/(32a). Cell norms multiply and one reserved free stretch of ≥ b steps is taken in trace norm (cost Z_b). Correct. This is the idea that makes the argument work: a bounded insertion sandwiched between long free evolutions is nearly translation invariant *along the transfer axis*, with no gap assumed.
- (6) C_A(b) ≤ C(L/k)^{−1+δ}exp(3X_b/k): follows from (3)–(5) with J = j₀^k, M ≤ C^k, Z_n ≥ 1. The exponent 3 on Z_b (two from (3), one from (5)) is where (3−α) degrades to 3(1−α). (7): second differences give (1+s)^{−4}, summable in three dimensions. Correct.
- `log-packing.md`. Forest count for the deleted fraction: π ≤ 2^{k+1}(CH/D)^{⌈εk/2⌉}, so π^{1/k} → 0 with H = De^{−√log D}, ε = (log D)^{−1/4}. Correct. Row bound: sixth differences give (1+d)^{−6} in each of three transfer directions; the cube root leaves (1+d)^{−2} per unmarked coordinate and a single Z_b/Z_n; relaxing the mark restrictions after bounding is legitimate because all summands are non-negative; E(1+d)^{−2} ≤ C(1/D + H^{−2}). Correct. (9) and the removal of the M prefactor by a second chord: correct.
- §5. Log-convexity of u ↦ C_A(u) on the same cube turns the moving-time bound at b into C_A(t) ≤ C_A(0)e^{−μt} + o(1) at fixed physical t; this is the device that avoids any continuum statement at separation ~log L. The averaged spectral measure then has no mass in (0, μ); positivity, continuity in χ and full support give each phase; totality gives 1_{(0,μ)}(H)·D(U) = 0, i.e. low spectrum can only sit on the planes p_j ∈ 2πℤ; a small boost moves any such point off all planes while staying in the open band. Correct, given Poincaré covariance.

**Errors / gaps.** None in the mathematics. Three dependencies deserve to be stated more prominently than the ledger row does:

1. *Bounded substitutes.* §5 needs, for every renormalised point word and tolerance, one bounded insertion of uniformly bounded sup norm and physical support whose reflected pairings match the word's. `pressure-audit.md` and `log-period-audit.md` derive this from internal declarations of the external Lean tree (`Origin.honest`, `Accent.inTime`, the `tariff` product estimate) and both say explicitly that the public existential specification would not suffice. I confirmed only that the cited files exist locally and that `Atom.lean` defines a structure `Origin` whose field `honest` has the shape described (a uniform cap M, an interior condition, and a "rootTest" of the difference ≤ ε). I did not check what `rootTest` is or that the chain of instantiations type-checks.
2. *Poincaré covariance of every phase.* Without it the conclusion is false: a spatially constant two-level degree of freedom has X_b ≤ log 2 and a correlator decaying at an arbitrarily small rate (this control is in `log-period-independent.md` §5). `Wightman.lean` does contain a Poincaré action and W0/W2 covariance fields; whether they are inhabited for each phase is the external construction's claim.
3. *The point-word lemma* (`window.md` §2), which I read only as a statement.

**Limiting cases and counterexample attempts** (outputs in "Scripts run").

- Massive free scalar, 3+1 dimensions: X_b tracks L³(m/2πβ)^{3/2}e^{−mβ} with a stable ratio (1.40 at a = 0.5, 1.2 at a = 0.25), so α = 3 − cm up to logarithms. Hypothesis holds iff cm > 2; implied bound 3m − 6/c for 2 < cm ≤ 3 and 3/c for cm ≥ 3; it equals the true mass exactly at c = 3/m.
- Massless scalar without its zero mode, and free Maxwell as two such towers: X_b follows the black-body value (π²/90)L³/β³ (ratio 0.98 at L = 128); α_eff = 2.3–2.9 at these sizes, consistent with L³/log³L (whose local exponent is 3 − 3/log L). Hypothesis fails. With the zero mode the trace diverges.
- 2D Ising, exact (one-axis version, rate (1−α)/c): disordered phase α_eff ≈ 1 − cm, so the criterion returns exactly m for every c ≤ 1/m; ordered phase X_b → log 2 and the criterion returns a bound ≤ the true two-kink gap; critical point X_b ≈ (π/12)L/b.
- A caution from the last line: in 1+1 dimensions the gapless case violates "α < 1" only by a logarithm (α_eff ≈ 0.8–0.9 up to L = 4096). In 3+1 dimensions the margin is wide (α → 3), but any future numerical "evidence for α < 1" at accessible sizes should be read with this in mind.
- Strong coupling, 4D SU(2), leading order (heuristic): X_b ≈ 3L³u^{4b}, so the hypothesis holds iff c·m₀ > 2 with m₀ = −4 log u. This is the regime where the gap is already a theorem (Osterwalder–Seiler, from memory).
- 2D SU(2) lattice gauge theory (exact): X_b is astronomically small; the conclusion is empty there because the model has no local excitations.

**Comparison with internal reviews.** `log-period-audit.md` and `log-packing-audit.md` verify the same steps I did, and they caught everything I listed under dependencies: the internal-declaration status of the bounded substitutes, the need for boosts, and the restriction of substitute limits to the witnessing meshes. `log-period-independent.md` gives a genuinely different proof of the one-axis rate (mutual information between slabs plus a sub-Gaussian bound for odd probes) and supplies the two-level and decoupled-sector controls. What the reviews do not do: evaluate the hypothesis quantitatively in a gapped model (the cm > 2 window and the sharpness at c = 3/m), or say plainly that the hypothesis is a thermodynamic restatement of the gap with finite-size control. `bulk-comparison.md` does show that bulk pressure decay alone does not imply the hypothesis. Two "proposed sharpenings" at the end of `log-period-audit.md` (rates (3−2κ)/c and 2(1−α)/c) are marked by their author as unreviewed; I did not examine them.

### TF — thermal fidelity (`thermal-fidelity.md`)

**Statement.** Same T (normalisation-free here), Y(b,n) = log(Z_bZ_{2n−b}/Z_n²) ≥ 0. (2): for two slabs of widths w₁, w₂ on the n-circle, the joint laws P_q, P_{q'} at free gaps q, q' satisfy the total-variation bound in the table whenever all four gaps are ≥ b/2. Physical theorem: Y ≤ L^{−γ+o(1)} at b = ⌈c log L/a⌉ on the usual witnesses, plus the LP coverage hypotheses, gives spec(H_χ) ∩ (0, γ/(cℓ₀)) = ∅ in every phase.

**Statement-first attempt.** Y = −2 log F(ρ_b, ρ_{2n−b}) with ρ_t = T^t/Z_t (a standard identity), and Y = ∫ min(t−b, 2n−b−t) Var_{p_t}(log λ) dt. A gapped gas has Y ≈ X_b ≈ L^{3−cm}, so γ = cm − 3 and the bound m − 3/c tends to m as c → ∞; photons give Y → ∞. I could not see in advance how to prove (2) for insertions not commuting with T, since pointwise kernels of T^q are not log-convex in q.

**Proof check.** K = e^{−σ}T with σ chosen so that Tr K^b = Tr K^{2n−b} = De^{Y/2}, D = Tr K^n. Then ‖K^s‖²_HS = Tr K^{2s} ≤ De^{Y/2} by log-convexity, and ‖K^s − K^t‖²_HS ≤ ‖K^{b/2} − K^{n−b/2}‖²_HS = 2D(e^{Y/2} − 1) eigenvalue by eigenvalue. The density of the two slabs against the product of open-path measures is K^q(y,z)K^g(w,x)/D; integrating out everything except one gap and applying Cauchy–Schwarz to kernels gives each of the two replacement errors ≤ D⁻¹‖K^q − K^{q'}‖_HS‖K^{n−q}‖_HS. All exponents lie in [b/2, n − b/2]. Correct; the Hilbert–Schmidt route is what removes the difficulty I anticipated. (6): three placements, factor 2M² per comparison, giving C_A(q) ≤ 4M²·bound for A = F − τF; then the same log-convexity chord as in LP. No boost is needed because the difference is in time and (1 − e^{−E})² vanishes only at E = 0. (7) checked.

**Elementary content, made explicit.** From Z_bZ_{2n−b} − Z_n² = Σ_{i<j}(x_ix_j)^b(x_i^{n−b} − x_j^{n−b})² with x_i = λ_i/λ₀,

  e^Y − 1 ≥ 4 p_n(0) p_n(1) sinh²((n−b)aE₁/2).

So if the vacuum carries at least half the weight of the Gibbs state at β = L, the hypothesis Y ≤ L^{−γ} forces either E₁(L,a) ≥ γ/c − o(1) or E₁ ≲ L^{−1−γ/2}. For a non-degenerate vacuum the hypothesis therefore *is* a uniform-in-(L,a) finite-volume transfer gap at the rate claimed for the continuum, strengthened by a multiplicity weight (which costs 3/c: γ/c = m − 3/c). The step from a uniform finite-volume gap to an infinite-volume one is standard. What TF adds is tolerance of frozen levels; the project's own toy (§4, first bullet) shows the hypothesis can hold with finite-volume gap 1/L when an enormous multiplicity dominates the trace.

**Tests.** Randomised positive kernels including near-frozen spectra: max TV/bound = 0.54 over 300 instances. Two-level example: pairing change, √Y and the bound agree to four digits, so the square-root order is sharp. 2D Ising ordered phase: Y ~ L^{2−2cm} while X_b → log 2, giving the bound 2m − 2/c below the true two-kink gap 2m. Massless: Y ≈ X_b grows like L³/log³L.

**Comparison with internal reviews.** The review `thermal-fidelity.md` passes the same argument and proposes variants; `thermal-filter-audit.md` reviews those variants. I read only their verdicts. Neither verdict paragraph states the dichotomy above; the proof file's remark "need not … give any uniform finite-volume gap" is true in general but understates how close the hypothesis is to one in the physically relevant case.

### P — one-direction purity (`purity.md`)

**Statement.** Z is the unnormalised Wilson integral on rectangular periodic lattices at one coupling; P(n) = Z(2n,2n,2n,2n)/Z(n,2n,2n,2n)² = Tr ρ² for ρ = T^n/Tr T^n on the (2n)³ slice. Hypothesis: for each large period p_j, along a mesh subsequence, some n → ∞ with a_N n ≤ ℓ + o(1) has P(n) ≥ S > S_*, both boxes at the actual β_{Np_j}. Conclusion: no spectrum in (0, γ(S)/ℓ) in every reconstructed phase.

**Statement-first attempt.** P ≥ S gives p₀ ≥ S, hence E₁ ≥ log(S/(1−S))/n on that one box (2.81/n at S = .943): elementary. The claim must therefore be a propagation from one box to all larger ones using the symmetry of the array. Solving Ψ = 0 by hand gave x_* ≈ 0.0306, S_* ≈ 0.9424. Free scalar estimate: seed needs mℓ ≈ 6. Gapless: photon purity ≲ 0.35.

**Proof check.** (3) is an identity. (4): with u = max p, z = (C − u²)/(1 − u), Jensen on the size-biased tail bounds Σp^s by u^s + (1−u)z^{s−1} (above for 1 < s < 2, below for s > 2); its u-derivative at fixed C is z^{s−1}[sv^{s−1} + s − 2 − 2(s−1)v] with v = u/z ≥ 1, which vanishes at v = 1 and has v-derivative (s−1)(sv^{s−2} − 2) of sign s − 2. I re-derived this; correct. (5): stretching a transverse side of the long box uses the weights q_j by permutation symmetry; the short-box cost enters with a favourable sign and is dropped. (6) and the expansion (7) with Ψ = 4E − 2H(b(x)) + 4H(b(x²)) = 6 log(1+x) + 2 log x [x/(1+x) − 4x²/(1+x²)]: correct. (9): 1 − Σq² = 2e^{2F}Σ_{i<k}(p_ip_k)² ≤ (e^F − 1)²/2 because 1 − C = 2Σ_{i<k}p_ip_k; D₂(q) ≤ F² for F ≤ .01. (10): 81F(2n) ≤ (81F(n))². (11): correct, including δ_L ≤ (Σρ^h)^{L/h}. §5 (12): the 00 term cancels, i = 0 terms are compared at k₀, i > 0 terms get Cauchy–Schwarz against ρ_i^{L/2}; (13) is pairwise AM–GM. The four-slab trace on the right of (13) is the norm-square of an ordinary ordered word at fixed physical separations, so only fixed-configuration convergence is used. Correct.

Unlike LP and TF, §5 works with the actual cutoff-bounded words and needs no bounded substitute and no boost. Its imports are the public `FixedPointReturns.fixedPeriod` statement (which I read: uniform convergence of finite moments on compact sets of separated configurations at fixed period), the period limit, and the phase structure.

**Constants** (question 3).

- S_*: my mpmath root is 0.94230552358627084…, inside the certified bracket.
- γ(S) = log(1000/81)·e^{−U(S)}: my quadrature gives 0.03275, 0.18926, 0.37344, 0.82877, 1.23468 for S = .943, .95, .96, .98, .99; the Arb script certifies the slightly smaller 0.031849…, 0.188820…, 0.373112…, 0.828532…, 1.234466…; the paper's table (.0318, .1888, .3731, .8285, 1.2344) is below both. The gap between my value and the certificate at .943 is the Riemann-sum slack near the threshold.
- .943 → .01/ℓ: the explicit induction of `purity-short-axis.md` (x_* = 0.03026, c = 1/100, n ≥ 10⁴). I re-derived identities (2), (3) there and checked every numerical margin (section 8 of `m2_constants.py`). One harmless slip: the review writes x^h ≥ 1 − 3.5/n ≥ 0.99965, but the exponent of x_m also contains −c(m−n)/n, so the correct bound is exp(−3.51/n) = 0.9996490…; the closing inequality 1.88·3.487·x^h > 3.00031·2.183 still holds (6.55326 > 6.54968). MINOR PRESENTATION ISSUE.
- .028 → .972² = .944784 > S_*. The largest CE this route allows is 1 − √S_* = 0.029276. At .944784 the rate is actually ≥ .0815/ℓ; the quoted .0318 is the conservative .943 value.
- 2.01³ = 8.1206 < 9; log(1000/81) = 2.51331; sup D₂(q)/F² over binary laws with F ≤ .01 is 0.505.

**What `purity_threshold.py` certifies.** With Arb at 160 bits: (i) a sign change of −log x − T(x) between the two stated 14-digit purities, which with the monotonicity argument in the text brackets S_*; (ii) E(1/2000) < 10⁻³; (iii) an upper Riemann sum for the integral of the comparison drift from x(S) down to x = 1/2000, valid because the integrand is decreasing in w = −log x (I verified both monotonicity claims), hence a lower bound for γ(S), and that each exceeds the tabulated value. It does not certify the inequalities (4)–(7), the o(1) terms, or anything about a lattice; its "lower" column bounds an extended integral, not U(S) (already noted by `purity-integrated.md`, and the labels were corrected). It takes no data.

**Counterexample attempts.** The proof is dimension-generic; in d dimensions Ψ_d = dE − 2H(b(x)) + dH(b(x²)) and S_*^{(2)} = 0.750850, S_*^{(3)} = 0.877992 (my extension, flagged as such). I tested the exact, non-asymptotic form of the bootstrap inequality on two models:

- d = 4 free massive scalar: 51 single-site steps, no violation; the bound is not slack (e.g. F(n+1) = 0.0516 against a bound 0.0630).
- d = 2 Ising via Kaufman's formula (validated against brute-force transfer matrices to 4·10⁻¹⁵): about 3,750 steps across five disordered couplings up to ξ = 93, no violation. At the critical point P₂ → 0.456108, matching the conformal value Z(i)/Z(2i)² that I computed independently, and far below 0.7508; in the ordered phase P₂ → 1/2 and never exceeds 0.5 for n < 1500. A unitary 2D CFT has p₀ ≤ e^{−πc/4} ≤ 0.675 at this aspect ratio by modular invariance, so no such CFT can reach the 2D threshold: a structural consistency check.

**Attainability** (question 2). Free massive scalar: P ≥ .943 iff mℓ ≥ 5.81 (n = 32; 5.90 at n = 16, 6.33 at n = 8), i.e. short side ≥ 5.8 and spatial side ≥ 11.6 correlation lengths. With the correlation length equal to the short side P = 0.195; with it equal to the spatial side, 0.095. So the answer to "is Tr ρ² ≥ .943 when the correlation length is comparable to the box" is no. The implied bound .0318/ℓ is then about m/180. P ≥ .99 needs mℓ ≥ 8.0 and returns about 0.15m. Massless scalar without zero mode: 0.376; free Maxwell: ≤ 0.141 (torons only lower it). 2D Ising (2D threshold): seed holds once n ≥ 2.2–2.5 ξ. 2D SU(2) gauge theory: seed holds at fixed physical area σn² ≈ 1–1.7. 4D strong coupling (heuristic): n ≥ 1–3, i.e. m₀n ≈ 8–13.

**Comparison with internal reviews.** `purity-short-axis.md` and `purity-integrated.md` are thorough; the latter found the script-label issue and the consequence that the seed forces a single observable phase, which I had not derived. `purity-cube.md` claims a counterexample for the equal-side seed on abstract arrays (verdict read only). `purity-improvement.md` claims lower thresholds for other aspect ratios (0.937633 at aspect 2 via a propagation aspect 44/25) and `purity-aspect-audit.md` passes them; I read the argument's first half and did not audit it: NOT EXAMINED. None of the reviews evaluates the seed in a solvable gapped model or records how large the box must be.

### EV — variance test (`trial.md` §1)

**Statement.** On the (2n)³ slice with even period n, K = T^{n/2}, ρ_n = T^n/Z_n. If ψ > 0 is smooth, gauge invariant, of unit norm and Var_{ψ²}(g) ≤ C∫|Dg|²_A ψ², then with h = D log ψ and E = Z_n⁻¹∬|D_xK − hK|²_A one has 1 − CE ≤ ⟨ψ,ρ_nψ⟩ ≤ p₀ and Tr ρ_n² ≥ p₀².

**Check.** Apply the variance inequality to g = K(·,y)/ψ: the Dirichlet term is ∫|D_xK − hK|²_A dx, the variance is ∫K(x,y)²dx − (Kψ)(y)², and integrating over y gives Z_n − ⟨ψ,T^nψ⟩ ≤ C Z_n E. The probabilistic form of E follows from conditional independence of the two half-circles given (x,y). Correct. It is a three-line argument.

**Attainability.** 1 − CE is a lower bound on a fidelity, so CE ≤ .028 can hold only if ⟨ψ,ρ_nψ⟩ ≥ 0.972 (and the route needs at least 0.9707) on a lattice whose number of links grows without bound. For a Schrödinger-type parent Hamiltonian with ground state ψ the Poincaré constant is the inverse of that Hamiltonian's finite-volume gap, and for the exact vacuum CE = ⟨H − E₀⟩_ρ/gap. In the free scalar with the exact Gaussian vacuum (continuous-time approximation) CE ≤ .028 iff mℓ ≥ 6.19. For any approximate trial the overlap decays exponentially in the number of degrees of freedom. The project reaches the same conclusion rigorously for local trials (`trial.md` §2: CE ≥ 1 − o(1)). The criterion is logically sound and practically reserved for an exactly known vacuum.

### NE — local entropy (`local-entropy.md`)

**Statement.** As in the table. Z_loc(b,R) = sup Σ_i⟨A_iΩ, e^{−bH}A_iΩ⟩ over finite families in 𝒜(O_R) with Σ A_iA_i* ≤ 1; Z_loc ≤ ν(b,R), the nuclear norm of A ↦ e^{−bH}AΩ.

**Check.** (2): row-contraction bound, correct. (5): each row of a unitary matrix over the algebra is admissible; average with weights q_i, Jensen twice. Correct. (6): marginals unchanged by commuting gates, subadditivity of entropy, additivity of energy from U*[H,U] = Σ_jU_j*[H,U_j], which needs the gates to commute with each other's time derivatives (true for strictly spacelike supports). §3: F = ∫w(t)α_t(B)dt creates ξ = f(H)BΩ and F*Ω = 0; the Gaussian and compact time cut-offs give ‖F_b*Ω‖ ≤ C_se^{−sb} with s > a at localisation radius O(b). §4: h(p) − h(q) ≥ (p − q) log((1−p)/p) with p = e^{−ab}. Correct. The result is exactly the lower-bound half of "thermal behaviour reflects the mass spectrum" (Buchholz–Wichmann nuclearity, Buchholz–Junglas; from memory, unverified).

**Scope.** It is a theorem about Haag–Kastler nets. The external construction supplies Wightman fields; the proof file itself says bounded local access is a separate missing input, and `bounded-net.md` (not read) is cited as ruling out a direct identification with Euclidean slabs. There is no finite-volume or finite-spacing object in NE at all, so the lattice-to-continuum step asked about in question 1 is absent rather than proved.

---

## Answers to the five questions

### 1. Assumptions, limits and where the lattice statement becomes a continuum one

| | (a) transfer matrix at finite volume and spacing | (b) limits and order | (c) covered phases | Where the passage happens and its status |
| --- | --- | --- | --- | --- |
| LP | T ≥ 0 Hilbert–Schmidt, identical along all four axes of the n⁴ torus, positive path weights; X_b ≤ CL^α at b = ⌈c log L/a⌉, constants uniform. No gap, no simple top assumed | Inner mesh limit at fixed period, then period; hypothesis only on arbitrarily fine meshes for an unbounded set of periods. The moving time b ~ log L never reaches the continuum: log-convexity brings it back to fixed t on the same cube | Mixture over a compact phase space with full-support measure, continuity in χ, per-phase spectral representation of reflected pairings, totality, translation covariance, **Poincaré covariance**, **bounded substitutes** | `log-period.md` (8)→(9), `log-packing.md` §3 end. Convergence of pairings: imported (C). Inequality ⇒ spectrum: proved in the text from the imports |
| TF | Same T; Y(b,n) ≤ L^{−γ+o(1)} | Same | Same without Poincaré covariance | `thermal-fidelity.md` §3 after (6). Same status |
| P | The whole array Z(t,A) at one β: permutation symmetry and an ordinary trace with non-negative spectrum in every direction; one number P(n) ≥ S per (N,p) with a_Nn ≤ ℓ + o(1), n → ∞ | Same order; seed for all large periods (or a subsequence) on a mesh subsequence | Mixture, continuity, full support, spectral representation, totality. No substitutes, no boost | Two steps. `purity.md` (11): uniform gap and trace bound for every larger even cube at the same (N,p), **proved**. §5 (12)–(13): fixed-separation four-slab moments, imported convergence (C, public interface) |
| EV | As P, plus a trial state with a Poincaré inequality on the (2n)³ slice | As P | As P | Through P |
| NE | none | R → ∞ then b → ∞ | a single vacuum sector of a bounded local net | **Missing** (class D): no bounded net is constructed |

In every case the conclusion is silent on whether the phase has any non-vacuum states and on the Yang–Mills identification; the proof files say so.

### 2. Attainability

| Model | LP: X_b = O(L^α), α<1 | TF: Y ≤ L^{−γ} | P: Tr ρ² ≥ .943 at (ℓ, 2ℓ, 2ℓ, 2ℓ) | EV |
| --- | --- | --- | --- | --- |
| Massive free scalar, 3+1 | holds iff cm > 2; returns 3m − 6/c or 3/c; exact at c = 3/m | holds iff cm > 3; returns m − 3/c | holds iff mℓ ≥ 5.8 | exact vacuum: mℓ ≥ 6.2 |
| 2D Ising, disordered (1+1 versions) | holds for all c; returns exactly m for c ≤ 1/m | holds iff cm > 1 | 2D analogue: n ≥ 2.2–2.5 ξ | — |
| 2D Ising, ordered | holds (X_b → log 2) | holds (Y ~ L^{2−2cm}) | fails (P → 1/2) although each phase is gapped | — |
| 4D strong coupling (heuristic) | holds iff c m₀ > 2 | iff c m₀ > 3 | n ≥ 1–3 | — |
| 2D SU(2) gauge theory | holds trivially | holds trivially | 2D analogue at σn² ≈ 1–1.7 | — |
| Massless scalar / free Maxwell | fails: X_b ≈ (π²/90)L³/β³ per mode tower | fails | fails: 0.376 / ≤ 0.141 (0 with the zero mode) | fails |
| 2D Ising, critical | fails, but only by a logarithm | fails | 0.4561 < 0.7508 | — |

All five hypotheses are attainable in gapped models in a definite parameter window and fail in the gapless controls. None is attainable for Yang–Mills by perturbation theory: each is an infrared statement at scales where the coupling is strong (for P, in a small torus the toron levels are split by O(g^{2/3}/ℓ) (small-volume expansion, from memory), so e^{−ℓE} is not small and the seed fails; the seed can only hold at ℓ of several inverse glueball masses). NE: I did not evaluate ν(b,R) in any model; that the massive free field satisfies the hypothesis and the massless one does not is my recollection of the nuclearity literature, unverified.

### 3. Constant chains

All verified; see the P section. Summary: S_* = 0.942305523586…; .943 → γ ≥ 0.031849 (certified) with true value 0.03275; .943 → .01/n for n ≥ 10⁴ by the explicit induction; .028 → .972² = .944784; 3(1−α)/(cℓ₀) follows from J ~ D^{3k}, ‖G‖ ≤ (Z_b/Z_n)C^kJD^{−(3−2ε)k} and Z_b³ = e^{3X_b}; γ/(cℓ₀) follows from C_A(q) ≤ M²L^{−γ/2+o(1)} at aq = (c/2) log L.

### 4. Elementary content versus new steps

Three of the hypotheses are one object in three regimes: X_b ≤ −log Tr ρ_b² ≤ 2X_b, P(n) = Tr ρ_n², e^{−Y/2} = fidelity(ρ_b, ρ_{2n−b}).

| | Elementary spectral content | Genuinely new step |
| --- | --- | --- |
| P | Tr ρ² ≥ S ⇒ p₀ ≥ S ⇒ gap ≥ log(S/(1−S))/n in that one box (2.81/n at .943) | Propagation to every larger box through the symmetric array and the binary Rényi extremum; costs a factor ≈ 86 in the rate at .943. Then (12)–(13) for singular fields |
| LP | Z_b ≤ e^{CL^α} ⇒ at most e^{CL^α}L^{cE} states below E | Turning a count of all states into absence of *local* low-energy excitations with no finite-volume gap: Gram/Bessel interpolation, repetition by Hölder, and the rotated-cube decay of padded spatial differences |
| TF | Y small ⇔ the Gibbs laws at b and 2n−b nearly coincide; for a dominant simple vacuum this is a finite-volume gap | The whole-slab TV bound (2); short |
| EV | all of it | none |
| NE | "few local states at low temperature ⇒ no low spectrum" is the known direction of nuclearity | the entropy inequality (5)–(6) is a clean way to prove it |

### 5. Circularity

- **TF: effectively yes.** For a thermally dominant non-degenerate vacuum the hypothesis contains inf_{L,a} E₁(L,a) ≥ γ/c − o(1), the very rate concluded.
- **LP: not circular, not easier.** It does not imply any finite-volume gap. It is a uniform-in-(L,a) bound on a thermal free energy at temperature 1/(c log L): the thermodynamic form of the gap with finite-size control. `bulk-comparison.md` shows that even exponential decay of the infinite-volume pressure does not imply it.
- **P: no.** One number at one bounded physical scale, uniform only in the lattice spacing. It is the only one of the five that reduces an all-scales statement to a single-scale one. It remains a non-perturbative statement of the same kind as confinement.
- **EV: no in the infinite-volume sense**, but the Poincaré constant is the inverse gap of a parent Hamiltonian of the trial state on the (2ℓ)³ box, and the smallness of CE is a fidelity statement about the vacuum.
- **NE: the hypothesis is already an infinite-volume, uniform-in-R statement**, strictly stronger than the conclusion.

---

## Things the project claims that the proofs do not support

I found no claim in the five proof files, the ledger rows or `STATUS.md` lines 25–33 that outruns its proof: every implication is labelled conditional and every hypothesis is labelled open. Points where the presentation could mislead a reader:

1. The ledger rows LP and TF name only the open Wilson estimate. The gap conclusions also rest on bounded substitutes obtained from internal declarations of the unvalidated external tree and, for LP, on Poincaré covariance of each phase. The proof files state this; the ledger and `STATUS.md` do not. P does not share the first dependency, which makes it the more robust of the routes.
2. "Criterion" and "test" suggest something checkable. For LP, TF and NE the hypothesis is a uniform infrared estimate at least as strong as the conclusion; for TF it nearly is the conclusion.
3. The .943 threshold is asymptotic in n. The explicit statement is n ≥ 10⁴ with rate .01/n; at fixed small n the proof covers only F ≤ 10⁻³.
4. The ledger says of the variable-aspect thresholds that they "passed nine independent checks". Those checks are by the same model family, and the audit's own sharpness claim is marked as awaiting review. I did not examine them.
5. `purity-short-axis.md`: the bound x^h ≥ 1 − 3.5/n should read exp(−3.51/n). Harmless.

## Scripts run (commands and outputs)

All under `ym/external-review/fable/scripts/M2/`, run from that directory with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`. The blocks below for my own scripts are excerpts, shortened and re-wrapped for width with numbers unchanged; the verbatim outputs are saved beside each script as `*.out`. The two project-script blocks are verbatim. Peak memory 0.48 GB (`m2_free_scalar.py`).

**Project scripts.**

`~/.cache/ym-research/ym-venv/bin/python ym/experiments/purity_threshold.py` (0.1 s):

```
0.943 extended integral lower [4.313479490 +/- 4.60e-10] extended integral upper [4.368325006 +/- 4.38e-10] rate lower [0.03184974386 +/- 1.69e-12]
0.95 extended integral lower [2.584173131 +/- 3.61e-10] extended integral upper [2.588559509 +/- 3.08e-10] rate lower [0.1888201240 +/- 1.55e-11]
0.96 extended integral lower [1.905926328 +/- 5.81e-11] extended integral upper [1.907473994 +/- 2.53e-10] rate lower [0.3731126380 +/- 1.76e-11]
0.98 extended integral lower [1.109331360 +/- 1.94e-10] extended integral upper [1.109698704 +/- 4.97e-10] rate lower [0.8285321506 +/- 3.7e-14]
0.99 extended integral lower [0.7108251724 +/- 3.64e-12] extended integral upper [0.7109605652 +/- 1.68e-11] rate lower [1.234466018 +/- 3.11e-10]
```

`python3 ym/experiments/thermal_fidelity.py` (0.4 s): 40 slab comparisons on 3–5 state positive-definite kernels at n = 8, 9 and b = 2, 3, a brute-force path enumeration at n = 6, scale invariance and tensor additivity; ends `ALL REGRESSIONS PASS`. Largest TV/bound in its cases is about 0.39. It tests conventions of (2) on tiny Markov chains in floating point; it certifies nothing about the rate, the limit or a Wilson kernel.

**`m2_constants.py`** (`~/.cache/ym-research/ym-venv/bin/python m2_constants.py`), mpmath at 40 digits, independent quadrature:

```
== 1. x_* = 0.030642210467843003493   S_* = 0.94230552358627084073   F_* = -log S_* = 0.0594257219737
== 3.  S=0.943: U=4.340436889  gamma=0.03275047472 | extended U=4.340545957 gamma_ext=0.0327469029 | claimed 0.0318  ok=True | elementary one-box rate log(S/(1-S))=2.80602
       S=0.95:  U=2.586254854  gamma=0.1892557912  | claimed 0.1888  ok=True | 2.94444
       S=0.96:  U=1.906590767  gamma=0.3734423267  | claimed 0.3731  ok=True | 3.17805
       S=0.98:  U=1.10940594   gamma=0.8287747512  | claimed 0.8285  ok=True | 3.89182
       S=0.99:  U=0.7107837963 gamma=1.234684252   | claimed 1.2344  ok=True | 4.59512
== 4.  S - S_* = 1e-3: gamma = 0.0424682;  1e-4: 0.00829378;  1e-5: 0.00162954;  1e-6: 0.00032036
== 5.  .972^2 = 0.944784  > S_*: True;  largest admissible C*E: 1 - sqrt(S_*) = 0.02927577367;  gamma(.944784) = 0.08154322
== 6.  2.01^3 = 8.120601 < 9;  log(1000/81) = 2.51330612431;  sup D_2(q)/F^2 over binary laws, F<=.01: 0.5050420453
== 7.  d=2: S_* = 0.750849825686   d=3: 0.877991755563   d=4: 0.942305523586   d=5: 0.974044162666
== 8.  purity of b(0.03026) = 0.942982884552 < .943;  -log x_* = 3.497928571;  E'(1.001 x_*) = 1.880675543 > 1.88
       sup (E(x) + 1.003 B(x))/x = 2.182771265 < 2.183;  (r^3-1)/h = 3.00030001 <= 3.00031
       closing inequality with the review's x^h >= 0.99965: 6.553265554 > 6.54967673 True
       with the exact lower bound x^h >= exp(-3.51/n) = 0.9996490616: 6.553259402 > 6.54967673 True
```

**`m2_inequalities.py`** (`python3 m2_inequalities.py`, 13 s), random instances. A first run reported TV/bound = inf in block D; that was my own cancellation error in evaluating Y for a nearly frozen spectrum (Y returned as 0.0), fixed by the pair-sum formula. Final output:

```
A  log-period (3): min relative slack (RHS-LHS)/RHS = 5.310e-01
B  log-period (4): min relative slack (RHS-LHS)/RHS = 2.489e-03
C  padded differences v in {1,2,6}: max ||.||/bound = 0.5262 (claim <= 1)
D  thermal-fidelity (2): max TV/bound = 0.5410 (claim <= 1)
D' two-level sharpness, m=1, c=2, a=1/8:
    L=8   Y=1.3501e-02 L^-mc=1.5625e-02 dPair=8.5582e-02 sqrtY=1.1619e-01 bound=1.1678e-01
    L=32  Y=9.1147e-04 L^-mc=9.7656e-04 dPair=3.0197e-02 sqrtY=3.0191e-02 bound=3.0201e-02
    L=128 Y=5.8293e-05 L^-mc=6.1035e-05 dPair=7.6351e-03 sqrtY=7.6350e-03 bound=7.6351e-03
    L=512 Y=3.7266e-06 L^-mc=3.8147e-06 dPair=1.9305e-03 sqrtY=1.9305e-03 bound=1.9305e-03
E  purity (4): min[D_r(p)-D_r(b)] = -5.551e-16  min[(r-1)H(b(x^2))-D_r(p^[2])] = 5.988e-15  min[sum p^2r - binary] = -4.441e-16
F  purity (9): min[(e^F-1)^2/2 - (1-sum q^2)] = -3.130e-16  min[F^2 - D_2(q)] = 4.413e-15
G  purity (12): min relative slack = 1.547e-01   (13): min relative slack = 0.000e+00
```

The negative entries of order 10⁻¹⁶ are rounding at the binary equality case.

**`m2_free_scalar.py`** (`python3 m2_free_scalar.py`, 26 s):

```
== 1. Purity, spatial (2n)^3, time n
   m*l    n=4       n=8       n=16      n=32      CE_exact_vacuum(n=32)
     1.0  0.105020  0.176337  0.191814  0.195440  2.46850
     2.0  0.243526  0.381331  0.409643  0.416178  0.88514
     4.0  0.574776  0.756071  0.787849  0.794838  0.16895
     5.0  0.709048  0.865747  0.890813  0.896149  0.07486
     6.0  0.807075  0.929289  0.947022  0.950651  0.03283
     7.0  0.873974  0.963508  0.975210  0.977493  0.01423
     8.0  0.918024  0.981263  0.988650  0.990010  0.00610
   smallest m*l with P >= S_*:  n=8: 6.3095  n=16: 5.8851  n=32: 5.7953
   smallest m*l with P >= .943: n=8: 6.3279  n=16: 5.9015  n=32: 5.8112
   smallest m*l with P >= .99:  n=8: 8.9479  n=16: 8.1603  n=32: 7.9987
   smallest m*l with P >= .999: n=8: 12.5837 n=16: 11.0381 n=32: 10.7345
   smallest m*l with C*E <= .028 for the exact vacuum trial (n=32): 6.1912
   massless (k=0 dropped): n=8: 0.337184; n=16: 0.368619; n=32: 0.376025;  free Maxwell <= 0.113693, 0.135880, 0.141395
== 2. drift n*(F(n+1)-F(n)) versus Psi(F(n)), lattice mass 0.25: 15 rows, all "yes", e.g.
   24   6.00  5.157408e-02  -2.241099e-01   -1.018234e-02   yes
   32   8.00  1.003994e-02  -6.083410e-02   -2.183166e-02   yes
== 3. LP/TF, m = 1, a = 0.5
   c=2.5: L=8..128  X_b = 1.71e-02, 1.95e-02, 1.38e-02, 1.92e-02, 1.58e-02   X_b/gas = 1.661, 1.522, 1.452, 1.425, 1.408
   c=3.0: L=8..128  X_b = 4.74e-03, 3.13e-03, 2.40e-03, 1.98e-03, 9.84e-04   X_b/gas = 1.608, 1.465, 1.425, 1.408, 1.404
   c=4.0: L=8..128  X_b = 4.32e-04, 9.56e-05, 4.64e-05, 1.39e-05, 7.47e-06   X_b/gas = 1.619, 1.415, 1.404, 1.409, 1.422
   c=1.0: L=8..128  X_b = 1.84, 5.69, 19.5, 34.2, 135.6  (hypothesis fails)
   Y(b,n) equals X_b to the digits shown for L >= 32.
   massless, a = 0.5, c = 3: L=8..128  X_b = 5.15e-02, 3.91e-01, 2.47, 13.7, 66.9;  black-body = 0.204, 0.731, 3.10, 14.7, 68.1;  alpha_eff = 2.92, 2.66, 2.48, 2.28
```

The effective exponents printed by the script jump because b is rounded up to an integer; the stable ratio to the ideal-gas value is the cleaner evidence for α = 3 − cm.

**`m2_ising2d.py`** (`python3 m2_ising2d.py`, 6 s):

```
== 0. max |log Tr(V/L0)^M brute - Kaufman| over K in (0.25, Kc, 0.6), N<=8, M<=8: 3.664e-15
== 1. disordered K=0.30, |g_0| = 0.63336
     c*|g_0|=0.5: X_b = 1.00, 1.84, 3.48, 6.72 at L = 64, 256, 1024, 4096   a_eff = +0.44, +0.46, +0.48
     c*|g_0|=1.5: X_b = 1.27e-02, 3.34e-03, 1.80e-03, 9.84e-04              a_eff = -0.96, -0.45, -0.43
   critical: c=1.0: X_b = 3.42, 11.4, 38.8, 120.0   a_eff = +0.87, +0.89, +0.82   (X_b ~ (pi/12) L/b)
   ordered K=0.60: c*|g_0|=1.5: X_b = 0.69320, 0.69315, 0.69315, 0.69315;  Y = 5.58e-05, 6.67e-06, 2.78e-06, 3.53e-07
== 2. K=Kc: P_2 = 0.453408 (n=8), 0.455947 (32), 0.456098 (128), 0.456107 (512), 0.456108 (2048)
   K=0.430 (disordered, xi=23.22): P_2(n=4..1024) = 0.44665 0.46566 0.49781 0.60364 0.83238 0.98408 0.99991 1.00000 1.00000
   K=0.450 (ordered,    xi=27.02): P_2(n=4..1024) = 0.44306 0.45358 0.46109 0.47741 0.49550 0.49992 0.50000 0.50000 0.50000
   first n with P_2 >= S_*^(2): n/xi = 5.07 (K=0.30), 2.35 (0.40), 2.24 (0.43), 2.22 (0.435), 2.21 (0.438)
   max_(2<=n<1500) P_2(n) at K = Kc, 0.445, 0.45, 0.5, 0.6, 0.8: 0.456107, 0.500000, 0.500000, 0.500000, 0.500000, 0.500000
```

The asymptotic drift test in this script flags K = 0.30 at n = 12 with an excess of 7·10⁻⁴; that is inside the O(1/n) allowance of (7) at such small n, and the exact-form test below shows no violation there.

**`m2_bootstrap_exact.py`** (`python3 m2_bootstrap_exact.py`, 8 s):

```
== d = 4, free massive scalar
   M=0.25: 35 single steps with finite bound; max[F(n+1) - B_4] = -3.4304e-05  ->  consistent
      n= 23 F(n)=6.28745e-02 F(n+1)=5.15741e-02 B_4=6.30131e-02
      n= 28 F(n)=2.29932e-02 F(n+1)=1.87242e-02 B_4=2.19749e-02
   M=0.5: 16 single steps with finite bound; max[F(n+1) - B_4] = -8.6377e-05  ->  consistent
   doubling r = 2:  M n = 7: F(n)=2.6118e-02 F(2n)=6.2129e-05 B_4(F,2)=5.1963e-02;  M n = 10: 2.0892e-03, 2.6703e-07, 2.6633e-04
== d = 2, Ising
   K=0.3000: 48 steps, max[F(n+1) - B_2] = -3.7441e-15   K=0.4000: 184 steps, -8.5099e-16   K=0.4300: 725 steps, -5.5990e-17
   K=0.4350: 1371 steps, +1.5493e-16 (rounding)          K=0.4380: 1428 steps, -7.1588e-10
   critical and ordered couplings: 0 steps with finite bound (F >= log 2 throughout)
```

**`m2_gauge2d.py`** (`~/.cache/ym-research/ym-venv/bin/python m2_gauge2d.py`):

```
== (a) 2D SU(2) Wilson lattice gauge theory on a torus
   beta=   4: sigma=0.41848  P_2(n=1,2,4,8,16)= 0.4850 0.9340 1.0000 1.0000 1.0000  first n: 2   (sigma n^2 = 1.674)
   beta=  64: sigma=0.02362  P_2(n=1,2,4,8,16)= 0.1042 0.2173 0.4673 0.9110 1.0000  first n: 7   (sigma n^2 = 1.157)
   beta= 256: sigma=0.00587  P_2(n=1,2,4,8,16)= 0.0509 0.1040 0.2167 0.4658 0.9096  first n: 13  (sigma n^2 = 0.992)
   LP / TF, beta = 4: c=0.5 L=8: X_b = 0.00123554; L=32: 2.3359e-12; larger: below 1e-30
== (b) 4D SU(2) strong coupling, leading order (heuristic): F(n) ~ 48 n^3 u^(4n), m0 = -4 log u
   beta=1.0: u=0.2402 m0=5.705  smallest n: 2 (m0*n = 11.41);  alpha < 1 iff c > 0.351
   beta=2.0: u=0.4331 m0=3.347  smallest n: 3 (m0*n = 10.04);  alpha < 1 iff c > 0.598
```

## Coverage limits

- **Imports not verified.** The point-word lemma (`window.md` §2 proof), the bounded-substitute derivation (I confirmed file existence and the shape of one structure only), per-phase Poincaré covariance, and everything about the external construction's validity. The gap conclusions of LP, TF and P are exactly as good as those imports.
- **Reviews read only at verdict level:** `thermal-fidelity.md` (review), `thermal-filter-audit.md`, `electric-test.md`, `local-entropy-audit.md`, `nuclearity-edge.md`, `bulk-audit.md`, `purity-aspect-audit.md`, `purity-cube.md`. The additional criteria proposed inside reviews (short chords and filters, variable-aspect thresholds, the two LP sharpenings, the equal-side counterexample, the bulk-pressure rescue) are NOT EXAMINED.
- **Not opened:** `reviews/lattice-frontier.md`, `thermal-wilson-audit.md`, `bounded-net.md`, `bounded-net-audit.md`, `maxwell-scale.md`, `mesoscopic-*.md`, and the external PDF. Positivity and the Hilbert–Schmidt property of the Wilson transfer and the permutation symmetry of the partition function are taken as standard.
- **Numerics.** Floating point except the project's Arb script; randomised tests cover small matrices only. The 2D purity threshold and its test are my extension of the proof to d = 2, not a statement of the project. The 4D strong-coupling numbers are a leading-order heuristic. No interacting four-dimensional model was computed. No experiment evaluates NE.
- **Prior work.** Not searched. The 2026 sources cited by the project (Grover arXiv:2611.07400, Bhattacharjee et al., Ospina) post-date my training and were not opened. From memory, unverified: chessboard estimates (Fröhlich–Israel–Lieb–Simon), finite-size criteria in the style of Dobrushin–Shlosman and Knabe as conceptual relatives of P, the fidelity literature for Y, Buchholz–Wichmann and Buchholz–Junglas for NE, Sakai–Iwata for the Rényi extremum.
- **Lean.** Correspondence judged by reading; the successful build and axiom listing are the lead's (`work/lean-replay.txt`), not mine.
