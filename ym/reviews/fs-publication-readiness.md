# Verification and publication readiness of the revised Comment

22 December 2026 · [Manuscript and mathematical supplement](../critique/faizal-shabir/output/pdf/scale-direction-and-summability.pdf) · [Complete LaTeX](../critique/faizal-shabir/paper.tex) · [Standalone ZIP](../critique/faizal-shabir/output/scale-direction-and-summability.zip) · [Concordance](../critique/faizal-shabir/CROSSWALK.md) · [Editorial decisions](fs-editorial-revision.md)

**Recommendation.** The unsigned Comment is ready for a qualified human mathematical review. Before any submission, a responsible author should check the interpretation of the cited construction, approve the attribution and AI disclosure, choose the venue and settle licensing. No submission, public release or contact with researchers was made.

## What the reader can conclude

For a fixed pair, convergence of a sum makes each sufficiently late tail small. It need not make the tails small uniformly over a changing family. For the stronger local law with small bare inputs, R5 ties the full scalar difference sum at equal step numbers to the distance between the reciprocal bare couplings. Matching the reciprocals suffices for the response estimate. T1 misses this condition. T2 meets it and has a vanishing total one-step error, yet its two time-one correlations stay apart. That example now appears in the main argument.

The numerical comparison requires assumptions whose physical compatibility remains open. Decreasing coupling and contraction of irrelevant activities point in opposite directions in the cited setup. Equal step numbers can represent different physical scales. No proof places the matrix example in the claimed regulator class. The Comment identifies missing implications. It establishes neither inequality of actual continuum limits nor a result on the physical mass gap.

