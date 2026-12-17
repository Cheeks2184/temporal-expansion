# Track M5a (microscopic Wilson–Maxwell total-variation comparison): independent audit

- Reviewed commit: `c9669cc763c3d613305dfeec9759d7e3b05e153e` (branch `research/yang-mills`, as checked out).
- Reviewer: Claude (Fable 5.2), 17 December 2026, about 60 minutes wall time (08:42–09:40 CST).
- Primary files, read fully and checked line by line: `ym/proofs/maxwell-local.md` (118 lines),
  `ym/proofs/maxwell-scale.md` (131 lines).
- Internal reviews, read fully and only after my own assessment was complete:
  `ym/reviews/maxwell-local.md`, `maxwell-entropy.md`, `maxwell-integrated.md`, `maxwell-sixth.md`,
  `ym/reviews/maxwell-scale.md`, `maxwell-quarter-audit.md`.
- Also read: ledger row UV (`ym/LEDGER.md` line 155), `STATUS.md` line 33 (use of the result).
- External sources opened (PDF downloaded from arXiv, text extracted with `pdftotext`):
  Chatterjee arXiv:1602.01222v6 (read §2, §4, §§8–10 and the start of §11; the remaining sections only by
  heading); Brennecke arXiv:2511.07297v2 (abstract, §1 including Theorems 1 and 2). arXiv abstract pages
  only: 0710.0870, 0907.2858, 2205.07376.
- Statement-first record, written before any proof body or internal review was read:
  `ym/external-review/fable/work/M5a-statement-first-notes.md` (file modification time 08:42; its header
  says "08:45", which was my estimate when writing it; the file has not been touched since).
- Nothing outside `ym/external-review/fable/` was modified; no git state was changed.

## Summary table

| Ledger ID / result | Precise statement (1–2 lines) | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| UV, original (`proofs/maxwell-local.md`) | Full periodic Wilson law, any compact matrix G with dim h > 0, all sides ≥ M, 2 ≤ M ≤ β^{1/32}, 2 ≤ k ≤ M/4: law of √β·log(tree-gauged chords) on an open k-cube is within TV C_G·sqrt(k⁴ log β / M) of the Z⁴ Maxwell chord law (covariance P ⊗ I_h) | CORRECT (every step checked) | A | Real estimate; expected by experts, assembled from standard tools; non-trivial only asymptotically | High | No explicit C_G or β₀; vacuous unless M > C_G²k⁴ log β, hence β astronomically large; microscopic |
| UV, ledger form (`proofs/maxwell-scale.md`) | Same setting, log β ≤ M ≤ β^{1/6}: TV ≤ C_G·sqrt(k⁴/M), any prescribed rooted tree | CORRECT (all five sections checked), MINOR PRESENTATION ISSUES | A | Real estimate; the cut-link entropy cancellation and the local-reading change of variables are genuine work | Medium–high | Long, unformalized; some conventions only implicit (see list); same asymptotic/vacuity caveat |
| Face exponential moment, scale (3) | E_μ exp(β s_f/2) ≤ (Z(β/2)/Z(β))^{1/V} ≤ C for every face when every period ≥ log β, any parity | CORRECT | A | Chessboard-type bound by Schatten–Hölder on transfer operators; routine for experts, useful that it avoids parity | High | Needs L ≥ log β on one axis (stated) |
| Restriction/extension lemma, local (8), and marginal entropy inequality, local (9) | Exact 2-forms on a k-cube extend to Z⁴ exact forms with norm ≤ C‖f‖ (C independent of k); Σ_i D((R_i)_*ρ‖N(0,Σ_i)) ≤ C·D(ρ‖γ) for disjoint patches | CORRECT | A | (9) is the known Gaussian Brascamp–Lieb/entropy-subadditivity mechanism; (8) is the real lemma that makes it usable | High | Constant c in (8) not explicit (numerically 0.66, 0.57, 0.51, 0.47 for k = 2..5) |
| Scope remark: convergence for all k ≤ M/4 is false (periodic U(1)) | On the M⁴ torus the unit-norm patch average of F has variance (1 − (k−1)⁴/M⁴)/2 against 1/2 | CORRECT (formula re-derived and checked numerically) | A | Simple but a useful control | High | None |
| Quarter-power estimate with √log β (`reviews/maxwell-scale.md` (A), M ≤ β^{1/4}) | TV ≤ C·sqrt(k⁴ log β / M) for 2 ≤ M ≤ β^{1/4} | NO ERROR FOUND (partially examined: reflection/strip bound (I), partition bound (D), entropy identity (F)–(H), and the power counting of §§5–6; the collar Jacobian and (P) were not re-derived line by line) | A | Real estimate | Medium–low | Lives only in a review file plus one same-family audit |
| Log-free quarter-power (`reviews/maxwell-quarter-audit.md` Part II) | TV ≤ C·sqrt(k⁴/M) for log β ≤ M ≤ β^{1/4} | NOT EXAMINED (read only) | A | — | — | Ledger itself marks it "separate" |
| Qualitative fixed-patch limit (`reviews/maxwell-local.md`, connected simple G) | Pressure + integration-by-parts route to the same limit at fixed k | NOT EXAMINED in detail (read; superseded by the quantitative theorem) | A | — | — | — |

## Statement-first assessment (before reading the proofs)

Full text in `M5a-statement-first-notes.md`. In brief:

- **Restatement.** As in the table. Constants depend on G and the representation only; uniformity in the
  torus sides (≥ M), in k and in the tree. The law of the chord vector is invariant under simultaneous
  adjoint action (residual root gauge), and so is the reference; the statement is therefore well posed.
- **Normalization check.** s(e^X) = ‖X‖²/2 + O(‖X‖⁴) in the norm (X,X) = Tr(X*X)/d, so β·s is the standard
  quadratic form of √β·X; with U_f ≈ exp(dA) the scaled field has weight exp(−‖dA‖²/2) per orthonormal
  color, and F = dA has covariance d(d*d)⁺d* = P. One plaquette per unoriented face is the count that makes
  this exact. The normalization of the reference is right. (Confirmed later by Monte Carlo.)
- **Plausibility.** I expected the statement to be true with a far better rate: local perturbation theory in
  a patch with k ≪ β^{small}, nonlinear corrections of order β^{−1/2}·poly(k); global sectors are locally
  pure gauge and only change the boundary condition at distance ≥ M/2.
