# Track M10 — stochastic-dynamics and entropy routes (ledger LD, LO, ED, SW, FB): independent audit

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (branch `research/yang-mills`). The worktree HEAD
is `56e1527`, which only adds review-track records; `git diff --stat c9669cc HEAD -- ym/proofs ym/reviews
ym/LEDGER.md ym/experiments` is empty, so the research files are those of the reviewed checkpoint.
Reviewer: Claude (Fable 5.2), 17 December 2026. Wall-clock time about one hour (my first file is stamped
10:29 and this report 11:00 local time, preceded by the statement-first reading).

**Files read.**

| File | Coverage |
| --- | --- |
| `ym/proofs/diffusion.md` (LD) | fully; lines 1–45 first, the rest after my own attempt |
| `ym/proofs/diffusion-limit.md` (LO) | fully; lines 1–20 first |
| `ym/proofs/entropy-volume.md` (ED) | fully; lines 1–41 first |
| `ym/proofs/sweep-propagation.md` (SW) | fully; lines 1–28 first |
| `ym/proofs/block-scale.md` (FB correction note) | fully (26 lines; statement and argument not separable) |
| `ym/proofs/coarse-shield.md` | lines 1–107 (statement, scales, list of inputs, and the statement and outline of the deterministic estimate (5)–(8)). I confirmed that LD applies (8) within its stated hypotheses; the proof of (6)–(8), which rests on `signed-locality.md` and `plaquette-healing.md`, was NOT audited |
| `ym/proofs/retained-band.md` | lines 1–45 (statement and spaces) |
| `ym/proofs/phase-area.md` | lines 1–40 (statement of the surface cost (1)) |
| `ym/proofs/retained-gap.md` | lines 5–31 and 141–155 (the one-grid test and its whole-word version) |
| `ym/reviews/shield-bootstrap.md` (primary text for FB) | fully, after my own assessment of the note |
| `ym/reviews/diffusion-audit.md` | fully, after my own assessment |
| `ym/reviews/diffusion-independent.md`, `diffusion-limit-audit.md`, `diffusion-ergodic.md`, `entropy-volume-independent.md`, `entropy-volume-audit.md`, `entropy-defect-independent.md`, `shield-sweeps.md`, `sweep-propagation-audit.md`, `shield-bootstrap-audit.md`, `scan-entropy.md`, `shield-poincare.md` | partly, after my own assessment: every verdict paragraph and section outline, plus the passages quoted or cited below (`diffusion-independent` 1–30, 113–121; `entropy-volume-independent` §4; `entropy-volume-audit` verdict, §2, §6; `sweep-propagation-audit` §1, §5; `shield-bootstrap-audit` lines 36–66, 91–122) |
| `ym/experiments/sweep_pair.py` | fully, and run |
| `ym/LEDGER.md` rows LD, LO, ED, SW, FB; `STATUS.md` lines 5–13 | read |
| External Lean (read-only, nothing built): `~/.cache/ym-research/OpenAI-YM-20261104/lean/YM/RG/Block.lean` lines 20–80; `YM/Gauge/MatrixGroup.lean` lines 116–179 as returned by grep | read |
| This review's `BRIEF.md`, `M7-stochastic.md` (lines 1–60), `X1a-external-status.md` (1–40), `X1b-lean-correspondence.md` (1–30) | read as context |

My statement-first notes, written before any proof body or internal review was opened, are in
`ym/external-review/fable/work/M10-statement-first-notes.md`. I refer to them below instead of repeating them.

## Summary table

| Ledger ID / result | Precise statement (1-2 lines) | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| LD, `diffusion.md` (1)⇒(2) | Retained torus law at one fine depth k, one-link gradient log-Sobolev constant C uniform in parent cutoff N and period p ⇒ covariance of bounded local readings ≤ C₁(1+min(\|A\|,\|B\|))e^{−c₁d}, c₁ ≈ κτ²/(b C² log C) | NO ERROR FOUND (§§3–6 checked step by step; §2 estimate (3) and the hot-face price are imported and not checked) | C for the implication; the hypothesis is open, so the gap conclusion is D | Real technical proposition: the "easy half" of Stroock–Zegarlinski carried through a law that is local only off rare configurations. As a route to the gap it relocates the difficulty: the hypothesis is strictly stronger than the conclusion | medium-high for the general argument, low for the imports | C necessarily grows at least like D_k^{1/2} up to powers of X_k; for SU(n≥5) the one-link conditional laws inherit wells from the noise kernel; neither is discussed |
| LD §7, (12)⇒(1) | Approximate tensorization of entropy over single links with constant A ⇒ (1) with C = A·C_G·e^{C_k} | CORRECT | B | Standard (Holley–Stroock perturbation; Cesi / Caputo–Menz–Tetali reduction) | high | none |
| LO, `diffusion-limit.md` | Log-Sobolev for the single limiting law ν on invariant cylinders, or Poincaré (4) plus the linear chain price (5), ⇒ clustering (8) in ν ⇒ physical gap under band inclusion | NO ERROR FOUND (§§1–5 checked; same imports as LD) | C; hypothesis open (D for the gap) | Real content: the marginal-score identity gives local Markov approximations with no infinite-volume generator theory; Feynman–Kac replaces hypercontractivity. Logically supersedes LD. Relocation as a route | medium-high | hypothesis forces ν to be tail-trivial (unique phase), which is more than a gap in each phase |
| ED, `entropy-volume.md` | Defect o(n⁴) in the log-Sobolev inequality at fixed C on cubes of ν or on the retained tori ⇒ tight inequality for ν with the same C; the averaged binary-reading test (3) is equivalent to tightness | NO ERROR FOUND (all of §§2–5 checked; surface cost and diffusion-limit (3) imported) | C; hypothesis open | A real theorem of moderate depth. No Poincaré input is hidden: the Rothaus step is replaced by the reverse-entropy surface bound, translation invariance and Herbst concentration (the Chazottes–Redig mechanism). It is an equivalence, not a reduction in difficulty | high for the general argument, low for the imports | "necessary" means necessary for the tight inequality, not for the mass gap; the torus supremum test (2) is not necessary |
| SW, `sweep-propagation.md` | ‖K₁⋯K_{s₀l}f‖₄ ≤ ‖f‖₂ for the color heat-bath sweeps, same s₀ for all N, p ⇒ covariance decay (2) with γ ≈ ρ log 3/(8 s₀ l log 2L) ⇒ one-grid test | NO ERROR FOUND (§§2–5 checked; positive pair representation imported) | C; hypothesis open | Block-dynamics analogue of LD; standard philosophy (Martinelli–Olivieri), new only in the treatment of long factors. Relocation | medium-high | s₀ must grow at least like (D_k/b)^{1/2}/polylog; hypothesis already contains a volume-uniform gap 3^{−1/2} |
| FB, `block-scale.md` | (i) the coupling gives only the inclusion {disagree} ⊂ {U ≤ q} ∪ {W > q}; (ii) any successful tile test needs Hb/D_k ≥ 1/(12 log(B(0)/B(1))) | NO ERROR FOUND in the note; the underlying finite-block argument (`shield-bootstrap.md` §§2–6) was read once and only partly checked | C; hypothesis (8) open | (i) a correct and necessary precision; (ii) a short, correct observation (a k-independent physical state bounds every physical rate). The finite-block criterion itself is a Dobrushin–Shlosman / Weitz type finite-size condition | medium | (8) at a tile of fixed physical size is the whole nonperturbative problem in a box |

