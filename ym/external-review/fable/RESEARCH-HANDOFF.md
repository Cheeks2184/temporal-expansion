# Research handoff

From the independent review of `research/yang-mills` at commit
`c9669cc763c3d613305dfeec9759d7e3b05e153e`. This file tells whoever continues
the project what to correct, whom to credit, what the best result says
exactly, what is still unproved or unchecked, how to change the framework, and
how to turn the best result into a paper.

It is a set of instructions, not new research. No proof was changed and no
manuscript was started. Paths are relative to the repository root. Line numbers
refer to the reviewed commit.

Supporting evidence: [MATHEMATICAL-AUDIT.md](MATHEMATICAL-AUDIT.md),
[NOVELTY-REVIEW.md](NOVELTY-REVIEW.md), [LITERATURE.md](LITERATURE.md),
[PUBLICATION-CANDIDATES.md](PUBLICATION-CANDIDATES.md),
[METHODOLOGY-REVIEW.md](METHODOLOGY-REVIEW.md).

## 1. Corrections to the research files

The review first listed 18 corrections. An independent fact-check of the
review added three (19–21) and changed the wording, location or credit of
several others. All 21 are below, with the original numbering kept for 1–18.

No correction affects the truth of a theorem.

**Severity scale.**
- **P**: presentation. The mathematics is right; the wording is wrong or loose.
- **O**: repairable omission. A needed condition or hypothesis is not stated where the claim is made.
- **L**: ledger or status accuracy. The proof file is right; the summary of it is not.
- **H**: reading hazard. Accurate, but likely to mislead.

| # | File and line | What is wrong | Required change | Severity |
| --- | --- | --- | --- | --- |
| 1 | `ym/proofs/covariant-green.md:66` | The constant c in (4) is only required to keep 1 − cB_z ≥ 1/2. The next sentence (a missing return path "alone pays for this gain") needs c ≤ 1/(4JM) as well | Add the second condition on c | O |
| 2 | `ym/proofs/covariant-tail.md:31` | "At every site at fixed distance from the boundary" | "at least a fixed distance" | P |
| 3 | `ym/proofs/wilson-curvature.md:120` | "For constants K ≥ 16" in (8). The argument needs K ≥ 20; the project's own `ym/reviews/wilson-curvature-audit.md:92` says so | State K ≥ 20 (even) | O |
| 4 | `ym/reviews/purity-short-axis.md:81` | "x^h ≥ 1 − 3.5/n ≥ 0.99965" | "x^h ≥ exp(−3.51/n)". Harmless to the result | P |
| 5 | `ym/proofs/stress.md:9–21` | The proposition uses translation covariance of T, existence of its adjoint on the domain, and temperedness of its matrix elements, but assumption 1 states these for the fields only | List them for T among the hypotheses | O |
| 6 | `ym/LEDGER.md:151` (row WM) | "Both scales are necessary". The thermal term is necessary only as min(1, √(p/β)); necessity of n^{-2} is written out only for defining SU(2) (`ym/proofs/wilson-boundary.md` §4) | Qualify both; or prove the n^{-2} example for general G | L |
| 7 | `STATUS.md:33` | "range R = o(β^{1/24})" needs all four periods ≥ β^{1/6}; "It rules out a variational strategy" is broader than the class excluded (finite-range positive densities) | State the side condition; say which strategy | H |
| 8 | `ym/LEDGER.md:147` (row CT) | Omits that the lower bound on the density of states needs a stationary state | Add it | L |
| 9 | `ym/LEDGER.md:127` (row SL) | Omits the hull-weighted norm hypothesis (3) of `signed-locality.md`; without it the statement is false, by the project's own audit example | Add it | L |
| 10 | `STATUS.md:19`, `STATUS.md:21` | Line 21 ("What is controlled") omits "conditional on the November construction", "simple" and the depth threshold. Line 19 ("Changing phase") omits its conditional | Add the conditions | L |
| 11 | `STATUS.md:7` | "it suffices to bound the logarithmic Sobolev deficit up to an error smaller than the four-volume". By ED itself that bound is equivalent to the full tight inequality | Say so. The ledger row ED (`ym/LEDGER.md:132`) is accurate | H |
| 12 | `ym/LEDGER.md:175` ("Diagonal reflection") | Reads as a failure of diagonal reflection positivity of the Wilson action. The violation comes from the glide seam of the square periodic torus and appears identically for the 2D Ising model | Reword the heading and first sentence | H |
| 13 | `ym/reviews/shield-bootstrap.md:123` (§5) | A probability bound is read conditionally on an event that can select the coin. The correction exists only in `ym/proofs/block-scale.md:5`; the source was never changed | Correct §5 in place with a dated note | P |
| 14 | `ym/LEDGER.md:116`, `:124`, `:165` | The ID `TF` names two different rows. Row G's list of sufficient routes omits at least RF, MH, SG and CL, which the graph draws into G | Rename one row; regenerate row G from the graph | L |
| 15 | `ym/LEDGER.md:146` (BS), `:154` (SB); `STATUS.md:17` | No attribution for the centre-star obstruction, although `ym/reviews/lsi-claim.md:85` says "I use its star and cube ideas" | Carry the attribution into the ledger and status (Section 2, item 3) | L |
| 16 | `ym/reviews/lsi-claim-audit.md:12` | Says the external paper "asserts joint uniformity for β ≥ β₀ and all sides". Theorem 1.1 can be read that way in isolation, but the paper's Appendix A.3 and §7 say the constant depends on the coupling | Report those passages. Suggested sentence in Section 2, item 3 | P |
| 17 | `ym/sources/frontier.md:18`, `:20`, `:21` | Five understatements about the external construction (Section 2, item 7) | Add them | O |
| 18 | `ym/sources/replay.md:60` | "within 9.1×10⁻¹⁴". The script gives 8.97·10⁻¹⁴. The bound is valid | None needed; optionally quote the observed value | P |
| 19 | `ym/proofs/wilson-filling.md:3` | "a quantitative interior bound for approximate minimizers" | "for configurations with a small available global decrease". Local minimisers are not covered | H |
| 20 | `ym/LEDGER.md:123` (LP), `:124` (TF, thermal), `:125` (CL), `:133` (LO), `:134` (LD), `:137` (RB) | Each row names only the open estimate and omits conditions the proof files state. LP and the thermal TF row: bounded substitutes from internal declarations of the external code; LP also needs Poincaré covariance of every phase. CL: readout hypotheses that are the project's reading of one witness term and partly go beyond the external Lean text. RB: "conditional" on the construction | Add the conditions to each row | L |
| 21 | `ym/LEDGER.md:150` (MC); `ym/reviews/lsi-claim.md:167` | "precisely when n/β^(1/4) diverges": the converse is an existence statement obtained by conditioning, with no explicit boundary data. "fails at every rank" rests on a small-volume winding bound that was checked only in outline | Soften both, or supply the missing detail | L |