- **Proof sketch I wrote down.** (1) ν = product of open-box Wilson laws × Haar on cut links;
  D(μ‖ν) ≤ log(ΠZ_B/Z); only a lower bound on Z is needed, so a neighbourhood of the trivial connection
  suffices and holonomy sectors are harmless. (2) I predicted that the factor log β is genuine for this ν:
  counting Gaussian modes, ΠZ_B/Z ≈ β^{h·E_cut/2}, so removing the logarithm requires changing the reference
  on cut links, not a sharper estimate. (3) Passing from the Wilson box law to a Gaussian reference needs
  control under μ, hence a face moment bound under the full torus law. (4) Inside a box the reference is not
  a product, so one needs Gaussian entropy subadditivity with a constant > 1 (I noted the two-dimensional
  example with correlation ρ where the constant is 1 + ρ). (5) Patch readings are nonlinear in box
  coordinates unless the patch tree is a subtree. (6) Averaging over ~(M/k)⁴ patches, translation invariance,
  Pinsker. (7) Heuristic for the exponent: the cubic term of the action is β^{−1/2}·a² per face with a² the
  tree-gauge variance of the potential, which predicts a threshold of the form M^{power} ≲ β^{1/2}.
  All seven points turned out to be exactly the structure of the two proofs, and the three places I marked
  as dangerous — (2), (4), (5) — are each handled explicitly.
- **Counterexample attempts.** U(1) (Gaussian + exponentially rare monopoles; flux sectors on asymmetric
  tori give a scaled background flux ≤ 2π/(M·L) per face): no contradiction. Disconnected G, SO(3) twisted
  sectors: locally pure gauge, no contradiction. Non-abelian symmetric torus L = M: the constant
  non-commuting modes ("torons") have quartic action βL⁴|[c,c]|², so c ~ β^{−1/4}/L and they induce a random
  constant curvature of scaled size L^{−2} per face. This is a real finite-size effect, but it is a mean-zero
  random shift and changes patch statistics at relative order (k/M)⁴ (my notes first wrote k²/M²; that is
  the size for a deterministic shift and overstates it). Either figure is far below the claimed
  sqrt(k⁴/M), so no counterexample. These toron estimates are my heuristics, not verified.
- **Vacuity.** The bound is non-trivial only for M > C_G²·k⁴(·log β) ≥ 16·C_G² together with β ≥ M⁶ (resp.
  M³²). It is a purely asymptotic statement with no content at any simulated coupling.

## Answers to the seven questions

### 1. What exactly is proved; normalization

- **Measure.** The full periodic Wilson Gibbs measure on a rectangular torus Z_{L₁}×…×Z_{L₄}, product
  probability Haar on positively oriented links, density ∝ exp(−β Σ_f (1 − ReTr U_f/d)), one term per
  unoriented face. No gauge fixing, no sector selection: all commuting-holonomy sectors, twisted sectors
  (non-simply-connected G) and component twists (disconnected G) are included with their natural weights.
- **Observable.** A deterministic open k-cube D (k vertices per side, internal edges and faces only) and a
  deterministic rooted spanning tree of D. For each non-tree edge e = (x,y) the root-based holonomy
  W(r→x)·U_e·W(r→y)^{−1}; then √β times the logarithm in a fixed small Ad(G)-invariant chart, with a failure
  mark (or a tagged copy of the group element) off the chart. One common frame for the whole vector.
- **Limit object.** Centered Gaussian on (Lie algebra)^{chords}: F with covariance P ⊗ I_h, P the orthogonal
  projection of ℓ²(faces of Z⁴) onto the closure of im d₁, read on the fundamental cycles by linear Stokes
  (equivalently A_e for the lattice Maxwell field in the tree gauge of D).
- **Claims.** TV ≤ C_G·sqrt(k⁴ log β/M) for 2 ≤ M ≤ β^{1/32} (local); TV ≤ C_G·sqrt(k⁴/M) for
  log β ≤ M ≤ β^{1/6} (scale); all sides ≥ M, 2 ≤ k ≤ M/4, β ≥ β₀(G, representation).
- **Normalization.** Correct: covariance exactly P per orthonormal color for the inner product
  d^{−1}ReTr(X*Y). Numerically (script `mc_patch.py`) the SU(2) chord covariances agree with
  A⁺P_D(A⁺)ᵀ to 0.1–0.3 % at β = 256 (U(1): 0.3–0.5 % at β = 64), and β⟨s_f⟩ → h/4 (0.74993(52) and
  0.75028(26) against 0.75 for SU(2) at β = 256).
  A factor 2 or 1/2 in P, or a color-normalization error, would be a 50–100 % discrepancy.

### 2. Torus, flat connections and holonomy sectors

The proof never expands around flat connections on the torus, and this is why it is uniform.

- **Cost of opening the torus (local §1, scale §2).** D(μ‖ν) = Σ log Z_B − log Z − βE_μS_× ≤ Σ log Z_B − log Z
  is an exact identity plus positivity of the crossing action. What is then needed is only a *lower* bound
  on the torus Z. It is obtained by restricting, in box tree gauges, the cut links to radius β^{−1/2} and the
  boundary chords to scaled unit balls: a subset of a neighbourhood of the trivial connection. Other sectors
  can only add to Z. I verified: the gauge-fixing claim (product Haar on chords and transformed cut links);
  the filling bound (sorting a loop of length O(M) by adjacent interchanges costs O(M²) plaquettes, all inside
  a Cartesian box); (3) cM^{−8} ≤ H_B ≤ C; (4) by Markov from E s_f ≤ C log β/β; the Taylor bound (5)
  (cubic remainder M⁶β^{−1/4} per face, Haar M²β^{−5/12} per chord); (6); the ± averaging of the boundary
  block (domain is a product, symmetric in u_∂); the Schur-complement determinant bound; the cut-ball cost.
  All correct. Wraps cut inside a single interval are counted.
- **Is the log β real?** Yes for this reference: ν puts Haar on the cut links, and the entropy of a cut
  link relative to Haar is genuinely (h/2)·log β. The scale proof does not sharpen the estimate; it changes
  the bookkeeping. It keeps the cut links integrated: (11) is the exact identity
  D(μ_int‖⊗λ_B) = −log Z − βE ΣS_B + E log H, and (6) bounds log H ≤ −(h/2)(q − 4b)log β + Cq by integrating
  leaves of a spanning tree of each interface. Against (4), whose cut-ball term is exactly −(h/2)·q·log β,
  the q·log β terms cancel and 2hb·log β = O(V·log β/M⁴) ≤ O(V/M) remains (this is one of the two uses of
  M ≥ log β). I checked the coefficient h/2 on both sides, the count q − 4b (4b positive interfaces, one
  root per interface tree, self-wraps included), and the signs in (11)–(12), including that the bad-event
  action enters with a non-positive sign and that p_B·log J_B → log J_B costs (1 − p_B)·C·v_B·log β with
  1 − p_B ≤ CM⁴e^{−cβ/M²}. Correct.