The [editorial record](fs-editorial-revision.md#three-technical-questions) resolves the overbroad equation range, the conditional normalization discrepancy and the two telescopes. The [source register](../critique/faizal-shabir/SOURCES.md#editorial-source-checks) identifies the June v1 PDF and source used. The [earlier audit response](fs-revision-report.md) remains the record of literature coverage and attribution. Priority is unresolved, including for the specific R5 comparison. Trench’s 1992 paper and parts of the constructive literature remained inaccessible. The December Lean archive was examined as prior art and was not replayed in this check.

## What was reviewed

- The [first](fs-editorial-reader.md) and [second](fs-editorial-second-reader.md) isolated readings of successive drafts led to more explicit arguments on pp. 3 and 7–8. The [last isolated reader](fs-editorial-final-reader.md) saw only the final pp. 1–10, without navigation, earlier feedback, repository context or a description of the intended contribution. All ten extracted pages rendered identically to the main text at 82 dpi with Poppler. The reader recovered the central comparison and fixed-time limitation. Complete proofs of the secondary examples still require the supplement.
- The [adversarial review](fs-editorial-math.md) caught two potentially overbroad readings. The revised S2 states the pointwise law on the whole interior. The ordering argument for a family of interpolants specifies the step-function convention. A [second comparison](fs-editorial-delta.md) checked the final TeX against the reviewed edits. The [source review](fs-editorial-sources.md) and the lead’s separate reading are reconciled in the editorial record.
- Relative to `d08b019`, the proof set retains the 283 explicit theorems and adds three. [uniform_costs](../critique/faizal-shabir/formal/FSComment/Article.lean#L122) bounds both terms in the R4 explanation before they are combined in R5. [row_budget and terminal_identity](../critique/faizal-shabir/formal/FSComment/Rows.lean#L61) give the quantitative row estimate and the general finite subtraction. The [final formal review](fs-editorial-costs.md) checked that the choice of positive contraction factor strengthens a conclusion without adding an input. No prior theorem was dropped.
- All readings were performed by AI agents. The project owner designed and supervised the framework and directed the investigation. Agents performed the mathematical research, formalization and substantive drafting. The owner has no advanced mathematical training and cannot independently certify the reasoning. There has been no external scholarly peer review of this revision.

## Rendered document

All twenty pages were inspected as rendered pages. The main text occupies pp. 1–10, mathematical Appendices A–D occupy pp. 11–17, verification and disclosure appear on p. 18 and references on pp. 19–20. After the last edits, fifteen pages matched the previously inspected rendering byte for byte as PNGs. Pages 1, 3 and 6–8 were re-inspected. The final build produced no flagged box, font, cross-reference or citation diagnostic. No visible clipping, broken tables or misplaced equation qualifiers were found.

The [pagination and archive checks](fs-editorial-check.py) can be repeated from the repository with `python3 ym/reviews/fs-editorial-check.py` using Python 3.10 or later, pypdf and Poppler’s `pdftotext`. This run used Python 3.12.3, pypdf 6.21.4 and Poppler 24.02.0.

- All 211 internal links resolve. All 42 directed links among statements, proofs and concordance entries start and end on the intended pages. The R5 and reference bookmarks land on pp. 8 and 19.
- All 31 bibliography keys are cited and linked. The 38 distinct external destinations agree with the TeX. This comparison does not test continuing online availability.
- Both extraction tools returned `python3 verify.py --cache` with two ASCII hyphens. All 20 fonts are embedded subsets. Four lack explicit Unicode maps. For a faithful copy of a formula use the TeX. PDF accessibility has not been certified.
- In throwaway copies the index rejected a repeated proof target, a displaced equation label, a nonexistent theorem and an unmatched bibliography key. The [index](../critique/faizal-shabir/verify.py) checks (D), (W), the ordered inventory of (1)–(21), result labels, source anchors and declaration names. Whether each theorem expresses the intended prose requires separate mathematical assessment.

## Distribution identifiers

The scope is the Git tree `e4e7701aaa16080779eeb266dfb87792929ae4e3` at `ym/critique/faizal-shabir`, with formal subtree `0120c5e633e9cf3d3e519f67299300268f576681`. Review files live outside this tree so they can identify the tested package without changing it.

| Input | SHA-256 |
| --- | --- |
| Standalone ZIP | `dc262fa9536e074f4b701eec2d50426845b8811333cb7d72ad222a78aac84797` |
| PDF | `501ceef52d8cc62f9022481be8390c12284b37cb6d895dfccf82cf4e9e5014b8` |
| `paper.tex` | `f317935e494637966ddd596b3baa116e17f1d661b7a5128ce3a32b3ac0a5e2df` |
| `verify.py` | `d01d09d8dcbb4b26ce223ca28dbb25f45244bbd788ab8b7badd50016836576fd` |
| `formal/lake-manifest.json` | `1601ad575e9ed4fe084a67e9d968f3176a3332e0746c9991207d87a566da08a6` |
| `formal/IndependentAxiomWalk.lean` | `9dc263162fb2e16ae6d26c7be4bbc542de3aae9e034bed4edf8bfbe5d3f056e2` |

## Clean reproduction

Run the following in a shell starting in the directory containing the ZIP. See the [installation notes](../critique/faizal-shabir/README.md#reproduce-the-proofs) for prerequisites and cache use. The build used Linux x86-64, Tectonic 0.17.0 with its default resources, Lean 4.32.0 (`8c9756b28d64dab099da31a4c09229a9e6a2ef35`) and Mathlib `81a5d257c8e410db227a6665ed08f64fea08e997`.

```sh
set -eu
archive="$PWD/scale-direction-and-summability.zip"
sha256sum "$archive"
work=$(mktemp -d)
unzip -q "$archive" -d "$work"
cd "$work/scale-direction-and-summability"
test ! -e formal/.lake
sha256sum -c SHA256SUMS
./build-paper.sh --check
python3 -u verify.py --cache
sha256sum -c SHA256SUMS
python3 bundle.py
cmp output/scale-direction-and-summability.zip "$archive"
```

### Results from the identified ZIP

The extraction began with no `formal/.lake`. The ZIP (620,980 bytes) contained 55 inputs plus `SHA256SUMS`. All inputs passed their initial checks. The build reproduced the complete PDF (178,671 bytes) exactly. A separate export of the staged Git tree also reproduced that PDF and the ZIP. Both archive checks compared bytes. The packaged README and source register turn links to repository-only reviews into plain paths. All other distributed inputs are byte-identical to their repository counterparts. No proof depends on those reviews.

| Check | Observation |
| --- | --- |
| Source coverage | 14 labels, 36 proof modules plus the root, 286 explicit theorems, one entry each in the concordance. The set difference against `d08b019` was exactly the three additions above. |
| Build and dependencies | Lake reported success for 2,553 jobs. All nine dependency checkouts matched the manifest and passed Git cleanliness checks. The Mathlib cache reported 2,426 already-cached files. |
| [Axiom guard](../critique/faizal-shabir/formal/Audit.lean) | 686 local declarations, including 398 noninternal theorem entries. There are 397 distinct such names. The generated `residual.eq_1` occurs twice with matching types and bodies. |
| [Independent proof-term walk](../critique/faizal-shabir/formal/IndependentAxiomWalk.lean) | 686 local entries including 553 theorem entries, 106 definitions and nine each of inductives, constructors and recursors. The walk reached 37,310 constants transitively. Only `Quot.sound`, `Classical.choice` and `propext` were reached as axioms. Neither audit found an admitted proof or unauthorized axiom. |
| Fresh replay and regeneration | `lake env leanchecker --fresh -v FSComment` passed. All 55 SHA-256 checks passed again after replay. The extracted project regenerated a byte-identical ZIP. The full run exited successfully. |

The clean check ran from 18:43:42 to 18:51:06 UTC on 22 December 2026. No process-limit denial or out-of-memory event was recorded by the host control group. Earlier development runs on superseded ZIPs do not enter these results.

The guard and the term walk use different methods within the same Lean environment. The walk follows dependencies of types and bodies, including those in imported libraries. The fresh check uses Lean’s own kernel. It excludes unsafe and partial declarations. The guard verifies that the only such local entries are the generated execution helpers `active._unsafe_rec`, `envelope._unsafe_rec` and `euler._unsafe_rec`. The corresponding safe definitions and theorems remain in scope. The pinned toolchain and cached dependencies are part of the trust boundary. A clean project build does not rebuild Mathlib from source, authenticate ignored build products or validate the historical reading of a source article.
