# Track X1b: independent audit of how the project uses the external Lean construction

**Reviewed project commit.** `c9669cc763c3d613305dfeec9759d7e3b05e153e` (branch `research/yang-mills`).
**External source.** `~/.cache/ym-research/OpenAI-YM-20261104`, git revision
`c1bb5a5566b2bad9d593980d470439f815895317`. Tracked files unmodified (`git status --porcelain`
shows only the untracked build directory `lean/.lake/`). All 37,673 entries of `SOURCES.sha256`
verify (`sha256sum -c --quiet`, exit 0).

**Method.** Read and grep only. Nothing in the external checkout was built or executed and
nothing was written into it. No `lake`/`lean` process was started. I did not read the internal
reviews as authorities; where I quote them it is to check their Lean citations.

**Files read in full (external).** `Comparators/{Existence,Matching}/{Challenge,Solution}.lean`,
`ComparatorChallenges/*.json`, `README.md`, `NOTES.md`, `lakefile.toml`, `lake-manifest.json`,
and in `YangMills/`: `Existence`, `Geometry`, `MatrixGauge`, `WilsonLattice`, `CutoffTrajectory`,
`FiniteVolume`, `VolumeLimit`, `Wightman`, `CorrelationHierarchy`, `VacuumReconstruction`,
`Phases`, `StressTensor`, `LatticeFields`, `FieldMeasurements`, `MaxwellReference`, `FreeFields`,
`ShortDistance`, `ScalingLimits`, `OPECoefficientLaws`, `LatticeSections`, `PerturbativeMatching`,
`PerturbativeMatching/{NativeLattice,Correlations,Asymptotics,Reference,Measurement}`,
`WilsonProof/{PublishedLattice,Construction}`; in `YM/`: `EveryPhase/Extension`, `RG/Block`,
`RG/History`, `RG/Activities`, `Lattice/Support`, `OPE/Therm/Request`,
`Integration/WilsonThermalReplicaChessboard`, `UVExtension/Orchard/Barrel`.
**Read in part (the cited ranges and their definitions).** `YM/RG/{Masks,PathActions,Patch}`,
`YM/EveryPhase/{Polynomials,Light,Projection}`, `YM/OPE/Therm/{Law,Rarity,Rite}`,
`YM/Push/GRID_APPROXIMATION/{Telescope,Cone,Iterate,KernelBasic}`, `YM/Cells/{Packing,Tiling}`,
`YM/MergeProof/South/{Dine,FinalG,Window}`, `YM/Next/UV_STRESS/Atom`, `YM/FullVolume/{Cross,Discrete}`,
`YM/Source/Construction`, `YM/Extraction/LatticeFamily`, `YM/Gauge/{MatrixGroup,Colors}`,
`YM/Lattice/Scale`, `YM/Slice/Positive`, `YM/RG05Readout/Address/Lit`,
`YM/SignedWilsonExpansion/{Public/World,Warehouse/Election}`, `YM/R2I/Campaign/Accepted`,
`YM/Independent/ConstructionRun`, `YangMills/PhysicalOPE/PowerTrees`.
**Project files read.** `ym/sources/{frontier,replay}.md` (full); `ym/proofs/window.md` (full);
`stress.md`, `sphere.md`, `coarse-shield.md`, `retained-gap.md`, `star-band.md` (statement and
input sections); the citing passages of `retained-band.md`, `covariant-green.md`, `coarse-line.md`,
`diffusion.md`, `purity.md`; the source sections of `ym/reviews/{coarse-information,
bare-star-information,coarse-flags,pressure-audit,internal-infrared,coarse-source}.md`;
`ym/LEDGER.md` (table).
**Time.** One working session of roughly three hours of tool work.

---

## Summary table

| Item | What the project asserts about the Lean source | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| Top-level existence statement (ledger E, as *reported input*) | For every closed unitary matrix group with simple Lie algebra there exist a free reference and a Wilson run realizing a continuum hierarchy, one refinement per increasing period sequence | ACCURATE description of the statement text. Its *truth* is NOT verified here or by the project | C | The statement is strong and not vacuous by inspection (§3) | High for the reading, none for validity | No local replay; statement has no mass gap, no uniqueness of limit |
| (a) Mixture over a compact metric phase space with full support, Wightman realization per character with unique vacuum, stress locally implementing translations (inputs of S, M, R, D, B) | `Hierarchy`, `Reconstructed`, `Reconstruction.Phases`, `PhaseSource`, `ContinuedStress.implements` | ACCURATE. I re-derived identity (8) of `stress.md` from `implements` | B once abstracted, C for an instance | Genuine structural content of the public statement | High | (8) for words needs the Leibniz step and translation covariance, both available from W2 and `PhaseSource.translations` |
| (b) Blocked ("retained") fields, history, schedule, last kernel, matched trajectory (inputs of CS, CL, SG, RB, SB, LD, PA, …) | `RG.StepData.density/noise`, `RG.History`, `History.Selected`, `Calendar`, `Family.Makes`, `OPE.Therm.scene` | ACCURATE. Every object is real and has the attributed property at the cited lines. Three things are the project's own layer on top, correctly labelled as such: the common-seed coupling, the weak limit law of retained fields, the extension of the chessboard bound to arbitrary face sets | C | Real estimates read from a 3.3M-line library with non-descriptive names | Medium-high (prose-level check of ~30 declarations) | None of it was compiled locally. `Poetry`, `Ties`, the chessboard and bounded lenses are internal to one witness, not consequences of either public theorem |
| (c) `EveryPhase.Completed` bounds `C_A u²`, `M_A/s²` | fields `light`, `heat` | ACCURATE, including uniformity in the phase and compact tests | C | Polynomial bounds only, compatible with gapless spectrum (project says so) | High | Internal theorem about `Spec.Final`, not part of the public interface |
| Trajectory normalization `β/log D_N → 2 b_W`, `b = 11n²/(12π²)` for SU(n) | `wilsonOneLoop`, `WilsonData.running`, `WilsonTrajectory.bare` | ACCURATE. I recomputed the normalization by hand | B | Standard one-loop slope in Wilson units | High | — |
| Soundness hygiene of the external tree | "admitted reference targets by design"; standard axioms only (reported) | Textual hygiene CLEAN: 2 `sorry`, both in unimported challenge files; 0 axiom declarations; 0 `native_decide` | — | — | High for the grep, none for a kernel verdict | Grep cannot replace a build. One declaration-generating metaprogram (`vintage`, kernel-checked `addDecl`) |
| Vacuity of the existence statement | Nontriviality via trace test, faithfulness | NOT VACUOUS by inspection; free and one-dimensional theories excluded | — | — | Medium-high | The trace test is stated for the selected phase only; mass gap absent by design |

Citation audit: **44 distinct cited declarations or ranges checked, 44 found at the cited lines,
0 MISREAD, 0 NOT FOUND, 2 with caveats (ACCURATE BUT WEAKER THAN USED in a limited sense), 1 trivial
range slip.** Details in §4.

---

## 1. Interface in ordinary mathematics

### 1.1 The two top-level theorems

`Comparators/Existence/Solution.lean:27–29` and `Comparators/Matching/Solution.lean:10–11`:

```
theorem YangMills.jointExistence (g : GaugeGroup) (simple : g.IsSimple) :
    ∃ (free : Maxwell.Reference g) (run : Wilson.Construction g), run.Realizes free
theorem YangMills.perturbativeMatching (g : GaugeGroup) (simple : g.IsSimple) :
    ∃ run : Wilson.Construction g, Nonempty (MatchedRun run)
```

The only hypothesis is `g.IsSimple`. Everything else is conclusion. All notions are `structure`s
and `def`s that unfold completely; there is no `opaque` constant and no axiom declaration in the
tree (§2).

**Quantifier structure of existence** (`YangMills/Existence.lean:41–46`):

> ∀ G (closed subgroup of U(n+1) with real simple nonabelian Lie algebra)
> ∃ B (free Maxwell reference), ∃ run = (family, refine)
> [ trajectory(B, family) ∧ ∃ lattice data D, ∃ finite-volume point tables F,
>   FixedPointReturns(family, F) ∧
>   ∀ p : ℕ → ℕ strictly increasing, with (indices, T) := refine(p):
>   ContinuumLimit(D, F, p ∘ indices, T) ].

So the lattice family, its insertions, the microscopic data and the fixed-period point limits
are chosen **before** the period sequence. The subsequence `indices` and the entire hierarchy `T`
(Hilbert space, labels, phase space, phase measure, selected phase, OPE data, stress) depend on
the requested sequence `p`. Nothing relates the hierarchies of two different sequences.

### 1.2 The objects

* **Gauge group** (`Geometry.lean:25–45`). A subgroup of the unitary matrices `U(n+1)`, closed,
  together with a real subspace `lieAlgebra` of matrices satisfying
  `X ∈ lieAlgebra ⇔ ∀t, exp(tX) ∈ image`. `IsSimple`: some commutator is nonzero and every ideal
  is `0` or everything. Connectedness and simple connectedness are not required.
* **Wilson law** (`WilsonLattice.lean:20–33`). On the periodic lattice `(ℤ/l)^4`, with one plaquette
  per site and unordered axis pair, density `exp(−β Σ_□ (1 − Re tr U_□/(n+1)))` normalized against
  product Haar probability. This is the standard Wilson measure, pinned, not chosen.
* **Wilson family** (`WilsonLattice.lean:35–46`). Prover-chosen data: strictly increasing
  integer periods `P_p` and denominators `D_N`, a table `β(N,p)`, a type `Token` and insertion
  maps `I_{N,p}(token, site, U) ∈ ℂ`. The lattice at `(N,p)` has `P_p D_N` sites per side and mesh
  `1/D_N`.
* **Trajectory** (`CutoffTrajectory.lean:30–39`). `D_0 = 1`, `D_m | D_{m+1}` with odd ratio `≥ 3`,
  `4 | P_p`, `log(D_{m+1}/D_m)/log D_m → 0`, and there is `β_ref > 0` with `β(0,p) = β_ref` for all
  `p` and `β(N,p) ∈ [c_N/2, 2c_N]`, `c_N = β_ref + 2 b_W log D_N`.
* **Microscopic data** (`LatticeFields.lean:50–67`, `CorrelationHierarchy.lean:12–22`).
  `b_W > 0`; `β(N,p)/log D_N → 2 b_W` uniformly in `p`; each insertion is continuous, gauge
  invariant, translation covariant, and depends only on links inside a stencil that is fixed per
  token (independent of `N,p`); conjugation and OS-reflection involutions on tokens, valid
  eventually in `N`; tokens are images of finite-dimensional graded coefficient spaces, linearly;
  a unit token that is identically one eventually.
  `b_W` (`wilsonOneLoop`, `LatticeFields.lean:13–18`) is `11·C/(48π²)` with
  `C = Σ_{ij} −tr([E_i,E_j]²)/((n+1)·dim)` in a frame with `−tr(E_iE_j) = (n+1)δ_ij`. For SU(n):
  `C = 2n²`, `b_W = 11n²/(24π²)`, `2b_W = 11n²/(12π²)`, which is the standard one-loop slope of
  `β = 2n/g²`. (My hand computation.)
* **Fixed-period limits** (`FiniteVolume.lean:33–42`). For each period index there is a
  continuous point function on separated configurations strictly inside the period such that
  the smeared lattice moments converge to its integral and, for compact `K` and `ε > 0`, there
  is `δ > 0` with: eventually in `N`, every lattice configuration within `δ` of `z ∈ K` has
  moment within `ε` of the value at `z`.
* **Hierarchy** (`CorrelationHierarchy.lean:24–49`). A Hilbert space, a complex label space, one
  Wightman theory on it, finite-dimensional normed graded field spaces `Field d` with linear maps
  to labels, a map `project : Token → Σ_d Field d`, a **compact metric Borel space `Character`
  with a measure and a distinguished point `selected`**, correlation functions
  `correlation(s; fields; points)` for `s ∈ {none} ∪ Character`, a continuation function, OPE
  channels and coefficients, a stress field `stress a b ∈ Field 4`, a unit in `Field 4`.

### 1.3 What `ContinuumLimit` asserts (`Existence.lean:20–37`)

1. `smeared`: for every test function supported on separated configurations, mesh limit at
   each fixed period, then the period limit along the subsequence, equals the integral against
   `correlation(none)`. Order of limits: `N → ∞` first, then periods.
2. `pointwise`: the point tables converge uniformly on compact separated sets.
3. `reconstruction : T.Reconstructed` (`CorrelationHierarchy.lean:117–143`): the selected
   theory satisfies W0–W3; fields are faithful; `toLabel d` injective; every label comes from some
   grade; `project` is onto; the phase measure is a probability with **full support**;
   correlations are symmetric and smooth on separated points; `i ↦ correlation(i)` is continuous;
   **`∫ correlation(i) dμ(i) = correlation(none)`**; the continuation is holomorphic in times with
   strictly ordered imaginary parts, equals the selected Euclidean correlation at ordered
   imaginary times, and has the selected vacuum expectation values as tempered boundary value.
4. `fieldSpace`: correlations are multilinear in labels, the zero-point function is 1, unit
   insertions delete.
5. `vacuumSectors : Nonempty (Reconstruction.Phases T)` (`VacuumReconstruction.lean:139–149`):
   **for every character** a Hilbert space and Wightman theory on the common labels, with
   `PhaseSource` (W0–W3, faithfulness, labels fixed by translations, common adjoint, unit acts as
   `∫f`, Hermitian stress and trace, an ordered complex-time wave function that is jointly
   continuous, holomorphic, polynomially bounded on slices, integrable, equal to the phase
   Euclidean correlation at imaginary times and with a continuous joint Schwartz boundary
   functional agreeing with vacuum expectations on tensor tests) and `ContinuedStress`
   (symmetric, tensorial, conserved, and `implements`, see §4.2). The selected character's theory
   is the hierarchy's own.
6. `adjoints`, `phaseCorrelations` (`Phases.lean:43–48`): characters are separated by their
   correlation signatures, and translated "trains" of whole words in the unselected limit
   converge to `∫ ∏ signature dμ`.
7. `ope`, `coefficients`, `fusionTrees`: power-law OPE with remainder, coefficient algebra,
   nested fusion.
8. `ward : Nonempty T.StressWardLaws` (`StressTensor.lean:59–91`): derivative fields, rotation
   action, symmetric divergence-free stress, and Euclidean translation and rotation Ward
   identities with a compact window, for the mixture and for every character.
