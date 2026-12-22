# Proof obligations and evidence

Current frontier and external pins are in the [source assessment](sources/frontier.md). A checked conditional implication never supplies its hypothesis. Each arrow below refers to the same group, trajectory, refinement, field normalization and phase, except when a mixed measure is explicitly specified.

**Scoped critique.** [Faizal–Shabir, arXiv v1](critique/faizal-shabir/README.md) is a separate proof audit. [Liu §5](https://doi.org/10.5281/zenodo.23850671) gives the earlier harmonic objection. The [checked results](critique/faizal-shabir/CROSSWALK.md) distinguish incompatible premises, insufficient bounds, and conditional repairs. The stronger recursion needs justification on the same pair of trajectories. Even a vanishing total of one-step differences leaves fixed-time identification open. This work supplies no implication to or from the physical mass gap.

```mermaid
flowchart LR
  W[Wilson law and tuning] --> X[Reported continuum hierarchy]
  X --> S[Ordered point words and cyclic sectors]
  X --> T[Local translation generator]
  X --> Y[Field and UV identification audit]
  Y --> CQ[Cover identification for connected quotients]
  X --> A[Actual infrared bounds]
  W -. open seed .-> P[One short-axis purity at fixed physical size]
  W -. open log-period trace .-> LP[Three-direction packing]
  W --> TT[Bounded spatial differences and spectral sum]
  TT --> LP
  S --> LP
  LP --> G
  W -. open log-trace curvature .-> TF[Slab displacement bound]
  S --> TF
  TF --> G
  W --> CL[Coarse link readout and odd line concentration]
  S --> CL
  W --> DF[Large plaquette tails and local repair]
  DF --> SL[Two-copy localization of signed responses]
  SL --> CS[Conditional information through a retained shell]
  CS --> FB[Positive two-copy block representation]
  FB --> SW[Propagation along coupled histories]
  W -. open hypercontractivity .-> SW
  SW --> SG
  SL --> LD[Short Langevin paths and propagation]
  W -. open retained entropy estimate .-> LD
  LD --> SG
  LD --> LO[Limiting diffusion and rare trajectory test]
  W -. open Poincaré and occupation costs .-> LO
  LO --> SG
  CS --> PA[Surface cost of exchanging two interiors]
  PA --> ED[Entropy per repeated reading]
  LD --> ED
  W -. open subvolume deficit .-> ED
  PA --> SF[Entropy and Fisher densities for fixed perturbations]
  W -. open fixed test .-> SF
  SF --> LO
  ED --> LO
  PA -. open concentration on a reference .-> ER[Trivial exterior tail and one observable character]
  FB -. open collar influence estimate .-> SG
  W --> MS[Intermediate marked history]
  SL --> SG[Single retained grid test]
  MS --> SG
  SG -. open uniform contraction .-> D
  S --> SG
  MS --> RB[Exact retention below a fixed energy]
  SL --> RB
  S --> RB
  RB --> RF[Character factor and time multiplicity]
  RF -. open finite-rank set .-> G
  RB -. open joint spectral exclusion .-> MH[Boosts and spectral addition]
  MH --> G
  SG -. whole words and same open contraction .-> G
  CL -. open information decay per length .-> G
  W -. open pressure and observability .-> MI[Ordered information budget]
  S --> MI
  MI --> G
  W --> BS[Local stochastic barriers and loss of information]
  BS --> SB[Invisible low stochastic subspaces]
  W --> CG[Covariant Green kernel screening]
  CG --> CT[Low modes of the auxiliary Laplacian]
  W --> WF[Boundary filling and absolute ground states]
  WF --> WC[Covariant interior curvature control]
  WC --> WM[Uniform bare Wilson thermal moments]
  WM --> WE[Interior entropy comparison]
  WE --> MC[Sharp boundary scale for centered Maxwell limit]
  W --> UV[Microscopic Wilson comparison]
  W --> ST[Transported strip moments]
  ST --> HT[Microscopic thermal counting]
  ST --> WD[Wilson midpoint response]
  WD -. open physical response estimate .-> LP
  X -. open bounded access .-> NE[Local heat row inequality]
  NE -. open exponential pressure upper .-> G
  UV --> LR[Trial range obstruction]
  W -. open total electric error .-> EV[Variance test]
  EV --> P
  P --> TR[Transfer gap and vanishing excited trace]
  TR --> L[Four separated slabs]
  S --> L
  L --> G
  W -. open bridge estimates .-> K[Local correlation and control of freezing]
  K --> L2[Bounded translated words]
  L2 --> G
  T --> B[Compact sphere Ward law]
  B -. open third moment and small initial value .-> I
  A --> C[Conserved tensor spectral powers]
  C -. missing dynamics .-> I[Positive stress or shear threshold]
  T --> U[Spatial moment of a local derivative]
  I --> U
  U --> G
  I --> D[Stress channel exclusion]
  T --> D
  T --> TF[Stress tail transfer at bounded energy]
  S --> TF
  S --> D
  S --> V[Nonzero positive spectrum]
  D --> G[Positive finite physical edge]
  V --> G
  Y --> J[Full Jaffe-Witten target]
  G --> J
```

| ID | Claim and dependencies | Classification and outstanding objections |
| --- | --- | --- |
| E | Nontrivial pure Yang–Mills theory for every compact simple group, including UV and local operator correspondence | External proofs and assessments, [partial replay](sources/replay.md). Full independent equivalence of perturbative reference and physics required by the official problem remains open. |
| CQ | Under the local flat-space specification, a complete identified cover vacuum transfers to its connected central quotients with the same spectrum. For the specified zero-angle regulator the full flux sum preserves observable phase support | [Local correspondence and flux proof](reviews/quotient-vacuum.md), [independent audit](reviews/quotient-audit.md). Conditional on the same assignments and, for the full sum, the cover's bounded approximations, clustering and refinement. Relative partition weights matter. Independent faithful quotient runs and nontrivial disconnected actions remain separate. |
| S | Ordered Euclidean point words give a total family with the physical heat pairing in each reconstructed phase | [Conditional analytic proof](proofs/window.md) from W0–W2, coverage, adjoints, distributional ordered waves, cyclicity. [Independent check](reviews/bounded-window.md). |
| M | The excited spectrum is nonempty with finite lower edge | Common unit, trace limit in selected phase, faithfulness in every phase, unique vacuum. [Argument](proofs/window.md) and [independent check](reviews/construction-frontier.md). Units fixed by reference length before limits. No numerical scale or positive lower bound inferred. |
| R | Bounded-time word scores characterize a common gap. Positive sums and train moments select at least one gapped sector | [Conditional analytic reduction](proofs/window.md), [independent selection proof](reviews/phase-selection.md). Countable probes suffice. A selected phase could differ from the designated phase. |
| TF | A nonzero massless projection forces at least polynomial weight at small positive masses in the spin-two stress measure | [Conditional quantitative charge theorem](reviews/stress-flat.md), [audit and precise source ranges](reviews/stress-flat-audit.md). Use the full spatial Ward law on the original field domain. Growing word families require polynomial total seminorm cost. Flatness transfers to each fixed word but a gapless continuum with no massless projection remains possible under this test. |
| D | A spectral hole of width m in local energy density forces a full physical hole of width m/2 | [Conditional analytic argument](proofs/stress.md) with label coverage, translation covariance and Ward action on all cyclic fields, external analytic completion. [Independent proof](reviews/stress-channel-independent.md) and [related completion](reviews/causal-completion.md). [Integrated review](reviews/stress-integrated.md) supplies a direct proof. Wick sign and domain wording corrected. |
| F | Admissible complex hyperboloids miss the smaller strip under the flat spectral boundary | [Lean, proved-formal geometry](formal/MassGap/CausalStrip.lean), kernel replay and [axioms](formal/Audit.lean). No Lean claim about distribution theory, analytic completion or Yang–Mills existence. |
| C | Centered energy density decays at least as the sixth power, with a positive null contribution possible | [Conditional derivation](proofs/stress-power.md) and [independent boost calculation](reviews/stress-power.md). General spectral kinematics. The bound is insufficient. |
| U | Zero-spatial-momentum shear edge lies between the physical edge and twice it. A positive Taylor radius of the subtracted-time transform suffices | [Conditional derivation](proofs/shear.md) and [independent local divergence](reviews/shear-channel.md). The spatial integral must follow the two Wilson limits, absent additional estimates. |
| N | Exact equality on prescribed finite stress tests and simultaneous passing of every fixed matrix-size cap do not ensure a gap in the general axioms | [Proof, five-field Arb certificate and commands](proofs/finite-stress.md), [nonlinear matching](reviews/finite-stress-data.md), [rank and matrix review](reviews/finite-stress-rank.md). Free-field controls only. |
| B | A normalized third moment on a compact sphere at every doubling scale plus one small value suffices | [Conditional Ward bootstrap](proofs/sphere.md), [independent check](reviews/sphere-bootstrap.md). [Lean](formal/MassGap/Dyadic.lean) proves the abstract iteration and Laplace exclusion only. [The gauge tests](reviews/stress-triangle-gauge.md) passed [independent audit](reviews/stress-triangle-gauge-audit.md), including failure of unrestricted plaquette positivity. The new switching extensions await review. |
| LP | Log thermal trace O(L^α) at time c log L for some 0 ≤ α < 1 implies a physical gap ≥ 3(1−α)/(c ℓ₀) in every covered phase | [Basic criterion](proofs/log-period.md), [independent information route](reviews/log-period-independent.md), [source and algebra audit](reviews/log-period-audit.md), [three-axis proof](proofs/log-packing.md), [packing challenge](reviews/log-period-packing.md) and [audit](reviews/log-packing-audit.md). The sufficient upper bound on the Wilson trajectory remains **open**. |
| TF | At b as in LP, log(Z_b Z_{2n−b}/Z_n²) ≤ L^(−γ+o(1)) for γ > 0 implies a gap ≥ γ/(c ℓ₀), even with arbitrarily large frozen multiplicities | [Slab comparison](proofs/thermal-fidelity.md), [independent proof check](reviews/thermal-fidelity.md), [finite controls](experiments/thermal_fidelity.py). This uses raw same-coupling traces on the same spatial section, n = L/a. The [short-chord and filter audit](reviews/thermal-filter-audit.md) passes. Its new positive-data criteria await review. The size of the curvature is open. |
| CL | On two bounded-width strips at cofinally fine fixed depths, information per length ≤ exp(−2ms+o(s)) along large separations implies a gap ≥ m/ℓ₀ in every covered phase | [Conditional proof](proofs/coarse-line.md), [odd source estimate](reviews/odd-line.md), [source and quantifier check](reviews/coarse-information.md), [finite path comparisons](experiments/odd_line.py). A uniform cutoff ceiling follows from the final noise. The [integrated audit](reviews/coarse-line-audit.md) passes both implications. Its displacement extensions await review. The rate in separation is **open**. A single retained grid loses observables even at finite cutoff. |
| DF | For compact connected simply connected matrix groups, large plaquettes on periodic four-cubes can be removed within distance O(t^(−1/2)) of the enlarged defect set, preserving exterior links | [Geometric derivation](proofs/plaquette-healing.md), [independent proof and sharpness](reviews/plaquette-healing.md). Thin tori and nonextendible flux obstruct generalizations. [Blocked defect bounds](reviews/coarse-flags.md) include a direct coloring argument from the November separated-array result. The [audit](reviews/plaquette-audit.md) passes the tail bounds. The proof now fixes one enlargement rule and allows several faces in one component. |
| SL | In a signed expansion with compulsory coverage, actual positive ratios on locally repaired fields and sparse defects imply exponential localization of normalized mixed and single source coefficients | [Analytic theorem](proofs/signed-locality.md), [independent reconstruction](reviews/signed-replica.md), [exact algebra](experiments/defect_replica.py). Bounded probes or suitable exceptional-event control are required for averaged conclusions. The long-distance covariance of the retained scores is a separate question. |
| CS | At sufficiently fine fixed depth for simply connected simple groups, information between two regions given the full complement costs at most an exponential in separation summed over the smaller side | [Conditional derivation](proofs/coarse-shield.md) on the published history. [Independent construction](reviews/coarse-shield.md) also gives a separator version. The proof uses an enlarged contact region and both directions of the density ratio. [Integrated audit](reviews/coarse-shield-audit.md) passes, with [exact swap regression](experiments/conditional_swap.py). Even exact conditional independence permits a critical law. |
| SW | Uniform single-field hypercontractivity for a fixed number of joint color sweeps on the retained law implies exponential spatial decay for all bounded cylinders and hence the one-grid test | [Proof](proofs/sweep-propagation.md), [independent derivation](reviews/shield-sweeps.md), [integrated audit](reviews/sweep-propagation-audit.md), [finite regression](experiments/sweep_pair.py). Use activation bits and fixed factor supports. A one-period bound follows from the density comparison. The required period-uniform estimate is **open**. |
| PA | Conditional on the history, all finite cuts have a positive-order exchange moment of boundary size. Any two supported time components have Rényi divergence at most proportional to that boundary on the interior. Sublinear growth of Gaussian concentration constants on even one reference forces the full exterior tail to be trivial | [Surface proof](proofs/phase-area.md), [independent derivation](reviews/phase-area-independent.md), [audit](reviews/phase-area-audit.md), [finite regression](experiments/area_exchange.py). Covers inhomogeneous components. The comparison by itself gives no concentration or physical gap. |
| SF | A single constant controlling relative entropy minus half that constant times relative Fisher information per site in the lower limit for every fixed test in either specified class suffices for the tight invariant inequality | [Stationary perturbations](reviews/specific-fisher.md), [comparison proof](reviews/specific-fisher-audit.md), [adversarial audit](reviews/specific-fisher-homogeneous.md). Use (7) on fixed randomized-origin posterior products or (9) on all fixed smooth invariant homogeneous potentials including (K), on the matched limiting law. The upper pressure comparison for the unmodified family is open. Neither inequality has been proved for these laws. |
| ED | A subvolume additive log-Sobolev defect on connected limiting cubes or the actual retained tori forces a tight inequality on invariant cylinders with the same constant. Mean deficits per repeated binary reading suffice and are necessary | [Conditional proof](proofs/entropy-volume.md), [limiting cube argument](reviews/entropy-volume-independent.md), [arbitrary supports version](reviews/entropy-defect-independent.md) and [integrated audit](reviews/entropy-volume-audit.md). Requires the surface and short diffusion comparisons. **Open** on the matched Wilson laws. |
| LO | Static entropy control on the single limiting law suffices. Alternatively impose Poincaré and a linear energy price for concentration on certain rare chains there | [Marginal proof](proofs/diffusion-limit.md), [independent limiting argument](reviews/diffusion-ergodic.md), [adversarial audit](reviews/diffusion-limit-audit.md). The marginal approximation needs neither inequality. A finite depth suffices. Neither dynamical input is established. |
| LD | At one sufficiently fine retained level a uniform logarithmic Sobolev constant for one-link gradients suffices for a physical gap. Static entropy factorization over individual links suffices for that constant | [Path argument](proofs/diffusion.md), [independent proof](reviews/diffusion-independent.md), [audit and counterexamples](reviews/diffusion-audit.md). Uses the full noisy density and its sparse one-link comparison. No discrete sweep norm is assumed. The entropy input is **open**. |
| FB | A replicated exceptional-set price for a robust finite block influence, at a single physical scale, would imply ordinary exponential mixing | [Two-copy positive representation and test (8)](reviews/shield-bootstrap.md) and [independent audit](reviews/shield-bootstrap-audit.md). Use the [pathwise coupling correction and necessary scale](proofs/block-scale.md). A microscopic tile test with fixed geometry cannot succeed cofinally. The actual physical-scale price is **open**. |
| MS | Pushing two bounded stress readings from any higher fixed level to a sufficiently fine fixed stop, with an exponent at the stop independent of the higher level | [Source derivation](reviews/coarse-source.md) and [alternative normalized argument](reviews/coarse-innovation.md). [Source audit](reviews/coarse-source-audit.md) passes for this fixed-stop use. Allow the marker radius to shrink. No uniform bound on literal fine stress is assumed. |
| RB | For simply connected simple groups, the mixed physical word space embeds isometrically into the limit of the retained spaces. Its entire low band fits in one fixed retained grid | [Theorem and conditions](proofs/retained-band.md), [independent stabilization](reviews/retained-stability.md), [norm embedding](reviews/retained-converse.md) and [integrated audit](reviews/retained-band-audit.md). [Lean](formal/MassGap/Band.lean) covers the complement norm implication. No assertion of physical exhaustion of the larger space. |
| RF | The physical phase variable is a measurable factor of the retained invariant information. Finite absolutely continuous energy multiplicity a.e. on a common set B of positive measure in (0,gₖ) implies a physical edge at least ess sup B divided by ℓ₀ in every covered phase | [Proof and moment criterion](reviews/retained-converse.md#4-which-phases-are-in-the-image), [adversarial checks](reviews/retained-factor-audit.md). Uses simultaneous word fits for the factor and Lorentz orbits for multiplicity. Fiber identities hold almost everywhere. Support inclusion covers exceptional characters. No such set B is known. |
| MH | A missing future timelike point of mass M gives a strict physical edge above M/2 in the same units | [Spectral addition for unbounded fields](reviews/momentum-hole.md) and [audit](reviews/momentum-audit.md). The [one-point retained test](proofs/retained-band.md#6-checks-and-a-test-at-a-timelike-point) is sufficient, conditional on RB. No such missing point is known for the matched theory. |
| SG | One-step contraction on all local time differences in a single fixed-depth law for simply connected groups would force an all-phase physical gap | [Proof](proofs/retained-gap.md) and [independent audit](reviews/retained-integrated.md). [Whole-word extension](reviews/retained-completeness.md) and [separate audit](reviews/whole-word-audit.md) remove the stress factor of two using the all-order history. Required common contraction in the reflected norm is **open**. |
| SE | Nonnegative log-convex sequences with a common late rate, even at sparse lags with probe-dependent losses, transfer a spectral hole to the endpoint limit | [Proved-formal scalar and measure lemmas](formal/MassGap/Retained.lean), [replay and independent correspondence check](sources/replay.md#one-retained-grid). Same approximant required at both endpoints and its own late lags. Dynamics and reconstruction external. |
| MI | Exponential suppression of the parent log trace per physical spatial volume at fixed physical times and a vanishing small-noise prediction test imply a gap at the pressure rate | [Ordered entropy proof](reviews/information-pressure.md) and [audit including an exactly soluble field](reviews/information-pressure-audit.md). Both Wilson inputs remain open. The conditional budget [with a distant slice](reviews/conditional-slices.md) cannot use unconditional concentration without another argument. |
| TT | Packed trace bound from absolute Gram rows, the raw entry budget, coordinate identity and short summable trace | [Proved-formal spectral step](formal/MassGap/Thermal.lean) with [mapping and replay](sources/replay.md#thermal-pair-estimate). The [audit](formal/Audit.lean) also instantiates all assumptions with a nonempty example. The spatial differences, collision counting and continuum passage are analytic. |
| P | At the actual coupling a one-direction purity of .943 at bounded physical length would imply a common physical gap | [Analytic implication](proofs/purity.md) and [independent integer proof](reviews/purity-short-axis.md). [Arb replay](experiments/purity_threshold.py) checks constants. [Integrated check](reviews/purity-integrated.md) confirms all five rates and gives the phase qualification. [Variable aspects](reviews/purity-improvement.md) passed [nine independent checks](reviews/purity-aspect-audit.md). The audit’s additional sharpness claim awaits review. The seed is open. |
| EV | A trial with variance constant times total crossed electric error at most .028 implies P | [Conditional derivation](proofs/trial.md) and [independent review](reviews/electric-test.md). The energy test needs the full trace and both endpoints. The tuned error remains open. |
| BS | At all rectangular periodic sizes with sides at least two, selected bare plaquette actions have a joint exponential moment bound. A six-face center fluctuation in defining SU(n), n ≥ 5, forces an exponentially small upper bound on the parent stochastic gradient gap. With the four adjacent cubes this beats inverse mesh-count squared on matched cubes at n ≥ 10 | [Claims and derivation](reviews/lsi-claim.md), [independent audit](reviews/lsi-claim-audit.md). The [blocking review](reviews/bare-star-information.md) confirms loss of normalized variance for each test and their span when the site count times the star Boltzmann factor tends to zero. Its §§3–5 are separate proposals. No implication of physical gaplessness. |
| CT | For the bare covariant Laplacian at small Xs the negative logarithm of the expected spectral density integrated up to s is of order s⁻² log(1/(Xs)). At fixed X the auxiliary spectrum reaches zero almost surely, also for retained fields | [Proof including finite-size law](proofs/covariant-tail.md), [adversarial audit](reviews/covariant-tail-audit.md) and [second derivation](reviews/covariant-tail.md). The [quadratic and local integral audit](reviews/covariant-retained-audit.md) and [central quotient audit](reviews/covariant-quotient-audit.md) also verify the same log order for ordinary matched retained limits under the pinned inputs, without arbitrary exterior conditioning. This is compatible with CG. |
| CG | The covariant vertex Green kernel and the off-diagonal gauge projection have inverse-square times exponential norm bounds in every finite moment, with rate at least c/√X at fixed moment | [Matrix return proof](proofs/covariant-green.md), [adversarial audit](reviews/covariant-green-audit.md) and [independent derivation](reviews/covariant-screening.md). Fixed representation without invariant vectors. Conditional on the last blocking kernel for retained fields. The [moment audit](reviews/covariant-moment-audit.md) verifies the stronger bound with length √X + (q/log(2+q/X²))^(1/4) in q-norm. The audit's sharpness arguments are separate. Auxiliary operator only. |
| WE | Normalized sums of local relative entropies against open Wilson blocks vanish inside thermal-size cubes when n/β^(1/4) diverges | [Entropy proof](proofs/wilson-interior-entropy.md), [audit including outer-radius correction](reviews/wilson-interior-entropy-audit.md), [separate argument](reviews/wilson-entropy-interior.md). The [range audit](reviews/wilson-entropy-range-audit.md) verifies uniformity over block sides from ⌈log² β⌉ to β^(1/4), including the two-parameter rate and failure of a uniform power of β alone. Its §§4–6 are proposals. Applies before any blocking. An averaged comparison alone does not single out the central site. |
| MC | For arbitrary tangential data in a radius-n box the scaled chord logs on every fixed central rooted tree converge uniformly in TV to centered lattice Maxwell precisely when n/β^(1/4) diverges | [Pointwise bound for specified and growing trees](proofs/wilson-centered.md), [quantitative audit](reviews/wilson-centered-quantitative-audit.md), [independent proof and every finite-ratio obstruction](reviews/wilson-centered-independent.md), [second audit](reviews/wilson-centered-audit.md). The [score audit](reviews/wilson-score-audit.md) verifies the stronger rate in total variation and the full group-link entropy and exterior-information bounds. Its §§5–6 await review. Simply connected, fixed faithful action. Do not substitute the full redundant array of projected face values. This is microscopic. |
| WM | At arbitrary tangential boundary the central bare plaquette chord has p-norm at most C(n⁻² + √(p/β)), p ≥ 2. Both scales are necessary | [Proof](proofs/wilson-moments.md), [integrated audit](reviews/wilson-moments-audit.md), [independent argument](reviews/wilson-logfree-independent.md), [collar obstruction](proofs/wilson-boundary.md), [first audit](reviews/wilson-boundary-audit.md). Simply connected group in a fixed faithful representation. No conditional tail yet at a fixed retained stop for unbounded parent depth. |
| WC | Curvature at a site is bounded by inverse radius squared and a sum of square roots of normalized action drops | [Interior Green estimate](proofs/wilson-curvature.md), [analytic audit](reviews/wilson-curvature-audit.md), [independent method](reviews/wilson-curvature-independent.md). Small-energy local lemma works for compact matrix groups. The arbitrary-boundary version uses WF. The [second audit](reviews/wilson-curvature-strength-audit.md) confirms the independent small-energy improvement and failure of every fixed ℓᵖ replacement for p > 1. |
| WF | In a simply connected compact group every Wilson field on the full four-dimensional lattice minimizing against arbitrary finite changes is flat. Interior action is controlled by the available decrease on a larger box | [Geometric proof](proofs/wilson-filling.md), [independent translation argument](reviews/wilson-ground-independent.md), [adversarial review](reviews/wilson-filling-audit.md), [finite combinatorial regression](experiments/filling_geometry.py). No fixed topological sector, no assertion about stochastic barriers or the physical vacuum. The [central quotient audit](reviews/wilson-quotient-ground-audit.md) confirms nonflat ground states and failure of the uniform interior tail for faithful actions downstairs. |
| SB | For defining SU(n), n ≥ 5, a superpolynomial-dimensional subspace in a shrinking stochastic band becomes invisible in conditional norm at every fixed sufficiently fine stop. The cutoff can be D_N^(−2.0005) at n ≥ 10 | [Conditional Wilson theorem](proofs/star-band.md), [statement-first proof](reviews/star-band-independent.md), [integrated audit](reviews/star-band-audit.md), [exact two-cell example](experiments/star_tensor.py). Uniform in period. The subspace need not be invariant. Other slow stochastic directions may remain visible. |
| UV | Local Wilson tree logs approach Gaussian Maxwell curvature in TV at lattice side k with k⁴ = o(M), log β ≤ M ≤ β^(1/6) and all periods ≥ M | [Proof](proofs/maxwell-scale.md) and [sixth-power audit](reviews/maxwell-sixth.md) on top of the [original estimate](proofs/maxwell-local.md), [fixed scale](reviews/maxwell-local.md), [entropy argument](reviews/maxwell-entropy.md) and [integrated audit](reviews/maxwell-integrated.md). The [quarter-power estimate](reviews/maxwell-scale.md) with an extra factor √(log β) [passed review](reviews/maxwell-quarter-audit.md). Its proposed log-free refinement is separate. All are microscopic. |
| ST | Sharp fourth moment of a thin Wilson rectangle, comparable to min(1, r²/β²) up to a full period r | [Transported source proof](reviews/wilson-strip-moments.md), [analytic audit and numerical correction](reviews/wilson-strip-audit.md). Actual Wilson law for fixed faithful positive-dimensional compact matrix groups. A [finite transfer regression](experiments/wilson_strip.py) checks two reduced models. The further density and conditional Haar assertions in the audit await review. |
| LR | Short-range positive density trials and their small finite mixtures lose all affinity to a full Wilson slice | [Analytic consequence](proofs/trial.md) of UV, the [planar-curl proof](reviews/mesoscopic-markov.md) and its [independent audit](reviews/mesoscopic-audit.md). The [fixed-range version](reviews/slice-markov.md) treats other support conditions. EX below supplies a separate whole-slice argument in a smaller range. |
| EX | On the full spatial slice, affinity ≤ exp(−c V₃/(R+1)³) under (1). Constant affinity for a local mixture costs extensive mutual information in these units | [Analytic proof](proofs/extensive.md) and [independent audit](reviews/extensive-audit.md). The [wider-range information argument](reviews/extensive-information.md) has an additive remainder and awaits separate audit. No implication for the actual thermal vacuum weight without a trial approximation. |
| FS | Exponential decay of the spatial thermodynamic pressure alone does not give LP for general symmetric traces. At the moving period one spatial purity ≥ exp(−1/16) plus the specified bulk bound suffices | [Finite-size comparison](reviews/bulk-comparison.md) and [audit](reviews/bulk-audit.md). A strictly positive local spin example retains an area contribution. Projecting to zero electric center flux costs at most 3 log of the center order for the stated Wilson group. Both physical inputs are open. |
| HT | In sites, s ≥ ⌊β^(1/4)⌋ and 1 ≪ q ≪ β^(1/16), the vacuum-normalized thermal log trace is asymptotic to (dim G) π² s³/(45 q³) | [Wilson proof, §§3–6](reviews/purity-uv-audit.md#3-a-direct-wilson-estimate-with-time-kept-periodic) and [independent audit](reviews/thermal-wilson-audit.md). Use the same Cartesian cuts for every q, including each based plaquette at q=2. Also gives a bound C s³ β^(−3/16) on this log trace at longer times. The bound diverges for a fixed physical box. |
| WD | At fixed lattice volume V with all sides at least 4(2b)^(1/3), the integral over bare inverse coupling [b,2b] of t² times the midpoint covariance of two full unscaled one-step actions is O_G(V b^(−7/6)) for large b | [Wilson dilation and response](reviews/thermal-dynamics.md) and [independent audit](reviews/thermal-dynamics-audit.md). Here t is the period in sites. The remaining V costs too much at fixed physical size. The integer-period comparison in audit §5 passed [independent review](reviews/thermal-transport.md). The added moving-period argument there awaits review. |
| NE | Exponential suppression of local heat pressure at rate m implies a physical gap at least m, assuming bounded local access | [Analytic implication](proofs/local-entropy.md), [independent derivation](reviews/nuclearity-edge.md) and [adversarial check](reviews/local-entropy-audit.md). [Euclidean slab analysis](reviews/bounded-net.md) rules out a direct identification. The [moment criterion passed a conditional audit](reviews/bounded-net-audit.md). Its Wilson feasibility and the low-temperature upper bound remain open. |
| K | Local four-slice control and a large-scale estimate against freezing would imply a physical gap | [Conditional argument](reviews/pressure-route.md) and [independent audit](reviews/pressure-audit.md) including bounded approximants on the specific published run. A discrete counterexample defeats the fixed-width additive tests alone. Both Wilson inputs remain open. |
| I | Positive threshold for an energy-density or spatial shear token on a physical Wilson trajectory | **Open, decisive.** [Internal audit](reviews/internal-infrared.md) locates an inverse-square result for compact smeared words. The stress-specific powers above follow by covariance. The zero interval, exponential rate or all-order scores remain missing. |
| G | E, S, M and a positive physical lower bound via LP, TF, MI, P, K, NE, or D combined with I for all groups | **Open.** A particular phase needs all identification requirements there. No unique global limit or confinement claim. |

## Failed shortcuts and reopening tests

* **Bare stochastic acceleration.** The [revision trail](reviews/lsi-claim.md#revision-trail) and [barrier calculation](reviews/lsi-claim-audit.md#3-the-star-the-four-cubes-and-the-threshold) rule out invoking an all-volume, all-large-coupling gradient constant on the parent. A fixed retained depth or a jump process avoids the particular obstruction. Each requires its own estimate.

* **Warm chains.** The [single-face and ordered tests](reviews/warm-capacity.md) can charge all fresh randomness. [Independent audit](reviews/warm-capacity-audit.md) including the precise chain geometry. Array rarity and bounded scores do not give the needed energy bound in the noisy spin example. Reopen with control of the conditional probabilities inherited from the previous level or a direct capacity estimate.

* **Static color entropy.** For three or more whole colors an entropy factorization constant arbitrarily close to one still allows a [rare cycle](reviews/scan-entropy.md) evading every fixed number of systematic sweeps. The [audit](reviews/scan-entropy-audit.md) confirms the example and the exact path test using consecutive tilted laws. The example can respect vertex gauge invariance and has global latent dependencies. It leaves tensorization over individual links open.
* **Stochastic gap plus shielding.** A [positive quasilocal spin field](reviews/shield-poincare.md) has a uniform site heat-bath gap and exponential conditional information given the entire exterior, yet one bounded reading lacks exponential decay. [Independent audit](reviews/shield-poincare-audit.md). This example has infinitely many signs per site. Its correlations violate buffered reflection positivity. Reopen with an actual Wilson estimate on joint histories or the deterministic sparse comparison with additional dynamics.
* **Diagonal reflection.** On the actual periodic Wilson cubes there are [strictly interior tests](reviews/retained-spatial.md) violating global positivity across a diagonal. The [audit](reviews/retained-spatial-audit.md) also checks the conditional continuity and component cone result from a bounded partition ratio. The counterexample moves with the remote seam. It leaves continuity on fixed retained windows open. The further polynomial log-ratio test in the audit awaits review.

* The [source audit of the vacuum scalar](reviews/purity-rg.md) finds no comparison of its values per cell at fixed bare action across periods. The [one-step audit](reviews/purity-uv-audit.md) isolates transport across the kinetic reset. Reopen with control of regular and forced terms at that step and the winding contribution at unchanged bare coupling. An [equal-side counterexample](reviews/purity-cube.md) concerns abstract ordinary traces and awaits independent audit. It leaves the shorter-period test intact.

* A good exponential fit, any fixed bound on the size of the time matrices, positivity alone or a power law can miss an arbitrarily weak soft tail. Reopen with a uniform analytic radius or a full support argument. See [controls](reviews/bounded-window.md).
* Arbitrary isolated probes or rates tending to zero as the probe changes can miss an entire sector. [Examples](reviews/spectral-alternatives.md). The energy density is special only because of local charge implementation. The *trace* alone does not have that implementation.
* The naive global one-step projective contraction has a vanishing physical rate. Investigate a local or blocked form instead. [Quantitative obstruction](reviews/internal-infrared.md).
* Strong-coupling clustering, stochastic gaps and finite-volume positivity require new uniform estimates and an observable transfer along the tuned isotropic trajectory. [Lattice alternatives and their unresolved assumptions](reviews/lattice-frontier.md). These proposals and additional statements in independent reviews are leads until separately checked.