- **Relative-entropy bookkeeping across boxes.** Subadditivity against a product gives Σ_B D(μ_B‖·) ≤ total,
  then pigeonhole on a box. In the local proof the conditioning on G_B (all plaquettes in B within
  β^{−5/12}) is the device that makes the log-density ratio between the open Wilson law and the Gaussian
  *bounded* (by Cv_B/M) on the support, so no moments under μ are needed; the chain rule costs a factor
  1/μ(G_B) ≤ 2. In the scale proof the ratio is controlled in expectation under μ(·|G_B) using (3). Both
  are correct. The box is chosen before its tree, which is legitimate because D(μ_B‖ν_B) is gauge invariant.
- **Gaussian entropy projection inequality (local (8)–(9)).** Correct, and the constant is handled properly.
  W_i = Σ_i^{−1/2}R_i are coisometries; Σ_i R_i*R_i ≤ I on the exact space because the patches have disjoint
  face sets; (8) gives Σ_i W_i*W_i ≤ c^{−1}I; the Ornstein–Uhlenbeck/Fisher-information argument then gives
  (9) with constant c^{−1}. This is the standard semigroup proof of a Brascamp–Lieb-type marginal entropy
  inequality (Carlen–Cordero-Erausquin; Barthe–Cordero-Erausquin–Ledoux–Maurey). The constant cannot be 1:
  in `entropy_check.py` on a 4⁴ box with sixteen 2⁴ patches a mean shift along the top frame direction
  attains the ratio 1.38275 = ‖ΣW_i*W_i‖ = 1/min eig Σ_i exactly, and no Gaussian test exceeds it.
  The proof of (8) (least-norm primitive with ‖a‖ ≤ Ck‖f‖ from the Dirichlet edge factor
  4 sin²(π/2k) of the product Hodge Laplacian; reflection folding; cutoff of slope 1/k) is correct; the
  factor k from the Poincaré bound is exactly cancelled by the 1/k of the cutoff. Numerically the lower
  eigenvalue of res_D P res_D* on S_D^{ex} is 0.658, 0.570, 0.509, 0.467 for k = 2, 3, 4, 5: decreasing but
  with shrinking decrements, consistent with a positive limit (a numerical trend, not a proof).
- **Comparison of the box Maxwell marginal with Z⁴ (local (10)).** P_B − res_B P res_B* ≥ 0 with trace
  m_B − #faces/2 = 1 + ½Σ_j v/n_j − ½Σ_{j<l} v/(n_jn_l) = O(v_B/M); the Gaussian divergence sum follows from
  λ − 1 − log λ ≤ λ − 1 and (8). Verified algebraically and numerically (trace 176.00114 against 176 on a 5⁴
  box, the difference being the documented 1/N⁴ error of my N = 32 proxy for Z⁴; smallest eigenvalue −7e−15).
- **Root frames.** The patch tree is a subtree of the box tree (corridor construction in the local proof)
  or is read through the change of variables (8) (scale proof). The box-frame and intrinsic readings differ
  by one simultaneous, configuration-dependent conjugation; equality of laws follows by averaging any test
  function over constant conjugations, since both laws are conjugation invariant. Correct; no independence
  of the conjugator is needed.
- **Does uniformity in the torus sides survive?** Yes. Nothing in the argument depends on the sides beyond
  min side ≥ M: the entropy bound is per site, the box is found by pigeonhole, the patch by a second
  pigeonhole, and translation invariance of the *unconditioned* law moves it. The theorem is a statement
  about the mixture over sectors. Two caveats that are scope, not errors: (i) it gives no control of the
  law conditioned on a sector whose weight is below the TV bound; (ii) convergence requires k⁴ ≪ M, and for
  k comparable to M it is false (U(1) missing constant mode: checked, `linalg_checks.py` part F).

### 3. Face exponential moment (scale §1)

Correct, for every compact G, every faithful representation, all periods ≥ 2 with no parity condition.

- **Positivity.** exp(−b·s) = e^{−b}·exp((b/2d)(χ + χ̄)); powers of χ + χ̄ are characters of tensor powers,
  hence non-negative combinations of irreducible characters; convolution by such a class function is positive
  semidefinite on L²(G). The product over links (different b allowed) commutes with the gauge-averaging
  projection because the kernels are class functions, so K = (⊗ convolutions)·Π_gauge is a product of
  commuting positive operators; sandwiching by the spatial half-weights keeps positivity. Disconnected G
  causes no problem.
- **Two cases.** Face containing the axis: A is the transfer step with halved temporal couplings on the
  marked links. Face transverse to the axis: Z_f = Tr(g·T^L) = Tr(A·T^{L−1}) with A = T^{1/2}gT^{1/2} ≥ 0 and
  Tr A^L = Tr (gT)^L. In both cases previously created copies stay in one slab or one slice of the next axis.
- **Schatten–Hölder.** Tr(A·T^{L−1}) ≤ ‖A‖_L·‖T‖_L^{L−1} for positive A, T; continuous kernels on a compact
  space are Hilbert–Schmidt, T^{1/2} ∈ S₄, so all traces exist for L ≥ 2. No reflection, hence no parity.
- **After four axes** the numerator has every translate of f at half coupling and is ≤ Z(β/2) because all
  plaquette costs are non-negative.
- **Partition ratio.** Z(β) ≥ e^{−CV}β^{−h(3V+1)/2} (global tree, 3V + 1 free links in β^{−1/2} balls);
  Z(β/2) ≤ (Cβ^{−h/2})^{3V(1−1/L)} (gauge away the non-wrapping links of one axis, keep the 3V(1 − 1/L)
  non-wrapping mixed plaquettes, integrate chains from the end using ∫e^{−bs} ≤ Cb^{−h/2}, which holds
  because faithfulness isolates the minimum of s). The ratio to the power 1/V is ≤ C·β^{(h/2)(3/L+1/V)} ≤ C′
  when L ≥ log β. This is the other use of M ≥ log β.
- Monte Carlo: ⟨exp(βs_f/2)⟩ = 1.5828, 1.5470, 1.5417, 1.5395 for SU(2) at β = 4, 16, 64, 256 on 4⁴, against
  the Gaussian value (4/3)^{3/2} = 1.5396; consistent with a uniform bound.

### 4. Lie-algebra coordinates, Haar Jacobian, cubic remainder, exponents