No counterexample to any of the five statements was found. Every limiting case I could compute behaves as the
statements require (Gaussian massive/massless, mixtures of product laws, Ising heat-bath sweeps).

## Answers to the assigned questions

### Q1. From a constant at fixed depth to a physical rate

* **Units.** `coarse-shield.md` §1: fine mesh ℓ₀/D_N, torus side P_p D_N fine sites, one level-k step has length
  ℓ₀/D_k, X_k = β̄ + b_G log D_k. The level-k retained lattice therefore has a FIXED physical spacing while
  N → ∞ refines the parent underneath it. A rate c per retained site is the physical rate **c·D_k/ℓ₀**.
* **How each proof converts.** LD §6 (last paragraph), LO §5 and SW §6 all do the same thing: for a buffered
  invariant polynomial f put ∂f = f − τ₁f with τ₁ the shift by one reference unit ℓ₀ (= D_k retained sites);
  apply the covariance bound to (Θ∂f)·τ_n∂f, whose supports are nD_k − O(1) sites apart; pass to the ordered
  limit (N → ∞ at fixed p, then p → ∞); by reflection positivity the limit is ∫xⁿ(1−x)² dρ_f(x) for the
  positive contraction T_k = e^{−ℓ₀H}; the bound C_f e^{−c₁D_k n} for all n forces ρ_f((e^{−c₁D_k},1)) = 0;
  density of the probes gives a hole in the spectrum of the retained Hilbert space; `retained-band.md` then
  identifies the physical spectrum below g_k = 3D_k/(8X_k²) with the retained one. Result:
  Δ_phys ≥ ℓ₀⁻¹ min(c₁D_k, g_k) (LD, LO), ℓ₀⁻¹ min(γD_k/(2b), g_k) (SW), D_k/(12Hb) (FB). No stochastic
  eigenvalue is ever read as a mass: the functional inequality is used only to prove static spatial
  clustering of the four-dimensional retained law, and time enters only through reflection positivity.
  I find this logic correct. I did not audit `retained-band.md`.
