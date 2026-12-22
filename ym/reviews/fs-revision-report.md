# Revision report for the Faizal–Shabir Comment

22 December 2026 · [Comment and mathematical supplement](../critique/faizal-shabir/output/pdf/scale-direction-and-summability.pdf) · [Standalone distribution](../critique/faizal-shabir/output/scale-direction-and-summability.zip) · [TeX](../critique/faizal-shabir/paper.tex) · [Proof inventory](../critique/faizal-shabir/CROSSWALK.md) · [Source register](../critique/faizal-shabir/SOURCES.md)

**Recommendation.** Retain the unsigned draft as a technical Comment for expert review. The strongest reason to read it is the contrast between a successful scalar comparison and a failed inference about correlations. Even under the stronger printed recursion, summability at each fixed start, uniformity as the starts change, and equality at a fixed physical time are three separate questions. The proof artifact makes those distinctions checkable. The evidence does not warrant a claim to have discovered the principal objections, a new general theory of iteration, a repair for the physical construction, or a conclusion about the mass gap.

The reviewed research revision was `8286be63eb832b551e64a747296907016cdfcd0c`. The independent Claude Fable 5.2 review remains on `t3/review-yang-mills-paper` at `28032ae4187d3cdafee0fe3fd9e368ce8759b329`. We examined the lead documents, all six reports and the evidence files under `ym/external-review/fs-comment/` at that commit. The later reproduction below concerns the corrected package at `7d7d6b7e85c075f8a9cd1cd880f414c10eac6a17`. The new reports and this ledger are outside the ZIP to keep the verification record separate from its subject.

## What survives the wider search

| Results | Assessment and evidence |
| --- | --- |
| S1, S2 | Prior public criticism and standard running-coupling physics. The fixed positive comparator and both finite step errors make the necessary assumptions explicit. The one-loop inverse-square calculation is exact for the truncated law. |
| S3, S4 | Useful applications. S3 bounds the number of matched cells with endpoint precision and shows why ratio accuracy alone is weaker. S4 uses standard Hermite interpolation to fit one sequence. Szekeres and Takens study iteration of a common map, a distinct problem. Neither the interpolating curve nor its error bound supplies an autonomous beta function for all data. |
| H1, H2 | The divergence is elementary and was already raised publicly. The logarithmic cost of an iterated upper bound follows by standard comparison. The readout table and analytic maps show exactly what the bounds permit. An equality recurrence for a majorant does not give a lower bound on an actual discrepancy. |
| H3 and Ψ | The Euler correction is classical. The explicit threshold and two-sided bounds are a direct diagnostic. The mixed feedback obstruction predates this work. The fixed-point curve and the factor of two in (10.68) versus (10.72) are convenient equation-specific tests. We found no earlier treatment of that exact quarter normalization in the sources examined. Its priority remains open. |
| R1, R2 | Weighted summation, Chung comparison and remainder calculus are established. R1's quartic witness shows the limit of a universal separate-power test. R2 is a useful synthesis for a given pair. Cancellation concerns the first absolute moment. On the successful side the residual difference itself is absolutely summable. |
| R3, R4 | Elementary invariant-region and branch arguments for numerical inequalities. Semi-attractive dynamics and constructive flow estimates provide precedents. Quadratic bare activity is allowed. The multiplicative activity law and the orientation remain separate assumptions. |
| R5 | The most useful quantitative refinement. Single-path quadrature and reciprocal comparisons have strong precedents. The estimate retains the terminal term and controls an absolute difference sum even with order changes, independent maps and the initial mixed transient. We did not establish historical priority or a novel method. |
| T1, T2 | Purpose-built witnesses for standard limitations of interchanging limits and accumulating local errors. The moving block stays large when the reciprocal starts remain separated. Even with equal bare values and vanishing total one-step cost in the rows, the time-one correlations differ. Earlier public checks cover finite accumulation and missing endpoint control. |
| Lean | The contribution is a separately reproducible proof collection for these precise implications. Prior Agda and Lean artifacts cover related examples. The December archive contains overlapping asymptotic proofs. No claim of first formalization is warranted. |

