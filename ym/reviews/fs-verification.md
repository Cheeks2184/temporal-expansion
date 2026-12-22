# Verification of the Faizal–Shabir comment

**22 December 2026 · Integration record.** The [article](../critique/faizal-shabir/output/pdf/scale-direction-and-summability.pdf) and [standalone supplement](../critique/faizal-shabir/output/scale-direction-and-summability.zip) address the main article in [arXiv:2606.19362v1](https://arxiv.org/abs/2606.19362v1). This record distinguishes formal verification from independent mathematical review. The project has made no submission.

## Mathematical checks

The [concordance](../critique/faizal-shabir/CROSSWALK.md) has 14 result groups and covers 253 explicit theorems in 34 Lean source modules. The following source tree is unchanged from commit `48525a56cbf1d8226a90dfdf775d89b9285d5ecf`.

```text
866a33a0d44b0d1264d727c79cd388d76eeb3ff8  Git tree ym/critique/faizal-shabir/formal
bdc4a0a88fa9dafaad004d1bd05f3609834a25cf9ae3e2166d309ffad758949a  SHA-256 verify.py
```

The project was rebuilt from the extracted proof sources without a project build directory. The nine package checkouts, including Mathlib, came from a clean provisioning of the pinned project. Each package HEAD matched the manifest and each tracked checkout was clean. The axiom audit and fresh replay passed with Lean 4.32.0. A separate run replayed the local modules. The main output from `python3 verify.py --cache` was

```text
Index passed for 14 results, 34 modules and 253 theorems.
Build completed successfully (2551 jobs).
Checked 619 declarations, including 359 named theorems.
Kernel replay passed.
```

The 359 include generated theorems. The [audit](../critique/faizal-shabir/formal/Audit.lean) examines all local declarations, including definitions, and rejects any local axiom or transitive axiom outside `propext`, `Classical.choice` and `Quot.sound`. The fresh replay uses Lean's kernel in a new environment. It does not independently verify the choice of definitions or the interpretation of the literature.

The [integrated review](fs-final-audit.md) covered the first 13 results. The [interpolation audit](fs-interpolation-audit.md) checked S4, including exact node matching, and the [cost audit](fs-cost-audit.md) checked the logarithmic limits in H1 and H2. The latter two reviews cover the additions since the first review. The [complete review list](../critique/faizal-shabir/README.md#review-record) distinguishes historical revisions. These were independent internal AI assessments, without external peer review.

## Distributed files

After the cost audit, the article added an adjacent citation to Liu §5, clarified the absence of a **strictly positive** inferred lower bound, recorded the preparation process and added the Resman journal reference. The proof inputs and cross-reference were unchanged. The final extracted sources and verification script matched the replayed inputs byte for byte. The archive passed its checksum manifest, the index check, a byte-identical PDF rebuild with Tectonic 0.17.0, and a byte-identical archive rebuild. All 15 pages were inspected after rendering. The 28 two-way result destinations, 132 internal links and 11 distinct external URLs were checked against the LaTeX source or PDF destinations.

SHA-256 relative to [the project directory](../critique/faizal-shabir/README.md) follows.

```text
fd93865687ea793a45c54e4216c7f60da75d08a23eef1f47835cad2f21a54ddd  paper.tex
106dbb7f42a1bbabd732fca5ff88098f471e46a64484591f0a1459bc2723e004  CROSSWALK.md
40ae8ebbb16a78bc1bd821ada791197ad82bc33de080ec8f28d7af6aa6bbfd08  output/pdf/scale-direction-and-summability.pdf
cd2b9fe0e1f38848842070a95addde1e9f470a415cf853cb3b47d3924746afba  output/scale-direction-and-summability.zip
```

See the [commands and prerequisites](../critique/faizal-shabir/README.md#reproduce-the-proofs) and the [primary source record](../critique/faizal-shabir/SOURCES.md). The proofs establish implications and counterexamples under the displayed numerical hypotheses. Whether the physical trajectories obey the stronger estimates and whether their limiting Schwinger functions coincide remain separate questions.