**Already found internally and not applied.** Items 1, 2, 3 and 9 were found by
the project's own audits. The audit said so; the source file or ledger row was
never changed.

**Provenance.** For 22 of the 28 proofs that have an internal audit, the audit
read an earlier draft than the committed text, and the header "independently
reviewed" was added afterwards. Either re-audit the committed text or change
the header to name the revision that was audited.

## 2. Attribution corrections and primary sources

Each item gives what to credit, where, and the source. "Opened" means a review
track read the cited statement in the source on 17 December 2026. Sources seen
only as an abstract or through another paper are marked.

1. **Stress-tensor criterion (D, U).** Not cited at all.
   - *Where:* `ym/proofs/stress.md:104` ("Literature boundary"); add a matching paragraph to `ym/proofs/shear.md` and `ym/proofs/stress-power.md`; ledger rows D and U (`ym/LEDGER.md:117`, `:120`).
   - *Credit:* K. Xu, "The Chiral Ring and the Mass Gap in Four-Dimensional Super Yang–Mills Theory", arXiv:2612.20720v1, 13 December 2026. Opened: §6, Appendices D.1–D.3 and E. It contains the compactly smeared curl of the stress tensor as a local generator of translations, the remark that null-orbit amplitudes drop out, the Lorentz-averaging treatment of the null orbit, and the conclusion of a gap in the whole vacuum sector.
   - *State the difference:* Xu assumes a hole in all low-energy matrix elements; D assumes a hole only in the vacuum channel and uses analytic completion, which is where the factor two comes from.
   - *Also cite:* H. Ezawa, J. A. Swieca, Commun. Math. Phys. 5 (1967) 330, doi:10.1007/BF01646447 (opened as DESY 66/38): the Jost–Lehmann–Dyson method for current commutators. D. Karateev, arXiv:2012.08538, eq. (6.11), and D. Karateev, S. Kuhn, J. Penedones, arXiv:1912.08940, eqs. (2.118)–(2.122): the form-factor normalisation that is the physics content. W. Dybalski, arXiv:0912.2013, Thm 6.3. Borchers 2002 is already cited.
   - *Disclose:* Xu's paper states that its text "was written entirely by GPT". It and this project come from the same model family.

