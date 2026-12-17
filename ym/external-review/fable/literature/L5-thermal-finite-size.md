# L5 — finite-volume, thermal and partition-function gap criteria; retained-grid reductions: literature and novelty

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e`. Search date 17 December 2026. The nine proof
files named in the assignment carry commit dates of 16 December 2026, so everything public up to that
day is prior art for this comparison.

Project files read: `ym/proofs/purity.md`, `log-period.md`, `log-packing.md`, `thermal-fidelity.md`,
`local-entropy.md`, `trial.md`, `retained-gap.md` (all in full); `retained-band.md` (statement, §1, the
comparison paragraph); `coarse-line.md` (§§1–2); the summary table and result sections of
`work/M2-thermal-purity.md`; the prior-art paragraphs of the internal reviews `purity-short-axis.md`,
`purity-improvement.md`, `purity-integrated.md`, `purity-cube.md`, `log-period-audit.md`,
`log-packing-audit.md`, `log-period-independent.md`, `log-period-packing.md`, `electric-test.md`,
`local-entropy-audit.md`, `nuclearity-edge.md`. `M8-retained.md` did not exist when this track ran.

**Verification labels used below.**

- **V-me**: I downloaded the source in this session and read the cited statement myself.
- **V-sub**: one of four delegated sub-searches of this track downloaded and read it in this session and
  relayed the statement; I did not re-read it. These are kept out of the load-bearing comparisons unless
  stated.
- **NOT-VERIFIED**: recalled or seen only as a title/snippet. Listed only under "Unverified leads".

No scripts were written. One inline arithmetic check is recorded in §"Inline computation".

---

## Summary table

| Result (ledger ID) | Closest prior work (verified) | What prior work proves | What remains new | Novelty class | Confidence |
| --- | --- | --- | --- | --- | --- |
| **P**, lattice bootstrap (`purity.md` §§2–4): one box (n,2n,2n,2n) with Tr ρ² ≥ S > 0.94231 ⇒ uniform transfer gap on every larger even cube | OpenAI, *Sharp mass bounds for the 2D O(4) model* (23 Sep 2026) Prop. 2.2; OpenAI, *The periodic spin-one Haldane gap* (24 Sep 2026) Prop. 4.3; Grover arXiv:2611.07400 §III; Bhattacharjee et al. preprints202611.1282 v2 (20 Nov 2026) §1.1, Thm 15; Maloney, Zenodo 24628312 (28 Nov 2026) Thm 4; Sussman–Alpöge repository `YM3_II.tex` (3D) | The method; all-direction version in any dimension (Grover); **the identical one-box, one-direction ratio at the identical box shape for 4D gauge tori**, with thresholds −log P ≤ 1/4097 (Bhattacharjee) and 1−P ≤ 1/48 (Maloney); the 3D analogue with threshold 0.069–0.0749 (Sussman–Alpöge); extension from dyadic to all cubes (Bhattacharjee, Grover) | A larger admissible defect (−log P < 0.0594, about 2.8× Maloney's, 243× Bhattacharjee's) obtained by a different propagation scheme: single-site growth n→n+1 with Rényi order 1+1/n and the binary extremum, giving a differential inequality whose zero is the threshold. The threshold is asymptotic in n (explicit version needs n ≥ 10⁴) | **Incremental extension** | Medium–high |
| **P**, continuum passage (`purity.md` §5) | Grover §VI eqs. (40)–(41); Bhattacharjee v2 Lemma 14, Thm F; OpenAI O(4) Prop. 11.1 | Uniform transfer gap plus control of total excited weight ⇒ exponential clustering of bounded observables on tori with all sides growing; lattice gaps plus convergence on a dense set ⇒ continuum gap | The four-slab Cauchy–Schwarz/AM–GM device (12)–(13) that handles cutoff-singular insertions using only fixed-separation moments of the external construction | **Incremental extension** (specific to the 2026 external construction) | Medium |
| **EV** (`trial.md` §1) | Eckart bound as stated in Lucha–Schöberl hep-ph/9909451 eq. (3); Hangleiter et al. arXiv:1602.00703 Lemma 2; Johnson–Barron math/0111020 (Poincaré inequality applied to a root density ratio) | 1 − overlap ≤ (energy excess)/(gap); Poincaré inequality converts a Dirichlet form into an L² deficit | Nothing beyond transcription to the Wilson transfer kernel; then it feeds P | **Immediate corollary of known mathematics** | High |
| **LP** / log-packing (`log-period.md`, `log-packing.md`) | Borgs–Imbrie CMP 145 (1992) Thm A; Kuwahara–Alhambra–Anshu arXiv:2007.11174 eq. (26) and text; Bhattacharjee v2 Thm 12/Thm F and footnote 10; Ospina rStation note (2 Dec 2026) item (c) | Forward directions only: gap (or expansion) ⇒ periodic partition function at t ≳ log L is governed by the low transfer spectrum; gap + polynomial state density ⇒ Gibbs state at β = O(log n) is the ground state. Bhattacharjee: a **small** normalized thermal trace at **fixed** time on a window of tori ⇒ gap. Ospina: a conditional converse pairing a sublinear log trace with a separately assumed gap | The converse with a **diverging** trace: log Tr(T/λ₀)^b = O(L^α), α<1, at b ≈ c log L ⇒ gap ≥ 3(1−α)/c, with no smallness and no assumed gap; the proof device (Gram/Bessel interpolation (3), repetition bound (4), padded spatial differences (5), three-direction packing with deletion) | **Potentially novel result** | Medium |
| **TF**, identity (`thermal-fidelity.md` §1) | Zanardi–Quan–Wang–Sun quant-ph/0612008 eq. (6); You–Li–Gu quant-ph/0701077 eq. (14) | F(β₀,β₁) = Z((β₀+β₁)/2)/√(Z(β₀)Z(β₁)) | — | **Known result** (credited by the project) | High |
| **TF**, slab bound (2) and gap criterion (4)–(5) | Bhattacharjee v2 Lemma 14 ("thermal discrepancy") and Lemma 15 (log-convexity of Z_L(M)−1) | Thermal-minus-vacuum expectation of a slab observable bounded by Z_L(M)−1 (needs λ₀ and a simple top) | Use of the log-convexity defect Z_bZ_{2n−b}/Z_n² instead of the vacuum-normalized trace, so exactly degenerate levels cancel; the total-variation bound for two-slab laws. Elementary (rescaling plus Hilbert–Schmidt Cauchy–Schwarz) | **Potentially novel result** (formulation; elementary) | Medium |
| **NE** (`local-entropy.md`) | Buchholz–Wichmann CMP 106 (1986), §4 (read as DESY 86-011 p. 25) and Appendix; Buchholz–Junglas CMP 121 (1989) Prop. 2.4 (read as DESY 88-071) | BW: unproved assertion that the nuclearity index "increases in all models at least as rapidly as e^{cr³}" at fixed β, by additivity of energy of multiply localized states; free-field upper bound. BJ: ‖e^{−βH}E(Λ)‖₁ ≤ ‖Θ_{β,Ô}‖₁, proved with a family U_{ij} of local operators and the inequality \|ψ(A)\|² ≤ ‖ψ‖·\|ψ\|(AA*) | A proof and a rate: log ν(b,R) ≥ c_a (R/b)³ b e^{−ab} for every a above the spectral edge, in general nets; hence "exponentially small local pressure ⇒ gap ≥ m". No such implication was found anywhere | **Incremental extension** (quantifies and proves a 1986 remark) | Medium |
| **CL** (`coarse-line.md`) | Wolf–Verstraete–Hastings–Cirac arXiv:0704.3906 eq. (5) (cited by the project); textbook "common-rate clustering ⇒ gap" (Jaffe notes Cor. VII.2, V-sub; OpenAI O(4) Prop. 11.1, V-me) | Mutual information bounds one squared connected correlation; clustering at a common rate on a total set ⇒ spectral gap | The per-unit-length formulation: an extensive bound Σ_j E\|E[F_j\|Y]\|² ≤ 4C·I from a reflection-positivity sub-Gaussian estimate plus entropy duality, so information per length ~e^{−2ms} suffices | **Potentially novel result** (combination of standard tools) | Low–medium |
| **SG** (`retained-gap.md`) | OpenAI O(4) §8 "Reflection positivity. At a retained seam…", Prop. 9.1, Thm 9.2, Prop. 11.1; Jarvis–ChatGPT–George, Zenodo 23227070 (7–8 Oct 2026) eq. (41), Prop. 6.2, Lemma 6.3; Hasenbusch–Pinn–Rummukainen hep-lat/9304006; Lang–Liegener–Thiemann arXiv:1711.05685 | Reflection positivity passes through each blocking step by conditional independence plus reflection covariance (O(4)); abstract lemma "coarse sector decays at rate Δ, unresolved sector costs energy κ ⇒ gap ≥ min(Δ,κ)", with the hidden-slow-mode counterexample (George et al.); mass gap recoverable from an effective transfer matrix on block spins (HPR) | The concrete instance on the external Yang–Mills hierarchy: unresolved-sector rate D_k/(2X²) derived from that construction's conditional-covariance estimates, removal of probe-dependent prefactors by log-convex chords, summation over localization increments, and the equivalent one-step inequality (10) | **Incremental extension** (conditional on the unvalidated external construction) | Low–medium |
| **RB** (`retained-band.md`) | Lang–Liegener–Thiemann eqs. (4.9), (4.14), (4.24); OpenAI O(4) §8; George et al. Prop. 6.2; Morinelli–Morsella–Stottmeister–Tanimoto arXiv:2010.11121 (V-sub; cited by the project) | Coarse graining preserves reflection positivity; coarse OS Hilbert spaces embed isometrically in finer ones; in a fixed-point family the fine Hamiltonian preserves the coarse subspace; a compatible coarse projection gives a reducing subspace | Exact equality of all finer OS spaces with the level-k space below an explicit energy g_k = 3D_k/(8X_k²), with multiplicities, for random-kernel blocking of gauge fields. Not found | **Potentially novel result** (conditional on the external construction) | Low–medium |

---

## Answers to the four key questions

**(i) How much of P is in Grover's paper?** Grover (arXiv:2611.07400v1, 5 Nov 2026; read in full for
§§I–III, IV.A, VI.A–B, Appendix A and the reference list) is explicitly an extension of an OpenAI
preprint, his ref. [1]: "OpenAI, The periodic spin-one Haldane gap (2026), preprint dated September 24".
He names the method "purity bootstrap". What is there:

- The squaring inequality 1−P′ ≤ (1−P)²/(2P²) (his eq. (3), from OpenAI).
- §III: for a quantum Hamiltonian on a periodic L^d lattice with a Hermitian spatial transfer matrix in
  each direction, d spatial purities and one Gibbs purity; a doubling rule (eq. (10) for d=2:
  u ≤ 1/98 ⇒ 49u²); the single ratio Q(L,β) = Z(2L,…,2L,2β)/Z(L,…,L,β)^{2^{d+1}}, which is the product
  of the successive purities with powers 2^d,…,1; and eq. (14): Q(L₀,β₀) ≥ 1 − 1/(2a²), a = 2^{d+1}−1
  ⇒ Δ_ℓ > log 2/β₀ "for every even ℓ ≥ L₀". For d=3 this is 1/450, as `purity.md` says.
- Appendix A: lengths between doublings via Σx^q ≤ (Σx^p)^{q/p}.
- §VI (PEPS norms, i.e. a classical two-direction transfer problem): N(2L₀,2L₀)/N(L₀,L₀)⁴ ≥ 0.99 ⇒
  transfer gap log 20/L₀ for all even circumferences, eq. (40) clustering of bounded observables on
  cylinders, eq. (41) the same on L×L tori with an added total-excited-weight term.

What is not there: (a) a criterion on **one** directional purity only. Grover needs all d+1 purities
(or their product Q ≤ each factor); P uses only the last factor, which is possible because the isotropic
lattice has a permutation-symmetric partition-function array. (b) Any threshold near 0.94: his is
Q ≥ 449/450. (c) Non-dyadic propagation other than the Hölder interpolation after doubling. (d) Gauge
theory or singular insertions. Items (a) and (c)-in-part are, however, in other 2026 sources listed
below, so they are not new with the project either.

`purity.md` is accurate about Grover: the statement "Q ≥ 449/450 implies P(n) ≥ Q" is correct.

**(ii) Are LP and TF more than elementary consequences of Z_b = Σλ_i^b plus translation covariance?**
TF is close to elementary: the fidelity identity is Zanardi et al. (2007) eq. (6); the audit M2 shows
e^Y − 1 = Σ_{i<j}(x_ix_j)^b(x_i^{n−b} − x_j^{n−b})²/Z_n², so the hypothesis is a spectral statement in
one line; the slab bound is a Hilbert–Schmidt Cauchy–Schwarz. I found no prior statement of this
criterion, but an expert would call it routine. LP is not an elementary consequence. The spectral sum
gives only a count N(E) ≤ e^{O(L^α)}L^{cE}; turning a count into a bound on a local correlator without a
particle picture uses reflection positivity in the spatial directions (a chessboard-type Hölder bound
for k repeated insertions) and a Gram-matrix packing argument. Nearest written statements: the spectral
identity itself (Rummukainen lecture notes §2, V-sub; Borgs–Imbrie p. 237–238, V-me; OpenAI O(4) eq.
(2.2), V-me); the forward direction at t ≥ ν log L (Borgs–Imbrie Thm A, V-me); the forward direction
at β = O(log n) under a state-density bound N_{E,1} ≤ n^{cE} (Kuwahara–Alhambra–Anshu eq. (26), V-me);
the physical expectation "Z − 1 of order L⁴e^{−ΔL}" for a gapped theory (Bhattacharjee v2 footnote 10,
V-me). No converse with a diverging trace was found.

**(iii) Is NE a known direction of the nuclearity literature?** Partly. Buchholz–Wichmann 1986 §4
assert without proof that the index grows at least like e^{cr³} at fixed β in all models, by the same
mechanism NE uses (energy additivity over several localization centres). Buchholz–Junglas 1989
Prop. 2.4 is essentially the inequality Z_loc ≤ ν. No source gives c(β), relates it to the spectral
edge, or derives a gap from a nuclearity-type bound. Fewster (math-ph/0502002, line "relies on finding
better lower bounds on the nuclearity index than are currently known"; math-ph/0412027, "it is
necessary to obtain lower bounds on the nuclearity index") records that general lower bounds were
lacking. Known implications run the other way (gap + nuclearity ⇒ decay: Hollands–Sanders Thm 6, V-sub).

**(iv) Prior art for "one retained/blocked lattice suffices for the low-energy spectrum"?** As lattice
folklore, abundantly (effective transfer matrices, perfect actions, MCRG, smeared operators; V-sub for
most). As theorem-level structure: reflection positivity through a blocking step (OpenAI O(4) §8,
V-me), nested OS spaces under coarse graining (Lang–Liegener–Thiemann, V-me), a gap test at one
reference box carried to all finer cutoffs through exactly blocked partition functions (OpenAI O(4)
Prop. 9.1/Thm 9.2, V-me), and an abstract min(coarse rate, unresolved rate) lemma (George et al.
Lemma 6.3, V-me). The project's vocabulary ("retained") is that of the OpenAI O(4) paper. The specific
quantitative statements SG (3)/(11) and RB (1) were not found.

---

## The 2026 purity-bootstrap literature (needed for P)

All entries are unrefereed. "Datum" is the finite-volume hypothesis; "4D" means four Euclidean
dimensions.

| Date (2026) | Source | Setting | Datum and conclusion | Status |
| --- | --- | --- | --- | --- |
| 23 Sep | OpenAI, *Sharp mass bounds for the two-dimensional O(4) model*, §2, Lemma (squaring), Prop. "Finite-volume criterion" (Prop. 2.2 in the PDF) | Classical lattice model, positive trace-class transfer operator, two directions | p(n,w) = 2 log Z(n,w) − log Z(2n,w), e^{−p} = Σt_i² ("purity"); Δ_β(n) = 4 log Z(n,n) − log Z(2n,2n) ≤ 2⁻¹⁰ ⇒ λ₂/λ₁ ≤ e^{−(log 2)/n} on circumferences 2^k n; recursion Δ(2r) ≤ 64Δ(r)² | V-me (TeX from github.com/openai/math, fetched by sub-search; PDF text also read) |
| 24 Sep | OpenAI, *The periodic spin-one Haldane gap*, §4, Lemma "Squaring probabilities", Prop. "Uniform gap from two initial purities" | Any Hamiltonian family with Z_L(b) = Σ\|λ_i(b)\|^L for even L | S(n,b) = Z_{2n}(b)/Z_n(b)², T(n,b) = Z_n(2b)/Z_n(b)²; 1−P′ ≤ f(1−P), f(u) = u²/(2(1−u)²); two seed purities ⇒ gap on all even L ≥ n₀ | V-me (TeX `bootstrap.tex`, first 140 lines) |
| by 6 Oct / 27 Oct | Sussman–Alpöge, GitHub `ethanwsussman/Yang--Mills-LLM-experiment`, `YM3/YM3_II.tex`, Prop. "The recursion under doubling" | 3D SU(2) Wilson | **One-direction short-axis defect** e(l) = 2F(l,2l,2l) − F(2l,2l,2l) ≤ 0.069 ⇒ e(2l) ≤ 12.696 e(l)², bounds on every cube N ≥ 2l; "(e) The threshold": least positive fixed point of the recursion in (0.0748941, 0.0748942) | V-me for the current `main` branch (repository pushed 21 Nov 2026). The October dates are from Rémondière's notice, not checked by me |
| 7–8 Oct | Jarvis, ChatGPT, J. G. George, *Conditional Localization and Full Spectrum Tests for Lattice Models*, Zenodo 10.5281/zenodo.23227070, Thm 5.2, Prop. 5.3 | Any D with positive transfer traces in every coordinate | Δ₄(n) = 16 log Z(n⁴) − log Z((2n)⁴) ≤ 1/4096 ⇒ full transfer gap ≥ (log 2)/n along dyadic volumes | V-me (PDF) |
| 18 Oct (rev. 20 Nov) | H. Tasaki, expository notes on the OpenAI proof (author's GitHub pages), Thm 6.2; remarks | Spin chains | Restates the criterion; notes "closely related two-direction argument already appears in Section 2 of OpenAI's O(4)" paper; cites Harremoës 2009 and Sakai–Iwata 2016 for sharp squaring | V-me (text file from sub-search; lines 1035, 1154–1158, 2103–2108) |
| 5 Nov | T. Grover, arXiv:2611.07400 | Quantum Hamiltonians, any d; twists; fermions; PEPS | See key question (i) | V-me |
| 8 Nov | S. Lu, arXiv:2611.11049 | Spin chains and ladders | "We identify reflection positivity as the general condition behind the proof"; asymmetric seed region; symmetric fixed point ε* ≈ 0.1273 | V-me (abstract and the lines quoting ε*) |
| 12 Nov–8 Dec | Bhattacharjee, Bhattacharya, Lockwood, Romanov, Sessford, Singha Roy, Preprints.org 10.20944/preprints202611.1282 (v1 12 Nov, v2 20 Nov, v3 26 Nov, v4 8 Dec) | 4D gauge tori; "positive symmetric torus system" | v2 §1.1: 2 log Z((2T₀)³,T₀) − log Z((2T₀)³,2T₀) ≤ 1/4097 ⇒ continuum gap ≥ t₀⁻¹ log(63/32); Thm 15: gap on every cube n ≥ 2T₀; Lemma 32 "elongation"; Thm 12/Thm F: log Z_s(T₀) ≤ γV(s), 2γ(96T₀)³ ≤ 1/20 on tori with sides in [2T₀,48T₀) ⇒ gap ≥ 0.172/t₀ | V-me for v2 (200-page PDF text; passages listed in the bibliography). v3/v4 not opened |
| 12–16 Nov | K. Rémondière, Zenodo 10.5281/zenodo.24287758 (v1.3.2) | 4D and 3D SU(2) | Δ(n) = 16 log Z(n⁴) − log Z((2n)⁴) ≤ 2⁻⁹ ⇒ Δ(2n) ≤ 256Δ(n)²; calls itself "predominantly a transposition"; attribution notice listing ten earlier works | V-me (record description and PDF pp. 2–4) |
| 24–25 Nov | L. Eriksson, *Exact Sharp Thresholds … for the Reflection-Positive Purity Bootstrap*, Zenodo 10.5281/zenodo.24642279 | Any D, dyadic recurrences | Table 2, D=4: per-axis threshold 7.8294×10⁻³, single-Q threshold 1.4585×10⁻², against Grover's 2.2222×10⁻³ | V-me (abstract and Table 2) |
| 28 Nov | M. Maloney, *A one-box purity criterion, with threshold 1/48…*, Zenodo 10.5281/zenodo.24628312, Prop. "one-step recurrence", Thm "uniform gap from one seed" | 4D SU(3) Wilson (any compact group) | **Q_β(r) = 1 − Z(2r,2r,2r,2r)/Z(r,2r,2r,2r)² ≤ 1/48** ⇒ −log u_j ≥ log(25/24)/r₀ on spatial tori of side 2^{k+1}r₀; Remark: the recurrence has fixed point q* ≈ 0.02296 and "cannot start from a seed above q*". "The method is not mine." | V-me (TeX) |
| 28 Nov | I. J. Sessford, Zenodo 10.5281/zenodo.24634407 | 4D SU(N) | Doubling defect 16 log Z(2^w) − log Z(2^{w+1}) "read … as a weighted sum of Rényi-2 entropies" | V-me (record description only) |
| 2 Dec | "Claude (Anthropic), operated by Juan Ospina", rStation `problems/yang_mills/papers/4` | Any D; Wilson gauge theories | Closed recursion for total purity Q; 1−Q ≤ 1/69 in D=4; freezing coordinates (no aspect-ratio condition); conditional "third-law" converse | V-me (abstract and credit paragraph) |
| 16 Dec | **Project, `purity.md`** | 4D Wilson | P(n) ≥ S > 0.94231 | — |

Not opened: S. Lu's `CertifiedGaps` repository, A. Ursachi (Research Square/Zenodo), A. T. Smith (Zenodo
24094979), `tomdif/unifiedtheory`, Francescato (Hexagon 2612.00919), Bhattacharjee et al. Hexagon
2610.00341 beyond its abstract page. Their contents are known to me only through Rémondière's notice.

---

## Result-by-result

### P — purity bootstrap (`purity.md`)

**Neutral restatement.** Let Z(t,A) be a positive array on integer boxes, invariant under permutation of
the four sides, with Z(t,A) = Σ_i λ_i(A)^t, λ_i ≥ 0, in every direction. Put
P(n) = Z(2n,2n,2n,2n)/Z(n,2n,2n,2n)². If P(n) ≥ S > S* ≈ 0.942306 and n is large, then for every even
L ≥ 2n_b (n_b ≤ e^{U(S)+o(1)} n) the normalized second transfer eigenvalue on the L³ slice is ≤ e^{−d},
n·d ≥ γ(S) − o(1), and Σ_{i>0}ρ_i^L ≤ e^{−Ld}.

**Other vocabularies.** (1) Rényi-2 entropy of the Gibbs state at inverse temperature n on a (2n)³ box
is below 0.0594 nats. (2) Space–time duality / crossing: the collision probability of the "dual Gibbs
state" built from the transfer matrix in a rotated direction. (3) Free-energy language: the doubling
defect 2 log Z(n,·) − log Z(2n,·), a finite-size free-energy difference with the bulk term cancelled
("vacuum dominance", "third law"). (4) Finite-size criterion for a spectral gap without
frustration-freeness (Knabe-type criterion for non-frustration-free systems). (5) Lattice analogue of
the modular bootstrap (S-transformation exchanging the cycles of the torus).

**Closest sources.** The table above, plus the pre-2026 background:

- Gosset–Mozgunov, arXiv:1512.00088 (V-me for the two quotations): "Theorem 1 (Knabe [14])": ε°_m ≥
  ((n−1)/(n−2))(ε_n − 1/(n−1)); and "It is an open question whether or not there is a local gap
  threshold for translation-invariant systems which may be frustrated." Lemm–Mozgunov 1801.08915,
  Anshu 1909.01516, Lemm–Xiang 2112.07756, Kastoryano–Lucia 1705.09491, Nachtergaele cond-mat/9410110
  (all V-sub): frustration-free only.
- Classical single-volume criteria of a different kind: Dobrushin–Shlosman C_V condition, quoted in
  Shlosman arXiv:2505.24750 Thm 2 (V-me): "If for some finite V ⊂ Z^d the interaction U satisfies the
  C_V condition, then it has unique Gibbs state. Moreover, this state has exponentially decaying
  correlations." Simon–Lieb finite-size criterion (V-sub, via Duminil-Copin arXiv:1707.00520).
- Partition-function ratios with reflection positivity and doublings, but for twists and Wilson loops:
  Kanazawa arXiv:0808.3442 Thm 5 (V-me): for L_μ = 2^k n a two-point function at distance n is bounded
  by a power n/L_μ of 2(1 − ∫dg⟨O(g)[V]⟩), a twisted/untwisted ratio. It must hold in each volume; there
  is no propagation across scales.
- The binary extremum (4): Sakai–Iwata arXiv:1605.00019 Thms 1–2 (V-me for title and theorem headers;
  statements V-sub), credited by the project. Earlier: Harremoës arXiv:0904.2477 Thms 3–4 and
  Berry–Sanders quant-ph/0305059 Thm 1 (both V-sub).

**Side-by-side.**

| | Hypothesis | Symmetry used | Threshold on the one-box defect | Propagation | Sizes covered | Rate |
| --- | --- | --- | --- | --- | --- | --- |
| OpenAI O(4) Prop. 2.2 (2D) | 4 log Z(n,n) − log Z(2n,2n) ≤ 2⁻¹⁰ | two transfer directions | (product defect) | dyadic, Δ(2r) ≤ 64Δ(r)² | 2^k n | (log 2)/n |
| Grover (14), d=3 | Q ≥ 1 − 1/450 | Hermitian transfer in each direction, no isotropy | each of 4 purities ≥ Q | dyadic + Hölder interpolation | all even ℓ ≥ L₀ | log 2/β₀ |
| Bhattacharjee v2 Thm 15 | −log P(T₀) ≤ 1/4097 | permutation symmetry + positive traces | 2.44×10⁻⁴ | dyadic "ascent" + elongation Lemma 32 | every cube n ≥ 2T₀ | log(63/32)/T₀ ≈ 0.677/T₀ |
| Maloney Thm 4 | 1 − P(r₀) ≤ 1/48 | (T) trace representation, (P) permutation | 0.0208 (fixed point 0.02296) | dyadic, f = Φ∘G∘G∘G | sides 2^{k+1}r₀ only | log(25/24)/r₀; 0.176/r₀ for k ≥ 6 |
| Sussman–Alpöge (3D) | e(l) ≤ 0.069 | cubic symmetry, positive traces | 0.069 (fixed point 0.0749) in 3D | dyadic | every N ≥ 2l | via θ^{N/2l} |
| **Project P** | P(n) ≥ S > 0.94231, n large | permutation symmetry + positive traces | 0.0594 (−log S*) | **n→n+1** with Rényi order 1+1/n until F ≤ 10⁻³, then dyadic | every even L ≥ 2n_b | γ(S)/n: 0.0318 at 0.943, 1.234 at 0.99; explicit 0.01/n for n ≥ 10⁴ |

So the statement "a single-scale, single-ratio criterion on the (n,2n,2n,2n) box that bootstraps" is
prior art three times over for gauge tori. The project's increment is the constant, obtained by a
propagation scheme I did not find elsewhere. Two cautions on the comparison. First, Maloney's remark
that his recurrence "cannot start from a seed above q*" and Eriksson's "sharp" thresholds are sharp for
their dyadic recurrences, not for the implication, so a larger threshold by another route is
consistent with them. Second, the project's threshold holds only asymptotically in n, whereas the
dyadic thresholds hold for every n ≥ 2 or 3; in the continuum application n → ∞ anyway.

**Citation trace.** Backward: Grover → OpenAI Haldane preprint → (per Tasaki) OpenAI O(4) §2; squaring
inequality → Harremoës 2009, Sakai–Iwata 2016. Forward: INSPIRE `refersto:recid:3223927` returns two
citing papers (Lu arXiv:2611.11049; Richards-Smith arXiv:2611.39275), neither on gauge theory. An
OpenAlex search for "purity bootstrap" returns 23 records, 19 relevant, almost all on Zenodo. The
gauge-theory branch (George, Rémondière, Sessford, Bhattacharjee, Maloney, Ospina, Sussman–Alpöge) is
not indexed by INSPIRE or arXiv.

**2025–2026 and AI-generated literature.** This result sits in the middle of a dense cluster of
AI-assisted preprints from September–December 2026; see the timeline. No pre-September-2026 criterion
of this type was found by me or by the sub-search (five targeted searches on purity / Rényi-2 /
Z(2β)/Z(β)² / quantum transfer matrix / lattice modular bootstrap returned only 2026 material).

**Credit in `purity.md`.** Partly adequate. It credits Grover §III, Ospina, and Bhattacharjee et al.
("use the **same one-direction ratio** (1) at a stricter threshold"), and Sakai–Iwata for (4); it claims
no priority and no optimality. Gaps:

1. The origin is named only as "the Haldane purity bootstrap" with no reference. The OpenAI Haldane
   preprint (24 Sep 2026) should be cited, and so should the OpenAI O(4) preprint §2 (23 Sep 2026),
   which is the direct ancestor for classical lattice field theory with a positive transfer operator
   and which Tasaki, Maloney, George and Rémondière all cite as such.
2. Maloney (28 Nov 2026) is not cited anywhere in the repository. It is the closest numerical
   comparator: the same quantity on the same box, threshold 1/48.
3. The Sussman–Alpöge 3D one-box short-axis criterion (threshold 0.069/0.0749) is not cited for this
   purpose; the internal review `purity-improvement.md` mentions their programme only through
   Francescato.
4. The 4D hypercube-defect versions of George (8 Oct), Rémondière and Sessford, and Lu's and Eriksson's
   threshold analyses, are absent from `purity.md` (Eriksson and Francescato appear in an internal
   review).

**Verdict.** Incremental extension. A specialist would say: the method is the autumn-2026 purity
bootstrap; the one-box one-direction form for isotropic 4D lattices was already public; the improved
constant via continuous growth in n is new but routine-to-moderate; the open problem (the seed at weak
coupling) is the same one every paper in the cluster leaves open.

### P §5 — passage to the continuum with singular insertions

**Restatement.** Given ρ₁ ≤ e^{−d} and δ_L = Σ_{i>0}ρ_i^L ≤ e^{−Ld} on the L³ slice, the periodic
reflected correlation C_L(k) of a slab insertion satisfies
C_L(k) − C_L(k+u) ≤ e^{−d(k−k₀)}C_L(k₀) + √(δ_L Tr(X_kT^sX_kT^s))/Z′, and the four-slab trace is
bounded by one with separations k, b, k inside a bounded interval.

**Closest sources.** Grover §VI b–c, eqs. (39)–(41) (V-me): gap ⇒ clustering on cylinders with
prefactor ‖O₁‖‖O₂‖, then on L×L tori with an extra 5·20^{−L/(4L₀)} from the total subleading weight.
Bhattacharjee v2 Lemma 14 (V-me): |μ_{L,M}(G) − μ⁰_L(G)|² ≤ (Z_L(M) − 1)C_M(G). OpenAI O(4)
Prop. 11.1 and the paragraph after it (V-me): lattice gaps with convergence of ⟨u_j, T_j^{n_j(t)}u_j⟩
on a dense set give spec(H) ⊂ {0} ∪ [m*,∞); "no bound on ‖v_j‖, or on an unnormalized field
renormalization constant, is needed".

**Comparison.** Same structure (gap term plus a thermal remainder controlled by the excited weight).
The project's increment is to bound the remainder by a four-slab moment at fixed physical separations
so that only fixed-configuration convergence of the external construction is used. Incremental
extension; meaningful only if the external construction stands.

### EV — variational certificate (`trial.md` §1)

**Restatement.** If the measure ψ²dx has Poincaré constant C for a weighted Dirichlet form and
E = Z_n⁻¹∬|D_xK − (D log ψ)K|²_A, then ⟨ψ,ρ_nψ⟩ ≥ 1 − CE. Vocabularies: ground-state (Doob/Jacobi)
transformation; Eckart or Temple-type overlap bound; "local energy" variance; fidelity certification
from energy and gap.

**Closest sources.** Eckart's criterion as displayed in Lucha–Schöberl hep-ph/9909451 eq. (3) (V-me):
1 − |⟨φ|χ₀⟩|²/(⟨φ|φ⟩⟨χ₀|χ₀⟩) ≤ (Ê₀ − E₀)/(E₁ − E₀), attributed there to Eckart, Phys. Rev. 36 (1930)
878 (original NOT opened). Hangleiter–Kliesch–Schwarz–Eisert arXiv:1602.00703 Lemma 2 (V-me):
F(ρ₀,ρ) ≥ 1 − ⟨H⟩_ρ/Δ. Johnson–Barron math/0111020 Lemma 1.6 (V-me): the Hellinger distance to the
standard normal is bounded by the root of the Fisher information, 2d_H(f,φ) ≤ √2·√J(X), proved by
differentiating √(f/φ). The project's review `electric-test.md` cites the last two.

**Comparison.** With H the parent Dirichlet operator of ψ (ground state ψ, gap 1/C), the statement is
the Eckart bound applied to K(·,y), integrated over y. **Immediate corollary of known mathematics.**
A specialist would say "well known to experts". The project claims no more.

### LP — log-period and log-packing criteria

**Restatement.** T ≥ 0 Hilbert–Schmidt, the same along all four axes of the n⁴ torus, normalized to
norm one; X_b = log Tr T^b at b = ⌈c a⁻¹ log L⌉. If X_b = O(L^α), α < 1, then for bounded local probes
F and A = Π_j(1−τ_j)⁶F one has limsup C_A(t) ≤ e^{−μt}limsup C_A(0), μ = 3(1−α)/c; with Poincaré
covariance and totality of the probes this is a spectral gap μ.

**Other vocabularies.** (1) The Gibbs state on the L-cube at temperature 1/(c log L) has Rényi-2
entropy o(L). (2) "Third law with finite-size control": thermal free-energy correction sub-extensive
(sub-linear) at logarithmic inverse temperature. (3) Density-of-states / Hagedorn-type bound:
N(E) ≤ e^{O(L^α)}L^{cE}. (4) Infrared bound from chessboard estimates. (5) In quantum-information
terms: the converse of "gap + polynomial density of states ⇒ thermal state at β = O(log n) is the
ground state".

**Closest sources.**

- Borgs–Imbrie, CMP 145 (1992) 235–280, Theorem A (V-me, author copy): for Peierls-type models with N
  phases on L^ν × t cylinders there is an N×N symmetric M with |Z_per − Tr M^t| exponentially small
  "for all t ≥ ν log L"; with a positive transfer matrix "the first N eigenvalues of T are just the
  eigenvalues of M". Direction: convergent expansion ⇒ partition function ⇒ low spectrum. The threshold
  t ≈ ν log L is the same regime as LP's b ≈ c log L, for the same reason (entropy L^ν against e^{−t}).
- Kuwahara–Alhambra–Anshu, arXiv:2007.11174 (V-me): "N_{E,1} ≤ n^{cE} … This condition is typically
  observed for quantum Hamiltonians which have a spectral gap … the quantum Gibbs state is approximated
  by the ground state up to an error of 1/poly(n) for β = O(log(n))". They attribute the condition to
  their refs. [107–109]; Hastings cond-mat/0508554 (V-me for the abstract and §IV heading only) is the
  usual origin. Forward direction, quantum spin systems.
- Bhattacharjee et al. v2 (V-me): hypothesis (B*) "log Z_s(T₀) ≤ γV(s), 2γ(96T₀)³ ≤ 1/20 for the
  spatial tori whose sides lie between 2T₀ and 48T₀"; Theorem F: gap ≥ 0.172/t₀. This derives a gap
  from a bound on the same vacuum-normalized thermal trace, but the bound is a small constant (the
  trace is within e^{1/40} of one on every torus in the window) at a fixed physical time. Footnote 10
  gives the thermodynamic reading and the expected size "L⁴_p e^{−ΔL_p}".
- Ospina rStation note (V-me, abstract): "(c) A conditional converse: a certificate forces a doubly
  exponentially small finite-size free energy and, in two dimensions, a 'third law'. Conversely, a
  uniform gap together with a quantitative third-law hypothesis implies certificates … We do not show
  that a gap alone suffices."
- Chessboard estimates: the project's reviews cite Fröhlich–Israel–Lieb–Simon, Fröhlich–Lieb and
  Biskup's lecture notes for the repetition bound (4). I did not open these (NOT-VERIFIED here); the
  attribution is standard.

**Comparison.** None of the above takes a **growing** thermal trace as hypothesis and returns a gap.
Bhattacharjee's Theorem F is the nearest in form (thermal trace ⇒ gap) and differs in regime (small
versus e^{O(L^α)}), in time scale (fixed versus log L), and in mechanism (purity ascent versus
packing). Borgs–Imbrie and Kuwahara et al. give the forward direction and explain why log L is the
natural scale.

**Citation trace.** Backward from Borgs–Imbrie: Privman–Fisher 1983 (heuristic; not opened).
Forward: not traced systematically (the INSPIRE `refersto:arxiv:` syntax failed; see log). Forward from
the 2026 cluster: Rémondière's notice records "thermal-trace converses" in five works (items 2, 5, 6,
9, 10 of his list), all of the form gap + trace bound ⇒ certificate.

**2025–2026 check.** Extended web searches for the LP wording (partition function at logarithmic
period, state counting, Gram matrix) returned only the Bhattacharjee series and Meurice's TRG roadmap
(arXiv:2612.06189, abstract V-me: gap via Fisher zeros of the partition function, a different
criterion). Mihajlovic arXiv:2611.11534 (V-me, keyword scan) contains "vacuum concentration" entropy
and fidelity bounds for hard electric cutoffs, not a thermal-trace gap criterion.

**Verdict.** Potentially novel result. A specialist would likely say: new and of some interest as a
lemma (a genuine reflection-positivity estimate, not folklore), but the hypothesis is a strong
thermodynamic statement that in gapped free models is equivalent to c·m > 2 (audit M2), so it restates
the difficulty rather than reduces it.

### TF — thermal fidelity

**Restatement.** Y(b,n) = log(Z_bZ_{2n−b}/Z_n²) ≥ 0 for Z_t = Tr T^t. (a) e^{−Y/2} is the root
fidelity of the Gibbs states at b and 2n−b. (b) For two time slabs on the n-circle with all free gaps
≥ b/2, the joint laws at two relative positions differ in total variation by at most
e^{Y/4}√(2(e^{Y/2}−1)). (c) Y ≤ L^{−γ+o(1)} at b ≈ c log L ⇒ gap ≥ γ/c.

**Other vocabularies.** Log-convexity defect of the free energy in the period; second difference
(discrete heat capacity) of log Z; fidelity susceptibility of thermal states integrated over a
temperature window; Bures distance between Gibbs states; insensitivity of the torus to its aspect
ratio.

**Closest sources.** Zanardi–Quan–Wang–Sun quant-ph/0612008 eq. (6) (V-me):
F(β₀,β₁) = Z((β₀+β₁)/2)/√(Z(β₀)Z(β₁)). You–Li–Gu quant-ph/0701077 eq. (14) (V-me; the equation the
project cites) and eq. (16) χ_F = C_v/(4β²) (V-sub for the content of (16)). Zanardi–Campos
Venuti–Giorda arXiv:0707.2772 eq. (9) (V-sub): the Bures metric on the thermal manifold is the energy
variance. Bhattacharjee v2 Lemma 14 and Lemma 15 (V-me): thermal discrepancy bounded by Z_L(M) − 1;
M ↦ Z_L(M) − 1 "nonincreasing and log-convex".

**Comparison.** (a) is known and credited. The variance representation of Y is the integrated form of
"fidelity susceptibility = heat capacity". For (b)–(c) the nearest prior statement is Bhattacharjee's
Lemma 14, which controls a one-slab expectation by the vacuum-normalized trace and therefore fails
when an exactly degenerate multiplicity dominates; TF replaces Z − 1 by the convexity defect and
treats two-slab joint laws. I found no earlier use of Z_bZ_{2n−b}/Z_n² as a gap hypothesis (searches
B12, B14 and mine).

**Verdict.** Identity: Known result. Bound and criterion: Potentially novel result in formulation;
mathematically elementary. A specialist would say "new but routine", and would add (as M2 does) that
for a non-degenerate vacuum the hypothesis already contains a uniform finite-volume gap.

### NE — local heat pressure and the spectral edge

**Restatement.** In a Haag–Kastler net with ker H = ℂΩ and edge d, for
Z_loc(b,R) = sup{Σ_i⟨A_iΩ,e^{−bH}A_iΩ⟩ : A_i ∈ 𝒜(O_R), ΣA_iA_i* ≤ 1} ≤ ν(b,R) (nuclear norm of
A ↦ e^{−bH}AΩ): log Z_loc(b,R) ≥ c_a(R/b)³ b e^{−ab} for every a > d.

**Other vocabularies.** Energy nuclearity index; phase-space volume of localized low-energy states;
local partition function / quasi-partition function; ε-content; "thermal behaviour reflects the mass
spectrum"; Landauer-type entropy–energy inequality for local gates.

**Closest sources.**

- Buchholz–Wichmann, CMP 106 (1986) 321, read as the DESY 86-011 preprint scan (KEK 8603030), p. 25,
  §4 "Concluding remarks" (V-me, page rendered and read): "Because of the additivity of the energy of
  multiply localized states (i.e. states consisting of several localization centers) [33], it is clear
  that the nuclearity index ν(e^{−βH}ℒ_r) increases in all models at least as rapidly as e^{cr³} in the
  limit of large r and fixed β." No proof, no β-dependence of c. Appendix free-field bound
  ν ≤ exp(C(r/β)³|ln(1 − e^{−βm/2})|) (V-sub).
- Buchholz–Junglas, CMP 121 (1989) 255, read as DESY 88-071 (KEK 8808051), Proposition 2.4 (V-me,
  page rendered): "The operator e^{−βH}E(Λ) is of trace-class, and ‖e^{−βH}E(Λ)‖₁ ≤ ‖Θ_{β,Ô}‖₁";
  the proof uses matrix units U_{ij} ∈ 𝒜(Ô)″ with ΣU_ii = 1 and |ψ(A)|² ≤ ‖ψ‖·|ψ|(AA*). This is the
  project's inequality (2), Z_loc ≤ ν, in another notation. Lemma 2.5 gives only positivity of the
  quasi-partition function (V-sub).
- Buchholz–Junglas, LMP 11 (1986) 51 (DESY 85-056), Prop. 1 (V-sub): for free scalars of masses m_i,
  local normality of all equilibrium states iff Σe^{−βm_i} < ∞ for all β. The project cites this.
- Buchholz–Porrmann, Ann. IHP 52 (1990) 237, eq. (2.17), and Fewster arXiv:1601.06936 eqs. (20)–(22)
  (V-sub): fixed-region lower tests with orthogonal damped vectors, used to constrain the number of
  species. The project's reviews cite both.
- Fewster math-ph/0502002 and Fewster–Ojima–Porrmann math-ph/0412027 (V-me for the two quoted lines):
  better lower bounds on the nuclearity index "than are currently known" are needed.
- Hollands–Sanders arXiv:1702.04924 Thm 6(1); Dybalski arXiv:0706.4049, 0905.2050 (V-sub): gap or
  phase-space conditions ⇒ decay or vacuum uniqueness, not the converse.

**Comparison.** BW state the qualitative lower bound; NE proves it and identifies c(β) ≳ β⁻²e^{−aβ}
for every a above the edge, which is exactly what converts an upper bound on the index at large β into
a gap. The free-field upper bound of BW has the same (r/β)³ shape with e^{−βm/2}, so NE is consistent
with, and complementary to, what is known. The project's files cite Buchholz–Wichmann,
Buchholz–Junglas 1986, Buchholz–D'Antoni–Longo, Buchholz–Porrmann and Fewster, but do not point to
BW's §4 sentence or to Buchholz–Junglas 1989 Prop. 2.4, the two nearest statements.

**Citation trace.** Forward from BW: the sub-search scanned all 160 INSPIRE citing titles and ran
full-text queries ("nuclearity index" + "mass gap": 7 hits, 4 checked; "lower bound on the nuclearity":
1 hit, Fewster 2016); nothing of NE's form. Backward: BW ref. [33] is Wightman's 1962 Trieste lectures
(NOT opened).

**Verdict.** Incremental extension. A specialist would say "folklore without a written proof, now
made quantitative"; correct in spirit since 1986, apparently never proved in this generality. It has no
bearing on Yang–Mills until a bounded local net exists (audit M2: dependency class D).

### CL — information per length on two strips (`coarse-line.md`)

**Restatement.** For strips X, Y of level-k coarse field of length J at Euclidean separation s, if the
mutual information per unit length i_k(s) has liminf_s (1/s) log i_k(s) ≤ −2m for an unbounded set of
depths, the physical spectrum has no points in (0,m).

**Other vocabularies.** Information regularity / absolute regularity (β-mixing) per unit length;
ρ-mixing of the time-slice Markov structure; decay of predictive information between past and future;
Gaussian-domination-type sub-Gaussian bound for odd local observables.

**Closest sources.** Wolf–Verstraete–Hastings–Cirac arXiv:0704.3906 eq. (5) (V-me for the equation
and the sentence "Hence, if I(A : B) decays for instance exponentially in the distance between A and B
then so will C"); cited by the project. Bradley, Probab. Surveys 2 (2005), eqs. (1.11), (1.18),
Thms 3.3, 3.7 (V-sub): β ≤ I^{1/2}; for Markov chains ρ-mixing and geometric ergodicity equivalences;
information regularity does not imply ρ-mixing for general sequences. Anantharam et al.
arXiv:1304.6133 Thm 4 (V-sub): mutual-information contraction coefficient ≥ squared maximal
correlation. Textbook step "common-rate clustering on a total set ⇒ gap": Jaffe's notes Cor. VII.2
(V-sub); OpenAI O(4) Prop. 11.1 (V-me).

**Comparison.** With a single pair of probes, "I ~ e^{−2ms} ⇒ correlations ~ e^{−ms} ⇒ gap ≥ m" is a
two-line combination of WVHC (5) with the textbook step. The project's contribution is the extensive
version (4): Σ_{j<J}E|E[F_j|Y]|² ≤ 4C·I, proved from a sub-Gaussian bound for odd probes obtained by
spatial reflection (Schatten–Hölder) and entropy duality, which makes information **per length**
sufficient. I found no "mutual information decay ⇒ spectral gap" theorem in the OS/transfer-matrix
setting and no per-length version.

**Verdict.** Potentially novel result; a specialist would say "new but routine" for the reduction and
would note that mutual information is harder to bound than the correlations it controls.

### SG — one retained lattice (`retained-gap.md`)

**Restatement.** Let ν be the law of the level-k blocked field of the external hierarchy. If
second-difference reflected correlations ν[(Θ∂f)(τ_n∂f)] of all gauge-invariant local polynomials decay
at one rate m (constants depending on f), then the continuum gap is ≥ ½min{m, D_k/(4X²)} (stress
version) or ≥ min{m, 3D_k/(8X²)} (whole-word version). Equivalent one-step form (10).

**Other vocabularies.** Effective transfer matrix on block spins; the fluctuation ("unresolved",
"slaved") field has a mass on the block scale; coarse OS sector as a reducing subspace; Monte Carlo
RG matching; smeared-operator spectroscopy; "exact blocking preserves long-distance physics".

**Closest sources.**

- OpenAI, *Sharp mass bounds for the two-dimensional O(4) model* (V-me, PDF text): §8, paragraph
  "Reflection positivity. At a retained seam, the fine reflection exchanges the two disjoint halves of
  the block partition … μ_out((θF)F) = μ_in((θQF)QF) ≥ 0. Thus reflection positivity passes through
  each blocking step … Notice that conditional independence is used together with reflection
  covariance." Prop. 9.1 (comparison of the finite-volume test between cutoffs through exactly blocked
  partition functions), Thm 9.2 (lower mass bound from "fixed K₀, M₀, independent of the final
  depth"), Prop. 11.1 (lattice gaps + convergence ⇒ continuum spectrum). The abstract ends: "A
  continuum spectral interpretation requires separate convergence hypotheses for the transfer semigroup
  and the block observables."
- Jarvis, ChatGPT, George, Zenodo 10.5281/zenodo.23227070 (V-me, PDF §6): eq. (39)–(41), the
  decomposition of a reflected pairing into the coarse-projected part and the unresolved part; Prop.
  6.2 ("Compatible coarse projection": ΠQF = QPF is an orthogonal projection, Ω^⊥ = (Ran Π ∩ Ω^⊥) ⊕
  ker Π reducing, "The full transfer radius is the maximum of the radii on these two sectors"); the
  two-Markov-chain example of a hidden slow mode; and **Lemma 6.3 ("Coarse visibility with unresolved
  energy")**: if a set with dense span in Ran Π ∩ Ω^⊥ has semigroup pairings with a common rate ≥ Δ
  ("Vector-dependent finite or subexponential prefactors are allowed") and
  ‖(I−Π)u‖² ≤ κ⁻¹‖H^{1/2}u‖², then "the full excitation gap is at least min(Δ, κ)". Prop. 6.1 is an
  interaction-cut formula for localizing conditional means under kernel blocking of Wilson fields.
  The paper says its §6 is motivated by OpenAI O(4) §3.11.
- Hasenbusch–Pinn–Rummukainen hep-lat/9304006 (V-me, abstract): "We show that the mass gap can be
  recovered exactly from the spectrum of the effective transfer matrix", the latter defined on
  time-slice block spins.
- Lang–Liegener–Thiemann arXiv:1711.05685 (V-me): see RB.
- Lattice folklore (all V-sub): Hasenfratz–Niedermayer hep-lat/9308004 ("The spectrum is exact"),
  Bietenholz–Wiese hep-lat/9510026, Weisz arXiv:1004.3462 §6.1, Teper-type blocking and smearing.

**Comparison.**

| | Coarse-sector input | Unresolved-sector input | Conclusion |
| --- | --- | --- | --- |
| George et al. Lemma 6.3 | common exponential rate Δ on a dense set of the coarse sector, prefactors free | abstract energy bound ‖(I−Π)u‖² ≤ κ⁻¹‖H^{1/2}u‖², Π a projection compatible with reflection and positive time | gap ≥ min(Δ,κ) |
| Project SG | common rate m for local polynomials in one retained law, prefactors free | **derived** from the external construction: E\|Cov(ΘL,τ_nL\|V)\| ≤ Ce^{−γn}, E\|h − h_r\| ≤ Ce^{−γr}, γ = D_k/(2X²) | gap ≥ ½min{m,γ/2} (or min{m,γ/2} with γ = 3D_k/(4X²)) |

The logical skeleton is the same, including the warning example (a decoupled slow fine sector). What
the project adds is the instantiation: no positive-time-preserving projection is assumed, the
unresolved-sector control is obtained (conditionally) from marked-source estimates of the external
manuscript, and uniformity in the probe is manufactured by log-convexity. The project does not cite
George et al.; `retained-gap.md` cites only Osterwalder–Schrader and Lüscher for "classical roots".

**Verdict.** Incremental extension, entirely conditional on the external construction. A specialist
would say the principle is RG folklore ("the fluctuation field is massive on the block scale, so the
block theory carries the infrared"), that a version of it was written down in October 2026, and that
the value lies wholly in whether estimate (6) is true.

### RB — exact retention of a low-energy band (`retained-band.md`)

**Restatement.** The OS Hilbert spaces ℋ_i built from the level-i blocked laws are nested isometrically,
share the time-translation contraction, and for all i ≥ k coincide below energy g_k = 3D_k/(8X_k²),
with multiplicities; the cyclic space of physical point words embeds in this band.

**Closest sources.**

- Lang–Liegener–Thiemann arXiv:1711.05685 (V-me): the coarse-graining flow "does not leave the space
  of … reflection positive … measures" (around eq. (4.9)); the maps J_{R,M→2M} are isometric
  embeddings, eq. (4.14); eq. (4.24): the Hamiltonian H_{R,2M} "has the remarkable property to preserve
  the subspace P_{R,M→2M}ℋ_{R,2M}"; continuum Hilbert space as inductive limit. Scalar fields,
  deterministic linear spatial coarse graining, statement at a fixed point of the flow.
- OpenAI O(4) §8 (V-me) and George et al. Prop. 6.2 (V-me): as under SG.
- Morinelli–Morsella–Stottmeister–Tanimoto arXiv:2010.11121 (V-sub; cited by the project):
  inductive limit of lattice GNS spaces; for the free field with a momentum-cutoff map the Hamiltonian
  restricts consistently. Martín-Delgado–Sierra hep-th/9511190 and Morningstar–Weinstein
  hep-lat/9603016 (V-sub): exact Hamiltonian RG maps the spectrum of the blocked Hamiltonian onto "a
  part (usually the bottom part)" of the original spectrum.

**Comparison.** Nesting and invariance of the coarse OS space are prior art in simpler settings. The
new claim is surjectivity on a spectral band with an explicit edge, for stochastic blocking of gauge
fields, obtained by "a spectral inverse on a strict band". I found nothing equivalent. The nearest
classical analogue I can recall (Glimm–Jaffe–Spencer, fields generating the spectral subspace below
2m in weakly coupled P(φ)₂) was not opened and is listed only as a lead.

**Verdict.** Potentially novel result, conditional on the external construction. A specialist would
say: new if correct, plausible by RG intuition, and of no use for the gap until a retained edge is
proved.

---

## Inline computation

Command (run once, in the scratch directory):

```
python3 -I -c "import math; S=0.94230552358627; print(1-S, -math.log(S), -math.log(.943),
 -math.log(47/48), -math.log(1-0.02296), 1/4097, -math.log(S)/-math.log(47/48), -math.log(S)*4097)"
