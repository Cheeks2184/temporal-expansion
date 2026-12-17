# Claim inventory

Reviewed checkpoint: `research/yang-mills` at `c9669cc763c3d613305dfeec9759d7e3b05e153e`
(16 December 2026, 23:45 −0600). The checkpoint holds 36 derivations in
`ym/proofs/`, 138 files in `ym/reviews/`, 13 scripts in `ym/experiments/`,
7 Lean files in `ym/formal/` and a claim ledger in `ym/LEDGER.md`.

This inventory lists every substantive mathematical claim I could identify,
with its hypotheses, conclusion, dependencies and scope. Verdicts on
correctness are in [MATHEMATICAL-AUDIT.md](MATHEMATICAL-AUDIT.md); novelty is
in [NOVELTY-REVIEW.md](NOVELTY-REVIEW.md).

## Conventions

**IDs.** I use the project's ledger IDs. The ledger uses `TF` twice; I write
**TF-s** for the stress-tensor tail row and **TF-t** for the thermal-fidelity
row. `wilson-boundary.md` has no ledger ID; I call it **WB**.

**Type.**
- *Primary*: a new estimate or implication with real content.
- *Supporting*: a lemma used by a primary result.
- *Reformulation*: an implication whose hypothesis is as strong as its conclusion, or nearly so.
- *Known*: a standard fact re-derived.
- *Counterexample*: a negative result.