2. **Plaquette repair lemma (DF) and the linear regime of the filling inequality.** Not cited.
   - *Where:* `ym/proofs/plaquette-healing.md` (after the statement, line 5 onward) and `ym/proofs/wilson-filling.md:97` ("Scope"); ledger row DF (`ym/LEDGER.md:126`).
   - *Credit:* D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, "Mass Gap of Four-Dimensional Lattice Yang–Mills Theory for Every Compact Simple Group", 30 October 2026, doi:10.5281/zenodo.23821221, Lemma 132. The same statement is Lemma 391 of Hexagon 2610.00341v7. Opened by keyword search, not read through. Content: for SU(2) on one cube, small boundary plaquettes extend to the interior with small plaquettes.
   - *Note:* the review's tracks recorded two different dates for Hexagon v7 (18 October and 4 November 2026). Check the document before citing a date.

3. **Centre-star obstruction (BS, SB).** Credited in `ym/reviews/lsi-claim.md:85` and `ym/reviews/lsi-claim-audit.md`, absent from the ledger and status.
   - *Where:* `ym/LEDGER.md:146`, `:154`; `STATUS.md:17`; `ym/proofs/star-band.md` §1.
   - *Credit for the local minimum:* C. Bachas, R. Dashen, Nucl. Phys. B 210 (1982) 583, doi:10.1016/0550-3213(82)90181-X. Seen only through the quotation in J. Greensite, Š. Olejník, arXiv:hep-lat/0209088 §3 and arXiv:hep-lat/0209138 §1 (both opened): thin centre vortices are stable local minima of the Wilson action for SU(N), N > 4.
   - *Credit for the gap bound:* L. Eriksson, AIRR ARR-2026-1EK8XY3VEJ9J78K0 v1, 13 December 2026, Theorem 1.3 (opened). Self-published and not peer reviewed. Same well depth, same four-cube function and same exponents, for lattice sides divisible by 4 or 8.
   - *Credit for the expectation that no β-uniform constant exists:* J. Piazza, H. Shen, arXiv:2610.35286, §7 (opened).
   - *What is the project's own:* removal of the divisibility condition through the tilt bound; the prefactor and one probability estimate; the arithmetic for n ≥ 10.
   - *Suggested replacement for the sentence in `lsi-claim-audit.md:12`* (from review track C1): "Read literally, Theorem 1.1 of 2602.0041v2 would be uniform in β ≥ β₀; the paper's Appendix A.3 and §7 show the author means a fixed coupling with a constant that decreases in β. The literal form is excluded for N ≥ 5 by the author's own bound of 13 December 2026, re-proved here without divisibility conditions. The fixed-coupling theorem is not refuted; its proof fails at the steps named, and the author retracted it as unproved on 15 December 2026."

4. **One-box purity criterion (P).** Credited in part: `ym/proofs/purity.md:33` cites Grover, Ospina and Bhattacharjee et al. and claims no priority.
   - *Add:* OpenAI, "The periodic spin-one Haldane gap", 24 September 2026, Prop. 4.3, and OpenAI, "Sharp mass bounds for the two-dimensional O(4) model", 23 September 2026, Prop. 2.2 (both opened, `github.com/openai/math`): the origin of the method. M. Maloney, "A one-box purity criterion, with threshold 1/48…", 28 November 2026, doi:10.5281/zenodo.24628312, Thm 4 (opened): the same ratio on the same box for 4D gauge tori. E. Sussman, L. Alpöge, `github.com/ethanwsussman/Yang--Mills-LLM-experiment`, file `YM3/YM3_II.tex` (opened): the three-dimensional analogue.
   - *Where:* `ym/proofs/purity.md:33`; ledger row P (`ym/LEDGER.md:144`).