9. `trace : T.TraceTest` (`CorrelationHierarchy.lean:177–197`): in the **selected** phase the
   two-point function of the vacuum-centered stress trace on the time axis satisfies
   `r⁸ log²(1/r) ⟨θ(−r/2) θ(r/2)⟩ → 3 dim(g)/π⁴` as `r ↓ 0`, and is not eventually equal to any
   finite Wick profile.
10. `ultraviolet` (`ShortDistance.lean:98–108`): scale-dependent linear isomorphisms
    `B.sector d ≃ Field d` such that all rescaled correlations and their derivatives converge to
    free Maxwell Wick moments, in every phase, with two-sided power bounds on the frames.

### 1.4 Wightman axioms as formalized (`Wightman.lean:213–277`)

W0: a projection-valued measure on `ℝ⁴` whose Fourier transform on diagonals is the translation
group, vanishing off the closed forward cone, and every translation-invariant vector is a multiple
of the vacuum. W1: common dense invariant domain equal to the span of field words on the vacuum,
norm-continuity in each Schwartz test, adjoint relation. W2: strongly continuous unitary action of
a group homeomorphic to and multiplying like the proper orthochronous Poincaré group, covariance
of fields with a linear action on labels. W3: commutation at spacelike separated supports.

### 1.5 Matching (`PerturbativeMatching.lean:20–59`)

`MatchedRun run` supplies one perturbative reference, lattice data on `maxwellReference g`, the
trajectory, an `AdmissibleLattice` certificate, smooth mesh limits, fixed-period limits and, for
every increasing period sequence, a `MatchedRefinement` containing a `ContinuumLimit` plus
finite-order expansions. The expansions are of the form "error ≤ A·|g(r)|^{order+1} eventually in
r", per fixed order, compact set and derivative order (`Correlations.lean:31–71`). No convergence
of the series is asserted. `MatchedRun.realizes` (lines 56–59) shows the matching witness also
satisfies `Realizes`. The measured coupling obeys `g(r)·sqrt(2β₀ log(1/r)) → 1`
(`Measurement.lean:24–25`).

**A fact the project relies on and which I confirm is public for the matching witness.**
`AdmissibleLattice` (`NativeLattice.lean:34–36`) says: there is an internal `YM.Family` whose
associated public family equals `run.family`, with `Family.Makes`. `Makes.wilson` is
`C.path.Selected` (`YM/Source/Construction.lean:44–45`), a block renormalization `History` with the
properties listed in §4.3. So the existence of a selected block history for the same Wilson
family is part of the **public matching statement**. It is not part of the public existence
statement, whose statement closure is 18 modules, all in `YangMills/`.

### 1.6 What neither statement contains

No mass gap, no spectral bound of any kind, no uniqueness of the infinite-volume limit, no
independence of the period sequence, no statement that the phase space is a point, no clustering
rate. The README says so explicitly: "Neither comparator proves that a mass gap exists or that
the infinite-volume limit and its vacuum sector are unique."

---

## 2. Hygiene grep results

Scripts: `ym/external-review/fable/scripts/X1b/hygiene.sh`, `hygiene2.sh`, `import_closure.py`.
Full output: `ym/external-review/fable/work/X1b-hygiene-output.txt` (416 lines).

```
bash ym/external-review/fable/scripts/X1b/hygiene.sh
bash ym/external-review/fable/scripts/X1b/hygiene2.sh
cd ym/external-review/fable/scripts/X1b && python3 -I import_closure.py \
    "$HOME/.cache/ym-research/OpenAI-YM-20261104/lean" <module paths…>
```

All greps are `grep -rEn --include='*.lean' --exclude-dir=.lake -- <regex> $ROOT/lean`.

**Size.** 37,657 `.lean` files: `YM/` 36,716 files and 3,305,684 lines; `YangMills/` 908 files
and 69,655 lines; `Solution/` 12; `Comparators/` 4; 17 at top level. `ComparatorChallenges/`
contains no Lean, only `Existence.json` and `Matching.json`.

| Token | Regex | Matching lines / files | What they are |
| --- | --- | --- | --- |
| `sorry` | `\bsorry\b` | **2 / 2** | `Comparators/Existence/Challenge.lean:8`, `Comparators/Matching/Challenge.lean:11` |
| `admit` | `\badmit\b` | 742 / 249 | Identifiers, hypothesis names and comment prose. In tactic position (`(^\|[;·]\|\bby\|<;>)\s*admit\s*($\|;\|--)`): **0** |
| `axiom` | `\baxiom\b` | 240 / 127 | Comment prose. Declaration position (`^\s*(private\s+\|…)*axiom\s`): 2 hits, both continuation lines of doc comments (`YM/RG04B/Envelope.lean:8`, `YM/WilsonCoeffUV/Emit/PhysicalLease.lean:8`). **0 axiom declarations** |
| `native_decide` | `\bnative_decide\b` | **0** | — |
| `unsafe` | `\bunsafe\b` | 3 / 3 | Two comments and one error-message string (`Barrel.lean:63`). Declaration position: 0 |
| `implemented_by` | `\bimplemented_by\b` | **0** | — |
| `opaque` | `\bopaque\b` | 64 / 64 | Comment prose. Declaration position: **0** |
| `@[extern`, `@[csimp`, `ofReduceBool`, `sorryAx`, `mkSorry`, `axiomDecl`, `unsafeCast`, `lcProof`, `#eval`, `#exit`, `run_cmd`, `skipKernelTC` | — | **0** each | — |
| `decide +kernel` | `decide\s*\+kernel\|decide!` | 3 / 3 | Kernel-evaluated `decide`; adds no axiom |
| `partial def` | — | 2 / 1 | Meta-level helpers in `YM/UVExtension/Orchard/Barrel.lean` |
| `import Lean` | — | 1 | Same file |
| `addDecl` | — | 2 (one in a comment) | Same file, line 55 |
| line-initial `stop` | — | 23 | All 23 inspected by eye: identifiers and structure fields (the lattice walk endpoint `stop`), none is Mathlib's `stop` tactic |
| custom `elab`/`macro`/`initialize` | `^\s*(elab\|macro\|syntax\|…\|initialize)\b` | 11 lines, 8 real | Two `simp` tactic macros; three term elaborators of the form "`X% t` = the inferred type of `t`" (all three read); one tactic that unfolds four named definitions and checks definitional equality; one command (`vintage`); one `initialize registerTraceClass`. The other three hits are comment prose |

**The one metaprogram that creates declarations.** `YM/UVExtension/Orchard/Barrel.lean` defines
a command `vintage N` that copies the type and proof term of an existing theorem or safe
definition with constants replaced by `Vintage.`-prefixed variants, and adds it with
`Lean.addDecl`. `addDecl` runs the kernel on the new declaration, so this cannot introduce an
unchecked fact; it refuses unsafe definitions and non-definition constants. It is used 23 times
in 6 files under `YM/UVExtension/Orchard/`. Consequence for a human auditor: those 23 statements,
and the lemmas stated through the `…Type%` elaborators, are not written out in the source. Their
statements exist only after elaboration.