- **Coordinates.** Tree gauge leaves product Haar on chords; on the good event chords are in the chart and
  Haar is j(a)da with |log j(a) − log j(0)| ≤ C|a|. The scaled Gaussian prefactor is (j₀β^{−h/2})^{m_B}.
  J_B is tree independent because linear tree changes are unimodular (integer matrix with integer inverse).
- **Remainder.** U_f − 1 = (d₁a)_f + O(A_f²), hence |s_f − ½|(d₁a)_f|²| ≤ C(|(d₁a)_f|A_f² + A_f⁴) (scale (5)),
  or the cruder O(A_f³) (local (5)). Correct.
- **Exponent 1/32.** In the local proof the remainder is bounded pointwise on G_B with chords of size
  M²β^{−5/12}: β·(M²β^{−5/12})³ = M⁶β^{−1/4} per face, required ≤ 1/M, i.e. M ≤ β^{1/28}. Removing the
  conditioning needs M⁴β^{−1/6}log β ≤ sqrt(log β/M), i.e. M ≲ β^{1/27}. The Gaussian cutoff and the bad
  integral need M⁴ log β ≪ β^{1/6}. So 1/32 is a safe round exponent below the binding 1/28 and 1/27; the
  text's "the powers are conservative" is accurate.
- **Exponent 1/6.** In the scale proof the remainder is bounded in expectation. With an O(M)-diameter tree
  (lower bound) or the ordered tree (actual measure) chords have L⁴ norm ≤ CM/√β (Gaussian: variance
  ≤ ‖j‖₁²·max|Δ₁^{−1}| ≤ CM²; actual measure: product of O(M) plaquette conjugates, Minkowski and (3)), and
  the curl has L² norm ≤ C/√β. Cauchy–Schwarz gives β·E|s_f − ½|da|²| ≤ C(M²/√β + M⁴/β). Requiring ≤ C/M
  gives M³ ≤ √β, exactly 1/6. The same threshold appears in (10) (kM⁴/β ≤ 1/M with k ≤ M). §5 needs only
  M·k⁶(log β)^{3/2}/√β ≤ β^{−1/12}(log β)^{3/2} → 0. The claimed range is supported by the error terms.
  The threshold is an artefact of taking absolute values of a cubic term; it is not claimed to be optimal.
- **Local readings without changing the global tree (scale (8)).** ã = a + (a′ − b′) on local chords only.
  Verified: the global tree inside a cube away from the lower plane of the last coordinate consists of
  last-direction bonds, all of which are in the local ordered tree, so ã stays in the global tree slice;
  a − b′ is a vertex gradient on the cube, so the linear local readings of ã are exactly the nonlinear
  local logs a′; with the local tree variables held fixed each chord map is a two-sided group translation
  in exponential coordinates followed by a shift depending only on fixed variables, so the map is triangular,
  injective on G_B, with Jacobian Π j(a_e)/j(a′_e). (9) follows from ‖h − 1‖₄ ≤ CkM/√β and ‖U_f − 1‖₄ ≤ C/√β.
  (10): interior faces M²/√β + M⁴/β, boundary faces (fraction 1/k) kM²/√β + k²M⁴/β. Correct.
- **Arbitrary patch tree (scale §5).** A purely Gaussian comparison: push N(0,Σ) on S_D^{ex} through the
  nonlinear tree change and compare with the linear one. I re-derived (13) (the k³ bound uses a simple
  cycle of ℓ² norm ≤ k² and the least-norm filling), the log error k¹⁰η², the curl difference k⁶η²√β, the
  exponent change k¹⁰βη³ and the Jacobian k⁷η, and the final TV accounting (ε + N(Ψ(E)^c) ≤ 2ε + Cβ^{−5}).
  Correct, and uniform in the tree.

### 5. Uniformity in the tree and in k; class of groups

- **Tree.** Local proof: the corridor tree contains a translated copy of any prescribed patch tree in each
  full cell; its diameter is O(M) + k⁴ = O(M) because k⁴ ≤ M is already assumed (otherwise the bound is
  trivial). Scale proof: §§1–4 use the ordered tree, §5 transfers to any tree at cost C(k⁴/M + β^{−5}) with
  constants independent of the tree. Monte Carlo with three trees on the 2⁴ cube (ordered, Gray-code
  Hamiltonian path, random) shows the same limit, with tree-dependent O(1/β) corrections (worst whitened
  eigenvalue excess ≈ 5/β, 8.5/β, 4.3/β), as expected from longer cycles.
- **k.** All constants in (8)–(10) are independent of k; the number of patches is ≥ c·v_B/k⁴.
- **Groups.** I found no step that needs connectedness, simplicity or simple connectedness. Faithfulness is
  used for the isolated minimum of s and positive-definiteness of the inner product on the Lie algebra;
  the chart and the Gaussian reference are invariant under all of G; characters are used for all of G.
  Non-identity components and non-trivial holonomies appear only on cut links or as torus holonomies and
  are never treated as small variables.
- **U(1).** The theorem holds with large room. Chord angles are exact sums of plaquette angles mod 2π, the
  plaquette field is Gaussian up to quartic corrections of relative size 1/β and monopoles of density
  e^{−cβ}; flux sectors are either suppressed by e^{−2π²β n² L₃L₄/(L₁L₂)} or, on very asymmetric tori,
  contribute a background of scaled size ≤ 2π/(M·L) per face. In the Monte Carlo the whitened covariance
  spectrum for U(1) is identical for the three trees (to all printed digits), as it must be for an abelian
  group where the tree change is linear and unimodular — an independent check of the code.

### 6. Relation to Chatterjee and Brennecke

- **Chatterjee, arXiv:1602.01222v6 (opened).** Theorem 2.1: for U(N), d ≥ 2, on the *free-boundary* box
  B_n = {0,…,n−1}^d, the free energy per site F(B_n,g₀) satisfies, as n → ∞ and g₀ → 0 independently,
  F − ½(d − 1 − d/n + 1/n^d)N² log g₀² → (d − 1)·log(Π_{j<N} j!/(2π)^{N/2}) + N²K_d, with K_d the limit of
  −log det(M_n⁰)/(2n^d) for the axial-gauge Maxwell form. §9 is axial gauge fixing (Proposition 9.1–9.2,
  Lemma 9.3: gauge-fixed non-tree links are independent Haar; Corollary 9.4). §10 is an upper bound on Z
  restricted to near-identity configurations (Theorem 10.1) via Lemma 10.2, ‖I − U(x,y)‖ ≤ (2|x|₁S)^{1/2}
  (a strip bound in axial gauge). §8 proves βS ≤ Cn^d log β with high probability from the lower bound on Z.