5. **Maxwell comparison (UV), strip moments (ST), single-grid test (SG).** Smaller omissions.
   - `ym/proofs/maxwell-local.md:23` ("Related work"): add T. Misumi, arXiv:2612.00849, Lemma 9, and F. Rajasekaran, O. Yakir, Y. Zhou, arXiv:2603.24555, Prop. 4 (both opened): local Gaussian limits in total variation where the Gaussian is massive. Add Preprints 202611.1282 v2, Thm 34, for the face-moment bound.
   - `ym/reviews/wilson-strip-moments.md:162` ("Prior art checked"): add the infrared-bound lineage, J. Fröhlich, B. Simon, T. Spencer, Commun. Math. Phys. 50 (1976) 79, and C. Borgs, E. Seiler, Commun. Math. Phys. 91 (1983) 329. Abstracts only were seen; the attribution of the method is the review track's recollection and must be checked.
   - `ym/proofs/retained-gap.md:155`: add Jarvis, ChatGPT, J. G. George, "Conditional Localization and Full Spectrum Tests for Lattice Models", doi:10.5281/zenodo.23227070, Lemma 6.3 (opened): gap ≥ min(coarse rate, unresolved rate) with the same hidden-slow-mode counterexample. Add the OpenAI O(4) preprint, §8, for reflection positivity through blocking.

6. **Faizal–Shabir and the block-variance condition.**
   - `ym/reviews/lattice-frontier.md:182` and `ym/sources/frontier.md:35`: the square-sum objection was published earlier by D. Z. Liu, "Comment on 'Reflection-Positive Construction…'", doi:10.5281/zenodo.23850671, 1 November 2026 (opened, read in full). Cite it. The sign and scale-direction objection is not in Liu's comment.
   - `ym/reviews/lattice-frontier.md:108`: the condition headed "Proposed reduction, independent derivation" has the same Dirichlet form, cubes and normalisation as Definition 62 and Theorem 66 of Hexagon 2610.00341v7 (opened). Say so, and state what is added.

7. **The external construction** (`ym/sources/frontier.md:18–21`). Add:
   - The 4 November submission was released on 25 November under the committee's statement "This release is not an endorsement of this material. Each item is marked as unassessed".
   - The group says the November analyses "were AI generated by GPT Astra under human supervision; human review remains limited", which is stronger than "include AI-generated material".
   - Jaffe–Witten footnote 2 excludes existence by compactness alone, and the infinite-volume limit here is by compactness.
   - The mixture identity holds at separated points; phases are not shown to be limits of lattice states; the phase space may be a single point.
   - The submitter's model, the tool that drafted the November analyses and this project's agent are one model family.
   - Primary sources: the four KITP statements and the `yang-mills-group` repositories, logged in `work/X1a-external-status.md` §7.

## 3. The strongest publication candidate: exact statements

The candidate is the weak-coupling regularity theory for four-dimensional
Wilson lattice gauge fields, results WF, WC and WM with DF and WB in support.
It needs no external construction.

**Setting.** G ⊂ U(d) is a compact Lie group in a fixed faithful unitary
representation. Links carry group elements, inverted on reversal. For a
plaquette p with holonomy U_p put

- r(U) = ‖1 − U‖_HS / √d (the chord),
- s(U) = r(U)²/2 = 1 − Re Tr U / d,
- E(Q) = Σ_{p ⊂ Q} s(U_p) for a closed cubical region Q,
- B_R(x) = x + [−R,R]⁴, E_R = E(B_R),
- 𝔡(Q) = the largest decrease of E(Q) achievable by changing links of Q while keeping all tangential boundary links,
- M(x) = the largest chord of the six positively oriented plaquettes based at x.

Constants C, c depend only on G and the representation. "sc" means G is
connected and simply connected.

**Lemma DF (local repair; `plaquette-healing.md` §1).** Let G be sc. There are
c ∈ (0,1), A ≥ 1 and t_* > 0 such that for 0 < t < t_* and R = ⌈A/√t⌉ the
following holds. Partition each period of a periodic four-dimensional lattice
into intervals of widths in [R, 2R], at least three per direction. Take any
union of the resulting closed boxes and prescribe all links on its interface
with the remaining boxes. If every interface plaquette has chord at most ct,
there is an extension to the union, equal to the prescribed links on the
interface, with every plaquette chord at most t/2.

**Theorem WF (filling; `wilson-filling.md` (1)–(3)).** Let G be sc.

