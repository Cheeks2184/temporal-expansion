# Novelty and prior art

Revision examined: `research/yang-mills` at `8286be6`. Sub-reviews: [reports/novelty-math.md](reports/novelty-math.md) (classical literature), [reports/reception.md](reports/reception.md) (public criticism of the June paper), [reports/sgf-comparison.md](reports/sgf-comparison.md) (the December follow-up). The lead reviewer re-read every primary source cited in the tables of §2 and §3 below.

**Finding.** No result in the manuscript is new mathematics of independent interest. One result (R5) is a modest refinement of recorded estimates, one (R2) is an unrecorded tidy criterion, and three (S1 as an obstruction, S3, S4) are purpose-built statements about the reviewed text that I could not find elsewhere. Of the six main objections to §10, five were public before this manuscript; three of those five are in sources the manuscript does not cite.

---

## 1. Classification of each result

Key: **A** already known, essentially verbatim in the literature. **B** immediate corollary of a named classical result. **C** routine application, apparently unrecorded. **D** meaningful refinement. **E** genuinely original. No result reaches E.

| Result | Class | As mathematics | As a criticism of §10 |
| --- | --- | --- | --- |
| S1 direction obstruction | A/B | Sign of β plus a minimum principle | Direction error public since 11 Aug 2026 (§2). The theorem-level obstruction (no samples at all can track) is not stated elsewhere |
| S2 two-sided step | B | The step-scaling expansion with explicit constants | Sign for each direction is textbook (Gupta, hep-lat/9807028, eqs. (14.1), (14.3)) |
| S3 finite-window bound | C | Two-line drift comparison | Not found elsewhere. The cleanest new statement of the direction section |
| S4 interpolation equivalence | C | Mean value theorem plus Hermite interpolation; sits beside Szekeres and Takens | Not found elsewhere |
| H1 harmonic divergence | A/B | Stolz–Cesàro | RAKL_math #166 (Aug 2026), Liu §5; rate also in SGF (I.68) |
| H2 permissive bounds, cost | C examples, B cost | Polyak/Chung-type recursion | "Does not follow" was in RAKL_math #166 and Liu §5. Explicit witnesses and the exact rate m·P_m → d/(1−q) are not elsewhere |
| H3 logarithmic correction | A | de Bruijn ch. 8; Stević 1996; Resman Prop. 3 | Liu §5 (unproved), FujoJTOP §5.5, SGF Thm I.17 with exact coefficient and Lean proof |
| H3 remark on (10.68) | new observation | Trivial once seen | Found nowhere else |
| H3 maps Φ_d, Ψ | C | Explicit analytic witnesses | dashi_agda has the pointwise counterexample g = K = 1/100 (Aug 2026). An analytic map with a fixed-point curve is not elsewhere |
| R1 weighted criterion, p > 4 | B, example C | Robbins–Siegmund / Chung | FujoJTOP §5.5 remarks the difference is O(k^{-3/2}); SGF Lemma I.29 has the mechanism. Threshold and sharp example are not elsewhere |
| R2 signed-tail iff | C/D | Short Hardy–Copson-type argument | Not found |
| R3 dichotomy | C | Centre versus strong-stable alternative | Not found. dashi_agda has a cone repair K ≤ ηg² of the same kind |
| R4 bare-entry invariant region | C | BBS Lemma 1.3, Thm 1.4 pattern | Not found for this system |
| **R5 reciprocal matching** | **D** | Single-trajectory identity follows from BBS (2.12); the two-trajectory ℓ¹ bound and iff criterion were not found | Not found. SGF Hyp. I.31 *assumes* summable smallness |
| T1 non-uniform tails | C | Illustration of R5's necessity | Not found |
| T2 fixed-time non-identification | A/B | Lax–Richtmyer consistency; Chernoff | RAKL_math #166 (finite telescope), stevemoraco/qs PR #792 (accumulation, Aug 2026), Liu §6, SGF Prop. H.31/Cor. H.32 |