- **What the two project files share with it.** Box decomposition with non-negative plaquette costs; tree
  gauge with product Haar on chords; strip control of gauge-fixed links; comparison with a Gaussian with the
  linearized quadratic form; the bound βE S ≤ −log Z.
- **What goes beyond it.** (a) The conclusion is about the *law* of local gauge-fixed variables in total
  variation with a rate; Chatterjee's theorem is a statement about log Z with o(n^d) error, and "behaves like
  a Gaussian process at small scales" appears there as the heuristic behind the proof, not as a theorem.
  (b) The mechanism that converts a free-energy comparison of relative precision 1/M into a local TV
  statement: relative entropy against a product of open boxes, the uniform exact-form extension (8), the
  marginal entropy inequality (9), the boundary-trace bound (10). (c) Periodic boundary conditions with
  arbitrary aspect ratios and all sectors. (d) General compact matrix groups (Chatterjee's explicit constant
  uses U(N) Selberg-type integrals; here only the Haar density at the identity is needed). (e) The
  parity-free exponential moment, the exact cancellation of the cut-link logarithm, and the change of
  variables for local readings, which raise the scale to β^{1/6}. The citation in `maxwell-local.md`
  ("follows Chatterjee, Theorem 2.1 and §§9–10 for U(N)") is accurate and not an overclaim.
- **Brennecke, arXiv:2511.07297 (opened).** It exists: "On the Leading Order Term of the Lattice Yang-Mills
  Free Energy", Christian Brennecke, v1 10 Nov 2025, v2 9 Jun 2026. Theorem 1 restates Chatterjee's theorem;
  Theorem 2 proves K_d = lim −(1/2n^d)·tr log(Π Q_d Π) and the explicit formula
  K_d = −((d − 2)/2)·∫_{[0,1]^d} log(Σ_k 2(1 − cos 2πx_k)) dx, by comparing the axial boundary condition with
  the periodic one. It concerns the Maxwell free-energy constant only; nothing about local laws. The phrase
  "See also Brennecke for the Gaussian free energy" is accurate. One internal review cites a journal version
  (DOI 10.1007/s10955-026-03649-4, "published 24 June 2026"); I did not verify that.
- **Other prior art.** Verified to exist (abstract pages): Carlen–Cordero-Erausquin arXiv:0710.0870;
  Barthe–Cordero-Erausquin–Ledoux–Maurey arXiv:0907.2858; Faria da Veiga–O'Carroll arXiv:2205.07376 (U(N),
  multi-reflection bounds on a generating function of scaled plaquette fields). Found by web search, not
  opened: Chatterjee arXiv:2401.10507 (SU(2) Yang–Mills–Higgs, massive Gaussian scaling limit after unitary
  gauge fixing) and Rajasekaran–Yakir–Zhou arXiv:2603.24555 (extension to compact connected G). From memory,
  unverified: Gross (1983) and Driver (1987) on convergence of U(1) lattice gauge theory to the free field;
  Bałaban's small-field analysis. A web search did not turn up a pure-gauge, non-abelian, growing-patch TV
  statement of this form; that is a limited search, not a novelty finding.

### 7. Numerical evidence

Numerical evidence only; none of it is in the theorem's asymptotic regime.

- `linalg_checks.py`: trace identity on five boxes; diag P = 1/2; spectrum of res_D P res_D* on S_D^{ex} for
  k = 2..5; P_B − res_B P res_B* ≥ 0 with the predicted trace; eigenvalue bounds for R_iR_i* at four patch
  positions; boundary Gram matrix integral and positive definite with Schur ≥ Gram and log det Gram > 0 on
  three boxes; sampled diagonal entries of Δ₁^{−1} ≤ 0.2903 up to side 32; U(1) missing-mode variance to
  8 digits.
- `entropy_check.py`: inequality (9) on Gaussian tests with sharp constant 1.38275.
- `mc_patch.py`: heat-bath + overrelaxation Monte Carlo of the full periodic Wilson measure for SU(2) and
  U(1) on 4⁴ and 6⁴ tori, measuring the 17 tree-gauged scaled chord logs on every translate of the 2⁴ cube
  for three trees.

| Group, L, β | β⟨s_f⟩ (h/4) | rel. Frobenius error of chord covariance vs Z⁴ Maxwell (ordered / Gray path / random tree) | β·(largest whitened eigenvalue − 1) | ⟨\|X\|⁴⟩/⟨\|X\|²⟩² (Gaussian) |
| --- | --- | --- | --- | --- |
| SU(2), 4, 4 | 0.7994(9) (0.75) | 0.104 / 0.124 / 0.089 | 6.8 / 11.4 / 6.1 | 1.7002(8) (1.6667) |
| SU(2), 4, 16 | 0.7587(4) | 0.020 / 0.022 / 0.016 | 5.3 / 8.8 / 4.5 | 1.6741(7) |
| SU(2), 4, 64 | 0.7522(5) | 0.0056 / 0.0053 / 0.0043 | 5.2 / 8.5 / 4.4 | 1.6696(4) |
| SU(2), 4, 256 | 0.7499(5) | 0.0029 / 0.0032 / 0.0025 | 5.6 / 8.4 / 4.0 | 1.6674(4) |
| SU(2), 6, 64 | 0.7523(2) | 0.0050 / 0.0049 / 0.0039 | 5.0 / 8.5 / 4.3 | 1.6688(3) |
| SU(2), 6, 256 | 0.7503(3) | 0.0017 / 0.0017 / 0.0012 | 4.5 / 8.6 / 4.1 | 1.6671(3) |
| U(1), 4, 16 | 0.2509(3) (0.25) | 0.014 / 0.010 / 0.013 | 0.4 | 3.013(3) (3) |
| U(1), 4, 64 | 0.2494(5) | 0.0048 / 0.0027 / 0.0037 | 0.7 | 3.001(1) |
| U(1), 6, 64 | 0.2503(2) | 0.0037 / 0.0052 / 0.0036 | 0.6 | 3.004(2) |

Reading: the covariance of the scaled tree-gauged chord logs converges to the Maxwell prediction with the
stated normalization; the deviation is O(1/β) with a tree-dependent constant; at β = 256 it is at the level
of the statistical error (rms z-score 1.0–1.9). The 4⁴ and 6⁴ results agree, so no finite-size effect is
visible at this precision (the expected (k/L)⁴ effect is below it). Only second and one fourth moment were
tested; odd cumulants of order β^{−1/2} were not measured.