1. For integers 1 ≤ w ≤ R and any link field on B_{R+w}, let A be the action
   on the plaquettes of B_{R+w} that are not in the interior of B_R. There is a
   box Q of side 2R + w with B_R ⊂ Q ⊂ B_{R+w}, and a link field on Q agreeing
   with the given one on all boundary links of Q, such that
   E_new(Q) ≤ C min{H, H^{3/4}}, where H = (R/w)² A.
2. E_R ≤ C(1 + 𝔡(B_{2R})).
3. There is σ > 0 such that for all 1 ≤ r ≤ R:
   E_r ≤ C (r/R)^σ (1 + 𝔡(B_{2R})) + C 𝔡(B_{2R}).

**Corollary (ground states).** Let G be sc. A link field on Z⁴ whose action
cannot be lowered by changing finitely many links is flat: every plaquette
holonomy is the identity, so the field is gauge equivalent to the trivial one.

*Limit of the statement.* It concerns global improvement. A field that is only
a local minimum in the usual sense need not be flat. For G/Γ with Γ a
nontrivial finite central subgroup and a faithful action of the quotient,
nonflat fields of this kind exist (`reviews/wilson-quotient-ground-audit.md`).

**Theorem WC (small-energy regularity; `wilson-curvature.md` (1), (8)).** Let G
be any compact matrix group.

1. There are C and ε > 0 such that for dyadic R ≥ 1, if E(B_{8R}(y)) ≤ ε then
   M(y) ≤ C R^{-2} √E(B_{8R}(y)) + C Σ_{r ≤ R, r dyadic} r^{-2} ( E(B_{8r}(y)) + √𝔡(B_{8r}(y)) ).
2. Let G be sc and put Z_L = sup_{z ∈ B_L(0)} Σ_{r ≤ L, r dyadic} r^{-2} √𝔡(B_{8r}(z)).
   There are K and δ > 0 such that 𝔡(B_{KL}(0)) ≤ δ implies M(0) ≤ C(L^{-2} + Z_L).
   (The file says K ≥ 16; the argument needs K ≥ 20. Correction 3.)

**Theorem WM (moments; `wilson-moments.md` (1), (4), (7), (8)).** Let G be sc.
In B_n = [−n,n]⁴ ∩ Z⁴ fix arbitrary links on the tangential boundary and give
the remaining links the probability law proportional to exp(−β E(B_n)) times
product Haar measure.

1. For every integer n ≥ 1, every β ≥ 2 and every real p ≥ 2:
   ‖M(0)‖_{L^p} ≤ C_G ( n^{-2} + √(p/β) ).
2. For each 0 < η < 1 there are K ≥ 32 and ρ, b₀, c > 0 such that
   P{ E(B_{8R}) > η } ≤ e^{−cβ} whenever KR ≤ n, R⁴ ≤ ρβ, β ≥ b₀, R ≥ 1.
3. P( M(0) > t ) ≤ C e^{−c′βt²} for t ≥ C₁ n^{-2}.
4. For any compact matrix group of positive dimension, any plaquette P with a
   free link and every 0 < t ≤ t_*: P( r(U_P) > t ) ≥ c e^{−Cβt²}. Hence
   ‖r(U_P)‖_{L^p} ≥ c min(1, √(p/β)).

The constant in item 1 does not depend on n, β, p or the boundary links.

**Proposition WB (necessity of n^{-2}; `wilson-boundary.md` §4).** For defining
SU(2), X = diag(i, −i) and a = η/(2R)² with 0 < η < 1/2, the field in B_R with
U_2(x) = exp(a x_1 X) and all other links the identity is an absolute minimiser
for its own tangential boundary data, and every minimiser has central chord
2 sin(a/2) in the 12 plane. So the term n^{-2} in WM cannot be improved
uniformly in the boundary.

**Supporting statements a paper would also need.**
- The partition-function sandwich `wilson-moments.md` (2) and its tail consequence (3) there.
- The deterministic identities and estimates `wilson-curvature.md` (2)–(7): first variation, remainder bound, lattice Sobolev inequality, the covariant elliptic estimate, the Green-function bound |G(x)| ≤ C(1+|x|)^{-2} and the cutoff estimates.
- The Schwinger–Dyson bounds `wilson-moments.md` (5), (6).

**Status of these statements.** Two independent AI referees and the lead
reviewer re-derived WF (1), WC and WM and found no error. No human has checked
them. The constants are not effective: by its own proof C_G is at least 10⁸.

