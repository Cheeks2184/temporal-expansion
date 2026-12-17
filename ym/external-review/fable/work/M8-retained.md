# Track M8 ("retained grid" spectral reductions): independent audit

**Reviewed commit.** `c9669cc763c3d613305dfeec9759d7e3b05e153e` of `research/yang-mills` (worktree HEAD
`56e1527`, which only adds review files on top of it). External Lean source read at
`~/.cache/ym-research/OpenAI-YM-20261104`, git revision `c1bb5a5566b2bad9d593980d470439f815895317`.
Nothing outside `ym/external-review/fable/` was written. No Lean build was started; nothing in the
external tree was executed.

**Files read.**

| File | Coverage |
| --- | --- |
| `ym/proofs/retained-gap.md` (SG) | fully. Lines 1–45 before my own attempt (statement §1 and, unavoidably, the first three paragraphs of §2); the rest afterwards |
| `ym/proofs/retained-band.md` (RB) | fully. Lines 1–40 first (abstract and §1, which defines the spaces) |
| `ym/reviews/retained-converse.md` (RF primary in §4; RB support in §§1–3) | fully, after my own attempt |
| `ym/reviews/coarse-source.md` (MS) | fully. Lines 1–32 first |
| `ym/formal/MassGap/Retained.lean`, `Band.lean` | fully; `Dyadic.lean` statement of `dyadic_hole` only |
| `ym/proofs/signed-locality.md` | fully (to check that SG/RB use it inside its hypotheses; its proof is another track's) |
| `ym/proofs/coarse-shield.md` | lines 1–62 (statement and §2 inputs) |
| `ym/proofs/stress.md` | lines 1–40 (statement and input correspondence) |
| `ym/reviews/coarse-information.md` | lines 1–75 (§§1–3) |
| `ym/reviews/coarse-innovation.md` | lines 1–12 and §2 (lines 32–68) |
| `ym/reviews/momentum-hole.md` | lines 1–60 |
| `ym/sources/replay.md` | lines 60–89 |
| `ym/LEDGER.md`, `STATUS.md` | rows SG, RB, RF, MS, SL, CS, DF and the status paragraphs naming them |
| Internal reviews, only after my own assessment | `retained-integrated.md`, `retained-band-audit.md`, `retained-factor-audit.md`, `coarse-source-audit.md` fully; `retained-completeness.md` lines 1–12 and 142–174; `retained-stability.md` lines 1–12 and 123–155; `whole-word-audit.md` and `coarse-innovation.md` headings and verdict paragraphs only |
| External Lean (read, not compiled) | `YM/RG/Block.lean` (all), `YM/Push/GRID_APPROXIMATION/{KernelLocal,Many,Iterate}.lean` (all), `Geometry.lean` 85–171, `Translate.lean` 55–110, `YM/RG/History.lean` 95–130, `YM/Lattice/Path.lean` 120–160, `YM/RG05Readout/UV/Enamel.lean` (all), `YM/MergeProof/{Temper,South/Window}.lean` (all), `Stretch.lean` 20–40, `Wicket.lean` 10–55, `South/Wakes.lean` 20–45, `Accent.lean` 46, `YM/Work/B15.lean` 1–30; existence and names only for `YM/QuadraticLocal/{Advent,Board,Lamps,Manifold}.lean`, `YM/Progress/DIRECTED_RECIPE/Pellets.lean` |
| External manuscript text (`~/.cache/ym-research/continuum.txt`, SHA-256 `dce292cd…61f9e4`, matches the value the project quotes) | lines 13673–13762 (§22.2, (22.7), (22.8), Theorem 22.4); grep for Lemma 33.1 |
| Context | `X1b-lean-correspondence.md` fully, `X1a-external-status.md` lines 1–110, `lean-replay.txt` |

**Time.** One working session; host clock 10:26–10:55 CST on 17 December 2026 for the tool work.
My statement-first notes are in `ym/external-review/fable/work/M8-statement-first-notes.md` and were
written before any proof body beyond the lines listed above and before any internal review.

---

## Summary table

| Ledger ID / result | Precise statement (1–2 lines) | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| **SG** (`retained-gap.md` §§1–6, stress route) | If ONE limit law ν of the level-k blocked field has a common rate m for the reflected second differences of all gauge-invariant local polynomials (hyp. (2)), every covered phase has physical gap ≥ (1/2ℓ₀)·min{m, D_k/(4X²)} | NO ERROR FOUND. Spectral logic (§§2, 4, 5, 6) fully checked and independently reconstructed; arithmetic of §3 checked; the inputs SL, DF, CS §2, MS, D and the external construction taken as given | C for the implication; the conclusion needs the open hypothesis (D) | Correct relocation. Hypothesis (2) is exactly "spectral gap of the retained OS transfer above its invariant vectors"; it is at least as strong as the conclusion | High for the logic, medium overall | (2) is not implied by a physical gap unless every low retained mode is physical. ν is not explicit; (2) cannot be certified from finitely many lags (script T4d) |
| **SG §7** (whole-word variant, bound (11)) | Same hypothesis gives ≥ (1/ℓ₀)·min{m, 3D_k/(8X²)} without the stress theorem | NO ERROR FOUND (logic only; the "quadratic transfer of the all-order history" input not examined) | C / D as above | Bookkeeping improvement of a constant | Medium | Rests on a second, witness-internal source chain |
| **RB-1** (`retained-band.md` §§1–3) | Reflected spaces H_k ⊂ H_{k+1} ⊂ … ⊂ H_* isometric and T-reducing; 1_{(e^{-g_k},1]}(T)H_* = 1_{(e^{-g_k},1]}(T_k)H_k, g_k = 3D_k/(8X_k²); no gap hypothesis | NO ERROR FOUND. Hilbert-space argument fully checked; reproduced in an exactly solvable Gaussian model including noisy blocking and a nearly massless field (T2, T3) and shown sharp in an exact non-Gaussian model (ladder control) | C | Genuine structural statement, conditional. The mechanism (fluctuations given the block field are massive at the block scale) is expected RG folklore; the exact band identity with multiplicity is a clean and non-trivial formulation | High for the logic; low-to-medium for the inputs | The version for ALL level-j polynomials needs the project's own "unmasked initialization" inside the external all-order machinery; highest-risk input, uncompiled |
| **RB-2** (§4) | The mixed physical word space K embeds isometrically in H_* and the embedding intertwines unit time shift and grid spatial shifts | NO ERROR FOUND (argument checked; relies on external chessboard-type "replicated root" estimates, statements of which I read) | C | Real but routine once the chessboard/telescope estimates are granted | Medium-high | Weak-vs-strong convergence is handled correctly by adjoining the literal words to one Gram form |
| **RB-3** (§§5–6) | Folded joint spectrum of each covered phase below g_k lies in the retained joint spectrum; one missing neighbourhood at a timelike point, or (11), gives a gap | NO ERROR FOUND for (9), (10); the timelike test also uses additivity of the spectrum (`momentum-hole.md`, read only in part) | C; hypotheses open (D) | (9) real; the "tests" are restatements of the gap in the retained variables | Medium-high | No missing neighbourhood is known; a retained hole is again stronger than a physical hole |
| **RF-a** (`retained-converse.md` §4) | Phase label = pull-back of an I_k-measurable random character; ker(1−T) ≅ L²(I); I_k = I | NO ERROR FOUND (argument checked step by step) | C | Technical bookkeeping, correct | Medium-high | Needs the simultaneous fits of translated reflected products, as the internal audit says |
| **RF-b** (§5, "weaker infrared test") | Finite a.c. energy multiplicity a.e. on B ⊂ (0,g_k) of positive Lebesgue measure ⇒ every covered edge ≥ ess sup B/ℓ₀ | CORRECT as an implication from RB + Poincaré covariance per phase (sketched independently in my statement-first notes from the ledger row, then checked against the text) | B for the abstract multiplicity fact, C for the application | Near-restatement. In a Poincaré-covariant theory H on Ω^⊥ has Lebesgue type of infinite multiplicity above the edge, so the test only repackages "nothing dispersive in B" | High | Hypothesis is as inaccessible as a spectral hole (see RF section) |
| **MS** (`coarse-source.md`) | Two bounded level-j readings push to level k with support exponent A_k ≥ 100 independent of j; exact conditional-moment identity (1); site bounds giving SL (3) with θ_k fixed | NO ERROR FOUND, partially examined: 11 cited Lean declarations opened and found as described; the full instantiation of `Wakes`/`Ride`/`rough` and the manuscript comparison not verified | C (witness-specific) | Source-reading bookkeeping; no new estimate | Low-to-medium | Entirely prose correspondence to uncompiled, non-descriptively named Lean |
| **Lean `Retained.lean`** | Nonnegative log-convex sequence with a liminf root bound q decays as u(t) ≤ u(0)qᵗ; endpoint approximation variant; finite measure with such moments has no mass below m | CORRECT (kernel-checked per the lead's replay; statements read and matched to SG §§2, 5, 6) | A | Routine exercise | High | Covers only the scalar steps |
| **Lean `Band.lean`** | Bounded symmetric T, commuting contraction Q, dense set with approximants killed by Q at rate qⁿ (polynomial loss, sparse times allowed) ⇒ ‖TQv‖ ≤ q‖Qv‖ | CORRECT (as above; matched to RB §6 line 147) | A | Routine exercise | High | Covers one paragraph of RB |

---

## Answers to the six questions of the assignment

1. **Hypotheses and dependency graph.** Full numbered lists are in the SG, RB, RF and MS sections
   below. The graph is acyclic: SL, CS, DF, D, `window.md`, `coarse-line.md`, `log-period.md`,
   `coarse-information.md`, `pressure-audit.md`, `momentum-hole.md` do not cite any `retained-*`
   file (checked by grep), MS cites only the hypotheses (1), (3) of SL as its target, SG does not use
   RB, and RF uses RB. Each used result is applied inside its stated hypotheses as far as I could
   check: SL (16)–(17) with bounded probes, fixed θ, ε = X⁻² ≤ δ/B and K ≥ 5+log(486 ε⁻⁴);
   D with its three hypotheses, of which SG supplies (9).
2. **Why the retained OS space sees the whole low band.** Not because the retained law is
   reflection positive as a lattice law (it is not in general: T1b), but because (i) blocking is
   covariant under site reflections through coarse sites and under coarse translations, (ii) the
   blocking randomness of disjoint cones is independent, so buffered retained functions pull back to
   positive-time fine functions and their reflected pairings are fine Wilson OS pairings, and
   (iii) the fine field given the retained field mixes exponentially at a rate of order D_k/X_k²
   per reference unit (inputs 4–9 of the SG list). From (iii),
   dist(Tⁿv, H_k) ≤ C_v e^{-g_k n}, and because H_k reduces T this forces the complement of H_k to
   have transfer norm ≤ e^{-g_k}. I derived this mechanism before reading the proof and checked the
   threshold arithmetic (g_k = α/8) afterwards. T is self-adjoint, positive and contractive on H_i; the one-native-step
   shift S_i is its positive D_i-th root and S_iⁿ is a semigroup. See RB section.
3. **Strength of the SG hypothesis.** It is equivalent to a spectral gap of T_k on H_k ⊖ ker(1−T_k),
   hence (by RB) to a gap of the full inductive space H_*. That implies the physical gap; the
   converse needs "no non-physical retained modes below m", which is open (the project says so). In
   the abstract class of systems satisfying every structural input it is strictly stronger (the
   project's two-sign control; I checked its two-point function by hand). The reduction relocates the
   problem; it does not simplify the dynamics.
4. **Computable model.** Free scalar with centred odd block averaging plus independent noise:
   the analogue of RB holds (complement of the retained space at energy ≥ ~π per retained step,
   independent of the mass), the approximation estimate (4) holds with a mass-independent rate
   even at mass 0.01, the SG hypothesis holds in the massive case with m equal to the gap and
   fails in the massless case (B_ff(n) ~ 1/(2πn²)). Outputs below.
5. **Lean.** Faithful to the two abstract steps they claim; those are the easy steps. Everything
   that carries content (the OS tower, positivity, conditional estimates, embedding of physical
   words, phase argument, stress theorem) is unformalized and there is no machine-checked bridge to
   the external library.
6. **Verdicts on substance.** RB-1: genuine structural insight, conditional. SG: correct technical
   reduction that restates the gap problem for one retained law. RB-3 tests and RF-b: restatements.
   RF-a, RB-2, MS: technical bookkeeping.

---

## Result-by-result

### SG — a spectral test on a single retained lattice (`ym/proofs/retained-gap.md`)

**Statement as I understand it.** Setting: the external matched construction for a compact
connected simply connected simple group; periodic Wilson law at level N; blocked field V_k at one
sufficiently fine level k on the construction's own blocking path; ν an accumulation law of V_k
(N → ∞ at each fixed period, then periods → ∞) refining the sequence that defines the continuum
correlations. τ_n = time shift by n reference units (n·D_k retained sites), Θ = reflection in time
zero with link reversal and conjugation, ∂ = 1 − τ₁, B_fg(n) = ν[(Θ∂f)(τ_n∂g)].
Hypothesis (2): ∃ m > 0 ∀ f in a countable list (gauge averages of rational polynomials on every
finite box): liminf_n |B_ff(n)|^{1/n} ≤ e^{-m}. Quantifier order: k (large, fixed by construction
thresholds), then ν, then m, then f; prefactors and successful lags may depend on f.
Conclusion (3): Δ_phys ≥ (1/2ℓ₀) min{m, D_k/(4X²)}, X = β̄ + b_G log D_k, in every covered
character phase.

**Every hypothesis, with origin.** [E] = property of the external construction; [P] = the project's
own earlier result; [O] = open.

1. [E] Existence of the matched November run: Wilson family, schedule D_i with odd ratios, couplings
   β(N,p,i), selected block history, fixed-period continuum limits, subsequential period limit,
   compact phase space with full-support measure and continuous dependence, a Wightman theory per
   character (`retained-gap.md:7` → `window.md` §1, `sources/frontier.md`).
2. [E] Blocking kernel structure: output density = mixture over site and bond tags of products of
   translates of e^{-κβ·price}/Z (`YM/RG/Block.lean:63–67`, read); locality with cone budget
   tail(i) = 30a_i(J_i+5) (`Geometry.lean:107` `tail`, `:147` `scales_budget`, `:153` `room`, read); factorization over disjoint site sets
   given the finer field (`KernelLocal.lean:141` `back_factors`, `Many.lean:43` `backTo_cells`, read); covariance under
   signed lattice maps and coarse translations and under gauge transformations
   (`History.lean:111–119`, `BlockControl.symmetric`, `.gauge`, read; `Iterate.lean:117`
   `backTo_orient`, read); coupling band (`History.Conv.band`, per X1b #23). Used at `retained-gap.md:34`.
3. [E] Positivity of the fine Wilson one-step transfer (classical; `YM/Slice/Positive.lean` per
   X1b #42). Used at `retained-gap.md:36` via `log-period.md`.
4. [E] Vacuum polymer representation at level k with budgets θ = c(1+log X)⁻⁸, ratio price
   u ≤ CX(1+log X)¹², forced allowance e^{-M^{1/5}} (`coarse-shield.md` §2, the project's reading).
5. [E→P] Hot-face bound Pr(all b faces hot) ≤ e^{-(2/3)(log X)³ b}: external chessboard on a sparse
   array plus the project's pigeonhole (X1b #30, "accurate but weaker than used", elementary step).
6. [E→P] **MS**: two bounded level-j energy readings pushed to level k (`coarse-source.md`).
7. [E] Bounded lens approximation of the literal stress in the replicated-root seminorm and the
   telescoping tariff (`FinalG.inTime`, `Dine.dine`, `Telescope.tariff`, `Translate.lean:104` `rooted_translates`;
   the last read by me). Used at `retained-gap.md:111` via `coarse-information.md` §3.
8. [P] **DF** (plaquette healing, simply connected groups only). `retained-gap.md:73`.
9. [P] **SL** (signed locality) (16)–(17). `retained-gap.md:74`.
10. [P] **D** (`stress.md`): hypotheses (8) [E: `ContinuedStress.implements`] and locality/coverage;
    SG supplies its hypothesis (9). `retained-gap.md:124`.
11. [P] Point-word and phase arguments (`window.md` §2, `coarse-line.md` §4). `retained-gap.md:109,124`.
12. [P] Existence of the limit law ν and of uniformly continuous versions of the box-conditional
    means (`retained-gap.md:9,76–80`; the project's own layer, as X1b also notes).
13. [O] **Hypothesis (2)**, a common m > 0 on that ν.

**Statement-first attempt (before the proof).** Recorded in the notes file. I identified (2) as
the statement ‖T|_{(ker(1−T))^⊥}‖ ≤ e^{-m} on a retained OS space, sketched the proof as
(a) positivity by pull-back to the fine Wilson pairing, (b) approximation of time-translated fine
vectors by retained ones through conditional mixing, (c) log-convexity to remove prefactors, and
listed six things that could go wrong. I could not see at statement level why a stress threshold
gives half of it for the Hamiltonian; that is ledger D, audited as correct by track M1a.

**Step-by-step check.**

* §2, (4): B_ff(2u_r+d) is nonnegative and log-convex in d. At finite cutoff the pairing is
  Tr(T^{a} A T^{P−a−w} A†)/Tr T^P = Σ|A_xy|² λ_x^{a} λ_y^{P−a−w} with λ ≥ 0, a positive combination
  of exponentials in d. Requires items 2, 3 and the collar < 1 reference unit. Verified. Chord with
  the success subsequence gives 0 ≤ B_ff(2u_r+d) ≤ 4‖f‖²e^{-md}; the d = 0 bound is ordinary
  Cauchy–Schwarz for ∂f. Density extension: B_ff(n) is continuous in f for the L²(ν) norm
  (|B_fg| ≤ 4‖f‖‖g‖) and the polynomial list is L²-dense in gauge-invariant functions on the box.
  Verified.
* (5): n = u_r+u_l+d, B_fg(n) = ⟨τ_{u_r}∂f, T^d τ_{u_l}∂g⟩, reflected Cauchy–Schwarz and (4) at lag
  2d. Verified.
* §3, (6): the two conditional estimates with γ = D_k/(2X²). I checked only the matching:
  δ = θ/[8(σ+2u)] ≥ cX⁻¹(log X)⁻²⁰; footprint per hot face ≤ CX/M² with M = exp((log log X)²);
  ε = X⁻² satisfies ε·CX/M² ≤ δ and 5+log(486ε⁻⁴) = 5+log 486+8 log X ≤ (2/3)(log X)³ for large X;
  θ/2 ≥ 3ε. SL (16) with d = nD_k gives rate 3D_k/X² per reference unit; SL (17) with
  R = ⌊(rD_k−2)/4⌋ gives 3D_k/(4X²). Both exceed γ. Arithmetic verified; the truth of the inputs
  not examined (tracks M9, M3).
* §4, (7)–(8): ‖q_r‖₂² ≤ 2M_j‖q_r‖₁; tower-law split into conditional covariance plus product of
  conditional means; (5) applied to the increments with (n−a−b−4)₊; sum bounded by C(1+n)²e^{-μn},
  μ = min(m, γ/2). Verified.
* §5, (9): bounded level-j substitute matches the literal second difference at the two lags 0 and
  t only; its own pairing A is log-convex (it is a fine-transfer pairing of one vector), so
  A(t) ≤ A(0)^{1−t/s}A(s)^{t/s}; s → ∞ first, then η → 0. Verified. This is the correct order of
  limits and the argument never multiplies an additive error by a growing factor.
* Phase step and D: accepted from other tracks.
* §6, (10): equivalence of (2) with a one-step contraction ⟨∂a, T∂a⟩ ≤ q⟨∂a, ∂a⟩ on buffered
  polynomials. Verified in both directions (uses `late_ratio`, `even_to_all`).

**Errors / gaps.** None found in the implication. Presentation points only: three different
buffer conventions are used across the files (time ≥ 2 in SG, b_i = 1/2+δ_i in RB, strictly above
ρ_i in `retained-converse.md`); their equivalence (ker T = 0) is proved only in
`retained-converse.md` §1. The cap D_k/(4X²) is not the best the same inputs give (3D_k/(8X²)).
There is no point of failure. The earliest point at which an input I did not verify enters is
§3, display (6); §§4, 5 and 7 of SG depend on it, and RB (4)–(6), (9)–(11) and all of RF depend on
the analogous display (3) of RB.

**Confidence.** High for the spectral implication: I reconstructed it before reading the proof,
re-derived every display of §§2, 4, 5, 6, and it behaves correctly in three computable models
(massive, massless, hidden sector). Medium overall, because (6) rests on SL, DF, CS §2, MS and
the external construction, none of which I audited.

**Is the hypothesis the conclusion in disguise?** With T_k the unit shift on the retained OS space
H_k, the vectors [τ_{u_r}∂f] = (1−T_k)[τ_{u_r}f] are dense in (ker(1−T_k))^⊥ (ker T_k = 0). So

  (2) ⇔ spec(T_k) ⊂ [0, e^{-m}] ∪ {1}.

By RB this is equivalent, for m < g_k, to the same statement for the full inductive space H_*,
which contains the physical space K as a reducing subspace. Hence
(2) ⇔ [physical edge ≥ m in the mixture] ∧ [no non-physical spectrum of T_k in (e^{-m},1)].
The second conjunct ("exhaustion", (9) of `retained-converse.md` §6) is open. So the hypothesis is
at least as strong as the conclusion and is a mass-gap statement for a non-explicit effective
lattice law at lattice spacing ℓ₀/D_k and large effective inverse coupling X_k, with the gap equal
to m/D_k ≪ 1 in retained lattice units. That is the classical infrared problem, relocated. The
proof file says this plainly (`retained-gap.md:137–139`).

**Limiting cases and counterexample attempts.**

* Massive and massless free field (script `sg_hypothesis.py`, outputs below): (2) holds with
  m = B·ω(0) in the massive case; in the massless case n²B_ff(n) → 1/(2π) and
  −log B_ff(n)/n → 0, so (2) fails. B_ff is positive and log-convex in both cases.
* Light sector seen with weight ε (T4d): the local decay rate equals the massive gap up to
  n* ≈ log(1/ε²)/m and then collapses to 0. (2) is a statement at n → ∞ and no finite set of
  lags can certify it.
* Exact two-leg Ising ladder (script `ladder_control.py`): the retained law (functions of noisy
  block sums) has transfer gap m = 1.0106 while the full transfer has gap 0.0106, carried by an
  exchange-odd vector orthogonal to every retained vector. The conditional covariance of the odd
  probe decays exactly at 0.0106. So "retained gap" alone gives nothing; min{m, g} with g the
  conditional-mixing rate is right and sharp. For the Wilson case the cap g_k is supplied by
  items 4–9, not by the spectral argument.
* Multi-phase mixture: ∂ removes all stationary components; no uniqueness is used. Agreed.
* Non-simply-connected groups: the spectral part is indifferent, but DF is not available, so the
  cap is not established. Abelian groups are outside the external construction altogether.
  Consistent with the statement.

**Comparison with internal reviews.** `retained-integrated.md` addresses the points I had listed
(shared tags and cone widths, positivity at the seam, the density extension, the order of limits,
probe-dependent success times), re-derives the same arithmetic, and states that no transfer on the
retained slices is required. It caught everything I caught and I
found nothing it missed in the implication. What I add: an explicit exhibition that naive
reflection positivity of the retained law fails at the reflection plane (T1b), and the exact
ladder model showing the min is sharp.

### RB — exact retention of a low-energy band (`ym/proofs/retained-band.md`)

**Statement as I understand it.** For k beyond construction thresholds and all fixed i ≥ k:
H_i = completion of bounded gauge-invariant cylinder functions of V_i with all link endpoints at
times ≥ b_i = 1/2 + δ_i (δ_i = 30a_i(J_i+5)) under ν_i[(ΘF)G]; T_i = unit time shift. Then
(a) pull-back by conditional mean embeds H_i isometrically in H_j (j > i), T is a positive
self-adjoint contraction on H_* = closure of the union, every H_i reduces T;
(b) 1_{(e^{-g_k},1]}(T)H_* = 1_{(e^{-g_k},1]}(T_k)H_k with g_k = 3D_k/(8X_k²) (open lower endpoint);
(c) the completion K of the mixed literal point words at ordered times > 1 embeds isometrically in
H_*, intertwining T and grid spatial shifts; (d) for every covered character the folded joint
spectrum below g_k lies in the joint spectrum Σ_k of (T_k, U_k); (e) tests (10), (11).
No spectral gap is assumed; constants C_{Fjk} may depend arbitrarily on the test function.

**Hypotheses.** Items 1–9, 11, 12 of the SG list (everything except the stress theorem D and the
open hypothesis), and in addition:

14. [E→P] The estimates (3) of RB for every fixed gauge-invariant polynomial cylinder F of V_j,
    j > k: for masked lenses this is MS; for general polynomials it is the project's
    "unhealthy-stencil" initialization in the external all-order/QuadraticLocal machinery
    (`retained-band.md:59–66` → `coarse-innovation.md` §2, `whole-word-audit.md` §6; external
    `WilsonOriginalAllOrderCourse.lean`, `QuadraticLocal/{Advent,Board,Lamps,Manifold}.lean`,
    `Pellets.lean`, whose cited declarations `spare`, `tile_exact`, `tile_test`, `forced_zero`,
    `claim` I confirmed exist, nothing more).
15. [E] Uniformly bounded, equicontinuous, strictly positive Haar densities of the last noise
    (item 2) so that marginal densities on fixed windows converge uniformly (`retained-band.md:30`).
16. [E] For (c): convergence of literal Gram entries at separated points (`FiniteVolume.lean`,
    `Existence.lean`), lens substitutes with small replicated root (`FinalG.inTime`), disjoint cones
    above j (`Many.backTo_cells`), tariff (`Telescope.lean:34–42`).
17. [E] For (d): continuity in the character and full support. For (10): forward cone and Lorentz
    covariance per phase (W0, W2). For (11): additionally locality, unique vacuum and cyclicity in
    the phase, through additivity of the spectrum (`momentum-hole.md`).
18. [O] For (10)/(11): a missing neighbourhood in Σ_k. Nothing is open in (a)–(d).

**Statement-first attempt.** In the notes: since H_k is closed and T-invariant and T is
self-adjoint, H_k reduces T; if dist(Tⁿψ, H_k) ≤ C_ψ e^{-gn} on a dense set then
‖TⁿQψ‖ = ‖QTⁿψ‖ ≤ C_ψ e^{-gn}, so the spectral measure of Qψ lies in [0, e^{-g}] and by closedness
all of QH_* does; vector-dependent constants are harmless. I noted that the OS projection onto H_k
is NOT the conditional expectation, that the right approximant is the conditional mean of the
translated reading given V_k in a positive-time box, and that both localisation of the conditional
mean and decay of the conditional covariance across the reflection plane are needed. The proof
does exactly this.

**Step-by-step check.**

* §1 positivity and isometries (`:26–39`). For F, G retained functions on buffered footprints,
  E[(ΘF)(V_k)G(V_k)] = E[E[ΘF|V_N]·E[G|V_N]] needs conditional independence of the two k-level
  readings given V_N (disjoint cones at every random stage: `back_factors`/`backTo_cells`, cone
  growth ≤ δ_k−δ_N so the pulled-back footprint stays at time ≥ 1/2), and E[ΘF|V_N] = ΘE[F|V_N]
  needs `BlockControl.symmetric`. Then the pairing is a fine Wilson pairing, positive by the
  two-arc trace. Verified. Mixed pairings ⟨[G_k],[F_j]⟩ need only the tower law. Verified.
  Positivity of the shift, contractivity (log-convex bounded sequence is nonincreasing), positive
  root. Verified.
* "Varying readings" (`:30–32`). The pull-back E[F(V_k)|V_j] depends on (N,p) because the kernels
  use β(N,p,·). The class is identified with that of the weak-* limit F_* because the joint Haar
  density of V_j on two disjoint reflected footprints converges uniformly and can be approximated
  in L¹ by sums of products, on which the multiplicative limit functional factorizes. Verified;
  this is the one place where a naive argument would have been wrong and the proof is careful.
* §2, (4) (`:68–79`). ‖Tⁿv − w_n‖² = 𝓛 E[(ΘF−Θf_r)τ_{2n}(F−f_r)] = 𝓛 E[Cov(ΘF, τ_{2n}F | V_k) +
  (Θf−Θf_r)τ_{2n}(f−f_r)]; cross terms vanish by the tower law; second term ≤ 2‖F‖_∞ E|f−f_r|.
  With (3): ≤ C(e^{-2αn}+e^{-α(n−c)/4}), α = 3D_k/X_k², hence norm ≤ C′e^{-αn/8}, g_k = α/8.
  Verified, including the rates 2α and α/4 from SL (16)–(17) with ε = X⁻².
* §3, (5)–(6). Inverse of Tⁿ on the band [e^{-u},1] has norm e^{un}; approximants lie in H_k by
  reduction; density over polynomials and levels; u ↑ g_k. Verified. Equivalent to the
  complement-norm formulation proved in `Band.lean`.
* §4, (7)–(8). ‖[F_{W,η}] − [W_lit]‖² is a sum of three differences from the all-literal pairing,
  each bounded by Π(c_l+η) − Πc_l. Verified given item 16. The remark that like-pair moment
  agreement alone would not give a vector is correct and the proof avoids that trap.
* §5, (9). Continuous bump off Σ_k, polynomial approximation in heat and Laurent polynomials in
  spatial shifts, continuity in χ, full support. Verified.
* (10). Boost any nonzero spectral four-vector of mass μ to spatial momentum q; if
  √(μ²+|q|²) < a ≤ g_k the image of the point would lie in Σ_k below the retained infimum.
  Verified; it uses only invariance of the closed support.
* §6, (11) and the bound d ≥ ½√(b²−|q|²). Verified from additivity: two copies of a point of mass
  μ < M/2 boosted back-to-back sum to (M,0), so all masses ≥ 2d are in the support. The
  additivity theorem itself is classical (from memory, unverified: Haag, *Local Quantum Physics*,
  section on additivity of the energy–momentum spectrum); I read the first 60 lines of the
  project's proof and saw the standard spacelike-translation argument, but did not audit it.

**Reflection positivity, self-adjointness, semigroup (question 2).**

* The retained law ν is reflection *invariant* because the blocks are centred with odd side and
  the kernels are symmetric under signed maps about coarse sites (external `symmetric`; the
  identifier `patch.odd_side` appears in the source, e.g. `YM/QuadraticLocal/Advent.lean:129`). It is not claimed to be reflection
  *positive* at the plane, and in the Gaussian control it is not: the Gram matrix of
  ν[(Θψ(X,T))ψ(X′,T′)] over layers T, T′ ≥ 0 has a negative eigenvalue for noise σ < 0.448 (T1b),
  because the blocks of layer 0 straddle the plane. Restricted to T ≥ 1 it equals the fine OS Gram
  matrix of the pulled-back vectors to 2·10⁻¹⁷, independently of the noise (T1a). A coarse *link*
  reflection would give positivity on all layers T ≥ 1 with no buffer (T1c). The project's buffer
  achieves the same thing and the statement "no reflection positivity across a blocked link
  touching the reflection plane is being postulated" (`retained-gap.md:36`) is accurate.
* T_i is self-adjoint, positive, contractive; S_i (one native step) likewise and T_i = S_i^{D_i}.
  These are restrictions of powers of the fine transfer to invariant subspaces. T_i is not the
  transfer matrix of a local action on the retained lattice and ν is not Markov in time; nothing
  in the argument needs that.

**Errors / gaps.** None found. Risk is concentrated in input 14: the earliest unverified step is
the paragraph at `retained-band.md:59–66`, and the statement about all of H_* (as opposed to the
physical words, for which masked lenses suffice) depends on it.

**Confidence.** High for the Hilbert-space argument of §§1, 3, 4 and for (9), (10): each step
re-derived, and the mechanism reproduced numerically with noise and without a gap. Low-to-medium
for the truth of (3), which I can only trace to its sources.

**Limiting cases (scripts).**

* T2: retained one-particle space of the Gaussian model. The complement consists of the exact
  form-factor zeros of the block average (coarse momentum 0, fine momentum 2πl/B) and, for even
  Lc, antisymmetric combinations at coarse momentum π. Its lowest energy is 3.00–4.76 per retained
  step in five parameter sets, including mass 0.01 where the lowest fine energy is 0.05–0.07.
  Dimension counts confirmed by 200-digit elimination (`rank_check_mp.py`).
* T3: the analogue of (4). At mass 0.01 and noise σ = 0.3, ‖Tⁿv‖ decays at rate 0.030 per step
  while ‖Tⁿv − w_n‖ decays at rate 2.80–2.89 per step, the squared error reaching 3·10⁻²⁴; at σ = 1.0 the rate is
  1.06–1.24, at σ = 0.05 it is 1.59–1.64 (not monotone in the noise). The tower-law split and
  dist² ≤ err² hold to rounding. So the mechanism of RB works in a nearly gapless theory with
  noisy blocking, and its rate is set by the posterior, not by the physical mass.
* Ladder control: an exact non-Gaussian case where the complement energy equals the
  conditional-covariance rate, so the implication "(3) ⇒ complement above g" cannot be improved
  in general.
* Decoupled erased massless sector: violates (3), as the proof file itself states.

**Comparison with internal reviews.** `retained-band-audit.md` passes (3)–(10) and makes two
clarifications (gauge-invariant arrays, averaging matrix coefficients not operators) that are in
the reviewed text. `retained-stability.md` reaches the band identity independently and adds the
caveat that spatial shifts on H_* are not shown continuous. Both flag the forced-label problem for
unmasked tests and resolve it by the all-order chain; neither compiles anything. They caught every
point I raised. I found nothing they missed in the logic.

### RF — phase factor and multiplicity test (`ym/reviews/retained-converse.md` §§4–5)

**Statement.** (a) ker(1−T) on H_* is L²(I) for the integer-time invariant σ-field I of the joint
retained law; by RB, I = I_k (level k alone); there is an I_k-measurable random character π with
law the phase measure such that ⟨Jv(W), M_a Jv(V)⟩ = ∫ a ⟨v_π(W), v_π(V)⟩ dP.
(b) Let r(E) be the a.c. multiplicity of −log T_k. If r(E) < ∞ a.e. on a set B ⊂ (0,g_k) of
positive Lebesgue measure, then every covered phase has edge ≥ ess sup B / ℓ₀.

**Hypotheses.** All of RB (a)–(c) [14 included for I_k = I]; [E] `Phases.lean` separation and
train limits; [E] Poincaré covariance, forward cone and unique vacuum per character; [E] continuity
in the character and full support; [O] existence of such a set B.

**Statement-first attempt (ledger row only).** For (b) I wrote: a mass shell of mass M
contributes to H alone on (M,∞) with infinite uniform multiplicity (fibre L² of a sphere of
momenta), the physical band embeds in the retained band, so any mass below ess sup B contradicts
finite multiplicity. That is the proof given. For (a): invariant vectors have energy 0 < g_k and
therefore lie in H_k.

**Check.** (a): the linear reflection R is a self-adjoint involution on invariant L² functions
(it conjugates the shift to its inverse) and ⟨Ra, a⟩ ≥ 0 because invariant functions are L² limits
of far-translated buffered functions; hence R = 1 there and the OS norm equals the L² norm on
L²(I). Mean ergodic theorem on both sides gives P₀[F] = [E(F|I)]. I_k = I follows from
ker(1−T) ⊂ H_k and injectivity of the class map on L²(I). Multiplicativity of U on signatures and
the passage to a point map are standard. Verified. (b): quasi-invariance of the maximal joint
spectral measure under the Lorentz group, averaging against a positive Haar density, submersion
onto each orbit, Tonelli; energy marginal on an angular patch is Lebesgue on (m,∞), including the
null orbit; countably many disjoint patches give infinite multiplicity. Verified. (From memory,
unverified: absolute continuity of the energy spectrum on the vacuum complement of a
Poincaré-covariant theory is a classical fact, attributed to Maison, 1968.)

**Substance.** (b) is true and nearly trivial once RB and Poincaré covariance are granted. As a
test it is hardly weaker than a spectral hole: T_k commutes with the lattice translations of
ℤ³, so finite energy multiplicity on B forces the joint spectral measure over B to sit on
finitely many momenta per energy, that is, on curves in (E, z). Any retained excitation with a
genuine three-dimensional dispersion gives infinite multiplicity. The only relaxation relative to
a hole is that singular spectrum and such degenerate a.c. pieces are tolerated. The file says
"I have no Wilson rank estimate"; I agree and would call this a restatement.

**Comparison with internal review.** `retained-factor-audit.md` confirms (6)–(9) and stresses
that the factor statement needs the simultaneous fits of the translated reflected product, not
just two abstract Hilbert inclusions; it also notes a.e. versus exceptional characters. It does not
make the observation in the previous paragraph about how little the test relaxes.

### MS — two bounded sources on one Wilson history (`ym/reviews/coarse-source.md`)

**Statement.** For the witness `construction.{0} g hg` there is a fixed k such that for every
j > k, all N ≥ j, all periods and all pairs of level-j sites with distinct level-k ancestors: the
density q_j(1+z₁F₁)(1+z₂F₂) for bounded masked readings F_s of V_j (z_s² = 0) pushed down the
actual kernels has at level k the form e^{exponent}·H(V,z) with H as in SL (1), H/W is the exact
conditional moment polynomial given V_k, and the weighted site sums satisfy SL (3) with
θ_k = 1/(16(2B_k+3)⁴) for all j, the marker radius r_{jk} and caps being allowed to degenerate
with j. It does not bound the normalized response (division by W is SL).

**Hypotheses.** All [E], all internal to the witness: `Lacquer.currency` (for each grade,
eventually in the level, for all p and N), `SignedPrice.author`, `rough`, `Ride.matchPay`,
`Moonlit.days` (`Volant`, `Duty`), `Matchup`, `Wakes`, `Accent.window`, `Served`, `Activities`,
`Masks`, calendar formulas. Nothing open; nothing from the project's own theorems.

**Statement-first attempt.** I could not attempt an independent proof without the external
machinery. I noted the two risks: whether the external induction accepts sources inserted at an
intermediate level with constants at k independent of j, and that term-by-term bounds do not
survive division by W.

**Check (sampling).** I opened these declarations and compared them with the project's sentences:

| Project claim (`coarse-source.md`) | External Lean, as read | Result |
| --- | --- | --- |
| "for each d, eventually in i, for all p, N with i<N, SignedPrice holds" (`:53`) | `Enamel.lean:23–24`: `∀ d, ∀ᶠ m in atTop, ∀ p N, ∀ h : m<N, SignedPrice X m p d N (D N p m h) (f d (m+1)) (f d m)` | accurate, quantifier order as stated |
| 0 < δ_i ≤ 1, A_i, A_{i+1} ≥ 100 (`:74`) | `Temper.lean:19–25`, fields `Duty.hats`, `Duty.exp` | accurate |
| "`Duty.pre` takes any input price exponent ≥ A_{i+1}−4 and returns A_i" (`:74`) | `Temper.lean:43–50`: hypothesis `hX : (P1).supportExponent-4 ≤ w`, conclusion `Served … (P0).supportExponent 1` | accurate |
| intermediate-level transfer by downward induction from j to k with j ≤ N (`:81,91`) | `South/Window.lean:43–71`, `window`, hypotheses `Selected`, `Matchup`, `Moonlit`, `Wakes`, `Served` at j, integrability; conclusion `Served (R m) … (budget m).supportExponent 1` for k ≤ m ≤ j | accurate; the exponent at k is the schedule quantity, independent of j |
| `Repegs` condition w_i^{|T|} ≤ (δ_i w_{i+1})^{|T|} exp(d_{B_i}(X)/2) (`:84–86`) | `Stretch.lean:31` and `Wicket.lean:31` (`Matchup.runs` with e = 1/2, c = 1) | accurate |
| `Matchup` needs occupancy, parent chains, positive radii (`:84`) | `Wicket.lean:26–31` | accurate |
| `Wakes` fields stocked/feeds/sways with 2w s ≤ 1, w t ≤ 1 (`:83`) | `South/Wakes.lean:33–36` | accurate |
| coefficient extraction commutes with push (`:91`) | `Wicket.lean:53–54`, `push_get` | accurate |
| manuscript (22.7), (22.8), Theorem 22.4 with separation and ratio hypotheses that the project deliberately does not use (`:88,152`) | `continuum.txt:13673–13762` | accurate description; the project's route goes through the Lean `window`, which has no separation hypothesis beyond occupancy |

Not verified: that the masked lens of `South/{Sand,Lens}.lean` produces a `Served` input at level
j with zero mixed atoms; the `Ride`/`rough`/`Signpost` chain of §3; the site-norm bookkeeping of
§5 beyond its arithmetic (81 = 3⁴, b_k = (2B_k+3)⁴, 3θ_k b_k ≤ A_k: correct).

**Verdict.** No misreading found in the sample. This is bookkeeping about a library that has not
been compiled on this host by anyone, with deliberately opaque names; a prose correspondence by one
model family checked on a sample by a second reader is weak evidence. `coarse-source-audit.md`
(read afterwards) re-traces the same chain, adds an analytic "boundary repair" for N = j and notes
that the published strict statement already suffices; it found no error either.

### Lean `Retained.lean` and `Band.lean`

**What the theorems state.**

* `late_ratio`: u ≥ 0, u(n+1)² ≤ u(n)u(n+2), and for every r > q and c > 0 frequently
  u(n) < c rⁿ ⇒ u(n+1) ≤ q u(n) for all n. `late_chord`: u(t) ≤ u(0)qᵗ. `polynomial_late`:
  frequently u(n) ≤ K n^d qⁿ implies the late bound. `even_to_all`: one-step bound at even offsets
  suffices. `endpoint_chord`: if for every t, ε there is such a u with u(0) ≤ C(0)+ε and
  C(t) ≤ u(t)+ε then C(t) ≤ C(0)qᵗ. `endpoint_hole`: for a finite measure μ on ℝ with
  ∫e^{-nE}dμ ≤ C(n) and the endpoint approximation at q = e^{-m}: μ((−∞,m)) = 0.
* `orbit_convex`: ‖T^{n+1}v‖² ≤ ‖Tⁿv‖‖T^{n+2}v‖ for bounded symmetric T.
  `retained_complement`: T bounded symmetric, Q linear with QT = TQ and ‖Qv‖ ≤ ‖v‖, D dense, and
  for v ∈ D constants K, d with frequently ∃w, Qw = 0 ∧ ‖Tⁿv − w‖ ≤ K n^d qⁿ ⇒ ‖TQv‖ ≤ q‖Qv‖ ∀v.

**Correspondence.** `late_chord` is the passage from (2) to (4) of SG; `even_to_all` is the
interleaving in (10); `endpoint_chord`/`endpoint_hole` is (9) and the exclusion for the weighted
measure (1−e^{-E})²dρ in SG §5; `retained_complement` is the second route to the complement bound
in RB §6. The hypotheses match the analytic ones (nonnegativity and log-convexity come from the
positive fine transfer, which is not formalized). The statements are true by inspection and
elementary. They cover, respectively, about ten lines of SG and one paragraph of RB.

**What is not formalized.** Existence of the limit laws; the OS spaces and their positivity; the
isometric tower and reduction; the conditional estimates (3)/(6) with every source input; the
weak-* identification of varying readings; the embedding of physical words; the phase argument;
the stress theorem; any link to the external library (the project's Lean imports Mathlib only).
These are the hard steps. `sources/replay.md:77,85` says so in the project's own words, accurately.

---

## Things the project claims that the proofs do not support

I found no claim in the four primary files, the ledger rows SG, RB, RF, MS or the STATUS
paragraphs that goes beyond what is argued, provided each is read with its stated conditions.
Points a reader could misread:

* **"Entire low band fits in one fixed retained grid" (ledger RB).** True as a statement about the
  auxiliary spaces H_i, conditional on the external construction, on SL/DF, and, for the part about
  all of H_* rather than the physical words, on the project's own unmasked initialization inside
  the external all-order machinery. The ledger row does not carry the word "conditional"; STATUS
  does.
* **SG as progress toward a gap.** The hypothesis is the gap of the full retained space and is at
  least as strong as the conclusion. The file says the "untouched task is an infrared inequality
  for the actual infinite-volume retained law". No overclaim, but the row's phrase "would force an
  all-phase physical gap" should not be read as a reduction to something easier.
* **RF "weaker sufficient infrared test".** Weaker than an open hole only by tolerating singular
  spectrum and a.c. spectrum carried by finitely many momenta per energy.
* **Lean coverage.** "Lean covers the complement norm implication" is exact. It should not be read
  as formal support for RB or SG.
* **External status.** All four results depend on a submission that is officially unassessed and
  not endorsed (X1a) and on inputs that hold for one specific witness term rather than for either
  public theorem (X1b §4.3). The primary files say "assumptions here" and "outside the partial
  Lean replay"; they do not mention the unassessed status.

---

## Scripts run (commands and outputs)

All under `ym/external-review/fable/scripts/M8/`. The blocks below are excerpts of the observed
output with elisions marked by "…" or omitted rows; the complete outputs are saved next to the
scripts as `out_gaussian_retained.txt`, `out_rank_check_mp.txt`, `out_sg_hypothesis.txt`,
`out_ladder_control.txt`. In the T3 block "rate" is the decay rate of the norm per retained step
(half the log-ratio of consecutive squared norms). numpy 1.26.4 with system `python3`; mpmath with the shared venv.

**1.** `cd ym/external-review/fable/scripts/M8 && OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 gaussian_retained.py`
(0.5 s). Free 1+1 lattice scalar, centred odd blocks of side B, independent Gaussian noise.

```
T1  B=3 Lc=6 mu0=0.3  coarse times up to 5
  (a) Tmin=1: max|retained Gram - fine OS Gram of pull-backs| = 2.082e-17
      eigenvalues: min = -7.399e-18, max = 1.163e-01  (PSD up to rounding: True)
  (b) Tmin=0 (blocks of the T=0 layer straddle the reflection plane):
      sigma=0.00: min eigenvalue = -3.047958e-02   PSD: False
      sigma=0.20: min eigenvalue = -2.129617e-02   PSD: False
      sigma=0.50: min eigenvalue = -4.454001e-17   PSD: True
      analytic threshold: PSD iff sigma^2 >= 2.008642e-01  (sigma >= 0.4482)
      sigma=0.4392: min eigenvalue = -6.220309e-10   PSD: False
      sigma=0.4571: min eigenvalue = -3.708450e-18   PSD: True
  (c) coarse LINK reflection T -> 1-T, all layers T >= 1, any noise: min eigenvalue = -7.539e-19 (PSD: True)
T2  (energies per COARSE lattice step)
  B=3 Lc=6 mu0=0.30: fine dim 18, retained dim 15, complement dim 3, min complement energy 3.0049, lowest fine energy 0.8967
  B=3 Lc=7 mu0=0.30: fine dim 21, retained dim 19, complement dim 2, min complement energy 4.7587, lowest fine energy 0.8967
  B=5 Lc=6 mu0=0.30: fine dim 30, retained dim 24, complement dim 6, min complement energy 3.3708, lowest fine energy 1.4944
  B=5 Lc=8 mu0=0.01: fine dim 40, retained dim 34, complement dim 6, min complement energy 3.0434, lowest fine energy 0.0500
  B=7 Lc=8 mu0=0.01: fine dim 56, retained dim 47, complement dim 9, min complement energy 3.0909, lowest fine energy 0.0700
T3  B=3 Lc=8 mu0=0.01 sigma=0.3; F = phi(x0=1, t0=1); predictor box = all X, coarse times [1, 2n-1]
    n   ||T^n v||^2    err_n^2 (vector)  ...  true dist^2    rate(err)  rate(T^n v)
    3   1.706536e+00   1.695800e-09      ...  1.220e-10      2.892     0.0309
    5   1.512832e+00   1.905467e-14      ...  1.176e-15      2.843     0.0300
    7   1.341730e+00   2.366140e-19      ...  1.134e-20      2.819     0.0300
    9   1.190007e+00   3.195241e-24      ...  1.093e-25      2.798     0.0300
    check: err^2 = cov term + localisation (tower law, covariance evaluation) -> True
    check: true dist^2 <= err^2 (w_n lies in the retained space) -> True
  same with sigma=1.0:  rate(err) 1.241 ... 1.057;   sigma=0.05: 1.639 ... 1.590
  mu0=0.5, sigma=0.3:   rate(err) 3.043 ... 2.960 against rate(T^n v) 1.570 ... 1.496
```

Notes. The float64 SVD rank printed by T2 is reliable only for B = 3 (Vandermonde systems); the
dimension counts come from an exact argument and are confirmed by script 2. In T3 the column
computed from covariances loses accuracy below 10⁻¹⁵ by cancellation; the "vector" column is the
same quantity evaluated as a norm in the fine OS space and is the one to read.

**2.** `~/.cache/ym-research/ym-venv/bin/python rank_check_mp.py` (mpmath, 200 digits)

```
B=3 Lc=6 mu0=0.3: fine dim 18, retained dim (200-digit elimination) 15, complement dim 3
B=3 Lc=7 mu0=0.3: fine dim 21, retained dim (200-digit elimination) 19, complement dim 2
B=5 Lc=6 mu0=0.3: fine dim 30, retained dim (200-digit elimination) 24, complement dim 6
B=5 Lc=8 mu0=0.01: fine dim 40, retained dim (200-digit elimination) 34, complement dim 6
B=7 Lc=8 mu0=0.01: fine dim 56, retained dim (200-digit elimination) 47, complement dim 9
```

**3.** `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 sg_hypothesis.py` (1.2 s). Infinite spatial
volume, probe = one retained site, B_ff(n) by quadrature.

```
T4a B=3 mu0=0.2: energy gap per retained step B*om(0) = 0.599004
       n        B_ff(n)       -log(B_ff)/n    B_ff(n+1)/B_ff(n)
      10   4.652739e-05      0.997547         0.519772
     100   5.233954e-29      0.651198         0.546578
     500   2.032911e-133     0.611069         0.548808        (e^-0.599 = 0.5494)
T4b B=3 mu0=0.0
       n        B_ff(n)       -log(B_ff)/n    B_ff(n+1)/B_ff(n)    n^2 * B_ff(n)
      10   1.321381e-03      0.662908         0.839662        1.321381e-01
     100   1.560275e-05      0.110681         0.980487        1.560275e-01
    2000   3.974898e-08      0.008520         0.999001        1.589959e-01
       expected asymptote of n^2 B_ff(n): 1/(2 pi) = 1.591549e-01
T4c mu0=0.2: B_ff > 0: True,  B(n+1)^2 <= B(n) B(n+2) for n=1..57: True      (same for mu0=0.0)
T4d eps=0.0001:   n  local rate:  10  0.654364 | 20  0.625579 | 30  0.608823 | 40  0.169363 | 60  0.032528 | 500  0.003988
```

**4.** `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 ladder_control.py`. Exact two-leg Ising
ladder, retained field = noisy block sums.

```
J=1.5 Jp=-0.5: transfer eigenvalues/lam0 = [1. 0.989424 0.363989 0.360139]
   exchange parity     = [ 1. -1.  1.  1.]
   retained vectors generated: 106, rank = 3, max |<odd, retained>| = 1.42e-14
   retained transfer gap above the invariant vector  m = 1.010632
   energy of the complement (exchange-odd) vector    E_odd = 0.010632
   odd probe: <v,T^n v> decays at rate 0.010632 for n = 2 … 32
   => min(m, E_odd) = 0.010632;  true gap of the full transfer = 0.010632;  m / (true gap) = 95.1
J=2.0 Jp=-0.25: m = 0.502725, E_odd = 0.002725, m / (true gap) = 184.5
J=1.0 Jp=0.5:   m = 0.074646, E_odd = 1.074646, m / (true gap) = 1.0
```

No experiment touches the Wilson measure or the external construction. They test the abstract
inferences and the role of each hypothesis.

---

## Prior work that looks close (from memory, unverified unless stated)

* Positivity of the Wilson transfer matrix: Lüscher (1977); Osterwalder–Seiler (1978). The project
  cites Lüscher.
* Block-spin renormalization with massive fluctuation covariance given the block field:
  Gawędzki–Kupiainen (1980), Bałaban's series (1980s); free-field perfect actions and the optimal
  smearing parameter: Bell–Wilson, Hasenfratz–Niedermayer, Bietenholz–Wiese. The non-monotone
  dependence of the T3 rate on the noise is the same phenomenon.
* Osterwalder–Schrader data under coarse graining and isometric embeddings of OS spaces:
  Lang–Liegener–Thiemann (the project cites arXiv:1711.05685); operator-algebraic scaling limits:
  Morinelli–Morsella–Stottmeister–Tanimoto (cited by the project). I did not open either.
* Additivity of the energy–momentum spectrum and absolute continuity of the energy spectrum on the
  vacuum complement: textbook algebraic QFT (Haag; Maison 1968).
* Chessboard estimates behind the "replicated root": Fröhlich–Simon–Spencer,
  Fröhlich–Israel–Lieb–Simon.

I know of no reference stating the exact band identity (6) for a noisy block-spin marginal of an
interacting reflection-positive lattice theory. Expert reaction I would expect: the mechanism is
standard, the precise conditional statement is new bookkeeping of real value, and it does not move
the infrared problem.

---

## Coverage limits

* I did not audit SL, CS, DF, D, the point-word lemma or the phase argument; SG and RB are only as
  good as those and as the external construction. I checked that they are invoked within their
  stated hypotheses and that the exponents combine as claimed.
* MS: 11 external declarations opened and matched (about 25 across the whole track, counting the
  blocking, cone and chessboard lemmas used by SG and RB); the instantiation of the transfer theorem for
  the masked lens was not reconstructed. The "unmasked initialization" behind RB input 14 was not
  checked beyond the existence of the named declarations.
* SG §7 and `whole-word-audit.md`, `retained-completeness.md`, `retained-stability.md`,
  `coarse-innovation.md` were read only in part, as listed in the header.
* `momentum-hole.md` (additivity) read in part; the timelike test (11) inherits that.
* No external Lean was compiled; the project's two Lean files were not rebuilt by me (the lead's
  replay log shows them built and kernel-replayed with standard axioms only).
* The numerical controls are Gaussian or four-state models. They confirm the abstract logic and
  show which hypotheses are necessary; they say nothing about whether the Wilson retained law has
  the conditional-mixing property or a gap.
* Prior-art remarks are from memory except where a file or line is cited.