**Role of the challenge files and whether anything depends on them.** `ComparatorChallenges/*.json`
are configuration for the `comparator` tool: challenge module, solution module, theorem name,
permitted axioms `propext`, `Quot.sound`, `Classical.choice`, `enable_nanoda: false`. The admitted
reference targets are the two `Challenge.lean` files in `Comparators/`. They state the theorem and
close it with `sorry` so that the tool can compare the solution's statement with a trusted one.
No module imports any `Comparators.*` module (grep count 0). `import_closure.py` confirms that
neither challenge module lies in the import closure of either solution; they are the only two
modules of the tree outside the union of the two closures. The project's sentence in
`sources/replay.md:41` ("The supplied comparator challenge files contain admitted reference
targets by design. They are not accepted as proofs.") is accurate.

**Import closures** (computed from `import` header lines only):

| Root | Modules in closure |
| --- | --- |
| `YangMills.Existence` (statement) | 18, all `YangMills.*` |
| `YangMills.PerturbativeMatching` (statement) | 330, of which 281 `YM.*` (includes `YM.RG.{Block,History,Activities,Masks,PathActions}`, `YM.Lattice.Support`, `YM.Source.Construction`) |
| `Comparators.Existence.Solution` | 9,997 |
| `Comparators.Matching.Solution` | 37,638 |
| External roots imported | `Mathlib`, `Batteries`, `Lean` only |

Every internal file checked in §4 is in the matching solution's closure (which omits only 19
modules of the tree). `YM/Integration/WilsonThermalReplicaChessboard.lean`, `YM/SignedWilsonExpansion/…` and
`YangMills/WilsonProof/{PublishedLattice,Construction}.lean` are in the matching closure only,
which is consistent with the project's choice to work on the matching witness.

**What the project actually replayed.** `sources/replay.md:39–41` states "No full local existence
or matching replay". The checkout contains exactly 18 `.olean` files, the 18 modules of the
existence statement closure, and `~/.cache/ym-research/nov-all-public-replay.log` lists the same
18 modules. So locally the **statement of existence type-checks**; no proof, no part of the
matching statement, and none of the internal declarations in §4.3–4.4 has been compiled on this
host by anyone. The project's own Lean library `ym/formal/MassGap` imports only Mathlib, so
there is no machine-checked bridge between a project result and the external library.

**Limits of this section.** A grep is not a kernel. It cannot see axioms in dependencies
(`lean/.lake/packages` is a symlink into the October checkout and was not examined), cannot tell
whether a file compiles, and cannot tell which imported lemmas a theorem actually uses.

---

## 3. Vacuity and triviality probes

Each probe asks whether a degenerate object could satisfy `run.Realizes free`.

| Candidate | Outcome | Enforcing definitions |
| --- | --- | --- |
| Hypothesis never satisfiable | No. SU(2) ⊂ U(2) is a `GaugeGroup` with `IsSimple` | `Geometry.lean:25–45` |
| Lattice measure replaced by something trivial or supported on flat fields | Impossible. `finiteMoment` integrates against `wilsonLaw` with Haar **probability** (`IsHaarMeasure` and `IsProbabilityMeasure`), at `β(N,p)` inside the band and with `β/log D_N → 2b_W` | `WilsonLattice.lean:29–57`, `CutoffTrajectory.lean:37–39`, `LatticeFields.lean:53–54` |
| Insertions that ignore the gauge field | Then all correlations are constants, contradicting the short-distance limits below | `ShortDistance.MaxwellLimit`, `TraceTest.shortDistance` |
| All correlations zero | Zero-point function is 1 and unit insertions delete | `TableLaws.empty`, `TraceTest.unitInsertion` |
| One-dimensional Hilbert space | Excluded. `centered` gives `⟨Ω, θ_c(f)Ω⟩ = 0`, so in dimension one `θ_c(f) = 0` for all `f`; faithfulness then forces the label of `θ_c` to vanish; by `linearInsertion` the trace two-point function is identically 0, contradicting `shortDistance` with positive amplitude | `CorrelationHierarchy.lean:182–196`, `Reconstructed.faithful`, `injective` |
| Free (Gaussian, Maxwell) theory | Passes `MaxwellLimit` but fails the trace test: the Ward-normalized free stress is traceless in four dimensions, and `excludes` rules out every finite Wick profile | `TraceTest.shortDistance`, `excludes` |
| Field content too small | `Field d ≃ B.sector d` linearly for every `d`, where `B.sector d` is the full space of gauge-invariant on-shell polynomials of weight `≤ d`; every field comes from a lattice token; labels are faithful in every phase | `ShortDistance.Frame`, `Reconstructed.represents`, `PhaseSource.faithful` |
| Fake phase decomposition | Phases integrate to the Wilson limit, are separated by their correlations, each has a unique vacuum, and train moments of the unselected limit reproduce moments of the phase measure | `Reconstructed.mixture`, `ObservablePhases.Law` |
| Phase space a single point | **Permitted**, and not degenerate: it is the case of a pure limit | — |
| Lean junk values (integral of a non-integrable function is 0, derivative of a non-differentiable function is 0) | I found no exploitable instance. `PhaseSource.integrable` is explicit and `selectedTube` ties the selected continuation to it; other integrands are continuous on compact supports inside the separated set, where correlations are smooth | `VacuumReconstruction.lean:125–133,144–147`, `Reconstructed.smooth` |

**On the trace test.** With `θ = (β(g)/2g) F²`, `β(g) = −β₀g³`, `⟨F²(x)F²(0)⟩_free = 48 dim/(π⁴x⁸)`
and `g² ≈ 1/(2β₀ log(1/r))`, one gets `⟨θθ⟩ ≈ 3 dim/(π⁴ r⁸ log²(1/r))`, independent of `β₀`. The
Lean constant `3·finrank/π⁴` is exactly this. (The free-field coefficient 48 is from memory,
unverified against a source; the arithmetic is mine.) So `shortDistance` is a real
asymptotic-freedom test with the universal constant and it is what separates the theory from
free Yang–Mills.

**Caveats that are not vacuity but matter for use.**

* The trace test concerns the selected phase. For another phase `s`, `PhaseBound`
  (`FieldMeasurements.lean:19–22`) bounds the rescaled difference of correlations by `2r^{1−δ}`,
  which is `o(1/log²)`, so the same asymptotic transfers; this is my derivation, and the project
  does not need it because `window.md:75` obtains nonvacuity in every phase from faithfulness and
  the common label space, which I checked.
* **The mass gap is absent** from both statements and from the internal `EveryPhase.Completed`.
* The physical scale is not fixed by the public trajectory law alone (the band and the leading
  slope leave `o(log)` freedom). It is fixed implicitly by existence of the limits at fixed
  period, and internally by `Selected.reaches` (`History.lean:230`: the level-0 effective
  coupling equals a fixed `bar` for all `N,p`). The project's `window.md:13` says the same: "No
  identification of a physical Λ from that leading slope alone is used."
* `Maxwell.Coordinates.covariance` (`FreeFields.lean:69–75`) uses a non-canonical left inverse
  of the shell inclusion. It is harmless if its arguments are on shell, which is plausible for
  Taylor jets of the curvature kernel away from the origin. I did not verify this. It belongs to
  an interface audit of the free reference, not to this track.

---

## 4. Citation audit

Verdict key: **A** = ACCURATE; **A−** = ACCURATE BUT WEAKER THAN USED (with the sense stated);
**M** = MISREAD; **NF** = NOT FOUND AT CITED LINES. "Checked" means I opened the cited lines and
the definitions they depend on and compared the Lean text with the project's sentence.