## 4. Remaining proof obligations and novelty uncertainties

### Proof obligations for the strongest candidate

1. **Write `plaquette-healing.md` §4 in full.** It was checked only in outline. The paragraph "Local versions for simultaneous comparisons" was added after the internal audit and is the least-scrutinised text in the chain.
2. **Write out the radial collar filling and its rounding conventions** (`wilson-filling.md` §2, the pull-back to the unit mesh). Reviewers checked these by reasoning, not line by line.
3. **Make every compactness argument explicit.** Each must be over a fixed unit cell or over G. State the cell, the compact set and the continuous function in each case.
4. **Give complete proofs or precise citations** for the lattice Sobolev inequality ‖a‖₄ ≤ C‖Da‖₂, the free Green-function decay, and the use of π₁(G) = π₂(G) = 0 in the extension over 2- and 3-cells.
5. **Prove necessity of n^{-2} for general sc G**, or restrict the claim to SU(2).
6. **Decide what to claim about the exponent 3/4.** Numerics suggest it is the right order for a uniform abelian field. No lower bound is known.
7. **Trace the constants.** At minimum state that they are non-effective and why. Explicit constants for SU(2) would make the theorem usable.
8. **If the U(1) counterexample to the corollary is wanted**, it must be written and checked. It is a review track's argument, not the project's.

### Obligations for the other candidates

- **MC:** the converse and its free-energy asymptotic live in `reviews/wilson-centered-independent.md` §§2, 3, 6. Move them into a proof. Exhibit explicit adverse boundary data or say the converse is an existence statement. Replace the exponent 1/1000 or state the threshold it implies (β ≥ 10^301 at least).
- **MC §5 and the quarter-power variants of UV:** partly checked or unchecked.
- **CG:** add the condition on c (correction 1). The stronger moment length is only in review files. A matching lower bound on the screening length is claimed in an unaudited review file.
- **CT:** the lower bound needs a stationary state. The version with arbitrary exterior rests on WM.
- **TF-s:** only partly verified.
- **Every result that uses the external construction:** nobody has replayed its proofs. To make RB, CS or PA independent of it, state the properties of a blocked lattice law that are used as hypotheses and prove the conclusions from them.

### Results this review did not examine

Ledger row SF; the warm-capacity analysis; `retained-spatial.md` §§1, 2, 4–6;
`shield-poincare.md` §6; most of the roughly 34 review files that carry new
claims no later review names; the seven files uncommitted at the checkpoint.

### Novelty uncertainties

Every "potentially novel" verdict rests on a bounded search on one day.

1. **Bałaban's papers** (Commun. Math. Phys. 1984–87) were seen as abstracts only. A precedent for DF, WC or a propagator bound like CG is most likely there.
2. **Brydges–Fröhlich–Seiler I** was seen as an abstract only. It mentions "a mass generation mechanism" that could bear on CG.
3. **J. Łopuszański, Commun. Math. Phys. 38 (1974) 317–330**, doi:10.1007/BF01607951, was not opened. A search excerpt indicates it assumes a mass gap and characterises admissible energy-momentum tensors, the converse direction to D. Read it before any submission of D.
4. **Buchholz–Fredenhagen, Nucl. Phys. B 154 (1979) 226** was seen as an abstract. A statement like D could be inside its form-factor analysis.
5. **The 2026 non-refereed manuscripts** (Bhattacharjee et al., Eriksson, Maloney, George and others) were read for statements only. Six versions of Bhattacharjee et al. were keyword-searched, not read. Unindexed repositories were not searched.
6. **Uhlenbeck, Lüscher, Driver, Gross, Borgs–Seiler** were seen as abstracts only.
7. **No specialist was asked.** Folklore is invisible to a search. For WF's corollary in particular, lattice practitioners know that instantons are unstable under the Wilson action; whether the general flatness theorem is written anywhere is unknown.
8. **Shared provenance.** Xu's preprint and this project come from one model family. Whether the overlap is independent rediscovery cannot be determined from the documents.

## 5. Improving the research framework

### Corrective measures from the cosmology program that were lost

On 8 December 2026 an outside review of the cosmology program
(`reviews/2026-12-08-independent-review.md`) found that "the review step never
says no" and that the program had drifted from its question. Rules were added
to the charter in response. They are still in `COSMOLOGY-AGENTS.md`. The
Yang–Mills charter (`AGENTS.md`) says "The former cosmology charter,
allocation, comparisons, publication routine and numbered-note cycle are
retired", and none of the following survives in it.