**Constructive field theory.** The [detailed comparison](../critique/faizal-shabir/literature/constructive.md) translates the test into the quartic variable. BBS (2.12) and the book (B.6.12) already provide the single-trajectory mechanism. Gawędzki–Kupiainen treat critical tuning and changes of cutoff. Hara–Tasaki (4.17) compares mass perturbations at common quartic input. Feldman–Magnen–Rivasseau–Sénéor use reciprocal variables and a summable sequence of changes in cutoff at fixed output scale. These are substantive precedents. None of those inspected estimates by itself computes the absolute sum over equal steps from independent bare starts. We examined the original massless lattice and Gross–Neveu scans, Hara–Tasaki's own exposition and later applications. Full access failed for the two detailed Hara series papers, the FMRS infrared paper, the earlier hierarchical pair and the Les Houches lectures. An intermediate estimate in an inaccessible paper could change the assessment.

**Signed perturbations.** The [Trench study](../critique/faizal-shabir/literature/trench.md) covers the 1993 paper, subsequent generalizations, second-order comparisons, nonhomogeneous systems, matrix summability and Migda's remainder operator. Trench's selected-mode theorem assumes convergent coefficient perturbations. The drift in R2 has harmonic order, while the signed forcing is additive. Migda's weighted remainder lemma gives the forward bound directly. The reverse argument uses R1 on the transformed difference. We could not retrieve the complete 1992 paper and some later results were available only as abstracts or restatements. Equivalence of their intermediate arguments is unresolved.

The [classical iteration record](../critique/faizal-shabir/literature/asymptotics.md) and [scaling and evolution record](../critique/faizal-shabir/literature/embedding.md) distinguish primary scans from translations, OCR and abstract-only checks. De Bruijn §8.5 already treats sequences, contrary to a fixed-germ-only reading. Stević's zero-coefficient remark and proof of Theorem 2 give more information in the Euler case than the audit's leading logarithm. Pólya–Szegő concerns the leading equivalent. Chung's Lemma 1 applies with an exponent strictly between one and the smaller of the available power and damping margins. Polyak §2.2.1, Lemma 3 and corollary cover the constant contraction. Szekeres gives a scaled difference limit for a common map. Ueda's neutral coordinate is quadratic. Lax–Richtmyer uses consistency on solutions of a prescribed evolution. The power bound here needs no generator. The register also records the limited Chernoff check. None of these sources is imported by the Lean project.

## Disposition of CORRECTIONS.md