## Result-by-result

### UV, original estimate (`ym/proofs/maxwell-local.md`)

- **Statement as I understand it.** As in the table and in Q1.
- **Statement-first attempt.** See above; plausible, proof sketch matched.
- **Step-by-step check.**
  - §1, (2) first inequality: exact identity plus S_× ≥ 0. OK.
  - §1, E_μ s_f ≤ C log β/β: Z ≥ (cβ^{−h/2})^{4V}e^{−48V}, D(μ‖Haar) ≥ 0, translation invariance per
    orientation. OK.
  - §1, (3): filling of area O(M²) by sorting; u zero on the tree gives |u_e| ≤ CM²·max|d₁u|. OK.
  - §1, (4): Markov and union bound over O(M⁴) faces; the bad integral is ≤ e^{−β^{1/6}/2}. OK.
  - §1, (5): |R_B| ≤ Cv_B(M⁶β^{−1/4} + M²β^{−5/12}) ≤ Cv_B/M for M ≤ β^{1/28}. OK.
  - §1, (6): Gaussian cutoff probability ≥ 1/2 from Var(u_e) ≤ CM⁴; J_B ≥ e^{−Cv_B log β}. OK.
  - §1, lower bound on Z: crossing faces contain only cut links and boundary links; ± averaging gives
    cosh ≥ 1; Schur complement eigenvalues in [cM^{−8}, C]; total loss Cv_B(1 + log M)/M + C·V·log β/M. OK.
  - §2, (7): pigeonhole, chain rule on G_B (factor ≤ 2), data processing, bounded log-ratio. OK.
  - §2, corridor tree: corridors are geodesic towards the origin; diameter O(M) + k⁴; ≥ c·v_B/k⁴ full cells;
    chord readings of R_iF are u_e by linear Stokes; conjugation argument. OK.
  - §3, (8): checked in Q2. OK.
  - §4, (9), (10), selection of one patch, two Pinsker inequalities, removal of conditioning
    (CM⁴β^{−1/6}log β ≤ C·sqrt(log β/M) for M ≤ β^{1/32}), translation. OK.
- **Errors / gaps.** None found.
- **Limiting cases.** U(1), disconnected groups, SO(3), symmetric small torus: no contradiction (above).
- **Comparison with internal reviews.** `maxwell-integrated.md` checks the same nine blocks and reaches the
  same conclusions; it also flagged, as I did, that the proof gives a marginal estimate only.
  `maxwell-entropy.md` derived the k⁴ form independently (from a draft with k²⁴) and supplied the U(1)
  obstruction. I found nothing they missed inside this file. Not in the internal reviews: the toron
  heuristic for non-abelian finite-size effects, the remark on low-weight sectors, any numerical check
  (all six reviews state that no numerical or formal verification was done), and an estimate of the
  vacuity threshold.
- **Verdict.** CORRECT. Dependency class A. Substance: a real estimate, of moderate depth. Confidence high:
  every displayed inequality was re-derived; the lemmas (8)–(10) were also checked numerically.

### UV, strengthened range (`ym/proofs/maxwell-scale.md`)

- **Statement.** log β ≤ M ≤ β^{1/6}, TV ≤ C_G·sqrt(k⁴/M), otherwise as above.
- **Step-by-step check.** §1: Q3. §2: boundary tree + interior tree + bridge has diameter O(M); every edge
  with both endpoints on the boundary lies in the boundary complex for sides ≥ 3 (checked by enumeration);
  Schur ≥ boundary Gram, integral and positive definite, so the determinant ratio is ≥ 1 (checked on three
  boxes); Var(u_e) = ⟨j, Δ₁^{−1}j⟩ ≤ CM² with bounded entries of Δ₁^{−1} (diagonal ≤ 0.2903 numerically);
  Jensen with a product reference whose interior part is symmetric, so the cross term has mean zero; cut
  balls give exactly −(h/2)q·log β − Cq; (6). All OK. §3: Q4. §4: Q2. §5: Q4.
- **Errors / gaps.** None found. Minor presentation issues:
  1. §3 does not say explicitly that a′ is computed from the globally gauge-fixed links (it is, and the
     intrinsic reading differs by the conjugation handled in §4).
  2. In (12) the reference is Haar restricted to G_B without renormalization (or with a cemetery state);
     this is only implicit. The binary-splitting bound p·D(μ^G‖λ) ≤ D(μ‖λ) + log 2 is correct as used.
  3. "by (3)" and "by (1)" are used as shorthand for "by the L^p bounds from (3)" and "since M³ ≤ √β".
  4. (13) states max|u_e| ≤ Ck·sqrt(log β) where the strip argument gives sqrt(k·log β); harmless.
  5. C_G and the threshold β₀ are not explicit; "sufficiently large β" should be stated as depending on G
     and the representation only (it does).
  6. The theorem depends on §§3–4 of `maxwell-local.md`; the two files should be read as one proof.
- **Comparison with internal reviews.** `maxwell-sixth.md` re-derives every section, including the Jacobian
  identity j(a′_e)|det D ã_e| = j(a_e), the interface count and §5; it agrees with my check on all points
  and caught the same implicit conventions (items 1–2). `maxwell-integrated.md` contains the first version
  of §§1–2 and 4 (with exponent 1/10). I found nothing they missed.
- **Verdict.** CORRECT with MINOR PRESENTATION ISSUES. Class A. Confidence medium–high: all steps
  re-derived, but the argument is long, has many simultaneous scales, and is not formalized.

### Quarter-power statements (in `ym/reviews/`)

- `reviews/maxwell-scale.md` claims TV ≤ C·sqrt(k⁴ log β/M) up to M ≤ β^{1/4}. I checked: the mixed
  site/bond-seam reflection positivity (kernel positivity is the same transfer-kernel argument);
  W_r² ≤ W_{2r} for thin rectangles and hence E‖1 − U_{1×r}‖² ≤ Cr/β; the resulting axial-gauge second
  moment E|a_e|² ≤ CM; the partition bound (D) with mean errors tM + t²M² + t√M; the entropy identity
  (F)–(H) and its signs; and the power counting of the collar estimate and of (Q), including that the
  first-order term t⟨F,KQ(F)⟩ vanishes by central symmetry. I did not re-derive the collar Jacobian bound or
  the expansion (P) line by line. Verdict: NO ERROR FOUND (partially examined), confidence medium–low.
- `reviews/maxwell-quarter-audit.md` Part II (log-free, M ≤ β^{1/4}): read, NOT EXAMINED.
- The ledger describes these accurately ("passed review", "separate"), but both rest on same-family review
  only and one of them lives solely in a review file.