| Lost rule, as written in `COSMOLOGY-AGENTS.md` | What it prevented | What happened without it |
| --- | --- | --- |
| "Open by naming the ledger row whose classification this pass could change… At most one pass in five may proceed without such a row, and it says so." | Drift away from the decisive question | Ledger row I ("Open, decisive") was last edited at 18:20; 37 commits and 44 rows followed |
| "A reviewer also returns a relevance verdict and a prior-art search for the conclusion, and may answer that a result is correct but not worth recording." | Reviews that can only accept | 76 audits, no rejection of a written proof; four clusters of prior art missing from the ledger |
| "Each ledger row also carries relevance to the mission (decisive, supporting or tangential) and novelty (new, corollary or textbook)." | Results recorded without saying whether they matter or are new | No relevance or novelty field in `ym/LEDGER.md` |
| "Sharpness of a bound is a property of the result and never a classification." | Label inflation | "Sharp" occurs 116 times in the reviews |
| "After every eight notes, one pass adds no result and rewrites the one-page state of the question in STATUS.md." | Unbounded accumulation | `STATUS.md` has 17 paragraphs and 76 links; no synthesis pass occurred |
| "Run the cheapest decisive test first" | Elaborate work before a quick check | No numerical test of any lattice theorem; no literature search before proving |
| "The originator alone cannot promote a consequential claim." with "Store each reviewer's report under reviews/ with the revision it examined" | Self-certification | The lead wrote the "independently reviewed" headers and ledger verdicts; 22 of 28 audits read a draft that is not in the published history |
| "Before examining data that could test a candidate, commit the statistic, data products and decision thresholds to a predictions file." | Tests chosen after the answer is known | No registered criterion for when a route is closed |
| "A project-wide stopping decision requires an independent adversarial audit…" paired with a mission that defines success | Running without end | The Yang–Mills charter says only "Continue across research cycles until directed to pause" |

**Restore all nine**, adapted to mathematics: "data" becomes "the estimate or
counterexample that would close the row".

### Further measures this review recommends

1. **Add a drift meter.** `STATUS.md` shows, by script, the time and number of results since the decisive row changed and the share of recent results by type. After a fixed number without movement, the next pass must be a synthesis.
2. **Use a reviewer from another model family, or a human, before the word "theorem".** Reserve "independent" for those. The 138 same-family reviews shared their blind spots: none asked about constants, hardness of hypotheses or relevance.
3. **Freeze, review, then label by script.** Commit the draft; the audit cites the commit; a script sets the status line only when the committed digest equals the audited one. Push the audited revisions.
4. **Apply corrections at the source.** Four corrections in Section 1 were found internally and never applied. An audit finding stays open until the file changes.
5. **Track effective constants.** Each estimate states explicit constants or "non-effective, because…", and the smallest β at which it says anything. Ban convenience exponents such as β^{1/1000} without the threshold they imply.
6. **Add a hypothesis-hardness field and a kill rule.** If the conclusion implies the hypothesis, record the result as a reformulation, close the route, and open no sub-routes until an estimate toward the hypothesis exists. Cap the number of open reformulations.
7. **Search the literature before proving, with web access.** Print the nearest prior source in the ledger. Before challenging an external claim, check whether it is still maintained and read the whole paper for passages that limit it.
8. **No primary claims in review files.** New claims go to a draft marked "unreviewed". Cap the unreviewed count.
9. **Require a numerical test of the statement itself** for each unconditional lattice estimate, on the smallest nontrivial instance. Keep toy regressions, labelled as regression tests.
10. **Keep a theorem registry with stable IDs** and generate the ledger and graph from it, with a check for duplicate IDs and stale rows.
11. **Throttle.** A minimum review time in proportion to proof length; a cap on new rows per session; a cold re-read on a later day before a result is called a theorem.
12. **Aim formalisation at risk.** Formalise order of limits, quantifier dependence and domain claims, not arithmetic.
13. **Number statements and keep one result per file**, so an outside reader can check a result without reading three files.

The full analysis, with sixteen recommendations and their evidence, is
`work/G1-methodology.md` §12.

## 6. Developing the first standalone paper