| Item | Decision and implementation |
| --- | --- |
| 1.1 | Adopted. The opening, local citations and dated register identify DASHI, RAKL_math, qs, YM-W04, YM-O03, RGENTRY, Liu and Figurelli. We distinguish contributor dates from server records. RAKL #166 already identified both grids. #172 and #178 also anticipate the two terminal tests. We credit the warnings without adopting a universal linearized rate or a necessarily nonzero logarithmic coefficient. |
| 1.2 | Adopted. H3 credits classical iteration and the December I.16–17 results where the Euler example appears. For the exact cubic the logarithm has coefficient 3a/2. Our proof supplies the explicit step constants and starting threshold. |
| 1.3 | Adopted. The abstract, direction discussion, conditional section, R5 and scope distinguish the printed orientation from physical blocking. Lowering momentum grows the weak coupling. A scalar inverse cannot supply reversed activity bounds. The comparison begins at equal bare step numbers. |
| 1.4 | Disclosure adopted. The owner designed and supervised the framework and directed the investigation. AI agents did the mathematics, formalization and substantive drafting. The owner has no advanced mathematical training and cannot independently certify the reasoning. No name, affiliation or credential was supplied. Authorship expressly awaits approval. |
| 2.1 | Adopted with corrections. [December comparison](../critique/faizal-shabir/literature/december.md) gives PDF pp. 219, 233–234, the release asset, toolchain, hashes and actual declarations. H.31–32 discuss physical cost. I.29 controls a cubic-weighted maximum with common terminal data via an inverse-square derivative estimate. R1 telescopes a directly factored difference under a weighted forcing hypothesis. The mechanisms are related but their inputs and conclusions are not nested. **R5 does not compute I.31.** The latter shifts the scale by one, takes weighted maxima, sums in the horizon and separately controls physical data. The archive's `YM.UVShift.running_countermodel` in `UvNextLimit.lean` is infinite-dimensional. The printed I.34 uses two levels. Neither is the T2 assertion. We found no basis to call the follow-up a withdrawal or an equation-specific erratum. |
| 2.2 | Adopted. Gupta and the step-scaling literature fix the physical interpretation. The exact one-loop subtraction and the finite inequalities have separate proofs. |
| 2.3 | Adopted with a qualification. The controlled expansion implies the necessary cancellation for bounded individual offsets. A bounded relative offset alone gives no summability without decay information. The proof uses a common envelope with summable cubes, provided in particular by the asserted individual bounds. The quoted December expansion is attributed, and the implication from it is checked separately. |
| 2.4 | Adopted. The notes give the internal switch in Theorem 10.7, the asymptotic gloss, spacing and primed coefficient distinctions, the low-momentum statement, the four Parts and Part 4 caveat, the initial-scale suggestion and the direction of (10.78). The source map places (10.62) in Lemma 10.6. We distinguish convergence in (9.28) from equality at a finite index and the spacing factor in (9.32) from (10.58). The missing terminal term in (9.35) is credited and tested without presuming admissibility. |
| 2.5 | Adopted. The bibliography and literature studies record the exact classical comparisons, including the change to squared coupling. Stolz–Cesàro replaces the longer H1 proof. |
| 2.6 | Adopted. Liu's stated publication date is 1 October and the Zenodo creation date is 1 November. The chronology uses the latter. Liu's common-entry, summability, activity and telescope criticisms are distinguished from the unproved positive limit for a one-sided comparison. We could not locate Liu's companion [16]. |
| 3.1 | Adopted by proving the side statements. The eight principal items and further direct checks are indexed below. |
| 3.2 | Adopted. Two polynomial maps take distinct small starts and nonzero activity. The proof shows strictly positive scalar residuals and nonlinear activity increments at every index and proves the R5 bound on that pair. |
| 3.3 | Adopted. H1's general lemmas precede the specialized raw-index result. The table and concordance separate mathematical implications from source interpretation. Equation references were renumbered after moving the proofs. |
| 3.4 | Adopted. The README distinguishes explicit source theorems, compiled entries and generated names. The verifier checks the manifest, toolchain, package pins and Git status. It requires agreement between the two audits and reports generated helpers excluded from kernel replay. See the replay qualification below. |
| 3.5 | Adopted. Seven main pages, mathematical and verification appendices on pp. 8–15, references on pp. 16–17. The previous PDF had 15 pages in all. The unoptimized constants, raw time unit, compact H1 proof and relocated T2 variants are explicit. |
| Historical acceptance | Amended in the [ledger](../LEDGER.md) and project record. The original acceptances concern the mathematical scope at their named revisions. They did not adequately establish priority or assess the December archive. Their original text remains available. |

## Formal correspondence and independent challenge

All theorem names are in `FSComment`. The [concordance](../critique/faizal-shabir/CROSSWALK.md) links to each module and exact row anchor.

| Audit item | Direct coverage |
| --- | --- |
| Moving windows, final drift and failure of simultaneous endpoint conditions | `moving_windows`, `node_deficit` |
| Same-scale change and obstruction for arbitrary descending samples | `scheme_obstruction` |
| Exact sample identity and upper decrement | `sample_bounds` |
| Compact coverage with explicit 2/(m+1) | `moving_windows`, `window_cell` |
| Both decrement bounds in the zero-activity T2 example | `mesh_ratio`, `zero_activity_test` |
| T1 specialized to both families at every index | `family_bounds`, `family_shift` |
| Both coordinates of the R3 polynomial | `branch_coordinates` |
| General H1 coefficient and logarithmic rate on every shift | `Leading.scaled`, `Leading.log_cost`, `leading_series` |

The finer sub-review also motivated `smooth_open_tail`, `log_bounds`, `coincident_readout`, `reserve` and `signed_transform`. New passages use `one_loop`, `squared_update`, `upper_only`, `geometric_conflict`, `log_cancellation`, `relative_offset`, `signed_absolute` and `active_pair`. Some intermediate identities still occur inside their enclosing proofs. The main statements do not take the desired summability, invariance or terminal comparison as inputs. For instance R5 derives `Tracked` from local data and chooses its constants before the pair and response spaces. Signed tails are identified with ordered limits. The S3 hypotheses admit a matched step. The conflicting pairs of conditions are conclusions of impossibility results.