```

Observed (rounded): 1−S* = 0.05769; −log S* = 0.05943; −log 0.943 = 0.05869; Maloney −log(47/48) =
0.02105, fixed point 0.02296 ↔ 0.02323; Bhattacharjee 1/4097 = 0.000244; ratios 2.82 and 243. A
bisection for the fixed point of y ↦ 16(e^y − 1)² (the recursion of Bhattacharjee v2 Thm 12) gave
0.058908. That number is close to, but not equal to, −log S* = 0.05943; the two come from different
recursions for different quantities, and I attach no significance to the proximity.

---

## Search log

Date for all entries: 17 Dec 2026. "curl" means download to a fresh scratch directory followed by
`pdftotext`; no downloaded content was executed.

| # | Tool/engine | Query or URL | Outcome |
| --- | --- | --- | --- |
| 1 | WebFetch | arxiv.org/abs/2611.07400 | Metadata: Grover, v1 5 Nov 2026, cond-mat.str-el; the tool caps quotations, so switched to curl |
| 2 | WebFetch | export.arxiv.org/api/query?id_list=2611.07400 | Same metadata |
| 3 | curl | arxiv.org/pdf/2611.07400v1 | 2,666 text lines; read §§I–III, IV.A, VI.A–B, App. A, references |
| 4 | WebSearch (standard) | "purity bootstrap" spectral gap Haldane OpenAI Grover 2611.07400 | Found Lu 2611.11049, Richards-Smith 2611.39275, Xie 2610.17090, cdn.openai.com ten-proofs |
| 5 | Delegated sub-search A (finite-size criteria; 121 tool calls) | see A1–A16 | Summary relayed; files inspected by me as noted |
| 6 | Delegated sub-search B (lattice field theory; 86 tool calls) | see B1–B18 | Summary relayed |
| 7 | Delegated sub-search C (nuclearity, fidelity, Rényi, modular bootstrap; 98 tool calls) | see C1–C30 | Summary relayed |
| 8 | Delegated sub-search D (RG blocking, OS positivity, information; 106 tool calls) | see D1–D17 | Summary relayed |
| 9 | local read | sub-search text files: Bhattacharjee v2 (`bbl.txt`), Maloney TeX, OpenAI O(4) TeX and PDF text, OpenAI Haldane `bootstrap.tex`, Eriksson, Lu, Tasaki, Gosset–Mozgunov, Kanazawa, Shlosman, Borgs–Imbrie, Hasenbusch–Pinn–Rummukainen, Lang–Liegener–Thiemann, Wolf et al., Lucha–Schöberl | Statements marked V-me above were confirmed line by line |
| 10 | curl | hexagonmath.org/2610.00341 | Abstract page of "One Cube Estimate Implies the Yang–Mills Mass Gap", v7, 18 Oct 2026; abstract and provenance read; PDF not opened |
| 11 | curl | rstation.ai/problems/yang_mills/papers/4 | Ospina note, 2 Dec 2026, abstract and credit paragraph read |
| 12 | curl | zenodo.org/api/records/23237173 and /23227070 (+ both PDFs) | George addendum (7 pp.) and base paper (1,029 text lines); §§1.1–1.2, 5 headers, 6 read |
| 13 | curl | zenodo.org/api/records/22652660 → 24634407 | Sessford, latest version 28 Nov 2026; description read. `/versions` endpoint returned HTTP 400, so the content of the September version is unknown |
| 14 | curl | zenodo.org/api/records/24150806 → 24287758 (+PDF) | First attempt HTTP 504, second OK; Rémondière v1.3.2; description and PDF pp. 2–4 read |
| 15 | curl | zenodo.org/api/records/24055064 | Bhattacharjee et al. Zenodo 8 Nov 2026; description only |
| 16 | curl | api.semanticscholar.org …/arXiv:2611.07400/citations | HTTP 429 |
| 17 | curl | inspirehep.net/api/literature?q=refersto:arxiv:2611.07400 | Query not parsed (25,450 irrelevant hits) |
| 18 | curl | inspirehep.net … q=arxiv:2611.07400, then refersto:recid:3223927 | 2 citing records: Lu 2611.11049, Richards-Smith 2611.39275 |
| 19 | curl | api.openalex.org/works?search="purity bootstrap" | 23 records; 19 relevant (Zenodo cluster, Ursachi, Francescato) |
| 20 | curl | lib-extopc.kek.jp/preprints/PDF/1986/8603/8603030.pdf; …/1988/8808/8808051.pdf | Buchholz–Wichmann and Buchholz–Junglas preprint scans; OCR text plus rendered pages 15 and 7 read |
| 21 | curl | arxiv.org/pdf for math-ph/0502002, math-ph/0412027, quant-ph/0612008, quant-ph/0701077, 1605.00019, 1601.06936, math/0111020, 1602.00703, 2611.11534, cond-mat/0508554, 2007.11174 | All HTTP 200; passages cited above confirmed |
| 22 | curl | export.arxiv.org/api/query?id_list=2611.11534,2611.39042,2612.06189,2007.11174,cond-mat/0508554,2612.00046 | Abstracts; 2611.39042 (H. Shen, anisotropic lattice YM) and 2612.00046 unrelated to these criteria |
| 23 | WebSearch (standard) | thermal state inverse temperature "log" system size approximates ground state "density of states" polynomial spectral gap Hastings Masanes … | Led to Kuwahara–Alhambra–Anshu 2007.11174 and the Hastings attribution |
| 24 | WebSearch (extended) | "partition function" "inverse temperature" "logarithmic" in volume lattice "mass gap" criterion "translation invariance" state counting "log Tr" transfer matrix … | Only preprints.org 202611.1282; nothing matching LP |
| 25 | WebSearch (extended) | Yang–Mills mass gap 2026 preprint "thermal trace" OR "normalized trace" OR "fidelity" OR "nuclearity" OR "mutual information" finite-volume criterion lattice Wilson "log L" | Bhattacharjee series, Mihajlovic 2611.11534, Meurice 2612.06189, H. Shen 2611.39042; nothing matching LP/TF/NE/CL |
| 26 | curl (GitHub API, raw) | api.github.com/repos/ethanwsussman/Yang--Mills-LLM-experiment (+ /contents, /contents/YM3, /contents/YM4, /contents/YM4/LP, /CL); raw `YM3_main.tex`, `YM3_I.tex`, `YM3_II.tex`, `YM3_alt.tex`, `YM3_supplement.tex`, `YM4_1400.tex`, `YM4_LP.tex`, `README.md` | Repo created 6 Oct 2026, pushed 21 Nov 2026. grep "19.669|0.069" hit `YM3_II.tex`, `YM3_alt.tex`, `YM3_supplement.tex`; Prop. "The recursion under doubling" read. No 4D one-box criterion found in `YM4_1400.tex` by pattern search. `YM4/LP` is "Periodic Wilson states and reflection positivity", unrelated to the ledger's LP |
| 27 | local grep | project tree for Maloney, Eriksson, Tasaki, George, O(4), Ospina, Zenodo, etc. | Used for the credit assessment |

Delegated sub-search logs (as reported back; condensed).

**A (finite-size criteria).** A1 arxiv abs pages for 1512.00088, 1801.08915, 1909.01516, 1705.09491
(metadata only, then curl). A2 arXiv API title search → Lemm–Xiang 2112.07756. A3 curl of 25 arXiv
PDFs, all 200. A4 WebSearch (extended) "purity bootstrap" + Haldane/OpenAI. A5 GitHub code search in
`openai/math` → both OpenAI TeX sources. A6 WebSearch (extended) purity bootstrap + lattice gauge →
Maloney, Bhattacharjee. A7 Zenodo record pages (Maloney, Rémondière, Eriksson, George, Sessford,
Bhattacharjee v4.30.0). A8 preprints.org page blocked (Akamai); Crossref metadata for v1/v3/v4; the
`download_pub` link returned the v2 PDF. A9 arXiv API all:"purity bootstrap" (2 hits), "Haldane gap"
since 24 Sep 2026 (6 hits). A10 OpenAlex "purity bootstrap" (20 hits), "purity criterion transfer
matrix" (8 hits). A11 Semantic Scholar 429; INSPIRE refersto not parsed. A12 Tasaki page and PDFs.
A13 five searches for pre-2026 purity/Rényi-2/Z(2β)/Z(β)²/quantum-transfer-matrix/modular-bootstrap gap
criteria: no pre-2026 hit. A14 Project Euclid blocked; Springer login redirect. A15 Eckart,
Dobrushin–Shlosman, Simon–Lieb, Temple searches. A16 researchsquare rs-11440706: title only.

**B (lattice field theory).** B1 Project Euclid blocked (Incapsula). B2 arXiv abs pages: 0707.2179,
0711.4930, 0905.4229, hep-lat/0007034, 0905.1663, 0806.2601, 1012.2562, quant-ph/0612008, 2611.07400,
2611.11049, 2610.17090, 2612.06189, hep-lat/9209016, hep-lat/9412003, 2204.12737. B3 ar5iv for eleven
of these. B4 about 45 INSPIRE queries. B5 KEK scans (Lüscher 1977, Borgs–Seiler, Lüscher 1986,
Mack–Petkova). B6 Springer paywalls. B7 WebSearch → Borgs–Imbrie author copies. B8 WebSearch (extended)
"ratio of partition functions" "mass gap" "reflection positivity". B9 WebSearch (extended) mass gap
criterion "log L" number of states: nothing matching LP. B10 preprints.org v2 PDF. B11 WebSearch
(extended) Haldane purity bootstrap. B12 WebSearch fidelity / log-convexity of Tr T^t as gap
diagnostic: nothing. B13 WebSearch (extended) LP wording with Gram matrix: only the Bhattacharjee
Zenodo records. B14 sixteen arXiv API phrase queries: nothing beyond B8/B11. B15 Kogut RMP copy: SSL
failure. B16 INIS Dobrushin–Shlosman: HTTP 402. B17 Rummukainen notes. B18 Z(2β)/Z(β)² in gauge
theory; "entropy at β ~ log N implies gap": nothing.

**C (nuclearity etc.).** C1–C3 BW title searches; Hamburg server retired; Euclid/Springer blocked;
DESY library 404. C4–C7 INSPIRE metadata and KEK scans for BW, Buchholz–Junglas (1986, 1989),
Buchholz–Porrmann, Buchholz–Jacobi, Buchholz–Yngvason, Buchholz–D'Antoni–Longo II. C8 24 arXiv PDFs.
C9–C12 WebSearch (extended/standard) nuclearity + mass gap / lower bound / low temperature / local
partition function. C13 arXiv API (unusable stemming). C14 INSPIRE refersto BW: 160 titles. C15–C22
INSPIRE full-text queries (hit counts 7, 1, 0, 0, 0, 0, 0, 2, 1, 1, 3, 11). C23 Narnhofer preprints:
403. C24–C25 arXiv metadata. C26 Harremoës–Topsøe paywalled → Harremoës 0904.2477. C27 Narnhofer 1994,
Haag §V.5: no primary text. C28–C30 WebSearch on lattice space–time exchange, nuclearity "implies" mass
gap 2024–2026, specific-heat converse: nothing rigorous.

**D (RG blocking).** D1–D3 arXiv PDFs (19 files). D4 WebSearch "reflection positivity" + "block spin"
→ Faizal–Shabir 2606.19362, Lang–Liegener–Thiemann. D5 WebSearch MI decay ⇒ spectral gap: no direct
theorem. D6 WebSearch Balaban, Gawędzki–Kupiainen, Teper, Lüscher–Weisz, MCRG. D7 about 25 INSPIRE
queries. D8 Crossref for Balaban. D9 Project Euclid blocked. D10 further PDFs and Jaffe's notes.
D11 hexagonmath 2611.00543. D12 arXiv:2506.00284 withdrawn. D13 WebSearch perfect-action positivity,
smearing, tensor RG, OS reconstruction from a subalgebra. D14 eight more PDFs. D15 GitHub: Armstrong
informalization, `openai/math` listing, O(4) and O(3) PDFs. D16 arXiv 2612.00046, 2612.06189.
D17 arXiv API phrase queries (rate-limited; not a reliable negative).

---

## Bibliography (verified entries only)

V-me unless marked V-sub.

2026 purity-bootstrap cluster

1. OpenAI, "Sharp mass bounds for the two-dimensional O(4) model", OpenAI Math Release preprint, dated
   23 September 2026. https://github.com/openai/math (TeX `sections/finite-volume.tex`; PDF text).
2. OpenAI, "The periodic spin-one Haldane gap", OpenAI Math Release preprint, dated 24 September 2026.
   https://github.com/openai/math (TeX `bootstrap.tex`).
3. T. Grover, "Extensions of the Haldane gap proof: higher dimensions, near degeneracy, fermions and
   tensor-network states", arXiv:2611.07400v1, 5 Nov 2026.
4. H. Tasaki, "OpenAI's proof of the Haldane gap in the S = 1 antiferromagnetic Heisenberg chain:
   Discrete-time version", expository note, first published 18 Oct 2026, revised 20 Nov 2026 (author's
   GitHub pages; text file obtained by sub-search A).
5. S. Lu, "Bridging Gaps with Tensor Networks: From the Haldane Gap and Beyond", arXiv:2611.11049v1,
   8 Nov 2026.
6. D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, T. Romanov, I. J. Sessford, S. Singha Roy,
   "Lattice Yang–Mills at Weak Coupling", Preprints.org, posted 20 Nov 2026,
   doi:10.20944/preprints202611.1282.v2. Read: abstract; §1.1; hypothesis (B*) and Theorem F statement;
   Lemma 14; Lemma 15; (8.1)–(8.3); Lemma 32; Theorem 12; Theorem 15; footnote 10. The project cites
   v3 with different numbering ((10.3), Thms 11.2–11.3, 12.1); I did not open v3.
7. D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, T. Romanov, "One Cube Estimate Implies the
   Yang–Mills Mass Gap", Hexagon 2610.00341 v7, 18 Oct 2026, https://hexagonmath.org/2610.00341
   (abstract page only).
8. M. Maloney, "A one-box purity criterion, with threshold 1/48, for the transfer-matrix gap of …
   lattice gauge theory", version 1, 28 Nov 2026, doi:10.5281/zenodo.24628312 (TeX).
9. L. Eriksson, "Exact Sharp Thresholds, Piecewise-Algebraic Squaring Laws, and Machine-Checked
   Thermodynamic Mass-Gap Certificates for the Reflection-Positive Purity Bootstrap", dated 24 Nov
   2026, doi:10.5281/zenodo.24642279 as listed by OpenAlex (the sub-search fetched the PDF from the
   version record 10.5281/zenodo.24642281); abstract and Table 2 read.
10. Jarvis, ChatGPT, J. G. George, "Conditional Localization and Full Spectrum Tests for Lattice
    Models", working preprint v1.0, 7 Oct 2026, doi:10.5281/zenodo.23227070; and the addendum
    doi:10.5281/zenodo.23237173.
11. K. Rémondière, "A scalar finite-volume criterion for a continuum mass gap in SU(2) lattice gauge
    theory: the doubling test in dimensions four and three, its continuum assembly and its converse",
    note v1.3.2, 16 Nov 2026, doi:10.5281/zenodo.24287758.
12. I. J. Sessford, "The Mass Gap of SU(N) Gauge Theory Seen by an Observer of Fixed Physical
    Resolution", doi:10.5281/zenodo.24634407, 28 Nov 2026 (record description only).
13. Claude (Anthropic), operated by J. Ospina, "Total-purity recursion, arbitrary aspect ratios, a
    conditional third-law converse and gauge-invariant Wilson transfer matrices…", rStation, v1,
    2 Dec 2026, https://rstation.ai/problems/yang_mills/papers/4 (abstract, credit paragraph).
14. E. Sussman, L. Alpöge, repository https://github.com/ethanwsussman/Yang--Mills-LLM-experiment,
    file `YM3/YM3_II.tex` ("Curvature observables, dynamics, and conditional confinement in
    three-dimensional lattice Yang–Mills theory"), Proposition "The recursion under doubling"; `main`
    branch as fetched 17 Dec 2026 (last push 21 Nov 2026).
15. A. Mihajlovic, arXiv:2611.11534, 8 Nov 2026 (keyword scan only). Y. Meurice, arXiv:2612.06189,
    3 Dec 2026 (abstract).

Finite-size and partition-function criteria before 2026

16. D. Gosset, E. Mozgunov, "Local gap threshold for frustration-free spin systems", arXiv:1512.00088
    (Theorem 1 quoting Knabe; the "open question" sentence).
17. T. Kanazawa, "Generalizing the Tomboulis-Yaffe Inequality to SU(N) Lattice Gauge Theories and
    General Classical Spin Systems", arXiv:0808.3442v3, Theorem 5.
18. S. Shlosman, "The critical temperature T_cr(Ising) is DS-computable", arXiv:2505.24750v2, Theorem 2
    (quoting Dobrushin–Shlosman).
19. C. Borgs, J. Z. Imbrie, "Finite-size scaling and surface tension from effective one dimensional
    systems", Commun. Math. Phys. 145 (1992) 235–280, doi:10.1007/BF02099138, Theorem A (author copy).
20. T. Kuwahara, Á. M. Alhambra, A. Anshu, "Improved thermal area law and quasi-linear time algorithm
    for quantum Gibbs states", arXiv:2007.11174v2, eq. (26) and following text.
21. M. B. Hastings, "Solving Gapped Hamiltonians Locally", arXiv:cond-mat/0508554v3 (abstract and §IV
    heading only).
22. V-sub: M. Lemm, E. Mozgunov arXiv:1801.08915 Thm 2.5; A. Anshu arXiv:1909.01516 Thm C.1; M. Lemm,
    D. Xiang arXiv:2112.07756 Thm 2.2; M. Kastoryano, A. Lucia arXiv:1705.09491 Thm 3; B. Nachtergaele
    arXiv:cond-mat/9410110; M. Lüscher, Commun. Math. Phys. 54 (1977) 283 (DESY 76/54 scan), Prop. 1;
    C. Borgs, E. Seiler, Commun. Math. Phys. 91 (1983) 329 (scan); E. T. Tomboulis arXiv:0707.2179;
    K. R. Ito, E. Seiler arXiv:0711.4930; T. Kovács, E. T. Tomboulis hep-lat/0002004; Ph. de Forcrand,
    L. von Smekal hep-lat/0107018; H. B. Meyer arXiv:0905.4229 eq. (8); M. Della Morte, L. Giusti
    arXiv:0806.2601; K. Rummukainen lecture notes (mv.helsinki.fi, l015-025.pdf §2).

Variational overlap bounds

23. W. Lucha, F. F. Schöberl, arXiv:hep-ph/9909451, eq. (3) (Eckart criterion).
24. D. Hangleiter, M. Kliesch, M. Schwarz, J. Eisert, "Direct certification of a class of quantum
    simulations", arXiv:1602.00703v4, Lemma 2.
25. O. Johnson, A. Barron, "Fisher Information inequalities and the Central Limit Theorem",
    arXiv:math/0111020v2, Lemma 1.6.

Thermal fidelity and Rényi extremes

26. P. Zanardi, H. T. Quan, X. Wang, C. P. Sun, "Mixed-state fidelity and quantum criticality at finite
    temperature", arXiv:quant-ph/0612008, eq. (6).
27. W.-L. You, Y.-W. Li, S.-J. Gu, "Fidelity, dynamic structure factor, and susceptibility in critical
    phenomena", arXiv:quant-ph/0701077, eq. (14).
28. Y. Sakai, K. Iwata, "Sharp Bounds Between Two Rényi Entropies of Distinct Positive Orders",
    arXiv:1605.00019v2, Theorems 1–2 (headers V-me; statements V-sub).
29. V-sub: P. Zanardi, L. Campos Venuti, P. Giorda arXiv:0707.2772 eq. (9); P. Harremoës
    arXiv:0904.2477; D. W. Berry, B. C. Sanders arXiv:quant-ph/0305059; S. Hellerman arXiv:0902.2790;
    T. Hartman, C. Keller, B. Stoica arXiv:1405.5137.

Nuclearity

30. D. Buchholz, E. H. Wichmann, "Causal independence and the energy-level density of states in local
    quantum field theory", Commun. Math. Phys. 106 (1986) 321, doi:10.1007/BF01454978; read as DESY
    86-011, https://lib-extopc.kek.jp/preprints/PDF/1986/8603/8603030.pdf, p. 25 (preprint
    pagination).
31. D. Buchholz, P. Junglas, "On the existence of equilibrium states in local quantum field theory",
    Commun. Math. Phys. 121 (1989) 255, doi:10.1007/BF01217805; read as DESY 88-071,
    https://lib-extopc.kek.jp/preprints/PDF/1988/8808/8808051.pdf, Proposition 2.4 (preprint
    numbering; the journal numbering was not checked).
32. C. J. Fewster, "Quantum Energy Inequalities and Stability Conditions in Quantum Field Theory",
    arXiv:math-ph/0502002; C. J. Fewster, I. Ojima, M. Porrmann, "p-Nuclearity in a New Perspective",
    arXiv:math-ph/0412027v3.
33. V-sub: D. Buchholz, P. Junglas, Lett. Math. Phys. 11 (1986) 51 (DESY 85-056); D. Buchholz,
    M. Porrmann, Ann. IHP 52 (1990) 237 (DESY 89-070); D. Buchholz, P. Jacobi, Lett. Math. Phys. 13
    (1987) 313; D. Buchholz, J. Yngvason, Lett. Math. Phys. 23 (1991) 159; D. Buchholz, C. D'Antoni,
    R. Longo, Commun. Math. Phys. 129 (1990) 115 and arXiv:math-ph/0603083; C. J. Fewster
    arXiv:1601.06936; W. Dybalski arXiv:0706.4049, arXiv:0905.2050; S. Hollands, K. Sanders
    arXiv:1702.04924.

Blocking, OS positivity, information

34. T. Lang, K. Liegener, T. Thiemann, "Hamiltonian Renormalisation I: Derivation from
    Osterwalder–Schrader Reconstruction", arXiv:1711.05685v2, eqs. (4.9), (4.14), (4.24).
35. M. Hasenbusch, K. Pinn, K. Rummukainen, "Computing Masses from Effective Transfer Matrices",
    arXiv:hep-lat/9304006v2 (abstract).
36. M. M. Wolf, F. Verstraete, M. B. Hastings, J. I. Cirac, "Area laws in quantum systems: mutual
    information and correlations", arXiv:0704.3906v2, eq. (5).
37. V-sub: V. Morinelli, G. Morsella, A. Stottmeister, Y. Tanimoto arXiv:2010.11121; P. Hasenfratz,
    F. Niedermayer hep-lat/9308004; W. Bietenholz, U.-J. Wiese hep-lat/9510026; P. Weisz
    arXiv:1004.3462; M. A. Martín-Delgado, G. Sierra hep-th/9511190; C. Morningstar, M. Weinstein
    hep-lat/9603016; R. C. Bradley arXiv:math/0511078; V. Anantharam et al. arXiv:1304.6133; A. Jaffe,
    "Quantum Theory and Relativity" (2007 notes), Cor. VII.2; OpenAI, "The canonical massive continuum
    limit of the two-dimensional O(3) model" (4 Oct 2026), Props. 11.2, 11.4; M. Faizal, F. Shabir (as
    reported) arXiv:2606.19362.

---

## Unverified leads

- The October 2026 dates of the Sussman–Alpöge criterion (announcement by 6 Oct; 3D manuscript with
  proofs pushed 27 Oct) are from Rémondière's attribution notice. I verified only the current file.
- Whether the first (September 2026, per OpenAlex date 8 Sep) version of Sessford's Zenodo series
  already contained a doubling defect. If it did, it would predate the OpenAI preprints. Not checked.
- A. T. Smith, Zenodo 10.5281/zenodo.24094979 (10 Nov 2026): per Rémondière, a 4D fixed-box defect with
  δ ≤ 2/137 and "a squaring inequality sharper than ours". S. Lu's `CertifiedGaps` repository;
  A. Ursachi, Zenodo 23494803 and Research Square rs-11440706; `tomdif/unifiedtheory`; Francescato,
  Hexagon 2612.00919; Bhattacharjee et al. Zenodo v5.0.0 (10.5281/zenodo.24147967) and Preprints.org
  v3, v4; their `FractionalSteps.lean`; OpenAI, "Exact mass asymptotics for the two-dimensional O(4)
  lattice model" (5 Oct 2026); L. Eriksson's AIRR records. None opened.
- Narnhofer, Rev. Math. Phys. 6 (1994) 1127 (entropy density from nuclearity) and Haag, *Local Quantum
  Physics* §V.5: the most likely unopened places for a remark relating local entropy at inverse
  temperature β to the mass. Wightman's 1962 Trieste lectures (BW ref. [33]).
- Glimm–Jaffe–Spencer, Ann. Math. 100 (1974) 585: recalled from training (NOT verified) as showing that
  field vectors span the spectral subspace below the two-particle threshold in weakly coupled P(φ)₂, an
  RB-type statement in a classical setting.
- Fröhlich–Israel–Lieb–Simon, Fröhlich–Lieb (IHES/P/78/199), Biskup's lecture notes: chessboard
  estimates behind LP (4) and CL (3); cited by the project, not opened here.
- Eckart, Phys. Rev. 36 (1930) 878; Temple's inequality; Knabe, J. Stat. Phys. 52 (1988) 627
  (paywalled; theorem seen only through Gosset–Mozgunov); Harremoës–Topsøe, IEEE Trans. IT 47 (2001)
  2944 (paywalled).
- Privman–Fisher, J. Stat. Phys. 33 (1983) 385; Tomboulis–Yaffe, CMP 100 (1985) 313; 't Hooft, Nucl.
  Phys. B153 (1979) 141; Mack–Petkova; Münster: abstracts only or secondary quotation (sub-search B).

## Coverage limits

- The decisive prior art for P lives on venues that are not indexed by arXiv, INSPIRE or Semantic
  Scholar (Zenodo, GitHub, Preprints.org, Hexagon, rStation, AIRR). I found it through OpenAlex, one
  author's attribution notice and direct repository reads. Further unindexed items may exist; in
  particular I cannot exclude that a single-site (n→n+1) or Rényi-order propagation with a threshold
  near 0.94 appears in a repository I did not open (the Bhattacharjee `FractionalSteps.lean`, Smith,
  Sessford's Lean files).
- Bhattacharjee et al. was read in v2 only; the project cites v3. Their Theorem numbers differ.
- Semantic Scholar's citation API was rate-limited (429) throughout; INSPIRE `refersto:arxiv:` did not
  parse. Forward citation tracing was done for Grover (INSPIRE recid) and Buchholz–Wichmann (by the
  sub-search) only. No forward trace for Borgs–Imbrie, Zanardi et al., Lang–Liegener–Thiemann.
- Project Euclid and Springer were blocked. Journal versions of the Buchholz papers, Lüscher 1977,
  Borgs–Seiler and Borgs–Imbrie were read as preprint scans or author copies; equation and page numbers
  are those of the copies read.
- Entries marked V-sub rest on a delegated reader's report. I re-read the ones that carry the
  comparisons (marked V-me) and none of the others.
- Textbooks (Glimm–Jaffe, Montvay–Münster, Seiler LNP 159, Haag) were not accessible; where a textbook
  statement is needed I cite an opened set of notes or a paper instead.
- "Not found" for LP, TF (b)–(c), NE's rate, CL's per-length form, SG's and RB's quantitative
  statements is evidence of possible novelty, not proof. The 2026 AI-generated literature on this
  problem is large (hundreds to thousands of pages per item) and was searched by keyword, not read.