## Things the project claims that the proofs do not support

I found no unsupported mathematical claim in the two primary files or in ledger row UV. Points a reader
should not over-read:

1. **Asymptotic only.** No constant is computed. The bound is non-trivial only when M > C_G²k⁴ ≥ 16C_G² and
   β ≥ M⁶; with any realistic C_G this means β far beyond 10¹⁰. The result has no quantitative content at
   couplings where lattice computations are done.
2. **Microscopic.** Under logarithmic running of β in the inverse lattice spacing, k ≤ β^{1/24} is a patch
   of vanishing physical size. The files say so explicitly and draw no mass-gap conclusion; `STATUS.md`
   line 33 uses the result only for a negative statement about a variational strategy at range
   R = o(β^{1/24}), which matches the proved range.
3. **Marginal statement.** A TV bound ε on a marginal gives no control after conditioning on events of
   probability ≲ ε (rare sectors, boundary data), no joint statement for patches with independent root
   frames, and no statement for redundant coordinates (e.g. logs of U, V and UV together). The internal
   reviews say the same.
4. **"November trajectory" sentence** in `maxwell-local.md` (one may take M = ⌊β^{1/32}⌋ at any fixed
   physical rectangle) is an application that needs the lattice sides to exceed β^{1/32} along that
   trajectory. That is a property of the external construction (class C) and was not checked in this track.
   The theorem itself is class A.
5. **Rate.** sqrt(k⁴/M) is far from the expected truth ((k/M)⁴ finite-size effects plus β^{−1/2}·poly(k));
   the exponents 1/32, 1/6 and 1/4 are artefacts of the method. The files claim neither sharpness nor
   priority.
6. **Process.** Several "review" files contain new primary claims (β^{1/10}, β^{1/4}, log-free β^{1/4}) that
   were then audited by the same model family. For the two primary files my independent check agrees with
   those audits; for the quarter-power claims an independent line-by-line check is still missing.

Dependents of this result (unaffected, since no failure was found): `ym/proofs/trial.md`,
`ym/proofs/extensive.md` (uses scale (4), (6) and the local trace calculation),
`ym/proofs/wilson-interior-entropy.md`, `ym/proofs/wilson-centered.md`, `STATUS.md` line 33.

## Scripts run (commands + outputs)

All under `ym/external-review/fable/scripts/M5a/`, system `python3` (numpy 1.26.4), single thread, run from
that directory with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`. Full outputs are stored next to the scripts
(`linalg_checks.out`, `entropy_check.out`, `mc_patch.out`).

A first attempt at `linalg_checks.py` with a 6⁴ box reached 1.9 GB resident memory and was killed; the box
was reduced to 5⁴ and the SVD replaced by an eigen-decomposition. A first Monte Carlo pass used a
per-configuration ratio for the fourth-moment statistic, which is biased by O(1/sites) (it gave 2.973 for
U(1) on 4⁴); the estimator was changed to a ratio of block means and everything was rerun with the same
seeds. The numbers below are from the final scripts.

### `python3 linalg_checks.py 32`

```
== A. trace identity for open boxes
  n=(2, 2, 2, 2): chords m_B=17 rank d1=17 faces=24 lhs=5.0 rhs=5.0 ok=True
  n=(3, 3, 3, 3): chords m_B=136 rank d1=136 faces=216 lhs=28.0 rhs=28.0 ok=True
  n=(3, 4, 5, 2): chords m_B=207 rank d1=207 faces=329 lhs=42.5 rhs=42.5 ok=True
  n=(4, 4, 4, 4): chords m_B=513 rank d1=513 faces=864 lhs=81.0 rhs=81.0 ok=True
  n=(5, 3, 4, 6): chords m_B=739 rank d1=739 faces=1253 lhs=112.5 rhs=112.5 ok=True
-- building P table from N=32 torus (proxy for Z^4), |dx|<= 6
== B. restriction estimate (8) for the infinite lattice: spectrum of res_D P res_D^* on S_D^ex
  k=2: dim S_D^ex=17 faces=24 diag(P) in [0.500000,0.500000] leak outside exact space=4.86e-16  eig min=0.65767 max=0.76435
  k=3: dim S_D^ex=136 faces=216 diag(P) in [0.500000,0.500000] leak outside exact space=9.99e-16  eig min=0.56992 max=1.00000
  k=4: dim S_D^ex=513 faces=864 diag(P) in [0.500000,0.500000] leak outside exact space=1.11e-15  eig min=0.50912 max=1.00000
  k=5: dim S_D^ex=1376 faces=2400 diag(P) in [0.500000,0.500000] leak outside exact space=2.33e-15  eig min=0.46653 max=1.00000
== B'/C. open box B and patches: Sigma_i=R_i R_i^*, and P_B - res_B P res_B^* >= 0
  B=(5, 5, 5, 5): m_B=1376 min eig(P_B - res P res^*)=-7.20e-15  trace=176.00114 formula=176.00000
    k=2 offset=(0, 0, 0, 0): eig(R R^*) in [0.72295,1.00000] ... min eig(Sigma_i-Sigma_inf)=1.4e-02 tr=2.3938  KL(N(0,Sigma_i)||N(0,Sigma_inf))/color=0.2040
    k=2 offset=(1, 1, 1, 1): eig(R R^*) in [0.66761,0.76615] ... min eig(Sigma_i-Sigma_inf)=9.2e-04 tr=0.0979  KL(...)/color=0.0005
    k=2 offset=(0, 2, 1, 1): eig(R R^*) in [0.67925,0.83227] ... min eig(Sigma_i-Sigma_inf)=1.4e-03 tr=0.6357  KL(...)/color=0.0265
    k=3 offset=(0, 0, 0, 0): eig(R R^*) in [0.62280,1.00000] ... min eig(Sigma_i-Sigma_inf)=-2.3e-15 tr=13.5149  KL(...)/color=1.0613
    k=3 offset=(1, 1, 1, 1): eig(R R^*) in [0.61499,1.00000] ... min eig(Sigma_i-Sigma_inf)=-1.6e-15 tr=1.0348  KL(...)/color=0.0157
  B=(6, 5, 5, 4): m_B=1311 min eig(P_B - res P res^*)=-6.54e-15  trace=171.50109 formula=171.50000