### 4.1 Public interface (`ym/proofs/window.md`, `stress.md`, `sphere.md`, `purity.md`, `ym/sources/frontier.md`)

| # | Project file:line | Lean file:lines | Verdict | Comment |
| --- | --- | --- | --- | --- |
| 1 | `window.md:7`, `frontier.md:18` | `YangMills/Existence.lean` (whole file; `Realizes` 41–46) | A | "one construction, one increasing period sequence, one refinement" matches the quantifier order of §1.1. `frontier.md:18` "existentially supplies a free Maxwell reference and a run … then a refinement for every increasing prescribed period sequence" is exact |
| 2 | `frontier.md:18` | `YangMills/Geometry.lean:20–46` | A | Closed unitary matrix subgroup, one-parameter Lie algebra, real nonabelian simplicity. Covers non-simply-connected and also disconnected groups, which the project treats separately |
| 3 | `window.md:13`, `star-band.md:15` | `YangMills/LatticeFields.lean:11–19` (`wilsonOneLoop`), with `50–54` and `CutoffTrajectory.lean:37–39` | A | Band `[c/2, 2c]`, fixed reference at `N=0`, `β/log D_N → 2b_W > 0` uniformly in `p`. `star-band.md`'s `b = 11n²/(12π²)` equals `2·wilsonOneLoop` for SU(n) by my computation |
| 4 | `window.md:20`, `purity.md:150` | `YangMills/FiniteVolume.lean:33–43` (`FixedPointReturns.fixedPeriod`) | A | Used on singletons strictly inside the period; the `δ` neighbourhood covers nearest-node rounding |
| 5 | `window.md:20` | `Existence.lean:24–26` (`ContinuumLimit.pointwise`) | A | Uniform on compact separated sets along `p ∘ indices` |
| 6 | `window.md:25` | `YangMills/CorrelationHierarchy.lean:117–144` (`Reconstructed`) | A | Probability, full support (`IsOpenPosMeasure`), continuity in the character, mixture identity. Compactness and the metric are fields of `Hierarchy` (lines 34–38), outside the cited range but in the same file |
| 7 | `window.md:51` | `YangMills/Wightman.lean:213–267` | A | Joint PVM, forward cone, translation group as its Fourier transform on diagonals, unique invariant vector, cyclic domain, adjoint, covariance |
| 8 | `window.md:52`, `frontier.md:21` | `YangMills/VacuumReconstruction.lean:92–153` (`PhaseSource`, `Phases`) | A | Every clause of the project's sentence has a field: `translations`, `commonAdjoint`, `continuous`, `holomorphic`, `sliceGrowth` (bound `K·gap^{−m}` uniform in real parts and spatial points), `boundary` with `tensor`, `euclidean` |
| 9 | `window.md:52` | `YangMills/LatticeFields.lean:74–87` (`AdjointOn`) | A | `starToken` maps to the adjoint label; `project` onto |
| 10 | `window.md:75` | `YangMills/CorrelationHierarchy.lean:177–202` (`TraceTest`) | A | The independence argument (unit vs centered trace) uses `centered`, `unitOperator`, `linearInsertion`, `shortDistance` exactly as available |
| 11 | `window.md:117`, `frontier.md:21` | `YangMills/Phases.lean:26–49` (`reflected`, `train`, `Law.trains`) | A | Cluster `j` shifted by `j·n` in Euclidean time, reflected word for a conjugate, limit equals `∫∏` of signatures and conjugates |
| 12 | `stress.md:25` | `YangMills/Wightman.lean:228–279` | A | W0–W3 and `Axioms` |
| 13 | `stress.md:25` | `YangMills/VacuumReconstruction.lean:50–153` (`ContinuedStress.implements`) | A | See §4.2 |
| 14 | `stress.md:25` | `YangMills/CorrelationHierarchy.lean:117–125` | A | `injective`, `covers`, `represents` are the coverage and injectivity facts invoked |
| 15 | `stress.md:25` | `YangMills/VacuumReconstruction.lean:35–40` (`wickAxis`, `minkowskiStress`) | A | Time–time coefficient `−(−i)(−i) = +1`, as the project states |
| 16 | `sphere.md:3` | `YangMills/StressTensor.lean:39–96` | A | `StressWardLaws.translation` (83–87) is a translation Ward identity with a compactly supported smooth window, for the mixture and each character |
| 17 | `purity.md:134` | `YangMills/CorrelationHierarchy.lean:11–22` (`WilsonRegularity`) | A | Continuous, gauge invariant, fixed finite stencil per token |
| 18 | `purity.md:134` | `YangMills/LatticeFields.lean:50–68` (`WilsonData`) | A | `reality`, `reflection` hold eventually in `N` for each token, as the project says |
| 19 | `purity.md:150` | `YangMills/CutoffTrajectory.lean:30–40` | A | `periodFour : 4 ∣ P_p` |
| 20 | `frontier.md:19` | `YangMills/PerturbativeMatching.lean` (whole file) | A | Own witness; `MatchedRun.realizes`; finite-order expansions only. "Two separate existential theorems do not identify their witnesses" is correct: existence uses `YM.Independent.fundedRun`, matching uses `WilsonProof.publishedRun` |
| 21 | `frontier.md:21` | `YM/EveryPhase/Extension.lean:44–74` (`Completed`, `all_characters`) | A | See §4.4 |

### 4.2 Claim (a): hypothesis (8) of `stress.md`

`ContinuedStress.implements` (`VacuumReconstruction.lean:65–87`), for a phase theory `A`: given a
field `B ∈ Field d`, a path `γ` of Lorentz transformations with `γ(0) = 1` and derivative `V`, and
`t ∈ ℝ⁴`, there are `W(τ)`, `Ẇ` (the rotated label and its derivative) such that for every
compact `X`, every real compactly supported Schwartz `f` on the time axis with `∫f = 1`, every
compactly supported spatial cutoff `c` equal to one on a ball outside which the time slab of `f`
is spacelike to `X`, and every test `m` supported in `X`,

  `i[Q, φ_B(m)] = φ_{Ẇ}(m) + Σ_a φ_B(−∂_a((t + Vx)_a m))`,  `Q = Σ_b T^{0b}((t + Vx)_b · c ⊗ f)`,

as an identity of linear maps on the common invariant domain.

Take `γ ≡ 1`, `V = 0`, `t = e_0`. Then `W(τ)` has the label of `B` for all `τ`, so `W ≡ B` by
injectivity of `toLabel d`, and `Ẇ = 0`. The identity becomes
`i[T^{00}(c ⊗ f), φ_B(m)] = φ_B(−∂_t m)`. By W2 with translation-fixed labels
(`PhaseSource.translations`), `U(a)φ_B(m)U(a)^{-1} = φ_B(m(·−a))`, so
`φ_B(−∂_t m)Ω = iHφ_B(m)Ω`. Hence `[T^{00}(c⊗f), φ_B(m)]Ω = Hφ_B(m)Ω`. Because the identity
holds as an operator identity on the invariant domain, the Leibniz rule extends it to finite
words, with one ball for the union of supports. This is exactly (8). **Verdict: ACCURATE.** The
quantifiers on `f`, `c` and "sufficiently large ball depending on the supports" match the Lean
text. The joint Schwartz continuity the project invokes is `PhaseSource.surface` with `tensor`.
Hypothesis (9) of `stress.md`, the single-channel condition, is not in the Lean source and the
project does not say it is.