* **Uniformity required.** The constant may depend on k, group, representation and run in any way. It must be
  independent of N and of P_p on the ordered tails. Uniformity in N at fixed p is free: the one-link
  oscillation of log p is ≤ C·X_k uniformly in N (from the definition of the last noise, see below), so
  Holley–Stroock against product Haar gives a constant e^{O(X_k · #links)} for all N (noted in `diffusion.md`
  §7 and `sweep-propagation-audit.md` §5). **The entire open content is uniformity in the physical volume at a
  fixed physical block scale.** LO and ED need only the single limit law ν.
* **Is it equivalent to assuming the gap?** Not logically equivalent: it is strictly stronger.
  (a) It implies the conclusion: uniform exponential clustering of every bounded retained reading, which via the
  band inclusion is the gap.
  (b) It implies more than the gap: Poincaré on invariant cylinders of ν already forces a single phase
  (`diffusion-audit.md` §5; ED §4 proves tail triviality), whereas the external construction only delivers a
  theory "per phase" (X1a). A non-trivial mixture of gapped phases would falsify the hypothesis.
  (c) No converse is known. Exponential clustering does not give a log-Sobolev inequality in general; the
  classical converse needs mixing uniform over boundary conditions for finite-range interactions.
  (d) By the theorem itself the constant cannot be small. If the retained band contains a physical state of
  energy E₁ < g_k/ℓ₀, then c₁D_k ≤ ℓ₀E₁, and with c₁ ≥ κτ²/(384 log 3 · b · C² log 2𝓑) (from the formulas in LD
  §§5–6 for C ≥ 2τ/log 3) one gets C² log(2𝓑) ≥ κτ²D_k/(384 log 3 · b · ℓ₀E₁). With b, τ, κ depending on k only
  through powers of X_k (my reading of LD §4; the exact powers are not verified), C must be at least of order
  D_k^{1/2} = exp(X_k/2b_G) up to powers of X_k. The same computation for SW gives
  s₀² ≳ κD_k/(l² b ℓ₀E₁ · polylog). The project records the analogous constraint only for FB
  (`block-scale.md`); it is not stated for LD or SW. So the required inequality lives at weak effective coupling
  X_k ≫ 1 with a constant exponentially large in X_k, outside the reach of Bakry–Émery, Dobrushin or cluster
  expansion arguments (the regime of Shen–Zhu–Zhu is strong coupling; from memory, unverified beyond M7's
  check of the abstract page).
  My judgment: the hypothesis is physically plausible for a single-phase massive theory (it is the standard
  expectation that local dynamics mix rapidly at fixed lattice spacing once the volume exceeds the correlation
  length), it is not known to follow from the gap, and proving it is at least as hard as the gap. The four
  results are sufficiency criteria that relocate the infrared problem; the project says so ("The entropy input
  is open", "substantive infrared requirement").

### Q2. Hypotheses and their class

| Hypothesis | Used by | Class |
| --- | --- | --- |
| Group compact connected simply connected simple, faithful representation; matched Wilson laws at β_{NpN}; blocking kernels down to level k; ordered limits exist | all | C (November construction; officially unassessed according to X1a) |
| One-link derivatives of F = log p of orders 1–3 bounded by C_k | LD §2, LO §1, ED §3 | C in name, B in substance. I confirmed in `Block.lean` that `density β U V = Σ_t likelihood U t * noise β (prediction U t) V` with `noise β Q V = Π_b Z⁻¹ exp(−β·penalty·price(V_b Q_b⁻¹))` and `price u = 1 − Re tr(u)/repDim`. So p is a positive mixture of products of translates of one smooth positive kernel, and the bound follows for any such channel. Not verified: the schedule bound β_{Np,k+1} ≤ 4X |
| Price e^{−Km}, K = (2/3)(log X)³, for m prescribed warm faces | LD §4, LO §3, SW §3 | C plus the project's `coarse-shield.md` §2 "Hot faces" (external chessboard estimate). Not audited here |
| Sparse locality (3): the one-link log-ratio and U_e change by ≤ A_k e^{−α_k r} between sparse backgrounds agreeing to radius r | LD §2 (then LO, ED through `diffusion-limit` (3)) | project's own lemma, `coarse-shield.md` (5)–(8) with `signed-locality.md` and `plaquette-healing.md`; C underneath. Not audited here. The finite-difference passage from L_e to U_e (LD §2) is correct |
| Positive two-copy representation with rare long factors | SW §§2–3, FB | project's own (`shield-bootstrap.md` §§2–3 and its audit); C underneath. Read once, not audited |
| Surface cost: E exp(q_k\|D_A\|) ≤ exp(C_k\|∂A\|) | ED §§2, 4 | project's own lemma `phase-area.md` (1); C underneath. Not audited. I checked that it yields both I(V_A;V_{A^c}) ≤ C\|∂A\| and D(ν_A⊗ν_{A^c}‖ν) ≤ C\|∂A\| (the swap is an involution with D_A∘swap = −D_A, so the forward and reverse entropies of the pair laws coincide; project onto one copy) |
| Short diffusion comparison, `diffusion-limit.md` (3) | ED §3 | project's own; I checked its derivation (LO §1) given (3) and the one-time prices |
| Translation invariance of ν under retained translations | ED §4 | consequence of periodicity and covariance of the kernels (C) |
| Whole-word band inclusion; finite non-empty excitation spectrum; identification with the physical theory | gap conclusions of LD, LO, SW, FB | project's own `retained-band.md`, `retained-gap.md` §7, `window.md`; C underneath. Not audited here |
| **Uniform log-Sobolev (1)** / **static tensorization (12)** | LD | **open** |
| **Log-Sobolev on ν, or Poincaré (4) + chain price (5)** | LO | **open** |
| **Defect o(n⁴) (2), or the averaged test (3)** | ED | **open** |
| **Sweep hypercontractivity (1) with one s₀** | SW | **open** (holds at fixed period for some s₀) |
| **Replicated price (8) for the finite-block influence** | FB | **open** |

### Q3. "Suffice and are necessary" in ED

Both directions hold, with the following precise meaning.

* Sufficient: (3) for every fixed p along arbitrarily large spacings ⇒ J_s(p) ≤ 2C·G(p) ⇒ (letting s → ∞ and using
  the dilute limit (5)) the tail-conditional inequality (6) ⇒ (§§3–4) tight inequality for ν with the same C.
  Checked.
* Necessary: tight inequality for ν ⇒ Σ_y Ent(u_y²) ≤ 2C Σ_y E(u_y) on every cube marginal of ν ⇒ J_s(p) ≤ 2C·G(p)
  for all s ⇒ (since §2 shows the per-reading information on the tori has the same limit J_s(p)) the liminf in
  (3) is ≤ 0 on the tori as well. Checked.
* What is NOT claimed and is false in general: necessity of the supremum test (2) on the tori. The internal
  audit (`entropy-volume-audit.md` §6) gives a synthetic stationary gauge law, with all abstract inputs, whose
  limit is product Haar and whose torus defect is extensive. I did not recheck every estimate of that example,
  but the mechanism (a component of weight e^{−αN}) is sound and the proof text says "not needed or asserted".
* Reading hazard: "necessary" is relative to the tight log-Sobolev inequality for ν. Nothing shows that the
  log-Sobolev inequality is necessary for the mass gap. The ledger row is accurate; a reader of STATUS line 7
  ("it suffices to bound the logarithmic Sobolev deficit up to an error smaller than the four-volume") should
  know that, by ED itself, that bound is equivalent to the full tight inequality on ν. An O(n⁴) defect is trivial
  (compare with product Haar using the bounded one-link scores), so o(n⁴) is the first non-trivial order and
  it already carries everything.

### Q4. Consistency with M7 (metastable centre stars for SU(n≥5))

* M7's obstruction is for the bare law at β = β_{NpN} → ∞. None of LD/LO/ED/SW assumes anything about the bare
  law or about a pinned law (`diffusion.md` §1 says so explicitly), and `star-band.md` (audited in M7) shows
  that the slow bare star directions are almost annihilated by E[·|V]. So there is no contradiction.
* The retained law at fixed k has one-link log-oscillation ≤ C·X_k, hence every local metastability has a
  bounded barrier and can only make the constant in (1) large, not infinite. Only a barrier growing with the
  volume would falsify the hypotheses. I know of none in a single-phase confined theory: centre sectors merge
  for large tori, topological-charge changes are local with a rate per unit volume, and a false vacuum in a
  quasi-local theory decays by nucleation with a volume-independent action (entropy cost Δf·V against exit
  rate ∝ V gives a volume-independent ratio). This is physics reasoning, not proof.
* Not addressed by the project: the retained law has its own stars. The last noise kernel is
  exp(−β·penalty·(1 − Re tr v/d)) (verified in the Lean source). For SU(n), n ≥ 5, in the defining
  representation Re tr has non-global local maxima at the centre elements with cos(2πj/n) > 0 (the fact M7
  uses for plaquettes), so the kernel is multimodal, and the one-link conditional law of the retained field,
  which is this kernel averaged over a narrow posterior for the prediction, has secondary wells at
  V_e ≈ z·(prediction). They are "hot faces" in the project's sense, correctly priced as rare, and harmless
  for locality. But they give, heuristically, C ≥ exp(c_n·penalty·β_{k+1})/poly, i.e. exponentially large in
  X_k. This is compatible with the hypothesis at fixed k and with the lower bound in Q1(d); it rules out any
  proof of (1) or (12) by convexity or small-oscillation arguments for n ≥ 5. I did not compute the constant.
* SW is less exposed: an exact heat-bath update of a whole tile is blind to metastability inside the tile.
* One genuine hazard is visible in the project's own material: a torus-uniform inequality (LD, and test (2) of
  ED) can fail because of components of exponentially small weight that disappear in the limit
  (`entropy-volume-audit.md` §6, `diffusion-limit-audit.md` §6), while ν still satisfies the inequality. LO and
  the averaged test (3) are insensitive to this. LD should be regarded as superseded by LO.

### Q5. Tests on computable models (scripts in `ym/external-review/fable/scripts/M10/`, outputs below)

* Gaussian field with block-average-plus-noise retention (`gaussian_retention.py`).
  (A) Fixed physical mass M = 2, D_k = 4 retained sites per unit length, parent refined by B = D_N/D_k = 1…16:
  the retained log-Sobolev constant is 5.0000 = (D_k/M)² + σ² for every B, the decay rate per retained site tends
  to 0.5000 = M/D_k, and rate × D_k → M. This is the unit conversion of Q1 and the N-uniformity, in the one
  model where both are exact.
  (B) The retained precision matrix decays at a fitted rate of 0.9–1.3 per retained site in BOTH the massive
  and the massless model. The analogue of the project's locality input (3) and of the shield estimate therefore holds in a gapless
  model: the class-C inputs carry no infrared information, all of it sits in the open hypothesis. The project
  knows this (`coarse-shield.md` §1, "Interpreting this rate as a lower bound on a particle mass would be an
  error").
  (C) Massless parent: C_LS/L² → 0.0254 ≈ 1/4π², so no volume-uniform constant exists, and the capped-tilt
  defect of ED (2) per site grows like L² (409.9 at L = 128 in d = 1, 98.7 at L = 64 in d = 2), i.e. the defect
  is of order L^{d+2}, not o(L^d). (D) At fixed C a positive fraction of the modes exceeds C (1.6–2.0 % for
  C = 6). The criteria fail in the gapless model, as they should; in the massive model with C above the
  constant the defect is zero. The Gaussian law is not compact, so this checks the logic, not the hypotheses.
* Mixture of two product laws on circle spins (`entropy_readings.py`, part 2). Defect ≤ log 2 on every window,
  forward mutual information → log 2, yet Var/E of a linear statistic grows linearly (457.9 at m = 1024) and the
  REVERSE relative entropy D(ν_A⊗ν_B‖ν) grows like 0.42·m. So the general statement "bounded defect ⇒ tight" is
  false for stationary laws with bounded scores; the reverse surface bound in ED (11) is indispensable. This
  matches the proof's own remark and the internal counterexample (`entropy-volume-independent.md` §4), found
  independently.
* Information per reading (`entropy_readings.py`, part 1). For an ergodic chain the information per reading
  increases with the spacing to the one-reading value (0.156 at s = 1 → 0.192745 at s ≥ 16); for a 50/50 mixture
  of two chains it tends to the smaller tail-conditional value of ED (5) (0.0205 at m = 20 against 0.018851,
  decreasing in m), not to the one-reading value 0.1927. ED (4)–(5) confirmed.
* Ising heat-bath colour sweeps (`ising_sweeps.py`). 1D ring: a = tanh²(2β) for every L, and the least s with
  2→4 norm one is s₀ = 1, 2, 4, 8 at β = 0.2, 0.5, 0.8, 1.0, the same for L = 4…12 and equal to the bound s_gap
  forced by the L² consequence 3a^{2s−1} ≤ 1. One sweep fewer is rigorously violated, and the violation grows
  with L (1.066 → 1.173 at β = 0.5), which illustrates why a prefactor above one is useless. 2D torus below the
  critical temperature: 1 − a = 3.2e-2, 1.2e-2, 8.4e-4 for 2×2, 4×2, 4×4 at β = 0.6 and 1.3e-3, 9.9e-5, 1.4e-7 at
  β = 1.0, so s_gap = 410 → 5536 → 3.8·10⁶: hypothesis (1) of SW cannot be volume-uniform in a two-phase
  regime, as it should not be. At β = 0.2, 0.3 on 4×4 the full 2→4 test gives s₀ = s_gap = 2, 3.

### Q6. Nature of each result

* LD: real theorem with content given its imports; the mechanism (reversible dynamics + gap/hypercontractivity
  + propagation estimate ⇒ spatial decay) is classical (Holley–Stroock, Aizenman–Holley, Stroock–Zegarlinski,
  Guionnet–Zegarlinski lectures; for lattice gauge theory at strong coupling Shen–Zhu–Zhu — all from memory,
  unverified). New here: a two-path Girsanov record that localizes the coupling when the drift is local only on
  sparse backgrounds, and the use of hypercontractivity solely to multiply stationary one-time prices along a
  path. Relocation of the difficulty.
* LD §7: standard machinery (Holley–Stroock; Cesi's quasi-factorization, Caputo–Menz–Tetali approximate
  tensorization — from memory; the project cites Caputo–Menz–Tetali and, elsewhere, Cesi).
* LO: real content (window marginals as exact Markov approximants via the conditional-score identity; a
  Feynman–Kac form bound in place of hypercontractivity). Relocation.
* ED: real theorem. Ingredients known separately: the identity Σ_y Ent(u_y²) = I(V;Y) (the project cites Aras et
  al.), the K-property-type limit (5), and "Gaussian concentration + zero specific relative entropy ⇒ uniqueness"
  (Chazottes–Redig, cited by the project; from memory I recall that paper as described). The classical way to
  tighten a defective inequality is Rothaus' lemma with a Poincaré inequality (from memory); here no Poincaré
  inequality is assumed and none is hidden. It establishes an equivalence and does not lower the difficulty.
* SW: standard block-dynamics philosophy (Martinelli–Olivieri, Bertini–Cancrini–Cesi; the project cites the
  latter and Caputo–Parisi), re-derived with long factors. Relocation.
* FB: a finite-size criterion of Dobrushin–Shlosman / Weitz / van den Berg–Maes type (cited by the project) plus
  a short necessary-scale remark. Relocation.
* Prior art the project does not cite and that looks relevant to any attempt to PROVE a log-Sobolev inequality
  for renormalized measures: the Polchinski-equation / multiscale Bakry–Émery method of Bauerschmidt–Bodineau
  and Bauerschmidt–Dagallier (sine-Gordon, φ⁴ in d = 2, 3), and the Stroock–Zegarlinski equivalence itself
  (from memory, unverified; `grep` finds neither name in `ym/proofs`, `ym/reviews`, `ym/sources`).

## Result-by-result

### LD — `diffusion.md`

**Statement as I understand it.** Fixed fine depth k. μ = p dV the level-k marginal of the Wilson law on the torus
of side P_p D_k, F = log p, reversible diffusion with generator Σ_e(Δ_e + ∇_eF·∇_e). Inputs from the construction:
(i) one-link derivatives of F up to order three bounded by C_k; (ii) estimate (3); (iii) the price e^{−Km} for m
prescribed warm faces. Hypothesis: Ent_μ(f²) ≤ 2C μΣ_e|∇_e f|² for smooth gauge-invariant f, one C for all N and
P_p on the ordered tails (quantifier order: k, then the constants of the construction, then C; b, η, τ are chosen
before and independently of C). Conclusion (2), then the physical edge under the band hypotheses.

**Statement-first attempt.** See the notes file. I predicted the structure (Girsanov comparison, locality off
rare events, hypercontractivity to price rare events along non-stationary paths, about εd short steps) and
listed the places where I expected trouble. I did not have a complete proof before reading. I found no
counterexample; I noted that the conclusion does not imply the hypothesis.

**Step-by-step check.**

1. §2, uniform derivatives: correct for a mixture of products of translates of a smooth positive kernel
   (∂^α p/p is a conditional expectation of ∂^α κ/κ). Confirmed against `Block.lean` 60–68.
2. §2, (3) for L_e: imported from `coarse-shield.md` (5)–(8). The application is consistent with the imported
   statement: with A = {e}, B the remote links where the two backgrounds differ and a common remainder, the
   four-field log ratio D there is exactly δL_e; sparsity gives at most 3ε|T| hot union faces on every witness,
   hence repair footprints of density ≤ 3B_*ε ≤ δ, which is condition (5) with every component retained, so the
   "partly repaired" densities in (8) are the actual ones; (8) then gives
   |δL_e| ≤ Σ_{x∈A⁺}(2θe^{−θr_x/2} + 4U_k e^{−λr_x}) with r_x ≥ r − O_k(1). So α_k is of order (log X_k)^{−8}: positive,
   small. The proof of (6)–(8) itself was NOT checked. The statement is plausible (it says that the effective
   action is exponentially local on small-field regions).
3. §2, (3) for U_e from L_e by first and centred second differences with h = (decay factor)^{1/3}: correct, uses
   only the third-derivative bound; the sparsity condition ignores the faces at e, so it is unchanged along the
   variation.
4. §2, local approximants as midpoints over sparse completions: correct; accuracy on sparse backgrounds follows
   from (3); boundedness from (i).
5. §3, path density (4): rederived. For dZ = √2 dB + ∇F dt the density against Brownian motion with generator
   ΣΔ_e is exp(½[F(Z_τ) − F(x)] − ∫(½ΔF + ¼|∇F|²)ds). Agrees, including the factors.
6. §3, telescope and (5), (6): the endpoint telescope is a pointwise identity. If r_j > 8R_e every connected set
   through y_e of size ≥ r_j/8 has at most an ε-fraction of faces of U, and U contains every face that is hot at
   any time or in any hybrid endpoint configuration (four links, each within η of its start, 4η < c_*t/2). So
   all backgrounds met are sparse at (e, r_j) and (6) holds on the record. Correct.
7. §3, activation bits and factorization: with |d| ≤ a_j, e^d = e^{−a_j} + (e^d − e^{−a_j}) is a decomposition
   into non-negative parts; given starts and motion bits the indices j_e are constants; the joint density of
   (paths, bits) against independent reference path pairs is a product of one-link constraints and factors with
   declared windows. Conditional independence over connected components follows. Correct. Integrating out the
   uniforms (rather than conditioning on them) is essential and is done.
8. §3, recoupling: on a component where the starts coincide every factor is symmetric under exchange of the two
   paths, so the two component marginals agree; replacing the second path by the first there preserves the full
   marginal law of the second path because the conditional law is a product over components. For identical
   starts, exchanging on a record-selected family of components preserves the joint law. Correct.
9. §4, motion price q^m independent of the initial field: the drift per link is bounded by C_k, so in the
   common-driver coupling a link that moves η needs its own Brownian driver to move η/2; drivers are independent
   over links. Correct, and this is where the bounded one-link score replaces finite speed of propagation.
10. §4, (7)–(8): order of choices k, b, η, τ is non-circular and independent of C (A′_k does not depend on η, τ
    for τ ≤ 1; K = (2/3)(log X)³ dominates log(C′ε⁻⁴) = O(log X)); prices multiply over disjoint balls because
    the warm-face price is for arbitrary prescribed lists and the motion price is conditional on the start.
    Vitali selection and the chain count are standard. No error found; I did not recompute the numerical
    constants (128, 64, 6c).
11. §5, (9): Gross integration with q(u) = 1 + e^{2u/C}, so 2→4 at u_* = (C/2) log 3; Poincaré constant C by
    linearization. Correct, also on the invariant subspace.
12. §5, multi-time bound E∏u_i(X_i) ≤ ∏‖u_i‖_{4h}: rederived (backward iteration of ‖u P^h φ‖₂ ≤ ‖u‖₄‖φ‖₂, then
    Hölder over the h residue classes). Correct.
13. §5, the ratio trick: ∏1_{A_i}(Z_i)/p_i(X_{i−1}) has expectation ≤ 1 because each preliminary path is fresh
    given the joint past, also for the second copy whose preliminary path is partly discarded; Cauchy–Schwarz
    then gives Pr(∩A_i) ≤ (E∏p_i(X_{i−1}))^{1/2} ≤ ∏p_{r_i}^{1/(8h)}. Correct. This is the step that makes
    "snapshots of a stationary process" multiply, and it is the only place where more than Poincaré is used.
14. §6, insertion identity: (X, Y) two conditionally independent τ-steps from a common stationary start gives
    E[v(X)g(Y)] = μ(v·P²g) by reversibility; exchanging on the components meeting B is a law-preserving
    involution swapping g(X), g(Y); hence (11). Correct.
15. §6, path sum and choice of J: Σ_{j<J} 2|B|𝓑^{1+2j}e^{−ρd_*/2} ≤ |B|e^{−ρd_*/4} for 2J log(2𝓑) ≤ ρd_*/4 and 𝓑 ≥ 3;
    residual ≤ e^{−2Jτ/C}. The displayed c₁ follows. Correct.
16. §6, gauge averaging of non-invariant readings on vertex-disjoint supports: correct (the gauge groups acting
    on the two supports are independent).
17. §6, physical transfer: see Q1. Correct given `retained-band.md`.
18. §7, static test: correct (see table). "What a spectral gap alone gives": the union-bound argument giving
    e^{−c√d} is correct, and the remark that this does not exclude spectrum near zero is correct.

**Errors / gaps.** None found in the parts examined. Earliest unverified point: (3) in §2 (import). Everything
after depends on it.

**Limiting cases.** Product Haar: trivial. Massless Gaussian analogue: hypothesis fails, conclusion fails
(script). Removing locality: the internal reviews give 1 + (δ/V)Σ_x z_x z_{x+a}, a law with uniform (12) and (1)
and bounded one-link derivatives whose antipodal covariance is 2δ(πz²)²/V; I checked this example by hand
(normalization, positivity, the two surviving terms). It shows that (3) is needed and that the theorem is not
a soft consequence of the functional inequality.

**Comparison with internal reviews.** `diffusion-audit.md` and `diffusion-independent.md` check the same steps
and reach the same verdict; they caught everything I caught in the proof, including the need to integrate out
the activation uniforms, the reason the second copy's discarded path still has the right conditional
probability, and the phase-uniqueness consequence of Poincaré (which I had noted only for mixtures). They add
the reduction from invariant to all test functions at cost 16C_G, which I did not check. They do not state the
lower bound on C from Q1(d), nor the multimodality of the one-link conditional laws for n ≥ 5, nor do they
frame the hypothesis as strictly stronger than the target; "substantive infrared requirement" is their wording.

### LO — `diffusion-limit.md`

**Statement.** ν the ordered-limit law on the infinite retained grid. Either (1) on smooth invariant cylinders,
or Poincaré (4) with the form bound (5) r·ν(f²1_{E_{x,r}}) ≤ A₁E_ν(f) + B₁ν(f²) for the static chain events.
Conclusion (8) and the gap. No inequality on finite tori is assumed.

**Statement-first attempt.** I observed in advance that for a cylinder on a window W, E_ν(f) is the Dirichlet form
of the diffusion reversible for the window marginal, whose drift is E_ν[∇_eF | V_W], so that the hypothesis is a
window-uniform inequality for finite-dimensional diffusions and no infinite-volume generator is needed. The
proof uses exactly this.

**Check.** (2): two stationary starts agreeing on the window and conditionally independent outside; a
discrepancy must cross R/(2b) tiles in m = 1 + ⌈T/τ⌉ steps; union bound with the one-time price (8) of LD.
Correct, no functional inequality used. Score formula ∇_e Π u = Π∇_e u + Π[(u − Πu)∇_e log p]: rederived. Energy
estimate for v − w: d/dt‖v − w‖² ≤ ½‖R‖², correct. (3) follows. §2 (definition of the limiting semigroup and
transfer of exponential functionals): followed, no error found, not checked line by line. §3: (1) ⇒ (5) by the
entropy inequality, correct with A₁ = 2C/κ, B₁ = log(1 + C₀)/κ; Feynman–Kac bound ‖e^{t(L+V)}‖ ≤ e^{tλB₁} for λA₁ ≤ 1,
correct. §4: the persistent/moving split is what makes the occupation integral equal λτΣr_j on the event; the
claim that a face warm at the start and with no marked incident link stays above c_*t_*/4 after recoupling is
correct (a replaced link has the same start in both copies and neither displacement exceeds η). (6), (7), §5:
same combinatorics as LD. Residual via Poincaré on every marginal. No error found.

**Remarks.** LD's hypothesis implies LO's (entropy and energy of a fixed smooth cylinder pass to the limit), not
conversely. `diffusion-limit.md` §6 and `phase-area.md` note that the hypothesis forces a single time component.

**Internal reviews.** `diffusion-limit-audit.md` accepts (2)–(8) and supplies three controls, including one in
which the limit satisfies the inequality and the approximants do not. Consistent with my reading; I did not
recheck its controls.

### ED — `entropy-volume.md`

**Statement.** As in the table. Test class: u_y = ∏_x p_x^{y_x/2}(1 − p_x)^{(1−y_x)/2} for translates p_x of one
invariant cylinder on a grid of spacing s.

**Statement-first attempt (notes file).** I derived Σ_y u_y² = 1, Σ_y Ent(u_y²) = I(Y;V), exact additivity of the
energy, and I(Y_J;V) = Σ_x I(Y_x;V) − TC(Y_J); hence correlations between readings make (3) easier and the
implication needs the readings to decouple. I constructed the product-mixture counterexample to the unqualified
statement and concluded that the proof must use the surface cost essentially, and asked whether a Poincaré
inequality is hidden in the tightening. I also checked on a droplet heuristic that surface-order phase
coexistence is itself incompatible with (2).

**Check.**

1. (4): as above. Convergence of the information per reading to a common J_s(p) in both experiments: block
   decomposition with loss ≤ I(V_cube;V_rest) ≤ C_k(ls)³ per block, i.e. C_k s³/l per reading. Correct; uses the
   FORWARD surface bound on the tori and translation invariance of the torus laws.
2. (5): upper bound from I(Y;𝒯) ≤ C_k n³ and conditional subadditivity; lower bound from conditioning each bit on
   the exterior of a cube of radius s/3 and reverse martingale convergence. Correct. In fact
   H(Y|𝓕_s) − νh(p) ≤ J_s ≤ H(Y|𝒯) − νh(p) for every large s. Confirmed numerically on chains and mixtures.
3. (6): expansion of h(δt) with p = δ(f² + ε): the log δ and linear terms cancel because ν[p|𝒯] and p have the
   same mean; G(p)/δ → νΣ f²|∇f|²/(f² + ε) ≤ E_ν(f). Correct, constant C unchanged.
4. §3, (7)–(8): w = u − Π_r u satisfies ½∂_t‖w‖² = −‖∇w‖² + ⟨∇v, R⟩ (rederived, using Π_r∇_{W_r}w = −R); with
   ‖w‖ ≤ A e^{−γr} from (7) and ∫‖∇u‖² ≤ ‖a‖²/2 this gives (8). Correct. (9): for tail-measurable h,
   ∇_e Π_j h = Π_j[(h − Π_j h)s_e], so ‖∇_e h_j‖ ≤ K_k‖h − h_j‖. Correct. Hence ⟨h, P₁a⟩ = ⟨h, a⟩, P₁h = h, and (10) by
   monotonicity of the energy along the symmetric marginal flow. Correct. This step shows that tail functions
   carry zero energy in a rigorous sense; it needs the quasi-locality of the dynamics and no inequality.
5. §4: (6) applied to b_l f gives the inequality in almost every tail component with the same C. Correct.
6. §4, (11): data processing from the pair of swapped fields to (interior, tail label). Correct, and it is the
   REVERSE entropy that is needed. Herbst: an inequality Ent(f²) ≤ 2C E(f) gives log E e^{t(F−EF)} ≤ CLt²/2 for
   |∇F|² ≤ L (rederived), then Donsker–Varadhan gives Σ_x|νa_x − ν_ωa_x|² ≤ 2CL_a D(ν_A‖ν_{ω,A}). Integrating: left
   side |Q|·Var(ν[a|𝒯]) with |Q| ≍ R⁴ by stationarity of ν; right side O(R³). Hence the tail is trivial on invariant
   cylinders, and then on all cylinders by finite gauge invariance. Correct.
7. §5 (necessity and the quantitative failure statement): correct, see Q3. The bound
   D(u_y) ≤ −log η(u_y²) ≤ m log(1/min(inf p, 1 − sup p)) used to pass from a mean to a positive fraction is
   correct.

**Hidden Poincaré?** No. The classical tightening needs Var ≤ C_P·E to remove the entropy of the phase label.
Here that term is removed because the label is shown to be trivial, by (a) the inequality inside each component,
(b) the reverse surface bound and (c) translation invariance. My mixture toy violates (b) only, and there the
conclusion fails; this locates the hypothesis that does the work.

**Internal reviews.** `entropy-volume-independent.md` and `entropy-volume-audit.md` reach the same verdict, contain
a counterexample of the same kind as mine for the necessity of the reverse bound, and add the result that the
torus supremum test has no converse. They caught everything I caught. `entropy-defect-independent.md` treats a
variant I did not examine.

### SW — `sweep-propagation.md`

**Statement.** As in the table; K_i is the exact joint heat-bath update of colour i; the product is aligned
(starts at colour 1); a prefactor above one is not allowed.

**Statement-first attempt.** I derived that (1) forces ‖T‖ ≤ 3^{−1/2} on mean-zero L² (expand 1 + εg to second
order), that product laws satisfy it with s₀ = 1, and that for finite range a gap alone suffices.

**Check.** §2 coupling through preliminary samples and a symmetric record: same structure as LD step 8; correct
given the representation; the project's exact four-bit regression `sweep_pair.py` passes (output below).
§3 prices and chain count: same as LD step 10. §4: the gap 1/√3, the extension to any segment of length
(s₀ + 1)l containing an aligned block, (5) and (6): correct. §5: (8) is a telescope, the leading term is
≤ 3^{−⌊t/(s₀l)⌋/2}‖f‖‖g‖, (9) is the discrete version of LD (11), the path sum and the choice of t give the stated γ.
Correct. §6: unit conversion with tiles of side ≤ 2b, m = γD_k/(2b). Correct. The gauge-restriction paragraph is
correct (vertex gauge transformations preserve the exterior σ-algebra and μ, hence commute with K_i).

**Controls.** Ising rings and tori, see Q5: s₀ is L-independent in 1D and explodes with the volume below the
2D critical temperature. The "refresh or hold" kernel in §6 correctly shows that a gap alone does not give the
product bound.

**Internal reviews.** `shield-sweeps.md` and `sweep-propagation-audit.md` accept the implication; the audit adds the
fixed-period verification of (1) and the "two-sign" example showing why one must condition on activation bits and
not on the uniforms. `scan-entropy.md` argues that static entropy factorization does not imply (1) for three or
more colours. I did not check that claim; it does not affect SW.

### FB — `block-scale.md` (with `shield-bootstrap.md`)

**Statement.** The finite-block argument's hypothesis (8), Pr{W_x > q for all x ∈ F} ≤ e^{−Λ|F|} for separated
tiles, where W_x is the worst-collar total-variation influence on a tile computed from the short factors in a box
of a tiles, implies (13): covariance ≤ C min(n_A, n_B) e^{−d/(6H)} with d in tiles. The note corrects how the
coupling step is read and derives a necessary scale.

**Check of the note.** (i) Given the past, the disagreement probability at a queried tile is the total variation
of the two conditional marginals, which is ≤ the diameter for the pins exposed so far ≤ W_x; with a fresh uniform
this gives the inclusion (10) pathwise and nothing about probabilities conditional on {W_x ≤ q}. Correct, and the
chain count (11) uses only the inclusion (Hölder across the three groups). (ii) B(n) = ∫xⁿ(1 − x)²dρ with
x = e^{−ℓ₀E}: 0 < B(1) < B(0) as soon as ρ has mass at a finite positive energy. If (13) holds at tile side b then
m_k = D_k/(12Hb) is below the cap (because b ≥ X³), so B(1) ≤ e^{−m_k}B(0), which is the boxed inequality. Correct.
The corollary (a tile polynomial in X_k cannot succeed along a cofinal set of depths) is correct under the
stated inputs. It is the same remark as my Q1(d).

**Not checked.** The restoration estimate (3), the local construction of F_{y,r} and the exact conditional law
under adaptive pins in `shield-bootstrap.md` §§2–5; I read them once and found nothing wrong but did not verify
the cluster-expansion steps, which rest on `signed-locality.md`.

**Internal review.** `shield-bootstrap-audit.md` contains the counterexample behind (i) and a variant of (ii).
Consistent.

## Things the project claims that the proofs do not support

I found no claim in these five files, their ledger rows or STATUS lines 5–9 that is contradicted by the proofs.
All five are stated as conditional and their hypotheses as open. The following are reading hazards, not errors.

1. "Suffices for a physical gap" (ledger LD, LO; STATUS "Attempt next") is true only together with: the
   November construction (officially unassessed, X1a); the project's locality and surface estimates
   (`coarse-shield`, `phase-area`), not audited in this track; the whole-word band inclusion; and "finite nonempty
   excitation spectrum and the full Yang–Mills identification", which the proofs themselves list as separate
   obligations. The ledger rows for LD and LO do not repeat these conditions.
2. STATUS: "it suffices to bound the logarithmic Sobolev deficit up to an error smaller than the four-volume."
   Accurate, but by ED the bound is equivalent to the tight inequality on the limit law; no difficulty is removed.
3. "Necessary" in row ED is relative to the tight log-Sobolev inequality, which is not known to be necessary for
   the gap. Each of the open hypotheses is strictly stronger than the gap (it also forces a unique phase).
4. "Independently audited" (ED header and elsewhere) means audited by the same model family. My audit agrees
   with those audits on every point I checked.
5. No statement is made about the size of the constant. It should be recorded that at depth k the constant in
   (1) is at least of order D_k^{1/2} (up to powers of X_k) whenever a physical state exists, and that for
   SU(n ≥ 5) the one-link conditional laws of the retained field are multimodal.

## Scripts run (commands and outputs)

All runs: single thread, numpy only, `PYTHONDONTWRITEBYTECODE=1` so that nothing is written outside
`ym/external-review/fable/`. Full outputs are stored in `ym/external-review/fable/work/experiment-logs/M10-*.txt`.

### 1. Project regression

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 ym/experiments/sweep_pair.py
PASS: recoupled full-field marginals match all 16 exterior pairs
PASS: same-exterior component swap preserves each record density
PASS: finite identity (9), both sides = 1/18
PASS: 1[long off and provisional X3!=Y3] changes after recoupling: 5/108 -> 0
```

This is an exact four-bit check of the coupling identities of SW §2 and (9). It is a regression check of
algebra, not evidence for the open hypothesis.

### 2. `gaussian_retention.py`

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 ym/external-review/fable/scripts/M10/gaussian_retention.py
== A. units: fixed physical mass, fixed retained lattice, parent refined ==
   retained sites per unit length D_k = 4, physical mass M = 2 (rate per
   retained site should be M/D_k = 0.5); parent refinement B = D_N/D_k
   d  L   B    m_f        C_LS      rate_cov(min,max)    rate*D_k   rate_prec
   1  64   1  0.50000     5.0000   (0.4949,0.4949)     1.9797     1.0667
   1  64   2  0.25000     5.0000   (0.4987,0.4987)     1.9948     1.1415
   1  64   4  0.12500     5.0000   (0.4997,0.4997)     1.9987     1.1634
   1  64   8  0.06250     5.0000   (0.4999,0.4999)     1.9997     1.1691
   1  64  16  0.03125     5.0000   (0.5000,0.5000)     1.9999     1.1706
   2  32   1  0.50000     5.0000   (0.4949,0.4949)     1.9797     1.1823
   2  32   2  0.25000     5.0000   (0.4987,0.4987)     1.9948     1.2478
   2  32   4  0.12500     5.0000   (0.4997,0.4997)     1.9987     1.2691
   2  32   8  0.06250     5.0000   (0.4999,0.4999)     1.9997     1.2748
   2  32  16  0.03125     5.0000   (0.5000,0.5000)     1.9999     1.2762

== B. volume dependence at fixed block factor B = 4 ==
   massive (m_f = 0.125, i.e. 0.5 per retained site) versus massless parent
   d   L    C_LS(massive)  rate_prec(massive)   C_LS(massless)  C/L^2    rate_prec(massless)
   1    8       5.0000       1.0798                2.5509   0.0399       0.9389
   1   16       5.0000       1.1493                7.4123   0.0290       1.0229
   1   32       5.0000       1.1634               26.8655   0.0262       1.0410
   1   64       5.0000       1.1634              104.6800   0.0256       1.0410
   1  128       5.0000       1.1634              415.9387   0.0254       1.0410
   2    8       5.0000       1.2777                2.5509   0.0399       1.1375
   2   16       5.0000       1.2661                7.4123   0.0290       1.1399
   2   32       5.0000       1.2691               26.8655   0.0262       1.1465
   2   64       5.0000       1.2691              104.6800   0.0256       1.1465

== C. entropy-volume.md (2): capped-tilt defect per retained site ==
   C fixed at 6.0 (above the massive constant 5.0), cap |grad log u| <= 1
   d   L    defect/L^d (massive)   defect/L^d (massless)
   1    8            0.0000                  0.0000
   1   16            0.0000                  1.4123
   1   32            0.0000                 20.8655
   1   64            0.0000                 98.6800
   1  128            0.0000                409.9387
   2    8            0.0000                  0.0000
   2   16            0.0000                  1.4123
   2   32            0.0000                 20.8655
   2   64            0.0000                 98.6800

== D. fraction of retained modes with eigenvalue above C (massless, B=4, d=2) ==
   L= 16  C=   6.0  fraction of modes with lambda > C = 0.01562   sum (lambda-C)_+ / L^2 = 0.0221
   L= 16  C=  20.0  fraction of modes with lambda > C = 0.00000   sum (lambda-C)_+ / L^2 = 0.0000
   L= 16  C= 100.0  fraction of modes with lambda > C = 0.00000   sum (lambda-C)_+ / L^2 = 0.0000
   L= 32  C=   6.0  fraction of modes with lambda > C = 0.01953   sum (lambda-C)_+ / L^2 = 0.1187
   L= 32  C=  20.0  fraction of modes with lambda > C = 0.00391   sum (lambda-C)_+ / L^2 = 0.0268
   L= 32  C= 100.0  fraction of modes with lambda > C = 0.00000   sum (lambda-C)_+ / L^2 = 0.0000
   L= 64  C=   6.0  fraction of modes with lambda > C = 0.01660   sum (lambda-C)_+ / L^2 = 0.2274
   L= 64  C=  20.0  fraction of modes with lambda > C = 0.00488   sum (lambda-C)_+ / L^2 = 0.1247
   L= 64  C= 100.0  fraction of modes with lambda > C = 0.00098   sum (lambda-C)_+ / L^2 = 0.0046
```

Notes. For a Gaussian law the optimal constant in Ent(f²) ≤ 2C E(f) is the top covariance eigenvalue (textbook;
from memory). In the massless runs the non-normalizable zero mode is dropped, so "C_LS(massless)" is the first
non-zero mode. `rate_prec` is a least-squares slope of log|precision| over distances 2–8 and is only meant to
show an O(1) exponential rate; it is not a precise asymptotic rate. The capped-tilt number is a lower bound on
the defect from one Fourier mode.

### 3. `entropy_readings.py`

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 ym/external-review/fable/scripts/M10/entropy_readings.py
== Part 1: information per reading, exact enumeration ==
   chain coupling beta=0.8, readings p(-)=0.2, p(+)=0.8, m=12 readings
   (a) ergodic chain, zero field
       one-reading information  h(E p) - E h(p) = 0.192745
        s    I(sigma;Y)/m     H(Y_m|Y_<m)-E h(p)   [-> one-reading value]
         1    0.160190         0.156333
         2    0.180189         0.178931
         4    0.190465         0.190254
         8    0.192660         0.192652
        16    0.192745         0.192745
        32    0.192745         0.192745
   (b) 50/50 mixture of chains with fields +0.6 and -0.6 (non-trivial tail)
       one-reading information  h(E p) - E h(p)         = 0.192745
       tail-conditional value   E h(E[p|tail]) - E h(p) = 0.018851
        s    I(sigma;Y)/m     H(Y_m|Y_<m)-E h(p)   [-> tail-conditional value]
         1    0.072877         0.028955
         2    0.073321         0.028578
         4    0.073404         0.028458
         8    0.073410         0.028448
        16    0.073410         0.028448
        32    0.073410         0.028448
       the remaining gap at m=12 is the phase not yet identified by 11 noisy
       readings; at fixed spacing s=8 the conditional value decreases with m:
        m    H(Y_m|Y_<m)-E h(p)
         2    0.138248
         4    0.086216
         8    0.043378
        12    0.028448
        16    0.022740
        20    0.020461

== Part 2: mixture of two product laws on the circle ==
   a=1.0: E cos = +-0.446390, Var cos = 0.354346, E sin^2 = 0.446390
   Holley-Stroock bound on each component's constant: exp(2a) = 7.3891
   defect of the mixture on any window: at most log 2 = 0.693147
   Poincare ratio of f = sum_{i<=m} cos(theta_i) under the mixture:
        m     Var_nu(f)/E_nu(f)    (exact: [m Var cos + m^2 (E cos)^2]/(m E sin^2))
           1         1.2402
           4         2.5794
          16         7.9360
          64        29.3628
         256       115.0696
        1024       457.8971
   two adjacent windows A, B of m sites each (Gaussian quadrature in the
   sufficient statistics S_A, S_B; CLT approximation for m >= 8):
        m    I(V_A;V_B) forward    D(nu_A x nu_B || nu) reverse    reverse/m
          8        0.602157                  1.9553                0.2444
         16        0.685046                  5.0663                0.3166
         32        0.693077                 11.6576                0.3643
         64        0.693147                 25.1651                0.3932
        128        0.693147                 52.6295                0.4112
        256        0.693147                108.2024                0.4227
   predicted reverse/m for large m: a * E cos = 0.4464
```

Notes. Part 1 is exact enumeration over all 2^m reading patterns. In (b) the value at finite m exceeds the limit
because m − 1 noisy readings do not yet identify the phase; the last block shows the monotone approach. Part 2:
the Poincaré ratio is an exact formula; the two entropies use a central-limit approximation for the sums S_A,
S_B and are indicative (the forward value must be ≤ log 2 and is; the reverse value grows linearly).

### 4. `ising_sweeps.py`

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 timeout 900 python3 ym/external-review/fable/scripts/M10/ising_sweeps.py
== 1D Ising ring: s0 versus beta and L (colors = even/odd sites) ==
   beta   L     a=top(A)   tanh(2b)^2   s_gap    s0   max ratio at s0-1   at s0
   0.20   4    0.144361    0.144361       1      1            nan   1.0000000000
   0.20   6    0.144361    0.144361       1      1            nan   1.0000000000
   0.20   8    0.144361    0.144361       1      1            nan   1.0000000000
   0.20  10    0.144361    0.144361       1      1            nan   1.0000000000
   0.20  12    0.144361    0.144361       1      1            nan   1.0000000000
   0.50   4    0.580026    0.580026       2      2     1.06582691   1.0000000000
   0.50   6    0.580026    0.580026       2      2     1.08586613   1.0000000000
   0.50   8    0.580026    0.580026       2      2     1.11303031   1.0000000000
   0.50  10    0.580026    0.580026       2      2     1.14260932   1.0000000000
   0.50  12    0.580026    0.580026       2      2     1.17335590   1.0000000000
   0.80   4    0.849473    0.849473       4      4     1.01820558   1.0000000000
   0.80   6    0.849473    0.849473       4      4     1.01875388   1.0000000000
   0.80   8    0.849473    0.849473       4      4     1.01990217   1.0000000000
   0.80  10    0.849473    0.849473       4      4     1.02183194   1.0000000000
   0.80  12    0.849473    0.849473       4      4     1.02446684   1.0000000000
   1.00   4    0.929349    0.929349       8      8     1.00531216   1.0000000000
   1.00   6    0.929349    0.929349       8      8     1.00537355   1.0000000000
   1.00   8    0.929349    0.929349       8      8     1.00545709   1.0000000000
   1.00  10    0.929349    0.929349       8      8     1.00558607   1.0000000000
   1.00  12    0.929349    0.929349       8      8     1.00578622   1.0000000000

== 2D Ising on 4x4 torus (and 4x2, 2x2 for the volume trend): a and s_gap ==
   beta_c(infinite volume) = 0.4407
   beta   lattice    a=top(A)      1-a          s_gap
   0.20   2x2     0.440944832    5.591e-01   2
   0.20   4x2     0.463336618    5.367e-01   2
   0.20   4x4     0.491705451    5.083e-01   2
   0.30   2x2     0.694980004    3.050e-01   3
   0.30   4x2     0.740349175    2.597e-01   3
   0.30   4x4     0.802725801    1.973e-01   3
   0.44   2x2     0.888311920    1.117e-01   6
   0.44   4x2     0.931515644    6.848e-02   9
   0.44   4x4     0.977159126    2.284e-02   25
   0.60   2x2     0.967616226    3.238e-02   18
   0.60   4x2     0.988393156    1.161e-02   48
   0.60   4x4     0.999157104    8.429e-04   652
   0.80   2x2     0.993375802    6.624e-03   84
   0.80   4x2     0.998905996    1.094e-03   503
   0.80   4x4     0.999989579    1.042e-05   52710
   1.00   2x2     0.998659049    1.341e-03   410
   1.00   4x2     0.999900768    9.923e-05   5536
   1.00   4x4     0.999999857    1.434e-07   3829806

== 2D Ising 4x4: full 2->4 test at high temperature ==
   beta   s_gap   s    max ratio found
   0.20      2    1   1.0663998149
   0.20      2    2   1.0000000000
   0.20      2    3   1.0000000000
   0.20      2    4   1.0000000000
   0.30      3    2   1.0453314788
   0.30      3    3   1.0000000000
   0.30      3    4   1.0000000000
   0.30      3    5   1.0000000000
```

Notes. A ratio above 1 is a rigorous violation (the ascent only evaluates the norm ratio at explicit
functions). A ratio of exactly 1 means that none of about 22 starts found a violation; it is evidence, not a
proof, that the 2→4 bound holds at that s. `a` is from power iteration (3000 iterations in 2D) started at the
magnetization; at β = 1.0 on 4×4 the value 1 − a = 1.4e-7 is near the resolution of that iteration and should be
read as an order of magnitude. Lattices of side 2 have doubled bonds. The elapsed times printed by the script
(about 150–260 s in total) are omitted here.

## Coverage limits

* Not audited: the proof of `coarse-shield.md` (6)–(8) and with it estimate (3) of `diffusion.md` (I checked
  only that LD applies (8) within its stated hypotheses); `signed-locality.md`;
  `plaquette-healing.md`; the hot-face price; `phase-area.md` (1); the restoration estimates of
  `shield-bootstrap.md` §2; `retained-band.md` and `retained-gap.md` beyond their statements. Every conclusion in
  this report is conditional on them. These are the points where the Yang–Mills content enters; what I verified
  is the general probabilistic and analytic argument built on top.
* Not audited: the external construction. I only confirmed the form of the last noise kernel and of the price
  function in the Lean source by reading two short passages. Nothing was built or executed.
* Numerical constants in the chain counts (128, 64, 6c, 48h and similar) were followed for consistency of order
  and direction but not recomputed.
* `diffusion-limit.md` §2 (construction of the limiting semigroup and passage of exponential functionals to the
  limit) was read and found plausible, not checked line by line.
* Internal reviews were read in part (see the table at the top); their additional examples (the rare-component
  control, the five-law mixture, `scan-entropy.md`, `shield-poincare.md`) were not rechecked except the
  antipodal-plaquette example, which I verified by hand.
* The lower bound on C in Q1(d) uses my reading that b, η, τ, κ depend on k through powers of X_k; the exponents
  were not derived. The statement about multimodal one-link conditional laws for SU(n ≥ 5) is a heuristic
  argument from the verified form of the kernel and the fact used in M7; no constant was computed.
* Literature statements marked "from memory" were not opened. I opened no external paper in this track.
* The toy models test the logic of the general parts. They say nothing about whether the open hypotheses hold
  for the retained Wilson law.