The lead used GPT-6.3 Astra at high effort. Five separate inherited research assignments covered constructive estimates, Trench, classical asymptotics, embeddings and the December sources. A Luna execution worker checked [repository provenance](fs-provenance-revision.md). The following separate inherited Astra reviews were scoped to the amended draft. Routing records identify assignments, without separate backend attestations. These are AI-assisted internal checks, without independent human refereeing.

- [Mathematics](fs-revision-math.md) and [historical sources](fs-revision-sources.md) at `ac382fc` identified the terminal issue and its prior documentation. We checked the original (9.34)–(9.35), credited [RAKL #172](https://github.com/SzeChunYiu/RAKL_math/pull/172), and added `terminal_difference`. We pinned YM-W04 and clarified T1's relation to R5.
- [Formal correspondence](fs-revision-formal.md) at `ac382fc` found two differences in side statements. `inv_product` now requires only the product smallness used in the prose. `relative_majorant` checks the right-hand side under relative offsets. `shifted_ratio` and `row_comparison` supply the requested ratio, separate initial activities and direct application of R5. The docstring and package inventory were corrected.
- [Adversarial recheck](fs-revision-recheck.md) examined `e09c190` and the edits in `7d7d6b7`. The proof walk must request theorem bodies explicitly before deduplicating names. We fixed this and also require equality with the loaded local types and bodies. The endpoint wording now excludes the conjunction unambiguously. The accepted mathematical content is unchanged by those last edits.


## Standalone reproduction

The inputs at `7d7d6b7` have formal Git tree `6edd730e5c84ca38584c6a23de476ecd67aba0c2`. These SHA-256 digests identify the files used for verification.

| File | SHA-256 |
| --- | --- |
| `output/scale-direction-and-summability.zip` | `42b5f5e05074601a443b36c6d0b26594fac0b3c8c083968dad99d69254db4b89` |
| `output/pdf/scale-direction-and-summability.pdf` | `3b24b460f928ca241aa1785a9e9ec4fcd14c5b2620151e60348a8a048625a040` |
| `paper.tex` | `01167968c390f6b281c920d5a499168cf268540dbadf1ecf056b1268522e84c1` |
| `verify.py` | `1340f5a2ad1903b2d17510e951c8bed6e931c33dc7c5b2f252f4807f68363c47` |
| `formal/IndependentAxiomWalk.lean` | `9dc263162fb2e16ae6d26c7be4bbc542de3aae9e034bed4edf8bfbe5d3f056e2` |
| `formal/lake-manifest.json` | `1601ad575e9ed4fe084a67e9d968f3176a3332e0746c9991207d87a566da08a6` |

Put the ZIP in an empty directory. The [build instructions](../critique/faizal-shabir/README.md#reproduce-the-proofs) give the prerequisites. Set `TECTONIC` to the executable path if necessary. Run with a shell that stops on errors.

```sh
set -e
unzip scale-direction-and-summability.zip
cd scale-direction-and-summability
sha256sum -c SHA256SUMS
./build-paper.sh --check
python3 verify.py --cache
sha256sum -c SHA256SUMS
python3 bundle.py
cmp output/scale-direction-and-summability.zip ../scale-direction-and-summability.zip
```

**Inputs and build.** Verification began with the exact distribution in an empty project directory, without the working project's Lake directory. Lake provisioned nine pinned packages. Lean 4.32.0 used prebuilt dependency files for Mathlib `81a5d257c8e410db227a6665ed08f64fea08e997`. The build completed with 2,553 jobs. The verifier checked the manifest digest, toolchain, package revisions and Git status, including nonignored untracked files. It checked all 14 labels, 36 proof modules plus the root import, 283 explicit theorems and their correspondence to the source index. The build and the review found no circular proof dependency. No independent compilation of Mathlib from source was attempted. The Git checks do not authenticate ignored build products.

**Logical checks.** The ordinary guard and the independent term traversal checked 683 local entries. Of the 550 theorem entries, 395 had noninternal names. These represent 394 distinct names because the compiler produced `FSComment.residual.eq_1` twice. The walker compared both copies to the loaded type and body and followed the dependencies of every entry. It reached 37,306 distinct constants, with exactly `Quot.sound`, `Classical.choice` and `propext` as axioms. No admissions or additional axioms occurred. The checks share a Lean installation and the imported environment.

**Replay scope.** We checked the [Lean 4.32 driver](https://github.com/leanprover/lean4/blob/v4.32.0/src/LeanChecker.lean) and [replay implementation](https://github.com/leanprover/lean4/blob/v4.32.0/src/Lean/Replay.lean). Fresh replay takes the loaded constant map, including eligible imports, into an empty environment. It uses Lean's own kernel, reconstructs constructors and recursors, and skips unsafe and partial declarations. The only local exclusions were the three generated `_unsafe_rec` execution helpers for `active`, `envelope` and `euler`. Their logical definitions and proofs are checked. This differs from replay of just the local project with the imports in place. Neither mode independently certifies the compiler, elaboration of imported sources, interpretation of the external papers or physical applicability.

**Negative controls.** In disposable test modules, each audit independently rejected a private admitted theorem outside the expected namespace, a new local axiom, a `native_decide` axiom, and a theorem using a forbidden imported axiom indirectly. The dependency checks rejected a modified tracked toolchain file in Cli, a nonignored untracked file in Cli and a changed manifest. The external audit's `evidence/numerics.py` also reproduced its recorded output. These are regression checks. No numerical experiment serves as a proof.

**Presentation.** Tectonic 0.17.0 rebuilt the PDF byte for byte without TeX warnings or box diagnostics. All 17 pages were visually inspected. All 180 internal PDF links resolved, including both directions for 14 result labels. All 28 bibliography keys were cited. The 34 distinct URL targets agreed with the source. This checks link construction, without implying continued online availability or primary access to every reference. All relative file links in the ZIP resolved. The distribution contains 55 checked files and `SHA256SUMS`. Only the README and source register transform links to internal reports into plain repository paths. The PDF, TeX, Lean project, verification scripts and concordance match the repository files byte for byte.

**Outcome.** Fresh kernel replay passed. Two earlier attempts on the final package terminated with status 143 during replay, once while a previous draft was also being checked and once alone. Neither produced a verdict. We observed no out-of-memory kill or process denial and could not establish the cause. The monitored serial rerun in the same clean extraction reused the packages and build products provisioned there. It repeated the PDF check, build, dependency checks, both audits and fresh replay and exited successfully. All 55 checksums passed before and after. Rebuilding the ZIP there produced exactly the original bytes. The separate repository check with `python3 bundle.py --check` matched the same digest. The following lines are from the completed run.

```text
Index passed for 14 results, 36 modules and 283 theorems.
Build completed successfully (2553 jobs).
Verified pins and clean Git trees for 9 packages.
Checked 683 declarations, including 395 named theorems.
local constants: 683; kinds: [(inductive, 9), (ctor, 9), (def, 106), (theorem, 550), (rec, 9)]
constants reached transitively: 37306
axioms reached by term walk: [Quot.sound, Classical.choice, propext]
+ lake env leanchecker --fresh -v FSComment
Kernel replay passed.
```

## Publication and communication

The present case for a Comment rests on the worked comparison of the printed inequalities with the claimed conclusion, the explicit separation of three limits and the reproducible formal record. The strongest objection to publication is overlap with earlier public criticism, classical estimates and the December treatment. Priority would need a more complete search of the unavailable works and an explicit comparison with any matching two-path theorem. A shorter venue may prefer a note centered on R5 and T1–T2 alone.

Seek a qualified human review of the mathematics and the interpretation of the renormalization argument before circulation. Compare the equations to the exact edition a venue would be asked to address. The analysis is of the June arXiv v1 text. Record any corrected grid, common-scale matching, activity estimates, terminal data or uniform physical-time argument as grounds for reassessment. Verify venue requirements, authorship responsibility and licensing before any submission. The project owner's supervision should not be represented as mathematical certification.

If the owner later approves contact after review, ask the original authors privately which scale convention and coefficient normalization they intended in (10.55), (10.57) and (10.68)–(10.72), and where the terminal comparison in (9.34)–(9.35) and fixed-time error are controlled. Supply the exact edition, a short calculation and the smallest relevant examples. Invite corrections and acknowledge the December work. No submission, external circulation or contact with the authors took place.