### 4.3 Claim (b): blocked fields, history, kernel, schedule (`coarse-shield.md` §2, `covariant-green.md`, `star-band.md` §1, `coarse-line.md`, `diffusion.md`, `retained-band.md`)

| # | Project file:line | Lean file:lines | Verdict | Comment |
| --- | --- | --- | --- | --- |
| 22 | `coarse-shield.md:31`, `covariant-green.md:31`, `coarse-line.md:78`, `diffusion.md:35` | `YM/RG/Block.lean:39–78` | A | `density β U V = Σ_t likelihood(U,t) · noise β (prediction U t) V` (66–67), `noise β Q V = ∏_b Z(β)^{-1} exp(−β κ price(V_b Q_b^{-1}))` (63–64), `likelihood ≥ 0`, `Σ_t likelihood = 1` (`chosen`, 118). `price(u) = 1 − Re tr(u)/dim ∈ [0,2]` (`Gauge/MatrixGroup.lean:116`). "Positive mixture of products of translates of `exp(−κβ s)/Z`" is exact. The four line ranges differ slightly; all contain the definitions |
| 23 | `coarse-shield.md:33` | `YM/RG/History.lean:155–233` | A | `Rep.eval = exp(exponent)·gas` (167–170); `Selected` (225–231): `starts` (top density is the bare Wilson weight), `steps` (`Transfer`: push with the **finer** coupling `β(N,p,m+1)`), `represents` (`Conv`, with `band : β ∈ [β̂/2, 2β̂]`), `reaches`, `running` |
| 24 | `coarse-shield.md:45` | `YM/RG/History.lean:63–110` | A | `hatBeta = bar + slope·log D_m`, `hatCoupling = β̂^{-1/2}`, `monitor = exp((log log β̂)²)`, `coverSize = ⌈(log β̂)²⌉`, `threshold = g·M`, `allowance = g^{11/5}`, `forcedAllowance = exp(−M^{1/5})`, `loopCap = 2M^θ`. These are exactly the project's `X, l, M, g, t, m₀`, `g^{11/5}` and `e^{−M^{1/5}}`. `slopeConstant = 11·casimir/(24π²)` (`Gauge/Colors.lean:180–184`), which equals `2·wilsonOneLoop`: both Casimir expressions reduce to `Σ c_{ijk}²/dim` in the same trace-normalized frame (my computation) |
| 25 | `coarse-shield.md:33` | `YM/RG/Activities.lean:37–137` | A | Nonempty inventories (45), disjoint supports and exact coverage of the flag set (`admissible`, 114–116), eligibility (54–55), `gas` (129), `additive` (132) |
| 26 | `coarse-shield.md:33` | `YM/RG/Masks.lean:85–104` | A | `UsesFinal`, `inspected` = support plus every touching plaquette, `flags_agree`. Flags are sites of faces with `chord > t` (35–37) and `chord² = 2·price` (`MatrixGroup.lean:121`), matching `r_p = sqrt(2 price)` |
| 27 | `coarse-shield.md:33` | `YM/Lattice/Support.lean:50–74` | A | `covers`: union of max-metric balls, connected in steps of max-distance ≤ 1; `coverNumber` |
| 28 | `coarse-shield.md:45` | `YM/OPE/Therm/Request.lean:11–35` (`Offstage`, `Poetry`) | A | `10/width ≤ log β̂`, `10⁵(1 + paths + relaxation + …) ≤ log β̂`: these give the project's "exponent at least `10/l`", "budgets `O(l)`", "relaxation·log(2/t) = O(l²)" |
| 29 | `coarse-shield.md:45` | `YM/RG/PathActions.lean:25–235` | A | Slot norm ≤ 2 (45), `Bounds` with exponential length weights (160–172), `principal` = `β·(base + cubic + quartic) + loop` (223–225). **Trivial slip:** the file has 231 lines |
| 30 | `coarse-shield.md:54` | `YM/Integration/WilsonThermalReplicaChessboard.lean:61–86` (`purchased`) | A− | The Lean theorem: eventually in `k` there is `i ≤ k` with cell pitch `≤ l²` such that for all `N ≥ k`, all `p`, the expectation of a product of one local function per cell is at most `∏ e_j`, where a cell holding the indicator of a face with chord `> g·l¹²` may take `e_j = exp(−4l¹¹)`. The functions must be local to the radius-2 window at the cell anchor. The project's bound `exp(−(2/3)l³ b)` for **arbitrary** sets of `b` faces is obtained by an extra pigeonhole over `6·l⁸` classes and translation invariance of the blocked law (`Law.lean:52`, `retune`). That step is the project's, it is elementary and I find it correct (`4/6 = 2/3`). The hypotheses `Poetry` and `Selected` hold on the witness by #37–38 |
| 31 | `star-band.md:17` ("common-seed realization") via `reviews/bare-star-information.md:18` | `YM/Push/GRID_APPROXIMATION/Cone.lean:160–185` (`site_dep`, `connector_dep`), `65` (`reach = 10·radius`) | A (for the Lean part) | The Lean source supplies the kernel as a density and locality of frames, frame masses and connectors on windows of radius `10(J+3)L`. The representation by independent uniforms and group noises is **the project's coupling**, a standard realization of a kernel, and is presented as such. "Retained links conditionally independent given input and all seeds but the last noises, bounded log oscillation" follows from the product form of `noise` and `Conv.band` |
| 32 | `retained-band.md:105`, `reviews/pressure-audit.md:51` | `YM/Push/GRID_APPROXIMATION/Telescope.lean:34–42` (`tariff`) | A | `‖E∏Z_i − E∏O_i‖ ≤ ∏(e_i + c_i) − ∏c_i` with replicated-root bounds. Equation (7) of the project is this |
| 33 | `coarse-line.md:36` | `YM/Cells/Packing.lean:22–34` | A | `side = 2·half` from `4 ∣ side`. "The number of unit cells is even" |
| 34 | `coarse-line.md:78`, `reviews/pressure-audit.md:46` | `YM/MergeProof/South/Dine.lean:53–80` (`dine`) | A− | The lemma gives a bounded linear combination of pulled-back lenses with replicated-root error `≤ stockK·stakes/w`, not error `→ 0`. Arbitrarily small error comes from `Accent.inTime` (#36). The strengthened shrinking-support statement is, in the project's own words, "a deduction by retaining the witnesses in the proof, beyond the fields exposed by `Origin`" (`pressure-audit.md:50`). It is not a Lean statement. Supports already shrink if the grid level is taken large, so the dependence on this extrapolation appears avoidable |
| 35 | `reviews/coarse-information.md:21` | `YM/OPE/Therm/Law.lean:30–69` | A | `scene` = prior with density `eval/Z` (31–34), strictly positive (38), probability (41), equals the Wilson law at the top (`onstage`, 51), symmetric (`retune`, 52), `retro` (65): `μ^i(P F) = μ^k(F)` with `P = backTo`, the iterated conditional expectation (`KernelBasic.lean:21`) |
| 36 | `reviews/pressure-audit.md:44–45` | `YM/MergeProof/South/FinalG.lean:47–83` (`inTime`), `YM/Next/UV_STRESS/Atom.lean:24–37` (`Origin`) | A | For every `ε > 0` there is a real substitute bounded by a constant independent of `N,p`, supported in the centred cell, with replicated root of the difference `≤ ε`, late in the extraction order |
| 37 | `reviews/coarse-information.md:15`, `pressure-audit.md:43–44`, `coarse-flags.md:18` | `YangMills/WilsonProof/PublishedLattice.lean:11–31`, `Construction.lean:95–103`, `YM/FullVolume/Cross.lean:30–75`, `YM/Source/Construction.lean:34–48` | A | `publishedRun`, `publishedLattice` use `construction.{0} g hg`; `Run.makes`; `Makes.wilson : Selected`; `Family.beta N p = path.β N p N`; `Run.again` first conjunct `Ties` |
| 38 | `reviews/coarse-flags.md:19` | `YM/SignedWilsonExpansion/Public/World.lean:43–47`, `Warehouse/Election.lean:48–53,79–88`, `YM/R2I/Campaign/Accepted.lean:54–67,114–119` | A | `Construction.receipts : PaidP`, `PaidP.way : Broad`, `Broad.paid : Funded`, `Funded.stoves : OPE.Therm.Poetry R.family.path.levels`. The chain exists as stated. The project's remark that an arbitrary selected history need not provide these inequalities is right |
| 39 | `reviews/coarse-source.md:62` | `YM/RG05Readout/Address/Lit.lean:53–102` (`rough`) | A | Stated for general grade `d` although its comment says `d=0`, as the project observes |
| 40 | `reviews/coarse-source.md:81` | `YM/MergeProof/South/Window.lean:43–71` (`window`) | A | Intermediate-level transfer by downward induction from `j` to `k`. I checked existence and shape, not the project's step-by-step use |

**Answer to the question "real objects or extrapolations?"**

* *Real Lean objects with the attributed properties:* schedule (`Lattice.Schedule`: blocks,
  periods, denominators), calendar and hatted coupling, history and its selection predicate,
  the one-step kernel and its noise, the blocked law `scene`, the vacuum representation
  `exp(exponent)·gas` with its budgets, the band on running couplings, the matched trajectory,
  hot-face pricing on a sparse array, bounded lens substitutes, the telescoping tariff, locality
  cones, transfer positivity (`YM/Slice/Positive.lean:28–85`, `step_positive`, checked),
  period-uniform bounds (`YM/FullVolume/Discrete.lean:48–52`, `FixedBounds.bounds`, checked).
* *The project's own constructions on top of them,* each identified as such in the project
  text: the word "retained" for the blocked field `V_k`; the common-seed coupling; weak
  accumulation laws `ν` of the blocked field as `N → ∞` then `p → ∞`; the passage from the
  sparse chessboard to arbitrary face sets; shrinking supports of lens substitutes; every
  inequality derived from them.
* *Scope.* Of these inputs, the history, the kernel, the representation and the band are
  consequences of the public matching statement through `AdmissibleLattice`. `Poetry` (hence the
  chessboard and the polylog sizes of stage parameters), `Ties` (hence bounded lenses),
  `FixedBounds` and `EveryPhase.Completed` are properties of the specific term
  `construction.{0} g hg` reachable only through its structure fields. The project states this
  (`pressure-audit.md:41`: "The public existential specification alone … would not suffice").

### 4.4 Claim (c): `EveryPhase.Completed`

`YM/EveryPhase/Extension.lean:50–56`:

```
light (A : SumOfWords S) (h : finite A) : ∃ M : ℝ, 0 ≤ M ∧ ∀ i u, u∈Ioc (0:ℝ) 1 →
    (νletter L i A).real (lowE u) ≤ M*u^2
heat (A : SumOfWords S) (h : finite A) : ∃ M : ℝ, 0 ≤ M ∧ ∀ i, ∀ s ≥ (1:ℝ≥0),
    let x := stands (L.actors i).operators A
    let P := (L.actors i).momentum.region zeroE
    let r := inner ℂ x ((bHeat (L.J i) s-P) x)
    0 ≤ r ∧ r ≤ ↑(M*(s:ℝ)⁻¹^2)
```

with `SumOfWords` = finite complex combinations of field words, `finite` = every test has compact
support (`Polynomials.lean:14,83–85`), `νletter` = spectral measure of `AΩ_i`
(`Light.lean:173`), `lowE u = {0 < E ≤ u}` (`Light.lean:132`), `zeroE = {E = 0}`
(`Projection.lean:30`), `bHeat` the heat semigroup (`Projection.lean:94`). `M` is chosen before
the phase `i`. So: `ν_{i,A}((0,u]) ≤ M_A u²` for `u ≤ 1` and
`0 ≤ ⟨x,(e^{−sH} − P₀)x⟩ ≤ M_A/s²` for `s ≥ 1`, uniformly in the phase at fixed word, constants
depending on the word. **Verdict: ACCURATE** (#21). The proof of `light_bound`
(`Light.lean:221–232`) uses spacelike commutation (`late`, 208) and cone support (`cave`), as
`frontier.md:21` says. The project's conclusion that neither bound excludes spectrum near zero is
correct. `Completed` is a statement about `Spec.Final`, an internal structure; it is in the
import closure of both solutions but is not a field of the public `Reconstruction.Phases`.

### 4.5 Additional internal citations checked in the reviews that the proofs lean on

| # | Project file:line | Lean file:lines | Verdict | Comment |
| --- | --- | --- | --- | --- |
| 41 | `reviews/internal-infrared.md:16` | `YM/EveryPhase/Light.lean:34–130` (`annulus`), `132–232` | A | Ring estimate `μ(ringE u) ≤ fee·u²` from compact spatial support of the averaged commutator; `dyadic` sums rings |
| 42 | `reviews/internal-infrared.md:45` | `YM/Slice/Positive.lean:28–85` | A | Positive semidefiniteness of the one-step weight and of the gauge-averaged heat kernel for `β ≥ 0` |
| 43 | `reviews/internal-infrared.md:61` | `YM/FullVolume/Discrete.lean:48–52` | A | Bounds on lattice moments and finite differences, eventually in `N`, for all `p`, at fixed clearance |
| 44 | `reviews/coarse-information.md:21` | `YM/RG/History.lean:155–241`, `YM/Push/GRID_APPROXIMATION/Iterate.lean:24–29` | A | `partition_eq`; `backTo`/`pushTo` use the finer coupling at each step, as the project stresses |

---

## 5. What survives if the external construction is wrong or misidentified

Two different failure modes must be separated.

*Mode 1: the Lean library does not check, or checks something other than what was reported.*
*Mode 2: it checks, but the object is not the Yang–Mills theory of the official problem*
(perturbative identification, composite operators, scheme conversion: the open items the project
lists in `frontier.md:20`).

This classification follows the dependencies **stated** in the proofs and the ledger. I did not
audit the proofs themselves; that is the work of other tracks.

| Group | Ledger IDs and files | Mode 1 | Mode 2 |
| --- | --- | --- | --- |
| Pure mathematics and the project's own Lean | F, SE, TT, N; `ym/formal/MassGap` (imports Mathlib only) | Unaffected | Unaffected |
| Statements about the bare Wilson measure at given `β`, boxes and periods | DF, WF, WC, WM, WE, MC, UV, ST, HT, WD, LR, EX, FS, BS, the bare parts of CG and CT; `plaquette-healing`, `wilson-*`, `maxwell-*`, `extensive`, `trial`, the finite-lattice part of `purity` | Unaffected. Where "matched" cubes appear (BS, part of P) only the relation `β = (2b_W + o(1)) log D` is used, which is then a hypothesis on a parameter family | Unaffected |
| Abstract signed-gas and information lemmas | SL | Unaffected as mathematics | Unaffected |
| Conditional implications from an abstract hierarchy with the listed public properties | S, M, R (`window.md`), D (`stress.md`), C, U, B (`sphere.md`), TF, MH, NE, LP, thermal fidelity, K, MI | Remain valid implications. They lose their only claimed instance, so they become statements about a hypothetical object | Remain valid for the object the Lean theorem describes. Their relevance to the Millennium problem is lost |
| Results using the block history, the last kernel, the vacuum representation, hot-face prices or bounded lenses of the matching witness | CS, CL, PA, SW, LD, LO, ED, SF, FB, MS, RB, RF, SG, SB, the retained clauses of CG and CT, the bounded approximants in K; `coarse-shield`, `coarse-line`, `phase-area`, `sweep-propagation`, `diffusion`, `diffusion-limit`, `entropy-volume`, `block-scale`, `retained-band`, `retained-gap`, `star-band` | **Collapse** to statements about an unspecified blocking scheme with the properties of `coarse-shield.md` §2. The project anticipates this ("For another blocking scheme the following conditions must be checked anew") | Remain valid for that object, relevance lost |
| The existence and identification claims themselves | E, CQ, G, J | Collapse | Collapse |

No ledger row claims an unconditional result about continuum Yang–Mills, and the open rows I and
G are marked open.

---

## 6. Overall judgment

**Fidelity of reading: high.** In 44 checked citations I found no misreading and no citation that
fails to land on the declaration described. The project's paraphrases track quantifier order
(for example "eventually in `k`, then all `N ≥ k` and all `p`" for the chessboard, "finer
coupling at each step" for the kernel, "eventually in `N` for each token" for reflection), and in
several places the project is more careful than the source comments (#39). The two places where
the Lean statement is weaker than the use (#30, #34) are supplemented by explicit project
arguments that are labelled as the project's.

**Three structural weaknesses remain, none of them a misreading.**

1. **Nothing beyond the existence statement was compiled.** The local build has 18 modules.
   The blocked-field results rest on declarations in a library of 37,657 files that this project
   has only read. The project says this in `replay.md` and in each affected proof. The report of
   comparator success is external.
2. **No machine-checked bridge.** The project's Lean code does not import the external library.
   Every correspondence in §4 is prose. Given that the external identifiers are deliberately
   non-descriptive (`Poetry`, `stoves`, `dine`, `grilled`) and that some statements exist only
   after elaboration (`vintage`, `…Type%`), a prose reading by one model family, checked here by
   a second reader on a sample, is weaker evidence than a short Lean file restating the dozen
   facts actually used. Such a file cannot be built on this host.
3. **Witness-specific inputs.** Part of what the retained-field programme uses is not implied by
   either public theorem. It holds for the particular term `construction.{0} g hg`. A committee
   endorsement of the two headline statements would not by itself endorse these inputs, although
   they are kernel-checked whenever the matching solution builds, since all cited files are in
   its import closure.

## Things the project claims that the Lean text does not support

None found at the level of misattribution. The following are **not** in the Lean source and
should not be cited as if they were; the project text already marks each as its own deduction:

* the common-seed realization of the kernels (`star-band.md:17`, `bare-star-information.md:13`);
* weak limit laws of blocked fields at a fixed stop (`retained-gap.md:9`);
* hot-face probabilities for arbitrary face sets (`coarse-shield.md:54`);
* shrinking supports of lens substitutes obtained "by retaining the witnesses in the proof"
  (`pressure-audit.md:50`, used in `retained-band.md:103`);
* hypothesis (9) of `stress.md` and every decay, entropy or contraction hypothesis in the
  conditional theorems.

Minor: `coarse-shield.md:45` cites `PathActions.lean#L25-L235` for a 231-line file.
`replay.md:41` says "comparator challenge files"; the `sorry` targets are in `lean/Comparators/`,
and `lean/ComparatorChallenges/` holds only JSON.

## Scripts run (commands and outputs)

1. `bash ym/external-review/fable/scripts/X1b/hygiene.sh` — counts and locations in §2.
2. `bash ym/external-review/fable/scripts/X1b/hygiene2.sh` — tactic and metaprogramming probes,
   challenge imports (0), `set_option` inventory (no kernel-skipping option), local `.olean` list
   (18), manifest check (`37673`, `sha256sum exit=0`).
3. `python3 -I import_closure.py "$HOME/.cache/ym-research/OpenAI-YM-20261104/lean" …` — closure
   sizes in §2 and membership of each cited file.

Combined output: `ym/external-review/fable/work/X1b-hygiene-output.txt`. First lines:

```
## revision
c1bb5a5566b2bad9d593980d470439f815895317
## tracked-file status (should be empty)
?? lean/.lake/
…
sorry :: regex /\bsorry\b/ :: 2 matching lines in 2 files
native_decide :: regex /\bnative_decide\b/ :: 0 matching lines in 0 files
axiom_decl :: regex /^\s*(private\s+|protected\s+|noncomputable\s+)*axiom\s/ :: 2 matching lines in 2 files
…
local .lean modules: 37657
Existence solution closure: 9997 {'YM': 9898, 'YangMills': 83, 'Solution': 12, …}
Matching solution closure: 37638 {'YM': 36715, 'YangMills': 908, …}
YangMills.Existence (statement) closure: 18 {'YangMills': 18}
challenge modules inside a solution closure: []
```

## Coverage limits

* **No build, no kernel check.** I cannot say that any external declaration type-checks, that
  the two solutions prove the two challenges, or which axioms they use. I report text.
* I read the public interface essentially in full (about 2,000 lines) and roughly 3,000 lines of
  internals out of 3.3 million. For internal declarations I unfolded the definitions that carry
  the cited property (`price`, `chord`, `flags`, `noise`, `scene`, `rootTest`, `backTo`, calendar
  quantities) but not the whole dependency cone. Predicates such as `Seam`, `Interior`, `room`,
  `Served`, `Ride`, `Scrim`, `Wakes`, `Moonlit` were taken at face value.
* The citation table covers all hyperlinked citations in the nine named project files plus
  `coarse-line.md`, `diffusion.md`, `purity.md`, and a sample from six reviews. It does not cover
  the roughly 250 further citations in `ym/reviews/` (for example the 28 in
  `log-period-audit.md`).
* "Accurate" means the Lean text says what the project says it says. It does not mean the
  project's downstream inequalities are right. I re-derived only identity (8), the hot-face
  arithmetic, the one-link energy bound (2) of `coarse-shield.md`, and the SU(n) normalization.
* I did not examine the October submission, the informal manuscript, the committee assessments
  or the comparator records, nor Mathlib and Batteries.
* The free-field coefficient used to sanity-check the trace-anomaly constant is from memory.
* The dependency classification in §5 follows stated dependencies and ledger text, not an audit
  of each proof.