== D. boundary Schur complement vs boundary Gram matrix (maxwell-scale section 2)
  n=(3, 3, 3, 3): edges w/ both endpoints on bdry all in bdry complex: True;  #bdry chords=129 #interior chords=7
     min eig Gram_bdry=0.0472 (integer matrix: True) logdet Gram=102.988 logdet Schur=109.972 min eig(Schur-Gram)=-1.20e-15
  n=(4, 4, 4, 4): edges w/ both endpoints on bdry all in bdry complex: True;  #bdry chords=433 #interior chords=80
     min eig Gram_bdry=0.0158 (integer matrix: True) logdet Gram=355.625 logdet Schur=394.207 min eig(Schur-Gram)=-2.29e-15
  n=(4, 3, 5, 3): edges w/ both endpoints on bdry all in bdry complex: True;  #bdry chords=305 #interior chords=35
     min eig Gram_bdry=0.0236 (integer matrix: True) logdet Gram=248.898 logdet Schur=272.521 min eig(Schur-Gram)=-2.32e-15
== E. diagonal of open-box edge Hodge Green function Delta_1^{-1} (direction-0 edges)
  n=4: 0.27155   n=8: 0.28559   n=16: 0.28934   n=24: 0.29005   n=32: 0.29029   (max sampled diagonal entry)
== F. variance of unit-norm patch average of F_01 on the periodic M-torus (exact part only)
  M=8 k=3: var=0.49804688  claimed (1-(k-1)^4/M^4)/2=0.49804688
  M=8 k=5: var=0.46875000  claimed 0.46875000
  M=12 k=4: var=0.49804687  claimed 0.49804688
  M=12 k=7: var=0.46875000  claimed 0.46875000
  M=16 k=5: var=0.49804688  claimed 0.49804688
```

(This is an excerpt: lines with "..." omit the "leak" column and shorten the KL label, a few patch offsets
and the per-patch lines of the third box are left out, and block E is condensed onto one line; the complete
output is in `linalg_checks.out`. The trace differs from the formula by 0.0011 = ½·2400/32⁴, the zero-mode
error of the N = 32 proxy. Block E samples three edge positions and two transverse positions per box, not
every diagonal entry.)

### `python3 entropy_check.py`

```
dim S_B^ex = 513; patches = 16; min eig Sigma_i over patches = 0.72320 (1/c = 1.3827)
frame constant || sum W_i^* W_i || = 1.38275;  || sum R_i^* R_i || = 1.00000 (<= 1 by disjoint faces)
  mean shift 0.01 along top frame vector    D(rho||gamma)=0.00005  sum of marginal D=0.00007  ratio=1.38275
  mean shift 1.0 along top frame vector     D(rho||gamma)=0.50000  sum of marginal D=0.69137  ratio=1.38275
  variance inflation 1+10.0 along top frame vector  D=3.80105  sum=2.07360  ratio=0.54553
  random covariance #2                      D=3150.42710  sum=1640.27126  ratio=0.52065
  ... (24 tests in all)
max ratio over tests = 1.38275  <=  frame constant 1.38275: True
```

(Excerpt with shortened labels; the complete output is in `entropy_check.out`.)

### `python3 mc_patch.py GROUP L BETA NITER SEED`

Nine runs: `su2 4 4 2000 11`, `su2 4 16 2000 12`, `su2 4 64 2000 13`, `su2 4 256 2000 14`,
`su2 6 64 1000 15`, `su2 6 256 1000 16`, `u1 4 16 2000 21`, `u1 4 64 2000 22`, `u1 6 64 1000 23`
(one iteration = 1 heat-bath + 2 overrelaxation sweeps; cold start; ≥ 200 thermalization iterations;
10 blocks for errors). Representative verbatim output (SU(2), L = 6, β = 256):

```
beta*<s_f> = 0.75028 +- 0.00026   (Maxwell prediction h/4 = 0.7500)
<exp(beta s_f/2)> = 1.53980 +- 0.00026   (Gaussian value (4/3)^(h/2) = 1.53960)
tree=ordered   vs Z^4 Maxwell : rel Frobenius err=0.0017  whitened eig in [0.9979,1.0177]  beta*(max-1)=4.54  Gaussian KL/color=0.00019  rms z-score=1.17
tree=ordered   vs exact part on 6^4 torus : rel Frobenius err=0.0019  whitened eig in [0.9989,1.0186]  beta*(max-1)=4.77  Gaussian KL/color=0.00022  rms z-score=1.19
   diag MC   min/max = 0.5001/1.0448;  diag Z^4 prediction min/max = 0.5000/1.0444;  max stat err on diag = 0.0010
   <|X_e|^4>/<|X_e|^2>^2 averaged over chords = 1.6671 +- 0.0003   (Gaussian value 1.6667)
tree=gray-path vs Z^4 Maxwell : rel Frobenius err=0.0017  whitened eig in [0.9963,1.0335]  beta*(max-1)=8.58  Gaussian KL/color=0.00045  rms z-score=1.92
tree=random    vs Z^4 Maxwell : rel Frobenius err=0.0012  whitened eig in [0.9973,1.0158]  beta*(max-1)=4.05  Gaussian KL/color=0.00019  rms z-score=1.03
```

The other eight runs are summarized in the table under Q7; all lines are in `mc_patch.out`.
"Gaussian KL/color" is the divergence between centered Gaussians with the measured and predicted
covariances, a covariance diagnostic only, not an estimate of the TV distance of the actual laws.

## Coverage limits

- The two primary proofs were checked by hand at referee level. Nothing was formalized; constants were not
  computed; the regularity steps of the Ornstein–Uhlenbeck argument for (9) were accepted as the standard
  argument for a known inequality.
- The uniform lower bound c in (8) was verified analytically; numerically only for k ≤ 5, where it is
  still decreasing.
- The quarter-power claims were examined only partially (see their section); the log-free quarter-power
  refinement and the qualitative fixed-patch derivation were read but not checked.
- The Monte Carlo is far outside the theorem's regime (k = 2, L ≤ 6, β ≤ 256), tests second moments and one
  fourth-moment ratio only, and uses 10 blocks for errors with no autocorrelation analysis. It supports the
  limit object, its normalization, tree independence of the limit and O(1/β) covariance corrections;
  it does not test the rate sqrt(k⁴/M) or uniformity in the torus sides.
- The toron estimate of non-abelian finite-size effects is a heuristic of mine and is not verified.
- Chatterjee's paper was read in §§2, 4, 8–10 only; lemma numbers in §§14–16 quoted by the internal reviews
  were not checked. Brennecke's journal publication and DOI were not checked. Two papers found by search
  (arXiv:2401.10507, arXiv:2603.24555) were not opened.
- The claim about the "November trajectory" and all downstream uses of the result were outside this track.