**Dependency class.**
- **A**: holds for the bare lattice theory or as pure mathematics, with no external construction.
- **B**: holds under explicitly stated general hypotheses (for example the Wightman axioms plus a stress tensor that generates translations).
- **C**: requires the specific 2026 external construction (OpenAI's 4 November Lean submission), which is officially unassessed.
- **D**: rests on a hypothesis that nobody has established.

A conditional reduction typically has two classes: one for the implication and
one for its open hypothesis.

**Notation.** β is the bare inverse coupling of the Wilson action
`exp(−β Σ_p (1 − Re Tr U_p / d))`. G is a compact matrix group; "sc" means
connected and simply connected. X is the effective inverse coupling at a
blocked ("retained") level. D_N is the number of lattice sites per reference
length ℓ₀ at cutoff level N. "Physical gap" means the infimum of the spectrum
of the reconstructed Hamiltonian above the vacuum.

## 1. Unconditional results on the bare Wilson lattice theory (class A)

These are the only theorems in the branch that assert something about an actual
Wilson measure without an open hypothesis. All concern lattice scales that
shrink to zero in physical units along an asymptotically free trajectory.

| ID | Where | Type | Hypotheses | Conclusion | Depends on |
| --- | --- | --- | --- | --- | --- |
| DF | `proofs/plaquette-healing.md` | Supporting | G sc; periodic 4D lattice; union of boxes of side in [R,2R], R = ⌈A/√t⌉; interface plaquette chords ≤ ct | The union can be refilled, interface links fixed, with all plaquette chords ≤ t/2; changes stay within distance O(t^{-1/2}) of the defect set | π₀, π₁, π₂ of G trivial |
| WF | `proofs/wilson-filling.md` | **Primary** | G sc; any link field; 1 ≤ w ≤ R; A = action in the annulus B_{R+w} minus the interior of B_R | (1) Some box between B_R and B_{R+w} can be refilled, boundary links fixed, at action ≤ C min{H, H^{3/4}}, H = (R/w)² A. (2) E(B_R) ≤ C(1 + 𝔡(B_{2R})), 𝔡 the largest available action decrease. (3) Decay E(B_r) ≤ C(r/R)^σ(1+𝔡) + C𝔡. Corollary: every field on Z⁴ that no finite modification improves is flat | DF §§2–3 |
| WF-q | `reviews/wilson-quotient-ground-audit.md` | Counterexample | G = sc group modulo a nontrivial finite central subgroup, faithful action downstairs | Nonflat absolute ground states exist; WF and WM fail without simple connectivity | — |
| WC | `proofs/wilson-curvature.md` | **Primary** | Any compact matrix group; E(B_{8R}) ≤ ε | Central plaquette chord ≤ C R^{-2} √E(B_{8R}) + C Σ_{dyadic r ≤ R} r^{-2}(E(B_{8r}) + √𝔡(B_{8r})). Equations (4), (6), (7), (8) are used downstream | Lattice Sobolev inequality, covariant Green function, Kato inequality |
| WB | `proofs/wilson-boundary.md` | Supporting, superseded by WM | G sc; arbitrary exterior; β ≥ β₀; C(log β)^{3/2}/√β ≤ t ≤ 2; R ≥ C t^{-1/2} | P(chord > t) ≤ C e^{−cβt²}, with a matching lower bound; the collar power 1/2 cannot be improved | WF, WC |
| WM | `proofs/wilson-moments.md` | **Primary** | G sc; box B_n with arbitrary boundary links; β ≥ 2; p ≥ 2 | ‖M(0)‖_{L^p} ≤ C_G(n^{-2} + √(p/β)), M(0) the largest central plaquette chord. Both terms are necessary | WF (1), WC (4),(6),(7); Schwinger–Dyson identity |
| WE | `proofs/wilson-interior-entropy.md` | Supporting | As WM; n ≥ 32 β^{1/4}; blocks of side m = ⌊β^{1/1000}⌋ | β^{-1} Σ_{x∈B_r} (relative entropy density against free-boundary blocks) ≤ C(r/T)^σ for β^{1/5} ≤ r ≤ T | WM, WF |
| MC | `proofs/wilson-centered.md`; "only if" in `reviews/wilson-centered-independent.md` §6 | **Primary** | As WM, stated for simple G, n ≥ 32β^{1/4}, β large | Scaled holonomy logarithms on a fixed central tree converge in total variation to centred lattice Maxwell theory, uniformly in the boundary, if and only if n/β^{1/4} → ∞. Bound: C j^{24} u^{1/3} | WE, WM |
| UV | `proofs/maxwell-local.md`, `proofs/maxwell-scale.md` | **Primary** | Any compact matrix group of positive dimension; periodic torus with all sides ≥ M; log β ≤ M ≤ β^{1/6}; k-cube with k ≤ M/4 | Tree-gauge fluctuation field on the k-cube is within total variation C√(k⁴/M) of lattice Maxwell theory | Chatterjee-type partition-function bounds; Gaussian entropy projection |
| ST | `reviews/wilson-strip-moments.md` | Primary (stated in a review file) | Any periodic 4-torus with sides ≥ 2; 1 ≤ r ≤ N | E‖1 − U_{1×r}‖⁴ ≤ C min(1,(r/β)²); matching lower bound for dim G > 0, β ≥ 1 | Gaussian domination along the transfer direction |
| HT | `reviews/purity-uv-audit.md` §§3–6 | Primary (stated in a review file) | Spatial side s ≥ ⌊β^{1/4}⌋; 2 ≤ q ≤ ⌊β^{1/4}⌋ | log Tr(T/λ₀)^q = Φ(q) + O(q s³ β^{-1/4}); hence ∼ (dim G)π² s³/(45 q³) for 1 ≪ q ≪ β^{1/16} | ST |
| WD | `reviews/thermal-dynamics.md` | Supporting (stated in a review file) | All sides ≥ 4(2b)^{1/3} | ∫_b^{2b} t² K_t du ≤ C V b^{−7/6} for a midpoint action covariance K_t | ST |
| CG | `proofs/covariant-green.md` | **Primary** | Connected compact G; unitary representation ρ with no invariant vector; any Wilson Gibbs state at X = β ≥ 2, any boundary, any killed region | (E‖G_U(x,y)‖^p)^{1/p} ≤ C(1+r)^{-2} exp[−c r √(log(1+p/X)/p)]; same for D G D* | Conditional small-ball estimate (3); random-walk expansion |
| CT | `proofs/covariant-tail.md` | **Primary** | As CG; for the lower bound a stationary state | −log N_X(s) is of order s^{-2} log(1/(Xs)) for Xs small; the lowest Dirichlet eigenvalue in a box of side R is of order √(log log R / log R) almost surely | CG (3); WM §1 for the sharp lower bound |
| BS | `reviews/lsi-claim.md` §§3–4 | Known, plus an incremental lemma (stated in a review file) | Defining SU(n), n ≥ 5; fundamental Wilson action | (i) Parity-free joint exponential-moment bound for selected plaquette actions. (ii) Dirichlet-form spectral gap ≤ C β^{6n²+2} e^{−β m_n/n}. (iii) With four adjacent cubes the bound beats D^{-2} along β ∼ b log D when n ≥ 10 | Classical centre-vortex local minimum |
| EX | `proofs/extensive.md` | **Primary** | Periodic 4D Wilson measure; time-slice link law W; any a.e.-positive density Q whose one-link conditionals have range R; conditions (1) on M, β, R | Affinity ∫√(dW dQ) ≤ exp[−c V₃/(R+1)³] | UV internals; time-replication inequality; planar-curl test |
| LR | `proofs/trial.md` §2; `reviews/mesoscopic-markov.md` | Primary | Mixtures of J components; log β ≤ M ≤ β^{1/6}; all four periods ≥ M; C₀L ≤ k ≤ M^{1/4} | Affinity ≤ C k/T_* + √J e^{−c(k/L)³}; vanishing overlap for R = o(β^{1/24}) | UV headline statement |

## 2. General results in axiomatic quantum field theory (class B)

These hold for any Wightman theory with the stated extra structure. They do not
need the external construction. Their hypotheses are open for Yang–Mills. The
Lean lemma F and the counterexample N are class A.

| ID | Where | Type | Hypotheses | Conclusion |
| --- | --- | --- | --- | --- |
| D | `proofs/stress.md` | **Primary**, but an equivalence up to a factor two | Wightman theory, unique vacuum; energy density T₀₀ local relative to the field algebra; [T₀₀(f⊗c), B]Ω = H BΩ for local words B; T₀₀(g)Ω has no spectral weight at energies in (0,m) | The Hamiltonian has no spectrum in (0, m/2). The factor two is attained by the free massive scalar |
| U | `proofs/shear.md` | Primary corollary of D's method | As D, plus the symmetric conserved tensor | The lower edge m₂ of the zero-momentum T₁₂ correlator obeys d ≤ m₂ ≤ 2d, d the physical edge |
| C | `proofs/stress-power.md` | Known | Positivity, conservation, covariance | r⁶ C(r) is nonincreasing for the centred energy-density correlator; a null contribution is possible |
| TF-s | `reviews/stress-flat.md` | Primary (stated in a review file) | As D | A nonzero massless projection forces at least polynomial spin-two spectral weight near zero mass |
| MH | `reviews/momentum-hole.md` | Known | Wightman fields | A missing timelike momentum of mass M forces the physical edge above M/2 |
| B | `proofs/sphere.md` | Primary, conditional | A normalised third stress moment L(2ⁿt₀) ≤ K 2^{kn} at every doubling scale, and one small value q < 1 | No spectrum below −log q/(2t₀) |
| F | `formal/MassGap/CausalStrip.lean` | Supporting (formal) | Real normed space with a unit vector | The final inequality of D's hyperboloid geometry. Nothing else of D is formalised |
| N | `proofs/finite-stress.md` | Counterexample | Any finite panel of stress correlations; any cap on window-matrix size | Two free-field theories, one gapless and one gapped, with identical data |

## 3. Finite-volume, thermal and purity criteria

Each except NE has a class A lattice inequality and a class C passage to the
continuum Hamiltonian; NE has no lattice bridge. Every hypothesis is open (class D).

| ID | Where | Type | Hypothesis | Conclusion |
| --- | --- | --- | --- | --- |
| P | `proofs/purity.md`; `reviews/purity-short-axis.md` | Primary lattice bootstrap; incremental over 2026 prior art | Tr ρ² ≥ .943 for ρ = Tⁿ/Tr Tⁿ on a (n,2n,2n,2n) box at the tuned coupling, n → ∞ at bounded physical size ℓ | Uniform transfer gap on all larger doubled boxes; physical gap ≥ .0318/ℓ (asymptotic) or .01/ℓ (explicit) in every phase |
| EV | `proofs/trial.md` §1 | Known | Trial state with Poincaré constant C and crossed electric error E, C E ≤ .028 | Purity ≥ .972² = .944784, hence P |
| LP | `proofs/log-period.md`, `proofs/log-packing.md` | Primary | log Tr(T/λ₀)^b = O(L^α), α < 1, at b = ⌈c log(L)/a⌉ | Physical gap ≥ 3(1−α)/(c ℓ₀) |
| TT | `formal/MassGap/Thermal.lean` | Supporting (formal) | Abstract Gram-row and trace hypotheses | The spectral summation step of LP §2 |
| TF-t | `proofs/thermal-fidelity.md` | Reformulation | log(Z_b Z_{2n−b}/Z_n²) ≤ L^{−γ+o(1)} | Physical gap ≥ γ/(c ℓ₀). For a thermally dominant non-degenerate vacuum the hypothesis already contains a uniform finite-volume transfer gap |
| NE | `proofs/local-entropy.md` | Primary, no lattice bridge | Exponential suppression of a local heat pressure at rate m; a bounded local net | Physical gap ≥ m |
| FS | `reviews/bulk-comparison.md` | Counterexample plus a small rescue lemma | Exponential decay of spatial thermodynamic pressure alone | Does not give LP; a strictly positive spin example keeps an area term |
| MI | `reviews/information-pressure.md` | Reformulation | Exponential suppression of the parent log trace per spatial volume; a vanishing small-noise prediction test | Gap at the pressure rate |
| K | `reviews/pressure-route.md` | Reformulation | Local four-slice control plus an estimate against freezing | Gap |

## 4. Reductions conditional on the external construction (class C, hypotheses class D)

"Retained" fields are the blocked lattice fields of the external
renormalisation-group construction at a fixed depth k.

| ID | Where | Type | Content |
| --- | --- | --- | --- |
| S, M, R | `proofs/window.md` | Known machinery applied to the construction | Ordered Euclidean point words are total in each phase; the excited spectrum is nonempty with finite lower edge; a bounded-time positive-definite score test on all words characterises a common gap |
| CQ | `reviews/quotient-vacuum.md` | Known physics re-derived | A complete vacuum for the simply connected group transfers to its connected central quotients; flux-sum density bounds between \|Γ\|^{-6} and \|Γ\|^{6} |
| SL | `proofs/signed-locality.md` | Supporting (class B in substance) | Signed forced expansion with hull-weighted activity norm, positive removal ratios and sparse defects gives exponential localisation of source coefficients |
| CS | `proofs/coarse-shield.md` | Primary, conditional | For sc simple G at fine fixed depth: I(V_A : V_B given the rest) ≤ C X^C Σ_{a∈A} exp(−c d(a,B)/X²), uniformly in parent cutoff and period |
| PA | `proofs/phase-area.md` | Supporting, conditional | Exchanging an interior between two retained samples costs a likelihood ratio with exponential moment ≤ exp(C\|∂A\|); Rényi divergence between time components ≤ C\|∂A\|; sublinear Gaussian concentration would force a trivial tail |
| CL | `proofs/coarse-line.md` | Reformulation | Information per length ≤ e^{−2ms+o(s)} on two strips at cofinal depths implies gap ≥ m/ℓ₀ |
| MS | `reviews/coarse-source.md` | Supporting | Two bounded stress readings can be pushed from any higher level to a fine fixed stop |
| RB | `proofs/retained-band.md` | **Primary structural statement**, conditional | The mixed physical word space embeds isometrically in the limit of retained spaces, and its whole spectral band below g_k = 3D_k/(8X_k²) lies in one fixed retained grid |
| RF | `reviews/retained-converse.md` §§4–5 | Reformulation | Finite absolutely continuous energy multiplicity on a positive-measure subset of the low band implies a gap |
| SG | `proofs/retained-gap.md` | Reformulation | A common one-step contraction rate m for all local time differences in one retained law implies gap ≥ (1/2ℓ₀) min{m, D_k/(4X²)} |
| SE | `formal/MassGap/Retained.lean`, `Band.lean` | Supporting (formal) | A log-convex sequence lemma and a short operator lemma used by SG and RB |
| LD | `proofs/diffusion.md` | Reformulation (hypothesis stronger than the gap) | A uniform one-link log-Sobolev constant at one fine retained level implies a physical gap |
| LO | `proofs/diffusion-limit.md` | Reformulation | Static entropy control on the limiting law, or Poincaré plus an energy price for rare chains, suffices |
| ED | `proofs/entropy-volume.md` | Primary as an equivalence | A log-Sobolev defect that is o(volume) on limiting cubes forces the tight inequality with the same constant |
| SW | `proofs/sweep-propagation.md` | Reformulation | Uniform single-field hypercontractivity for a fixed number of colour sweeps implies exponential spatial decay |
| FB | `reviews/shield-bootstrap.md`, `proofs/block-scale.md` | Reformulation plus a correction note | A replicated exceptional-set price for a robust finite block influence at one physical scale would imply mixing; a fixed microscopic tile test cannot succeed |
| SF | `reviews/specific-fisher.md` | Reformulation (not examined in depth) | Entropy and Fisher densities for fixed perturbations |
| SB | `proofs/star-band.md` | Primary, conditional | SU(n ≥ 5): a subspace of superpolynomial dimension inside the low stochastic spectral projection on which conditional expectation onto the retained field has norm o(1) |

## 5. Counterexamples and negative results

| Where | Refutes |
| --- | --- |
| `proofs/finite-stress.md` (N) | Inference of a gap from any finite panel of stress data |
| `reviews/bounded-window.md`, `reviews/spectral-alternatives.md` | Inference from bounded matrix sizes, exponential fits, isolated probes |
| `reviews/scan-entropy.md` | Static colour-entropy factorisation implies fast systematic scans |
| `reviews/shield-poincare.md` | Stochastic gap plus exponential conditional shielding implies clustering |
| `reviews/retained-spatial.md` §3 | Global reflection positivity across a diagonal on periodic Wilson cubes |
| `reviews/purity-cube.md` | An equal-side purity test for abstract traces |
| `reviews/bulk-comparison.md` (FS) | Pressure decay alone as a comparison principle |
| `proofs/block-scale.md` | Any fixed-geometry microscopic tile test on cofinal depths |
| `proofs/extensive.md`, `proofs/trial.md` (EX, LR) | Short-range positive trial densities as vacuum certificates |
| `reviews/lsi-claim.md` (BS) | A log-Sobolev constant uniform in β for SU(n ≥ 5) |

## 6. Challenges to external work

| Target | Project claim | Where |
| --- | --- | --- |
| L. Eriksson, ai.viXra 2602.0041v2, uniform log-Sobolev inequality | The literal joint uniformity of Theorem 1.1 fails: for SU(n ≥ 5) by the centre star, and at every rank by a small-volume winding bound; the proof of Theorem 1.1 has specific gaps | `reviews/lsi-claim.md`, `reviews/lsi-claim-audit.md` |
| Jacobsen, arXiv:2506.00284v1, orbifold lattice mass gap | Specific failures in the polymer estimate, the reduction and the spectral projection | `reviews/orbifold-claim.md` |
| M. Faizal, A. Shabir, arXiv:2606.19362 §10 | Wrong sign in (10.55) for the stated scale direction; the square sum is uncontrolled; an absorption step fails | `reviews/lattice-frontier.md` §4, `sources/frontier.md` |

Assessments are in [MATHEMATICAL-AUDIT.md](MATHEMATICAL-AUDIT.md) §7.

## 7. Numerical and formal artifacts

- **Experiments.** Thirteen Python scripts. All are small exact or
  floating-point regression checks of algebraic identities on toy systems
  (two cells, four bits, three-state transfer matrices), plus two Arb interval
  certificates for constants (`purity_threshold.py`, `stress_pair.py`). None
  tests a four-dimensional Wilson measure. See [REPRODUCTION.md](REPRODUCTION.md).
- **Lean.** Twenty theorems in five modules: four geometric lemmas (F), four
  dyadic-iteration lemmas, four trace-summation lemmas (TT), six sequence
  lemmas (SE) and two operator lemmas. All are elementary real analysis or
  linear algebra. No Lean statement mentions a gauge field, a lattice measure
  or a quantum field.

## 8. Unreviewed and speculative material

The project's review files introduce new claims of their own. Track G1 counted
85 of 138 reviews that declare new material needing review. For 34 of them
(887 KB) no later review names the file in its preamble, which is a keyword
proxy for "unreviewed". The ledger itself flags 14 items
as awaiting review. Examples named in the ledger: the switching extensions of
B; the positive-data criteria in `thermal-filter-audit.md`; the displacement
extensions in `coarse-line-audit.md`; §§3–5 of `bare-star-information.md`;
§§4–6 of `wilson-entropy-range-audit.md`; §§5–6 of `wilson-score-audit.md`;
the log-free quarter-power refinement of UV; the density and conditional-Haar
assertions in `wilson-strip-audit.md`; the moving-period argument in
`thermal-dynamics-audit.md`. I treat all of these as unverified proposals. This
review did not audit them, with the exceptions recorded in the audit.

Seven further files were uncommitted in the research worktree when this review
began (`ym/proofs/covariant-parallel.md` and six reviews). They postdate the
checkpoint and are outside this review.

## 9. Which results are primary

After the audit, the results with real mathematical content of their own are:

1. **WF, WC, WM, WE, MC and UV**: interior regularity and a local Gaussian limit for weakly coupled four-dimensional Wilson lattice gauge theory, uniform in boundary data.
2. **CG and CT**: annealed decay of the covariant Green kernel, with Lifshitz-type low modes.
3. **D and U**: a single-channel stress-tensor criterion in axiomatic field theory.
4. **EX and LR**: an overlap obstruction for finite-range trial densities.
5. **RB**: the one structural statement among the conditional results.

Everything else is supporting, a reformulation of the gap, a re-derivation of
known material, or a counterexample of modest scope.
