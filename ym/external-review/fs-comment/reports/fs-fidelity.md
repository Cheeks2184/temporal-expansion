# Fidelity report: does the Comment represent Faizal–Shabir §10 accurately and fairly?

**Referee task.** Check `ym/critique/faizal-shabir/paper.tex` and `SOURCES.md` (git 8286be6) against the original, arXiv:2606.19362v1. The Comment's own theorems are not evaluated here, and no literature search was done.

**Verdict in one paragraph.** The Comment cites the original accurately. Of 71 citation items, 63 are ACCURATE, 6 are ACCURATE BUT INCOMPLETE, none is MISLEADING, 1 is WRONG in a minor attribution (one equation number in the SOURCES map), and 1 could not be verified locally. Every equation number, theorem number, printed page and quoted phrase I checked sits where the Comment says it does. All six main objections survive the most charitable reading I could construct from the whole 593-page file. The main fairness gap is one of omission: the Comment never engages with the companion "Part 4" weak-coupling section, which the authors present as the detailed calculation and which argues differently from §10.

## 1. Method, and what was verified directly

| Check | How | Status |
| --- | --- | --- |
| Equation and theorem numbers, printed pages | `pdftotext -layout` per page for PDF pp. 98–131; PDF pp. 122, 125, 126, 127, 128 also rendered with `pdftoppm` and read as images | Verified directly |
| Wording | `fs-tex/main.tex`, lines 3524–4390 read in full; Part 4 weak-coupling section (20115–20437) and its appendix (20925–21092) read in full | Verified directly |
| Printed page = PDF page − 2 | Scripted comparison of page footers for PDF pp. 98–131 | Verified, no mismatches |
| SHA-256 of `fs.pdf`, `fs-src.tar.gz`, `main.tex` | `sha256sum`, plus hash of `main.tex` extracted from the tarball | All three match SOURCES.md |
| Rest of the file | Keyword and convention searches over all 21,093 TeX lines; targeted reading of §9 end, App. F, Conclusion, PDF p. 250 | Verified for the passages quoted below; not a line-by-line read of all parts |
| Liu, Figurelli, SGF content | Opened only for statements about which version they cite | Not audited |
| Journal version, Crossref, DOI | No local copy | Not verifiable |

Section 10 of the main article runs from PDF p. 109 to p. 129 (printed 107–127). Theorem-like items are numbered Hypothesis 1, Definition 10.1, Lemma 10.2, Proposition 10.3, Theorem 10.4, Lemma 10.5, Lemma 10.6, Theorem 10.7, Theorem 10.8; in §9 they are Theorem 9.1, Lemma 9.2, Theorem 9.3, Theorem 9.4, Corollary 9.5.

## 2. Citation table

Page numbers are printed pages unless marked PDF. "tex" is the line in `main.tex`. ABI = ACCURATE BUT INCOMPLETE.

### 2.1 `paper.tex`