Residual uncertainty: for R5, the constructive φ⁴ and Gross–Neveu literature (Gawędzki–Kupiainen, Feldman–Magnen–Rivasseau–Sénéor, Hara–Tasaki) was not obtained in full; for R2, W. F. Trench's papers on conditionally convergent perturbations were not read. Either could contain an equivalent statement.

## 2. Prior public criticism of §10

All dates were confirmed by the lead reviewer from the primary pages through the GitHub API. "Server" means a timestamp assigned by GitHub (issue or pull-request creation). "Git" means an author-supplied commit date, which is weaker evidence.

| Date (UTC) | Kind | Source | Content relevant to the manuscript |
| --- | --- | --- | --- |
| 2026-08-05T09:33:00Z | git | [chboishabba/dashi_agda](https://github.com/chboishabba/dashi_agda), commit `8f650fd`, file `DASHI/Physics/YangMills/BalabanClayCouplingPolymerDecouplingCounterexampleExact.agda` | Agda witness g = K = 1/100 against "dominated by ½β₀g³"; conditional repair in a cone K ≤ ηg² |
| 2026-08-11T20:36:07Z | server | [SzeChunYiu/RAKL_math issue #166](https://github.com/SzeChunYiu/RAKL_math/issues/166) | Direction mismatch between §10.2 and Theorem 10.7; harmonic order of g_k²; kernel bounds do not give summability; finite telescope does not give equality |
| 2026-08-11T23:04:02Z | server | [SzeChunYiu/RAKL_math issue #189](https://github.com/SzeChunYiu/RAKL_math/issues/189) | Mixed term not dominated on a product neighbourhood |
| 2026-08-17T01:38:13Z | server | [stevemoraco/qs PR #792](https://github.com/stevemoraco/qs/pull/792) (draft, unmerged) | "an O(a) one-step discrepancy can accumulate to an order-one fixed-time discrepancy", described as Lean-checked |
| 2026-11-01 | server (Zenodo record creation; stated publication date 2026-10-01) | [Liu, doi:10.5281/zenodo.23850671](https://doi.org/10.5281/zenodo.23850671) | Square-sum divergence, logarithmic drift, weighted Chung-type criterion, telescoping failure, and breaks outside §10. Cited by the manuscript |
| 2026-11-17 | git | [ernestyalumni/mathphysics, YM-W04](https://github.com/ernestyalumni/mathphysics/blob/master/docs/plans/yang-mills-mass-gap/notes/YM-W04-faizal-shabir.md) | "a flow with the wrong sign"; g_{k+1}^{-2} = g_k^{-2} − 2b₀ log b for a coarse-graining step |
| 2026-11-23/24 | git | [FujoJTOP/yang-mills-mass-gap, CHATGPT-METHOD-RGENTRY.md](https://github.com/FujoJTOP/yang-mills-mass-gap/blob/main/research/unconditional/CHATGPT-METHOD-RGENTRY.md) | Direction error including the Theorem 10.7 switch; "O(log k), not + O(1)"; true difference O(k^{-3/2}), summable |
| 2026-12-18 | arXiv | [Shabir, Gunara, Faizal, arXiv:2612.30552v1](https://arxiv.org/abs/2612.30552v1) | See §3 |

Qualifications that the manuscript's authors may fairly make when citing these:

- Every GitHub item is an AI-assisted working note, not a refereed or archived publication. None states a theorem with hypotheses.
- I read the issue bodies, PR descriptions and files. I did not compile any Agda or Lean source, and for stevemoraco/qs only the PR description was visible. "Machine-checked" is those authors' label.
- The 5 August date rests on a commit date. The server-dated lower bound for the mixed-term objection is 11 August.
- GitHub code search covers default branches of indexed repositories only. Other audits may exist.

Not found anywhere: the factor of two between (10.68) and (10.72)/(10.74); an iff criterion for the summed trajectory difference; a theorem-level descending-grid obstruction; a formal proof of the harmonic or logarithmic-cost statements about §10.

Status of the reviewed paper on the record (22 Dec 2026): no erratum, comment, reply, expression of concern or retraction was found for the *Fortschritte der Physik* article or the four companion parts; both arXiv items are v1; no author reply to any critic was found. PubPeer, Reddit, Google Scholar and the publishers' article pages could not be checked.

## 3. What the manuscript contributes beyond the December follow-up

Source read: arXiv:2612.30552v1, Appendix I in full (Def. I.14, Lemma I.16, Thm I.17, Hyp. I.25–I.26, Lemma I.29, Hyp. I.31, Cor. I.34) and Prop. H.31/Cor. H.32; public Lean archive [aslone186/yang-mills-mass-gap-lean](https://github.com/aslone186/yang-mills-mass-gap-lean), release v1.0.0, Lean 4.36.0. The archive was read, not compiled.

### 3.1 What the follow-up already has

| Topic | Follow-up | Consequence for the manuscript |
| --- | --- | --- |
| Sign of the coarse-graining step | Hyp. I.25, eq. (I.119): u_{k+1} = u_k + β₀u_k³ + …, "runs from the cutoff toward the physical scale" | The authors have adopted the corrected orientation, by hypothesis and without acknowledging an error |
| Scalar ultraviolet map | Negative cubic kept for the scalar inverse only; "forward ultraviolet hyperbolicity is not a property of the Yang-Mills coarse-graining map" | Matches the manuscript's remark that scalar reversal does not carry the other bounds |
| Logarithmic correction | Thm I.17, eq. (I.65): g_n^{-2} = 2β₀n + ((3β₀² − 2β₁)/(2β₀)) log(n+1) + O(1); Lean `YM.Marginal.quantitative_decay` | **Contains the Euler half of H3** (β₁ = 0 gives coefficient 3a/2) and the rate half of H1 under stronger hypotheses |
| Square sum | Σ_{j<n} g_j² = (1/(2β₀)) log(n+1) + O(1) | Concedes non-summability, the point of H1 |
| Near-isometry in h | Lemma I.29, eqs. (I.159)–(I.161) | The mechanism of R1 and of the "Hypothesis 1 granted" paragraph |
| One-step defect must be O(a) | Prop. H.31, Cor. H.32: "a fixed dimensionless error estimate does not control the continuum form" | The principle behind T2 |
| Entry into the weak-coupling domain | A hypothesis | Replaces Lemma 10.5/Theorem 10.6 of the June paper |

### 3.2 What the follow-up does not have

Verified absent from its text and, by search, from its Lean archive:

1. **Any statement that the June §10 is wrong.** It cites the June paper only as "Earlier work of the authors", cites no critic, and names none of (10.55)–(10.81). The manuscript ties each defect to a printed equation. This is its main documentary contribution.
2. **S1 as an obstruction, S3 and S4.** The follow-up has no continuous coupling function, no window bound and no interpolation statement.
3. **H2**, including the exact cost m·P_m → d/(1−q). The follow-up has upper bounds for an additive recursion only.
4. **Explicit analytic counter-models** Φ_d and Ψ. Its hypotheses exclude such maps by fiat.
5. **R1's threshold** (p > 4 with magnitude bounds only, sharp at p = 4) **and R2.**
6. **R3–R5.** In particular the follow-up's Hypothesis I.31 *assumes* a summable inter-horizon defect. R5 computes the corresponding quantity for the printed recursion: a·Σ|x_n − y_n| = |1/z − 1/w| + O(z+w).
7. **T1 and T2 as explicit counterexamples**, and the link to Theorem 9.3 of the June paper.

### 3.3 Where the follow-up undercuts the manuscript's framing

No mathematical contradiction was found. Three framing problems:

1. **"Hypothesis 1 granted" grants a bound that (I.65) shows is generically false.** |h(x_n) − 2an| ≤ C holds only if 2β₁ = 3β₀². The conclusion survives for two sequences with the same coefficients, because the logarithms cancel in the difference.
2. **R3–R5 keep the June orientation**: the coupling decreases while activities contract along one index. The follow-up assigns these to opposite directions. The repairs are correct mathematics about a system that is not a Yang–Mills coarse-graining flow.
3. **R5 aligns trajectories by step index from the bare coupling.** The follow-up compares at a common physical scale with a common terminal coupling. The manuscript does not argue that index alignment is the comparison relevant to (10.78)–(10.81).

## 4. Novelty of the formalization, separately from the mathematics

| Question | Answer |
| --- | --- |
| Is it the first formal check of a criticism of this paper? | No. Agda and Lean items dated August 2026 exist (§2), by their authors' description |
| Is it the first Lean formalization touching this mathematics? | No. The follow-up's archive formalizes Thm I.17, which contains the Euler case of H3 and a stronger form of H1's rate |
| What is formalized here and, as far as I can find, nowhere else? | S1–S4, H2, the (10.68) conflict, Φ_d and Ψ, R1–R5, T1, T2 |
| Does formalization add mathematical content? | No. Every proof is short enough to check by hand, and I did so. Its value is assurance and reproducibility |
| Is the artifact of good quality? | Yes. Pinned toolchain, no escape hatches, a guard that rejects the four injected failures I tried, fresh kernel replay, and statements that match the paper. See [FORMALIZATION-AND-REPRODUCTION](FORMALIZATION-AND-REPRODUCTION.md) |
| Is there precedent for a Lean-backed correction of a physics paper? | Yes: Tooby-Smith, [arXiv:2603.08139](https://arxiv.org/abs/2603.08139). No journal-published Lean-verified Comment in mathematical physics was found |

## 5. References the manuscript should add

1. N. G. de Bruijn, *Asymptotic Methods in Analysis*, ch. 8; S. Stević, Mat. Vesnik 48 (1996) 99–105; Pólya–Szegő I, Problems 173–174. For H3 and S1.
2. R. Bauerschmidt, D. C. Brydges, G. Slade, *Introduction to a Renormalisation Group Method*, LNM 2242, [arXiv:1907.05474](https://arxiv.org/abs/1907.05474), §6.1 and (B.6.12); and Lemma 2.1 and eq. (2.12) of the BBS paper already cited. For H3, R4, R5.
3. M. Lüscher, P. Weisz, U. Wolff, Nucl. Phys. B 359 (1991) 221; M. Lüscher, R. Sommer, P. Weisz, U. Wolff, [hep-lat/9309005](https://arxiv.org/abs/hep-lat/9309005). For S2 and S4.
4. R. Gupta, [hep-lat/9807028](https://arxiv.org/abs/hep-lat/9807028), §14.1. For the direction of the flow.
5. G. Szekeres, Acta Math. 100 (1958) 203–258; F. Takens, Ann. Inst. Fourier 23 (1973) 163–195. For S4.
6. K. L. Chung, Ann. Math. Statist. 25 (1954) 463–483; H. Robbins and D. Siegmund (1971); B. T. Polyak, *Introduction to Optimization*, §2.2. For R1 and H2.
7. Stolz–Cesàro theorem. For H1.
8. T. Ueda, J. Math. Kyoto Univ. 26 (1986) 233–261, or a centre-manifold text. For R3.
9. P. D. Lax, R. D. Richtmyer, Comm. Pure Appl. Math. 9 (1956) 267–293; P. R. Chernoff, J. Funct. Anal. 2 (1968) 238–242. For T2.
10. The public audits in §2 and the follow-up's Lean archive.

Several of the classical items (de Bruijn, Pólya–Szegő, Chung, Polyak, Szekeres, Lax–Richtmyer, Ueda) were identified through secondary sources and not opened during this review. The authors should check the exact loci before citing.