**The paper.** Interior regularity for four-dimensional lattice Yang–Mills
theory at weak coupling: the filling inequality, flatness of ground states,
small-energy regularity and the boundary-uniform plaquette moment bound.
Working title and abstract are in
[PUBLICATION-CANDIDATES.md](PUBLICATION-CANDIDATES.md) §2.

**It is not a paper about the mass gap.** Do not put "mass gap" or "Millennium"
in the title, abstract or introduction except to say that the estimates are
microscopic and do not bear on it.

### Scope

Include: Lemma DF, Theorem WF with its corollary, Theorem WC, Theorem WM,
Proposition WB, exactly as in Section 3 after the corrections.

Exclude: the entropy comparison and the Maxwell limit (a second paper);
everything that uses the external construction; the retained-field variants;
every claim that exists only in a review file.

### Steps, in order

1. **Apply corrections 3, 6 and 19 and attribution item 2** to the source files first.
2. **Freeze the four source files** (`plaquette-healing.md`, `wilson-filling.md`, `wilson-curvature.md`, `wilson-moments.md`, plus `wilson-boundary.md` §4) at a named commit. The paper is written from that commit.
3. **Fix notation once.** One page: group, representation, chord, action, boxes, 𝔡, M, the covariant operators D_i, L, d_U, δ_U, the projected curvature F. Use it without variation.
4. **Order the paper by dependency.**
   - §1 Introduction, statements of the four results, relation to prior work.
   - §2 Notation and standing conventions.
   - §3 Extending gauges and filling cells (DF and `wilson-filling.md` §1).
   - §4 The multiscale boundary price (`wilson-filling.md` §2) and the averaging argument (§3 there): Theorem WF and the corollary.
   - §5 Covariant calculus on the lattice and small-energy regularity: Theorem WC.
   - §6 The Gibbs measure: partition-function bounds, small action on interior boxes, the variation and the moment bootstrap: Theorem WM.
   - §7 Sharpness: the thermal lower bound and the n^{-2} example.
   - §8 Non-simply-connected groups: the quotient counterexample.
   - Appendix: lattice Sobolev inequality, Green-function decay, topological facts used.
5. **Write every proof in full.** Target length 40–70 pages. Each "indeed", "by compactness" and "similarly" in the notes becomes a displayed argument. Discharge the eight obligations in Section 4.
6. **State limitations in the introduction:** constants are not effective; the natural length scale is β^{1/4} lattice sites; the results are about the bare lattice measure at fixed coupling.
7. **Write the prior-work section from sources actually read:** Chatterjee (arXiv:1602.01222, arXiv:1803.01950); Faria da Veiga–O'Carroll (arXiv:2205.07376); Bhattacharjee et al. (Lemma 132; Preprints 202611.1282 v2, Thms 34–35); Uhlenbeck 1982; Caniato–Parise (arXiv:2410.15540); Petrache–Rivière (arXiv:1302.5659); Phillips–Stone 1986; Lüscher 1982; García Pérez et al. (arXiv:hep-lat/9309009). Read Bałaban's regularity and gauge-fixing papers in full first.
8. **Add numerical illustrations**, clearly labelled as such: the plaquette-moment scaling for SU(2) in small boxes, and the uniform-field filling. Scripts exist under `scripts/M3`, `scripts/M4` and `scripts/R1`; rerun them from a clean checkout.
9. **Internal verification before any human sees it.** A reviewer that has not seen the notes checks the manuscript against the frozen commit, statement by statement, and lists every step it could not reproduce. Use a different model family from the author.
10. **Human verification.** One specialist in probabilistic lattice gauge theory or geometric analysis reads the complete manuscript. Ask specifically about the cell-extension steps, the compactness arguments, and novelty relative to Bałaban's work. Nothing is submitted or posted before this.
11. **Authorship and disclosure.** A named human author takes responsibility for every step. The paper states that the results and first proofs were produced by an AI system, which one, that internal checks were by the same model family, and that an independent AI review found no error. AI review is not described as peer review. Check the target venue's current policy on AI-generated content.
12. **Venue.** Decide after the specialist's reading. Candidates and reasons are in [PUBLICATION-CANDIDATES.md](PUBLICATION-CANDIDATES.md) §2.

### What to stop doing while this is written

No new ledger rows, no new reductions and no new reviews that add claims. The
value of this project is now in consolidation and verification.