| # | Comment (line) | What the original says there | Verdict |
| --- | --- | --- | --- |
| P1 | Abstract (48): decreasing coupling on two opposite momentum grids | §10.2: `μ_k = μ_0 b^{-k}`, cells `[μ_{k+1}, μ_k)` (p. 120, tex 4227). Thm 10.7: `μ_k = μ_0 b^k`, cells `[μ_k, μ_{k+1})` (p. 123, tex 4279) | ACCURATE |
| P2 | Abstract: asymptotic in Thm 10.7 forces a divergent square sum | (10.63) `g_k = (1+o(1))/√(2β_0 k)` (p. 123) | ACCURATE (arithmetical consequence) |
| P3 | Abstract: "bounds following (10.59)" | Two inequalities in the paragraph after (10.59), p. 121 | ACCURATE |
| P4 | §1 (53): authors propose to identify two continuum Schwinger families | Thm 10.8, (10.77) `S^AF_n = S^IR_n`, p. 126 | ACCURATE |
| P5 | §1 (53): references are to the main article; the file "also contains supplementary texts" | PDF p. 250: "Details of the calculations done in this paper have been published as a series of four papers" (Parts 1–4, IJGMMP, with DOIs; tex 8362–8383). Parts follow and reuse equation numbers | ABI: the texts are the authors' declared detailed calculations, and Part 4 has its own weak-coupling section that the Comment does not discuss |
| P6 | §1 (55): `β_0 = 11N/(48π²)`, `b > 1` | (10.34), (10.57), (10.63). `b ≥ 2` in §10.1; "blocking factor b > 1" in Thm 10.7 | ACCURATE |
| P7 | Bullet 1: p. 109 between (10.6) and (10.7), reference momentum `b^{-n}` | "reference momentum `μ_k ∼ b^{-k}`" (tex 3896) | ACCURATE |
| P8 | Bullet 1: lattice spacing grows by `b` after (10.38) | "from mesh `a_k` to `a_{k+1} = b a_k`" (p. 115, tex 4109) | ACCURATE |
| P9 | Bullet 1: paragraph before (10.40) uses decreasing momentum | "continuum normalization at scale `μ_k ∼ b^{-k}`" (p. 116, tex 4118) | ACCURATE |
| P10 | Bullet 2: p. 120, (10.55) `x_{n+1} ≤ x_n − c x_n³`, `c = β_0' > 0` | (10.55) `g_{k+1} ≤ g_k − β_0' g_k³`; `β_0' > 0` introduced at (10.53) | ACCURATE |
| P11 | Bullet 2: grid `M b^{-n}` immediately before (10.57) | tex 4227 | ACCURATE |
| P12 | Bullet 2: continuous comparison `μ f' = −B f³ + O(f⁵)` | (10.57) | ACCURATE |
| P13 | Bullet 3: p. 121, (10.58)–(10.59) seek a summable bound on polymer norms of one-step kernel differences; following text compares by squared couplings | (10.58), (10.59); then `|g_j − g_j'| ≤ C(g_j² + g_j'²)` and the activity recursion with `c(g_{j−1}² + g'_{j−1}²)` | ACCURATE |
| P14 | Bullet 4: Thm 10.7 on p. 123 uses `M b^n`; (10.63); (10.74) with `log b`; proof discusses the time unit | All verified (p. 123; (10.74) and the "absorbs the harmless factor log b" sentence on p. 125) | ABI: the same proof fixes `g_k` at "momenta ≪ `b^{-k}`" and derives (10.68) by "Blocking by a factor b" (p. 124, tex 4299, 4306). The descending convention is inside the proof of Thm 10.7 too |
| P15 | Bullet 5: Thm 10.8 has a separate proof; (10.78)–(10.81) compare refining transfer steps, then fixed-time Schwinger functions | `a_k = a_0 L^{-k}`; (10.78)–(10.81), pp. 126–127 | ACCURATE |
| P16 | Priority paragraph (65): error summation located at (10.72)–(10.73) | `Σ|ε_k| < ∞` asserted between (10.72) and (10.73), p. 125 | ACCURATE as to location (Liu not audited) |
| P17 | Hypothesis (D) (71) | Abstracts (10.55) plus positivity (`0 < g ≤ ε_*` in Thm 10.7; "`g_k ↓ 0` monotonically") | ACCURATE |
| P18 | Hypothesis (W) (72–75): one positive continuous `f` on `(0, M]` with a fifth-order bound where `f` is small | "the solution of the one-loop renormalization group equation" (10.57); ratio → 1 "uniformly on compact subsets of `(0, μ_0]`" | ACCURATE, and weaker than the exact equation, so charitable |
| P19 | (94) "literal interpolation reading"; applies to the cells of (10.64) | Thm 10.7: "taking the piecewise-constant interpolation … one has the asymptotic differential law" (10.64) | ABI: does not quote the authors' own gloss, "(10.75) is precisely the logarithmic derivative of the piecewise-constant interpolation … up to an error that is higher order in g … in the sense of asymptotic expansions" (p. 125). The Comment does concede the finite-difference reading at line 110 |
| P20 | (94) no specified sequence of interpolants at fixed momentum in the sentence after (10.57) | Sentence after (10.57), tex 4231 | ACCURATE |
| P21 | (110) finite-difference reading of (10.75) on the ascending grid | (10.75) with `log(μ_{k+1}/μ_k) = log b` reproduces (10.65) | ACCURATE |
| P22 | (118) (10.57) printed variable; `a_{k+1} = b a_k` after (10.38) | As P8, P12 | ACCURATE |
| P23 | (157) the word "Equivalently" in Thm 10.7 | Verbatim, p. 123 | ACCURATE |
| P24 | (169) (10.75) as step estimate; (10.64) interpolant | As above | ACCURATE |
| P25 | (220) square-sum convergence asserted between (10.55) and (10.56); "product" followed by a sum sign; sums are what (10.59) uses | "`g_k ↓ 0` monotonically and the product `Σ_k g_k²` converges" (p. 120; tex 4221 `\sum_k g_k^2`; confirmed on the rendered page) | ACCURATE |
| P26 | (222) step coefficients: `B` in (10.34), (10.40); `B log b` in (10.62), (10.65) | Verified. Also `B` in (10.1), (10.4), (10.41), and `B log b` in (10.20) | ACCURATE (list not exhaustive) |
| P27 | (222) (10.63) and (10.74) with the same index need `log b = 1`; integer `b ≥ 2` | Verified; "integer blocking factor `b ≥ 2`" at tex 3532 | ACCURATE; the authors' "unit of discrete time" remark is acknowledged |
| P28 | (224–231) form of the estimates after (10.59) | (10.58) and the two inequalities after (10.59) | ACCURATE |
| P29 | (249) `‖K_n‖ → 0` suggested by (10.56) | "so that `‖K_k‖` converges to zero" | ACCURATE |
| P30 | (257) same geometric convolution as (10.56) | (10.56) | ACCURATE |
| P31 | (290) (10.65)–(10.66) need not give the bounded correction of (10.72)–(10.73) | `ε_k = O(g_k²) + O(‖K_k‖/g_k) + O(‖K_k‖²/g_k²)`; "`‖K_k‖ → 0` together with `g_k ≤ ε_*` implies `Σ|ε_k| < ∞`"; (10.73) "`O(1)` remainder has a finite limit" | ACCURATE |
| P32 | (290–295) factor 1/4 in (10.68) | (10.68) `1/(4g_{k+1}²) = 1/(4g_k²) + β_0 log b + O(g_k²) + O(‖K_k‖)`; (10.72) `h_{k+1} − h_k = 2β_0 log b + ε_k` | ACCURATE |
| P33 | (298) additional decrement (10.42) | (10.42) `|g_{k+1}| ≤ |g_k|(1 − ½β_0 g_k²)` | ACCURATE |
| P34 | (308) scalar estimate (10.34)–(10.35); "claimed domination of the mixed term" | "working in the polydisc with `‖K_k‖ ≤ δ_*` so that the mixed and purely irrelevant remainders are dominated by `½β_0 g_k³`" (p. 117, tex 4132) | ACCURATE |
| P35 | (311) p. 108 after (10.4): exponential activity decay and bounded inverse-square correction asserted, citing Thm 10.4 | "Consequently … `‖K_k‖ → 0` exponentially, and `g_k → 0` with the AF law `g_k^{-2} = 2β_0 k + O(1)`"; header "proved as Theorem (10.4) below" | ACCURATE (Thm 10.4's statement does not itself contain these two consequences) |
| P36 | (311) `a = B` per step in Hypothesis 1, `a = B log b` in (10.65) | (10.4); (10.65) | ACCURATE |
| P37 | (393) (10.65)–(10.66): linear factor `b^{-ω}`, remainder proportional to `‖K‖` | (10.65), (10.66), (10.70) | ACCURATE |
| P38 | (401) additive source allowed in (10.34), (10.39), (10.56); text around (10.39) and after (10.47) discusses a generated quadratic term | "a `g_k²` piece generated by integrating out the fluctuation" (p. 115–116); "the source produced by integrating one more scale" (p. 118) | ACCURATE |
| P39 | (428) (10.42) on a whole polydisc requires zero at `g = 0` | Thm 10.4: "whenever `‖K_k‖ ≤ δ_*`" | ACCURATE |
| P40 | (451) orders in (10.44)–(10.45), proof of Lemma 10.5 | `‖K_0‖ ≤ A_b (g^bare)²`; `|g_0 − g^bare| ≤ B_b (g^bare)³` (p. 118) | ACCURATE |
| P41 | (520, 543) (10.78), (10.80), (10.81); "order printed in (10.78)" | (10.78) `T_{k+1} = V_k (T_k)^b V_k − D_k + E_k`, `D_k ≥ 0`, `‖E_k‖ ≤ ε_k`, `Σ ε_k < ∞`; vacuum annihilated by `D_k`, `E_k` | ACCURATE |
| P42 | (553) positivity and vacuum annihilation in (10.79) | "all contributions from the negative part drop out in the OS inner product" (p. 126) | ACCURATE |
| P43 | (561) (9.28) bounds fixed-time correlations; (9.32) compares one-step kernels | (9.28), PDF p. 102; (9.32), PDF p. 104 | ACCURATE |
| P44 | (561) "The upper bound in (9.28) vanishes for admissible pairs" | Bound is `C Σ_{ℓ≥k} a_ℓ (d(α,α') + d(β,β'))`; "the tail … is `O(b^{-k})` and vanishes as `k → ∞`" | ABI: it tends to zero as `k → ∞`, it is not zero at fixed `k`. Also omitted: (9.32) carries a factor `a_ℓ` that (10.58) lacks |
| P45 | (561) Thm 9.4 uses matched limiting data | Requires `ρ_k = ρ̃_k`, `K_k = K̃_k` on a core, or common strong limits | ACCURATE |
| P46 | Scope (566): descending samples fail S1 | Follows from P10–P12 | ACCURATE |
| P47 | Scope (566): literal classical beta equation fails in the cells, listed under "incompatible as written" | As P19 | ABI (same omission as P19) |
| P48 | Scope: square-sum claim contradicts (10.63) under either normalization | P25, P27 | ACCURATE |
| P49 | Scope: (10.68) with printed prefactor conflicts with (10.74) | P32 | ACCURATE |
| P50 | Scope (569): majorants after (10.59) do not give summability | P28 | ACCURATE |
| P51 | Scope: `O(1)` in (10.73) does not follow | P31 | ACCURATE |
| P52 | Scope: a finite telescope such as (10.81) leaves the initial discrepancy; does not prove (10.77) | After (10.81): "tends to the initial difference plus `C Σ ε_k`. The initial difference at `k = 0` can be absorbed into the same summable error by adjusting the starting scale or, equivalently, by observing that admissibility provides a finite Lipschitz distance…" | ABI: the authors' stated reason for discarding the initial term is neither quoted nor rebutted directly |
| P53 | (614) change of grid in Thm 10.7 | P14 | ACCURATE |
| P54 | Bibliography: title, authors, arXiv id, 9 June 2026 | PDF stamp "arXiv:2606.19362v1 [hep-lat] 9 Jun 2026"; PDF metadata | ACCURATE (DOI not verifiable locally) |

### 2.2 `SOURCES.md`

| # | Claim | Finding | Verdict |
| --- | --- | --- | --- |
| S1 | PDF contains other texts that reuse equation numbers | (10.34) is displayed on PDF pp. 116, 436, 532; (9.28) on 102, 318, 424, 524 | ACCURATE |
| S2 | Printed page = PDF page − 2 in §10 | No mismatch on PDF pp. 98–131 | ACCURATE |
| S3 | Thms 9.3, 9.4: PDF 102–105; (9.28), (9.32), (9.34)–(9.35); §9.2 | Thm 9.3 and (9.28) on 102; (9.32), (9.34), (9.35) on 104; §9.2 and Thm 9.4 on 105 | ACCURATE |
| S4 | Hypothesis 1: PDF 110–111, (10.3)–(10.7) | Hypothesis 1 is (10.3)–(10.4) on PDF 110; the momentum remark is in following text between (10.6) and (10.7) on PDF 111 | ACCURATE (row label is loose) |
| S5 | Thm 10.4: PDF 116–119, (10.34)–(10.42) | Statement on 116, (10.42) on 119 | ACCURATE |
| S6 | Lemma 10.5: PDF 119–120, (10.44)–(10.47) | Statement on 119, equations on 120 (proof runs to 121) | ACCURATE |
| S7 | §10.2: PDF 122, (10.55)–(10.57) | Verified (heading itself is at the foot of PDF 121) | ACCURATE |
| S8 | Identification argument: PDF 123, (10.58)–(10.59) and next two paragraphs | Verified | ACCURATE |
| S9 | Thm 10.7: PDF 125–127, (10.62)–(10.76) | (10.62) is in the proof of Lemma 10.6. Thm 10.7 is (10.63)–(10.64), its proof (10.65)–(10.76) | WRONG (minor): first equation of the range is misattributed |
| S10 | Thm 10.8: PDF 128–129, (10.77)–(10.81) | Verified | ACCURATE |
| S11 | Source confirms the summation sign in the "product" sentence | tex 4221 | ACCURATE |
| S12 | `main.tex` lines 4214–4244 and 4267–4388 | 4213 is the §10.2 heading; 4244 is the last sentence before Lemma 10.6; 4267 is the (10.62) display; 4388 is the last paragraph of the proof of Thm 10.8 | ACCURATE |
| S13 | Three SHA-256 values | All match | ACCURATE |
| S14 | Reproduction commands (pages 122–123, 125–129) | Page selection consistent with the map; not run against the network | ACCURATE |
| S15 | v1 submitted 9 June 2026 | PDF stamp and tarball timestamps | ACCURATE |
| S16 | Journal record, Crossref date, zero updates | No local evidence | NOT VERIFIABLE |
| S17 | Loci attributed to Liu: (10.63), after (10.59), (10.72)–(10.73), (10.81) | These are the right places in the original; Liu's text not audited | ACCURATE as to the original |

**Counts.** 71 items: ACCURATE 63; ACCURATE BUT INCOMPLETE 6 (P5, P14, P19, P44, P47, P52); MISLEADING 0; WRONG 1 (S9, minor); not verifiable 1 (S16).

## 3. Strongest charitable reading of each objection

### Scale conventions found in the whole file

The direction conflict is not confined to §10.2 versus Theorem 10.7. It runs through the file:

| Direction as `k` grows | Passages |
| --- | --- |
| Coarser, lower momentum | "block scale `b^k`" (p. 108, tex 3886); `μ_k ∼ b^{-k}` (pp. 109, 116); `a_{k+1} = b a_k` (p. 115; also tex 2267, 4461); Lemma 10.5 "`k_0` coarse-graining steps to a fixed mesoscopic scale `a b^{k_0}`", "effective infrared scale `μ_0 ∼ b^{-k_0} ≪ a^{-1}`" (p. 117); `μ_k = μ_0 b^{-k}` (p. 120); "momenta ≪ `b^{-k}`" and "Blocking by a factor b" inside the proof of Thm 10.7 (p. 124); App. F `a_k = b^k a` (tex 7154) |
| Finer, higher momentum | Thm 10.7 `μ_k = μ_0 b^k` (p. 123, twice more on p. 125); Thm 10.8 `a_k = a_0 L^{-k}` (p. 126); §9 `a_k = b^{-k} a_0` (tex 3532, 3706, 3756); §6 `a_k = b^{-k} a_0` "after k coarse-graining steps" (tex 2671) |
| Both in one text | Part 4: `a_k = b^{-k} a_0` (tex 19661) and blocking to `a_{k+1} = b a_k` (tex 20164); RG step "one step closer to the continuum" (tex 20121); `μ_n = b^n a^{-1}` with `k_n = K(a) + n` (tex 20418) |

### (a) Decreasing coupling on a descending grid in §10.2, ascending in Thm 10.7: **survives**

- **Reading A, "Thm 10.7 is intended and `b^{-k}` is a slip."** Part 4 supports this as the authors' intent: the RG step goes "closer to the continuum" and `μ → ∞`. Under it, the sign of (10.57) is fine. But the map actually defined in §10 integrates out a fluctuation field (10.37), reblocks to `a_{k+1} = b a_k`, contracts irrelevant activities by `b^{-ω}`, and normalises at momenta ≪ `b^{-k}`. All of that is coarse-graining. A coarse-graining step with a decreasing coupling is the wrong sign for the theory in question.
- **Reading B, "§10.2 is intended."** Then (10.57) and (10.64) have the wrong sign on the stated grid, which is the Comment's S1.
- **Reading C, `μ` is a length.** The Comment addresses this in "Changing conventions".
- No passage in the file states that the §10 step is a refinement or supplies an inverse map. No single direction makes the cubic sign, the activity contraction and the lattice-spacing step simultaneously correct. The Comment says this at lines 118 and 102.
- Under Reading A the purely typographical form of the objection weakens, and S1 and S3 then address a misprint. The substantive form is untouched.

### (b) `Σ g_k²` claimed convergent although (10.63) forces divergence: **survives**

- The claim is drawn from an upper bound `g_k ≤ (2β_0' k + C)^{-1/2}`, which cannot give summability. (10.54) says the decay "will be used below to sum telescoping series".
- Reading "product" as `∏(1 − c g_k²)` does not help: that product also diverges under (10.63).
- The claim is not needed for (10.56), where `g_k → 0` suffices. The Comment says so. It is needed after (10.59).
- Part 4 would make the sum converge, because there the whole activity, marginal direction included, contracts geometrically (`‖L‖ ≤ ρ < 1`, tex 20193, 20934; `g_R(μ_n) → 0` exponentially, tex 20418, 21085). That contradicts (10.63), (10.74) and Hypothesis 1's own AF law, so it is not a consistent rescue.

### (c) Bounds after (10.59) do not give summability: **survives; the conclusion is recoverable**

- Both stated majorants are of order `1/j`.
- If Hypothesis 1's asserted consequences are granted (`g_k^{-2} = 2β_0 k + O(1)` and exponential activity decay), the series converges. The Comment supplies this repair itself at lines 310–321 and again in R3–R5.
- A second charitable route: import the factor `a_ℓ` from (9.32) into (10.58), on the refining convention of §9 and Thm 10.8. Then `Σ‖ΔT_j‖ < ∞` is immediate without any summability of couplings. Thm 10.8's proof hints at this ("`C_k` controlled uniformly in `k` up to the scaling factor `a_k`"). The route does not rescue the identification: one-step differences of order `a_k` over `T/a_k` steps give `O(1)`, which is exactly the Comment's T2. The Comment does not point out that (9.32) has this factor and (10.58) does not.

### (d) `O(1)` remainder in (10.73) and the 1/4 in (10.68): **survives**

- `ε_k` contains `O(g_k²)`, which is of order `1/k` by the authors' own (10.74). The stated reason, "`‖K_k‖ → 0` together with `g_k ≤ ε_*`", does not address that term. I found no sharper error estimate or logarithmic correction anywhere in the file. The leading asymptotics (10.74) do survive, as the Comment's H3 states.
- (10.68) as printed gives an increment of `4β_0 log b` in `g^{-2}`, against `2β_0 log b` in (10.72). (10.72) is derived from (10.65), not from (10.68), so the 1/4 does not propagate. But (10.68)–(10.69) are offered as the derivation of the coefficient in (10.65), so the mismatch matters for the claim that the coefficient is "fixed by a background-field computation". The Comment's wording, "printed prefactor", is proportionate.
- *Inference, not verified:* read literally, (10.67) with (10.69) gives a third value, an increment of `β_0 log b`. This depends on trace conventions the paper does not fix.

### (e) "Dominated by `½β_0 g³`" giving (10.42): **survives**

- The theorem asserts (10.42) "whenever `‖K_k‖ ≤ δ_*`". At `g = 0`, `K ≠ 0` this would force `g_{k+1} = 0`.
- Under the stronger entry condition `‖K‖ ≲ g²`, which is (10.44) and also the steady state of the additive law (10.34), the mixed term `c_3 |g| ‖K‖` is of order `g³`, the same as the leading term. Domination would need a relation between constants that shrinking the polydisc cannot give. The Comment's map `Ψ` sits exactly at `K = g²`.
- The later hedge to an unspecified `β_0' > 0` in (10.53) and (10.55) has the same gap.
- Under the multiplicative law (10.65)–(10.66), the decrement holds eventually along trajectories, not on the polydisc. The Comment proves this in R3 and R4. The authors' sentence that terms proportional to `‖K_k‖` "are summable along the flow and can be absorbed into the `O(g_k⁵)` remainder" (p. 125) is the corresponding claim; the Comment's dichotomy in R3 is the careful version of it.
- (10.66) has no additive source, while (10.3), (10.19), (10.34), (10.39), (10.47) do, and the text says a `g²` piece is generated. The Comment reports this without overstatement.

### (f) Telescoping (10.78)–(10.81) does not give (10.77): **survives**

- (10.81) bounds the difference by the initial difference plus a constant. "Adjusting the starting scale" shrinks only the tail of `Σ ε_k`. A "finite Lipschitz distance" gives boundedness, not smallness.
- The independent route is Thm 9.3. Appendix F restricts universality to regulators "based on the same local bare action (for instance the Wilson plaquette action at the same bare coupling), differing only in their admissible slice projector and blocking/finite-range-decomposition choices" (Lemma "UV alignment", tex 7637–7638). The AF and IR trajectories differ in `(g_k, K_k)`. The Comment's caveat at line 561 is therefore fair, and the Comment correctly declines to rule on §9.
- Part 4's identification theorem (tex 20423–20434) rests on a different claim: any two limits satisfying OS0–OS5 with the same clustering rate coincide. It does not supply the missing estimate for §10.

## 4. Fairness

### 4.1 Where the Comment is less than fully fair

1. **Part 4 is not engaged (P5).** PDF p. 250 presents the four parts as the detailed calculations. Part 4's "Extension to Weak Coupling" has no cubic recursion and no `log b`; it tunes the Gaussian coordinate to zero, obtains geometric decay, and says of the one-loop coefficient that "a fully rigorous derivation … we omit details here as they play no role" (tex 21090). An author reply could point there. The Comment should say that §10 is the only place the cubic law is argued, that Part 4's mechanism is incompatible with (10.63), and that Part 4 has the same direction conflict.
2. **"Literal interpolation" (P19, P47).** The authors themselves describe (10.64) as a finite-difference statement "in the sense of asymptotic expansions". Listing the literal failure under "Incompatible as written" without quoting that gloss overstates slightly. The body of the Comment does concede the finite-difference reading.
3. **(10.81) (P52).** The authors' "absorbed … by adjusting the starting scale" sentence should be quoted and answered in one line.
4. **(9.28) "vanishes" (P44).** Should read "tends to zero as `k → ∞`".
5. **SOURCES map (S9, S4).** (10.62) belongs to Lemma 10.6; Hypothesis 1 proper is (10.3)–(10.4).

I found no quotation out of context and no statement attributed to the authors that they do not make.

### 4.2 Relevant errors in the original that the Comment does not mention

1. **The descending convention is inside the proof of Thm 10.7** ("momenta ≪ `b^{-k}`", "Blocking by a factor b", p. 124). This strengthens objection (a) and closes off the reply that Thm 10.7 deliberately switched to an ultraviolet convention.
2. **Further descending statements in §10.1:** "block scale `b^k`" (p. 108) and Lemma 10.5's "effective infrared scale `μ_0 ∼ b^{-k_0} ≪ a^{-1}`" after "`k_0` coarse-graining steps" (p. 117). These show §10.1 consistently runs from the cutoff toward the infrared.
3. **Thm 10.8 against Thm 10.4.** Spacings `a_k = a_0 L^{-k}` refine, while `a_{k+1} = b a_k` coarsens. (10.78) uses the exponent `b` with spacing ratio `L`. With refining spacings, the displayed power `T_{k+1} = V (T_k)^b V` runs the wrong way. The Comment alludes to this only with "even in the order printed". The identification paragraph on p. 121 also speaks of "a refining sequence of time slices" while its index `k → ∞` is the coarsening index of §10.2.
4. **§9 has the same pathology.** `a_ℓ = a_0 b^{-ℓ}` gives the summable `Σ a_ℓ` behind (9.28), (9.31), (9.34). Yet the step `ℓ → ℓ+1` is described as replacing "`T/a_ℓ` fine steps with `T/a_{ℓ+1}` coarse steps", with the number of steps decreasing "by a factor b" (PDF pp. 102–103). §10.2 relies on this section, and the Comment names it as the possible separate defence, so the point is on topic even though the Comment declines to audit §9.
5. **Asymptotic equivalence drawn from an inequality.** §10.2 infers ratio → 1 with the specific `β_0` from an upper bound with an unspecified `β_0'`. The Comment handles this implicitly by keeping `c` and `B` separate, but never says it.
6. **Minor, off topic.** In the proof of (10.42), `c_2 |g|⁴ ≤ ½β_0` does not make `c_2 |g|⁵ ≤ ½β_0 |g|³`. Trivially repairable.

## 5. arXiv v1 versus the journal version

- No copy of the journal article is available locally, so no textual comparison was possible.
- The arXiv PDF carries the stamp "arXiv:2606.19362v1 [hep-lat] 9 Jun 2026" and bundles four companion papers after PDF p. 250.
- The local copies of Liu and Figurelli both state that their equation numbers were checked against arXiv v1 and cite the journal only as the version of record. They give no journal numbering to compare.
- SOURCES.md's statements about Crossref (online 20 April 2026, no updates) could not be checked. If correct, journal publication preceded the arXiv posting.
- *Inference:* the printed page numbers the Comment uses (108–127) are specific to the arXiv layout. The Comment says its citations are to the arXiv text and that identity with the journal text was not established, which is the right disclosure.

## 6. Recommended edits to the Comment (fidelity only)

1. Add a short paragraph on Part 4's weak-coupling section (see 4.1 item 1).
2. In the bullet list of §1, add that the proof of Thm 10.7 itself uses "momenta ≪ `b^{-k}`" and "blocking".
3. Quote the authors' finite-difference gloss beside the "literal interpolation" remark, or move that item out of "Incompatible as written".
4. Quote and answer the "absorbed … by adjusting the starting scale" sentence.
5. Change "vanishes" to "tends to zero as `k → ∞`" for (9.28), and note that (9.32) carries a factor `a_ℓ` absent from (10.58).
6. State the `L`/`b` mismatch and the direction of the power in (10.78) explicitly.
7. In SOURCES.md, change the Thm 10.7 range to (10.63)–(10.76) with (10.62) noted under Lemma 10.6, and the Hypothesis 1 range to (10.3)–(10.4) with the momentum remark listed separately.
