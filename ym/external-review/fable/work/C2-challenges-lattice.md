# Track C2: independent audit of the project's assessments of external 2026 lattice manuscripts

Reviewed checkpoint `c9669cc763c3d613305dfeec9759d7e3b05e153e` (worktree HEAD `56e1527`, which adds only `ym/external-review/`; `git diff --stat c9669cc HEAD` on the six project files below is empty). One session, 17 December 2026, about 80 minutes wall clock. Nothing outside `ym/external-review/fable/` was modified. No author was contacted and nothing was posted.

**Project files read in full:** `ym/reviews/lattice-frontier.md`, `ym/reviews/stochastic-frontier.md`, `ym/sources/frontier.md`, `ym/proofs/purity.md`, `ym/reviews/purity-short-axis.md`. **In part:** `ym/reviews/purity-rg.md` (lines 1–24 and its source references), `ym/proofs/stress.md` (statement only), `ym/LEDGER.md` (row P), `work/M2-thermal-purity.md` (summary table only, to avoid duplicating its correctness audit).

**External sources opened** (all fetched today; PDFs downloaded to a scratch directory, text extracted with `pdftotext`, key pages also rendered and read as images): see the source log at the end. Every quotation below was copied from the extracted text of the file whose checksum is logged, and the Faizal–Shabir quotations were additionally checked against rendered page images.

Labels used: **VERIFIED** means I read it in the primary file today. **NOT VERIFIED** means I could not open the source or did not read that part.

## Summary table

| # | Source | Project's statement | What the source says | Verdict on the project's statement | Confidence |
| --- | --- | --- | --- | --- | --- |
| 1a | Faizal–Shabir, arXiv:2606.19362v1 §10 | "wrong sign in (10.55) for the stated descending momentum scale" | §10.1–10.2 define one step as blocking `a_k → b a_k`, set `μ_k = μ_0 b^{-k}`, state `μ dg/dμ = −β0 g³` and assert `g_{k+1} ≤ g_k − β0' g_k³`. These are mutually inconsistent. Theorem 10.7 three pages later uses the opposite `μ_k = μ_0 b^k` | **ACCURATE AND FAIR.** Classification: **CREDIBLE NEW ERROR FOUND** (new relative to the one public critique I located) | High on the inconsistency, medium on novelty |
| 1b | same | "A bound of order k^{-1/2} would also leave the square sum uncontrolled" | Paper asserts "Σ_k g_k² converges" and uses summability after (10.59), while its own (10.63) gives `g_k² ~ 1/(2β0 k)` | **ACCURATE AND FAIR** on substance. Classification: **ERROR ALREADY KNOWN** (Liu, Zenodo 10.5281/zenodo.23850671, posted 1 Nov 2026, not cited by the project) | High |
| 1c | same | remainder in (10.41) "cannot be absorbed into half a cubic uniformly in a fixed product neighborhood" | The proof of (10.42) does exactly that on `{|g|≤ε*, ‖K‖≤δ*}` | **ACCURATE AND FAIR.** Classification: **ONLY A GAP** | High |
| 2 | Grover, arXiv:2611.07400v1 | "External result"; (P) `Z_{2n}/Z_n^{16} ≥ 1−1/450` gives lattice gap `≥ log 2/n`; ledger P builds on it | General-d finite-size purity criterion for quantum lattice Hamiltonians with Hermitian transfer in every direction. (P) is its d = 3 instance. No Yang–Mills or Wilson lattice gauge theory in the paper | **ACCURATE AND FAIR.** Credit in `purity.md` is adequate, with two small omissions | High |
| 3 | Bhattacharjee et al., Hexagon 2610.00341v7; preprints.org 202611.1282 v3, v4 | "cube estimate", "scope of strong-coupling control", "an estimate on one blocked marginal is insufficient", v4 rate `log(63/32)/(4τ)` verified only to `β_W = 0.3626` | All confirmed in the sources' own words. The authors say the estimate along the tuning is open | **ACCURATE AND FAIR.** One dating slip and one under-statement of how close the prior art is to the project's own §3 | High (v7, v3 full text; v4 abstract only) |
| 4 | Misumi, arXiv:2612.00849v1 | "fixed-size and magnetic-flux restrictions" | "fixed number N of sites in each compact direction", "one unit of magnetic 't Hooft flux", "No estimate uniform as N → ∞ is claimed" | **ACCURATE AND FAIR** | High |
| 5 | Shen, arXiv:2611.39042v1; Piazza–Shen, arXiv:2610.35286v1 | one-line characterizations; neither supplies the 4D isotropic estimate | Theorem 1.2 and Theorem 1.1 as described. Shen: "Our method does not seem to apply to the case that all β_p are large" | **ACCURATE AND FAIR** | High |
| 6 | Dybalski–Tanimoto–Stottmeister, arXiv:2612.00046v1 | "discuss the interpretation of the problem and proof strategies … separate from the official standard" | Non-technical essay on formulating the problem via Bałaban/Wilson block averaging with trace-anomaly matching as a renormalization condition | **ACCURATE AND FAIR** (terse; omits two remarks that bear on the project) | High |

No instance was found where the project's description of one of these six sources misstates it.

## Target 1. Faizal–Shabir, arXiv:2606.19362, section 10

### Bibliographic facts (VERIFIED)

- M. Faizal and A. Shabir, "Reflection-Positive Construction of a Four-Dimensional SU(N) Yang-Mills Theory with Mass Gap and Confinement". arXiv:2606.19362, hep-lat and hep-th. **Only version: v1, 9 June 2026.** No withdrawal notice. 593 PDF pages, because the four companion papers are appended (arXiv comment: "these papers are included at the end of the present paper").
- Journal reference on arXiv: Fortsch. Phys. 74 (2026) 4, e70097, DOI 10.1002/prop.70097. Crossref: received 9 October 2025, accepted 17 March 2026, published online 20 April 2026. Crossref lists no update, erratum or retraction (`filter=updates:` returned 0). INSPIRE record 3165984 shows 0 citations.
- Companion papers (Crossref): Int. J. Geom. Methods Mod. Phys., DOIs 10.1142/s0219887826501112, …1124, …1136, …1148, all issued 5 February 2026.
- I could not open the Wiley page (HTTP 403) or PubPeer (HTTP 403), so I compared nothing against the typeset journal version.

### Where (10.55) is and what surrounds it

PDF page 122 (printed "- 120 -"), read from the rendered page:

- "(10.55)  g_{k+1} ≤ g_k − β0′ g_k³"
- next sentence: "we obtain the bound g_k ≤ (2β0′k + C)^{−1/2} … In particular, g_k ↓ 0 monotonically and the product Σ_k g_k² converges."
- same page: "introduce a continuous scale parameter μ_k = μ_0 b^{−k} and a piecewise-constant function g(μ) defined by g(μ) = g_k for μ ∈ [μ_{k+1}, μ_k)"
- "(10.57)  μ (d/dμ) g(μ) = −β0 g(μ)³ + O(g(μ)⁵),  β0 = 11N/(48π²)"

Definitions that fix the direction of the index `k`:

- p. 110: "g_k is the (dimensionless) gauge coupling at the block scale b^k". p. 111: normalization "to agree with the MS-bar coupling at a reference momentum μ_k ∼ b^{−k}".
- p. 117, proof of Theorem 10.4: (10.36) `S_k(A) = (1/4g_k²) Σ tr F² + K_k(A)`, (10.37) `e^{−S_{k+1}(A)} = E_{C0} exp(−S_k(A+ξ))`, and "R_b denotes the standard rescaling and reblocking from mesh a_k to a_{k+1} = b a_k".
- p. 119, Lemma 10.5: "after performing k0 coarse-graining steps to a fixed mesoscopic scale a b^{k0}".

So in §10.1–10.2 the index increases toward coarser lattices and lower momentum, `g_k` is the coupling itself (the coefficient is `1/4g_k²`; it is not a contraction factor and not a logarithm), and the step integrates out fluctuations.

### Reproducing the computation

`d(g^{-2})/d log μ = 2β0` from (10.57). Across one step with `μ_{k+1} = μ_k/b`:

`g_{k+1}^{-2} = g_k^{-2} − 2β0 log b`, hence `g_{k+1} = g_k + β0 (log b) g_k³ + (3/2)(β0 log b)² g_k⁵ + …`.

This is the project's formula. The paper's recursion, in every one of its appearances ((10.1), (10.4), (10.20), (10.34), (10.40), (10.41), (10.42), (10.53), (10.55), (10.62), (10.65)), has the opposite sign. Script section A confirms numerically: `(g′−g)/g³ → +0.04828` for `μ′ = μ/b` and `→ −0.04828` for `μ′ = μ b` (N = 3, b = 2).

### Attempts to rescue the original

1. **Opposite scale convention.** The paper itself supplies one. Theorem 10.7 (p. 125, printed 123, read from the rendered page): "upon identifying the discrete scale μ_k = μ_0 b^k with blocking factor b > 1 … one has … μ dg/dμ = −β0 g³ + O(g⁵)". Under `μ_k = μ_0 b^k` the sign of (10.65) agrees with (10.64). Theorem 10.8 likewise uses "lattices with spacings a_k = a_0 L^{−k}". So the paper contains both conventions, three pages apart. The rescue fails for the reason the project gives ("Reversing the scale direction would leave the requested infrared step unproved"): the same recursion couples this `g`-equation to `‖K_{k+1}‖ ≤ θ‖K_k‖ + c1 g_k²`, which is a statement about blocking (irrelevant directions contract under coarsening, they expand under refinement), and to Lemma 10.5 about entry "after finitely many coarse-graining steps". Inside the proof of Theorem 10.7 the step is again a blocking: "Blocking by a factor b … writing the coarse-grained effective action in the same form … yields (10.68) 1/(4g_{k+1}²) = 1/(4g_k²) + β0 log b + …". For a coarse-grained action the one-loop change of `1/g²` is negative. No single direction makes the pair of recursions in (10.34) true.
2. **`g_k` is some inverse or rescaled quantity.** Excluded by (10.36).
3. **Different sign convention for β0.** Excluded: "β0 = 11N/(48π²) > 0 is the universal one-loop coefficient" and (10.57) is the standard asymptotically free equation.
4. **Isolated typo.** Excluded. The sign occurs eleven times and the conclusions rest on it: "the RG becomes a contraction in K and a strictly decreasing map in g" (p. 121), "g_k ↓ 0", "the trajectory approaches the Gaussian fixed point". The companion Part (4), appended at PDF p. 589, states the underlying premise outright: "In d = 4, the Yang-Mills self-interaction is marginally irrelevant at the Gaussian fixed point". At PDF p. 593 it concludes from decay under repeated block-spin steps that "g_R(μ) → 0 as μ ∼ a^{−1} b^{K+n} → ∞". For an asymptotically free theory the coupling is marginally relevant under coarsening. That is the established content of asymptotic freedom, and it is what the paper's own (10.57) says.

With the correct sign the blocking flow leaves any fixed polydisc after about `(g_0^{-2} − ε^{-2})/(2β0 log b)` steps (script section G: 145, 923 and 4030 steps for `g_0 = 0.2, 0.1, 0.05`, `ε = 0.3`). "Enters and persists" describes the refining direction only.

### Does the square-sum consequence follow?

Yes, as a criticism of the written proof.

- The sentence after (10.55) asserts that Σ_k g_k² converges. The bound it follows from, `g_k ≤ (2β0′k + C)^{−1/2}`, gives a divergent majorant. The paper's own (10.63), `g_k = (1+o(1))/√(2β0 k)`, makes the sum diverge. Script section B: partial sums grow as `log(k)/(2B)`, reaching 117.7 at `k = 10⁷`, with `2Bk g_k² → 1`.
- The project's comparison sequence `g_k = (C+2Bk)^{−1/2}` checks out (section C): decrement `B g_k³ − (3/2)B² g_k⁵ + …`, square sum unbounded.
- The summability is used after (10.59): "|g_j − g_j′| ≤ C(g_j² + g_j′²) … iterates to a summable bound as well. Hence the series Σ_{j≥k} ‖ΔT_j‖ converges". With `g_j² ~ 1/j` the stated majorant is not summable.

Two qualifications the project does not state:

- **Partial rescue.** Two solutions of the *same* scalar recursion differ by `O(k^{−3/2})`, which is summable (section D: `k^{1.5}|g_k − g′_k| → 81.0`, Σ|g−g′| → about 13.6, while Σ(g²+g′²) keeps growing). So the coupling half of the conclusion might be recoverable by a sharper Lipschitz-in-initial-data argument that the paper does not give. The project's sentence "This refutes the inference" is correct for the inference as written. It should not be read as a proof that the summability conclusion is false.
- **The K half is worse than the project says.** With the additive source `c1 g_k²` in (10.3)/(10.34), `‖K_k‖` tracks `g_k² ~ 1/k` (section E: `K_k/g_k² → c1/(1−θ)`). That is neither exponential decay, as Hypothesis 1 claims, nor summable.

### The third objection (absorption into half a cubic)

Accurate. The proof of (10.42) says the mixed remainders "are dominated by ½β0 g_k³" for all `‖K_k‖ ≤ δ*`. At fixed `δ > 0` the ratio `c3(gδ+δ²)/(½β0 g³)` diverges as `g → 0` (section F). One needs a cone `‖K‖ ≤ A g²`, and then `c3 g‖K‖` is itself of order `g³` and competes with the claimed universal coefficient. This is a gap rather than a refutation.

Further slips I noticed in the same pages, not raised by the project and offered at lower confidence because I did not study the surrounding constructions: the arithmetic of (10.42) (two terms each bounded by `½β0 g³` leave `g_{k+1} ≤ g_k`, not `g_k(1 − ½β0 g_k²)`); (10.50) to (10.51) drops a factor `m` in "g_m ≤ ε* for all m" (harmless for `m ≤ m*`, which is all Lemma 10.5 needs); (10.72)–(10.73) infer Σ|ε_k| < ∞ from `ε_k = O(g_k²)`.

### Has it been criticized?

One public critique was found. D. Z. Liu, "Comment on 'Reflection-Positive Construction of a Four-Dimensional SU(N) Yang–Mills Theory With Mass Gap and Confinement'", Zenodo, DOI 10.5281/zenodo.23850671, CC BY 4.0, 7 pages, unrefereed. Zenodo record created 1 November 2026 (metadata publication date 1 October 2026, PDF creation date 31 October 2026). VERIFIED, read in full. It lists five breaks. Its §5 is the square-sum point: "the discussion leading to Eq. (10.56) nevertheless says that Σ_k g_k² converges. Equation (10.63) gives instead … = ∞" and "the trajectory comparison following Eq. (10.59) uses |g_j − g_j′| ≤ C(g_j² + g_j′²) and declares the right side summable; under Eq. (10.63) it is only O(j^{−1})". It does **not** raise the sign or scale-direction conflict. It treats the weak-coupling "island" as classical and reads the trajectory as `a_k = a_0 b^{−k}`.

I found no reply from the authors, no erratum and no other commentary (two extended web searches, INSPIRE citation query, Crossref update filter, a Crossref bibliographic query; Semantic Scholar returned HTTP 429 and a Zenodo keyword search returned HTTP 500).

### Assessment

- The project's two sentences in `sources/frontier.md` and the bullet in `lattice-frontier.md` §4 are accurate about the text, use the paper's own definitions, and already contain the main rescue attempt and its failure.
- **Sign / scale direction: CREDIBLE NEW ERROR FOUND**, with the precise formulation: *§10 uses two opposite scale conventions; under the one stated next to (10.55) the recursion contradicts the paper's own (10.57); under the other it is not the blocking flow for which the K-contraction and the entry lemma are stated.* "New" means not in the Liu comment and not found elsewhere in a limited search.
- **Square sum: ERROR ALREADY KNOWN.** The project's review of 16 December does not cite the Liu comment of 1 November. It says it "covers public results located by that date", so this is a missed source and a missing credit, not a misstatement.
- **Scope.** These are failures of the §10 argument (weak-coupling entry and identification of the two continuum limits). I did not audit §§5–9 of the main paper or the companion parts beyond the pages quoted, so I make no independent claim about the strong-coupling transport. The Liu comment disputes those too.
- Fairness of tone: "A concrete failure in a published affirmative claim" is strong but supported. The frontier table row ("Unverified … Do not import the claimed gap") is measured.

## Target 2. Grover, arXiv:2611.07400

### Bibliographic facts (VERIFIED)

Tarun Grover, "Extensions of the Haldane gap proof: higher dimensions, near degeneracy, fermions and tensor-network states". arXiv:2611.07400v1, 5 November 2026, only version, cond-mat.str-el (cross-lists stat-mech, hep-th, math-ph, quant-ph), "15 pages main text + Appendices" (39 PDF pages), CC BY 4.0, no journal reference.

### What it proves

A finite-size sufficient condition for a spectral gap in the thermodynamic limit ("purity bootstrap"), extending Ref. [1] of the paper, "OpenAI, The periodic spin-one Haldane gap (2026), preprint dated September 24".

- Setting: a quantum Hamiltonian on a periodic lattice whose partition function has, in each spatial direction, a Hermitian transfer representation independent of the length in that direction. One dimension: "(1) Z(L, β) = tr X_β^L = Σ_a |λ_a(β)|^L, L even". Higher dimensions: "We assume that there is a Hermitian spatial transfer matrix in each direction" and "that the partition function admits both of these representations for all allowed sizes and inverse temperatures, with convergent sums"; "All spatial lengths below are even and at least four".
- Squaring inequality (3): a distribution of purity `1−u` has normalized square of purity `1−u′` with `u′ ≤ u²/(2(1−u)²)`.
- General dimension, eqs. (13)–(14): `Q(L,β) = Z(2L,2β)/Z(L,β)^{2^{d+1}}`, and "Q(L0, β0) ≥ 1 − 1/(2a²) ⟹ Δ_ℓ > log 2/β0 for every even ℓ ≥ L0, a = 2^{d+1} − 1". The ratio "is the product of the successive purities" with "powers 2^d, 2^{d−1}, …, 1".
- Further results: near-degenerate ground states via symmetry twists (2+1-D transverse-field Ising, toric code in a field), fermions (a symmetric-mass-generation model), PEPS (Jian–Zaletel state), and the spin-½ Heisenberg bilayer for `0 ≤ J/J⊥ ≤ 1/10`.
- "Yang" and "Wilson" do not occur in the text, and "gauge" occurs only for a fermionic sign change ("the gauge change c_{x,y} ↦ (−1)^{xy} c_{x,y}"). The paper does not treat Yang–Mills or any lattice gauge theory with a continuous group. The numbers 449/450 and 16 do not appear; they are the d = 3 evaluation.

### Relation to the project's criteria

1. **`lattice-frontier.md` (P), `Q_n = Z_{2n}/Z_n^{16} ≥ 1 − 1/450`, rate `log 2/n`, recursion `u_{j+1} = 225 u_j²`.** This is Grover's (13)–(14) at d = 3 with `β0` read as the lattice time extent `n` (script: `a = 15`, `1/(2a²) = 1/450`, `a² = 225`, powers 8, 4, 2, 1; `u_j = 2^{−2^j}/225` exactly). It is a **special case plus an adaptation**: the project supplies the check that the Wilson theory has such a trace representation (positive transfer, gauge projection, Hilbert–Schmidt kernel, all flux sectors). The project labels it "External result". Correct.
2. **Ledger P, `P(n) = Z(2n,2n,2n,2n)/Z(n,2n,2n,2n)² ≥ S > S* ≈ 0.9423`, rates `.01/ℓ` (explicit, `n ≥ 10⁴`) and `.0318/ℓ` (asymptotic).** This is the last factor of Grover's product, so `Q ≤ P` (identity checked exactly in the script). The observable is not new either: Bhattacharjee et al., preprints.org v3 (26 November 2026), §1.2 and (10.3), define exactly this "purity defect" `ψ_T = 2 log Z_{(2T)³×T} − log Z_{(2T)⁴}` and require `ψ_T ≤ 1/4097`, i.e. `P ≥ e^{−1/4097} ≈ 0.99976` (VERIFIED in the v3 PDF). What the project adds is the much weaker threshold, obtained by a different mechanism (one-site growth steps with a binary Rényi extremum instead of doublings), and the passage to singular local observables. It is **an incremental sharpening inside an existing framework, by a genuinely different induction**, and not a re-derivation of Grover's theorem. On a two-level toy trace the .943 one-axis test passes from `t ≈ 0.03` where Grover's total ratio needs `t ≲ 1.4·10^{−31}` (script). Correctness of the bootstrap was audited by track M2 (verdict CORRECT); I did not repeat that.
3. Grover's "squares between doublings" (Appendix A.3) uses monotonicity of power sums. The project's interpolation uses a different exact identity. No overlap problem.

### Is the credit in `purity.md` appropriate?

Yes in substance. `purity.md` §1: "The method builds on the Haldane purity bootstrap and Grover, §III"; it names Ospina's note, states that Bhattacharjee et al. "use the **same one-direction ratio** (1) at a stricter threshold", and cites Sakai–Iwata for the binary extremum. `purity-short-axis.md` adds "The same short-axis ratio is prior art" and "neither a short axis nor fractional resizing alone warrants a novelty claim". This is candid.

Two small defects:

- The originating source of the purity bootstrap (Grover's Ref. [1], and Tasaki's expository notes, Grover's Ref. [12]) is never cited anywhere in `ym/` (`grep -ri "tasaki"` returns nothing; "Haldane" appears only as an adjective).
- "His sufficient total purity Q = … ≥ 449/450" attributes to Grover a number he does not print. It is the correct d = 3 value of his formula, and the `1/450` for four dimensions is stated explicitly in the Ospina note (per a summarizing fetch, see coverage limits).

**Verdict: ACCURATE AND FAIR.**

## Target 3. Bhattacharjee et al.

### Bibliographic facts

- **Hexagon 2610.00341v7** (VERIFIED, 385-page PDF and abstract page). "One Cube Estimate Implies the Yang–Mills Mass Gap", D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, T. Romanov. Version history on the page: v1 18 October 2026 … v6 2 November, **v7 current, 6 November 2026** (PDF dated 4 November), CC BY 4.0. The site labels it "A mix of human-written and AI-generated text". No DOI.
- **preprints.org 202611.1282.** The manuscript pages return an Akamai bot challenge, so version metadata is from Crossref (VERIFIED there): v1 12 November "The Yang–Mills Mass Gap from One Bound at One Scale"; v2 20 November "Lattice Yang–Mills at Weak Coupling"; v3 26 November "The SU(2) Yang–Mills Mass Gap Δ > 0 from a Single Finite-Volume Bound"; **v4 8 December "Proof of the Yang–Mills Mass Gap from a Finite-Volume Bound"**. Six authors (the four above plus I. J. Sessford and S. Singha Roy). No v5 in Crossref. The direct `download_pub` link that `purity.md` cites did serve a PDF: it is **v3** (279 pages, "Not peer-reviewed version", posted 26 November), which I read in the relevant parts. **v4 full text and v1 full text: NOT VERIFIED** (abstracts only).

### What is claimed

Hexagon v7 abstract: "one averaged estimate in a single cube of fixed physical size gives a mass gap to every continuum limit. For SU(2) the block variables approach the Haar measure … and this proves the estimate at the coarsest scale on every torus of side up to e^{2^k/(17k)} after k blocking steps. The estimate along the whole tuning remains open." Author comment on the page: "it does not solve the Clay Millennium problem".

Body: "What is open. The inputs of (I1)–(I3), namely the cube condition along the tuning, the slice ratio in four dimensions and the tree bounds, are not proved". Concluding section: "Along the tuning this estimate follows from two statements about block variables: the condition (H1) at the coarsest scale and the split inequality (H2) at every finer scale (Corollary 102)" and "Three inputs remain". Also "single-link conditional laws within ε of the Haar measure do not give a constant independent of the torus (Proposition 133)".

v4 abstract (Crossref): gap "at least Δ = log(63/32)/(4τ)"; "We prove the inequality at strong coupling up to β_W = 0.3626 along the orbit of the tuning"; "the inequality above β_W = 0.3626 remains open, and from β_W = 1.205 the local criterion fails".

### The project's descriptions

- "cube estimate": the paper's own title. ✓
- "scope of strong-coupling control": Theorems 1–7 of v7 and the v4 range to 0.3626. ✓
- "An estimate on one blocked marginal is insufficient": this is the authors' own logic, (H1) at the coarsest scale **and** (H2) at every finer scale. ✓ Not a dismissal.
- `lattice-frontier.md` on v4: "different conditional SU(2) torus bound, rate log(63/32)/(4τ), and verification only through β_W = 0.3626 … They explicitly leave the weak end open." ✓ against the Crossref abstract, including the date 8 December.
- `stochastic-frontier.md`: "Hexagon v7, Def. 62 [page 38] and Def. 83 and Thm. 84 [page 47]. Their local condition bounds **all powers** on the individual centered local source. One Dirichlet quotient there does not imply it." ✓ Page numbers verified. Def. 83(a) is "‖K^t f − μ(f)‖₂ ≤ (1 − ε)^t ‖f − μ(f)‖₂" for every `t`, and footnote 22 says "a lower bound on the Rayleigh quotient of a function does not give it".
- `purity-short-axis.md`: "v3, (10.3), Theorems 11.2–11.3 and 12.1 use −log P ≤ 1/4097". ✓ in the v3 PDF: (10.3) is "Z((2T0)³, T0)² ≤ e^{1/4097} Z((2T0)⁴)". The cited Lean file `FractionalSteps.lean` exists at the cited commit and its header mentions `X(S) ≤ 20336·10⁻⁷` and `ψ < 1/4097`, matching the project's "0.0020336".

Two remarks:

1. **Dating slip.** "Their earlier block Poincaré formulation, §1.2" links preprints.org v1 (12 November), which is later than Hexagon v7 (6 November). The section number in v1 is NOT VERIFIED. In v3 the cube condition is §1.5 and §1.2 is the purity datum.
2. **The prior art is closer than "close".** Hexagon v7 Definition 62 is "ϖ Var_μ(f) ≤ n^{−4} Σ_x μ((f − P_x f)²) for every real f ∈ A", with `V_x` "the set of links … with base point in x + [0,n)⁴" and the remark that "every link is resampled at rate one". Theorem 66 turns `BP(n_k, ϖ)` with `n_k a_k ≤ ℓ` into `σ(H) ⊂ {0} ∪ [16ϖ/(625e²ℓ), ∞)`. This is the same Dirichlet form, the same cubes and the same normalization as the project's `E_b(f)` and (L) in `lattice-frontier.md` §3, which the project heads "Proposed reduction, independent derivation". What the project's §3 adds over v7 is the square-root rate (Chebyshev polynomial), the `(ab)²` allowance for shrinking blocks, the uniform-in-R Rayleigh-quotient form, and the relaxed version. This is a matter for the novelty tracks; it does not make the description of the external paper inaccurate.

**Verdict: ACCURATE AND FAIR.** If anything the project is generous: it reports the conditional content and not the titles ("Proof of the Yang–Mills Mass Gap from a Finite-Volume Bound").

## Target 4. Misumi, arXiv:2612.00849v1

Bibliographic facts (VERIFIED): Tatsuhiro Misumi, "Glueball bound state and mass gap at weak coupling in SU(2) lattice gauge theory on ℝ² × T² with 't Hooft flux", v1 only, 1 December 2026, hep-lat (hep-th, math-ph), "51 pages + appendices, 12 figures" (81 PDF pages), CC BY 4.0.

Passages:

- Abstract: "with one unit of magnetic 't Hooft flux, for a fixed number N of sites in each compact direction".
- Introduction: "the limit g0 → 0 at fixed N … is not the continuum limit at fixed physical L, which requires N → ∞"; "The magnetic twist removes all compact adjoint zero modes"; the free gap is "a Kaluza–Klein type mass rather than a mass generated by the interaction".
- §II C: "No estimate uniform as N → ∞ is claimed."
- §III C: "Such matching and the continuum gap are outside the fixed-N results."
- Theorem 1: "The open-rectangle limit defines a reflection-positive vacuum". Theorem 2: neutral gap limit `2ω0`.

"Fixed-size and magnetic-flux restrictions" is exactly right, with "size" meaning a fixed number of lattice sites in the two compact directions. The longer account in `stochastic-frontier.md` §1 also checks out item by item: SU(2), one twist, `N ≥ 2`, open rectangles, `ω0 = 2 arsinh sin(π/(2N))`, neutral edge `2ω0`, CC BY 4.0, 1 December. The project's own scale check "Nω0 = π + O(N^{−2})" is correct (script: `(π − Nω0)N² → π³/12 = 2.5839`), and the paper says the same ("tends to π as N → ∞"). The project is properly hedged ("Reported", "I did not certify the forest or two-particle estimates").

Misumi also records, independently of the project, that for the 2026 construction "neither a positive mass gap nor uniqueness of the infinite-volume limit is established there".

**Verdict: ACCURATE AND FAIR.**

## Target 5. Shen, arXiv:2611.39042v1 and Piazza–Shen, arXiv:2610.35286v1

**Shen** (VERIFIED). Hao Shen, "Anisotropic lattice Yang-Mills: mass gap at semi-strong couplings", v1 only, 28 November 2026, math.PR and math-ph, 21 pages.

- Theorem 1.2: "Let n ≥ 4 … for every N ≥ 2, if the couplings β_{2a−1,2a} < ∞ … N²β_r ≤ b*(n) for every r not in the paired orientations, then |Cov_μ(W_p, W_p′)| ≤ C_n N² e^{−m d(p,p′)}, m = ½ log 2", in "a finite rectangular box Λ ⊂ ℤⁿ with free boundary conditions", `d` the "minimum ℓ¹ distance between a vertex of p and a vertex of p′".
- Theorem 6.1: "unique DLR Gibbs measure … converge to μ in total variation on each fixed finite set of edges, both for free boundaries and uniformly over fixed exterior configurations".
- Method: "solvability structure in 2D Yang–Mills … and a replica and switching idea".
- Remark 4: "Our method does not seem to apply to the case that all β_p are large."

The project's sentences in `lattice-frontier.md` §4 reproduce each of these (`2^{−d/2}`, unnormalized traces, free boxes, DLR uniqueness, layers plus replica switching). "This domain misses the isotropic weak limit" and the frontier-table entry "The required four-dimensional isotropic inverse couplings all diverge" are consistent with the author's own Remark 4. Shen's "mass gap" is exponential decay of covariances at fixed couplings in lattice units, and the project describes it that way and does not inflate it.

**Piazza–Shen** (VERIFIED). Jack Piazza and Hao Shen, "Log-Sobolev inequality for 2D SU(N) lattice gauge theory at all couplings", v1 only, 26 October 2026, math.PR and math-ph, 13 pages. Theorem 1.1: on `Λ_L = (ℤ/Lℤ)²`, "For every integer N ≥ 2 and every β ∈ ℝ there exists C_{N,β} > 0, depending only on N and β, such that for every L ≥ 1 …" the log-Sobolev inequality holds. The authors add: "In higher dimensions, conditional integrations would naturally produce nonlocal, larger Wilson loops, which would be much more difficult to analyze."

The project: "a periodic two-dimensional SU(N) log-Sobolev constant uniform in side, for each N ≥ 2, β ∈ ℝ, with dependence on both" and "a volume-uniform inequality for two-dimensional Wilson measures at fixed coupling". ✓

**Verdict: ACCURATE AND FAIR**, including the statement that neither supplies the needed four-dimensional isotropic estimate. Both are unrefereed preprints a few weeks old that the project reports in the indicative ("proves", "give"). Neither is used as a premise of any project theorem in these files.

## Target 6. Dybalski–Tanimoto–Stottmeister, arXiv:2612.00046v1

Bibliographic facts (VERIFIED): "Towards an understanding of the Yang-Mills Existence and Mass Gap problem", v1 only, 27 November 2026, math-ph and hep-th, 16 pages. arXiv lists Dybalski, Tanimoto, Stottmeister; the PDF byline is Dybalski, Stottmeister, Tanimoto.

What it says:

- On the problem: "the Yang–Mills problem is arguably the least precisely formulated"; "it remains unclear what constitutes its solution"; "This non-technical discussion should pave the way towards a mathematically sound and physically meaningful statement of the problem."
- On the 2026 construction: "Even the recent candidate solution of the existence part of the problem, generated by AI, came with rather cryptic comments on the origin of the constructed quantum fields [YMG26]", where [YMG26] is the Yang Mills Group's "Validation of the OpenAI Yang–Mills construction", 10 November 2026 release.
- On the gap: "As of today, the mass gap problem appears to have resisted all the human and AI efforts."
- On strategy: a Bałaban/Wilson programme stated as steps (A)–(D) (choose the microscopic action, block average, impose `S^EFF ≃ S^CL`, control the limit of `Z_η`), with the remark that "The weakest point in our understanding is point (C)".
- Section 3 proposes "as a tentative condition the pointwise equality of the traces of the … stress-energy tensors of the effective and classical theories (T^EFF)^μ_μ = (T^CL)^μ_μ" ("trace anomaly matching") and derives a heuristic glueball action.

Bearing on the project:

- **Stress tensor.** They do discuss the stress tensor, but only its trace, as a heuristic renormalization (matching) condition that fixes the macroscopic action. It is not a spectral criterion. The project's stress reduction (`ym/proofs/stress.md`: a single-channel spectral condition on the `T_00` two-point function plus a local charge-generation identity implies `P_H((0, m/2)) = 0`) is a different kind of statement, and `stress.md` already notes "a theorem about the trace anomaly alone would not supply the hypothesis". No anticipation.
- **Thermal, purity or finite-size criteria.** None. "Thermal" occurs once, in the textbook remark that the Euclidean path integral is "an auxiliary system in thermal equilibrium".
- The paper offers no theorem that the project could import, and none is imported.

The project's one line is accurate. "Separate from the official standard" is fair: the paper is the authors' proposal for how the problem should be formulated. The project does not relay the paper's cautionary phrase "candidate solution … cryptic comments", which is mildly relevant to every class-C result, but `frontier.md` independently treats the construction as a "reported" input with "No independent complete reproof or endorsement".

**Verdict: ACCURATE AND FAIR.**

## Cross-cutting question: imports and dismissals

**Does the project import an external unverified claim as if established?** In these three files, no instance was found.

- The one external criterion it leans on, Grover's, is re-derived (the short argument is reproduced in `lattice-frontier.md` §2 and proved independently in `purity.md`, which M2 checked). The text says "I have not replayed either project's certificates".
- AI-generated notes are labelled and not relied on: Ospina's note ("reports", "I rely on the conservative Grover criterion"), the flat-tube note (the project re-derives the simplest case), the Magicalliuning gists ("survives my checks", with the central calculation redone).
- Misumi is "Reported", Bhattacharjee et al. "report", Tomar and Nissim's later manuscript "reports".
- Faizal–Shabir: "Do not import the claimed gap."
- Unrefereed preprints by established authors (Shen, Piazza–Shen, Cao–Nissim–Sheffield, Nissim v2) are stated as theorems without a "preprint" flag. None is a premise of a project result here. A reader should still know that Shen's and Piazza–Shen's papers are three to seven weeks old.
- The large external dependency, the 2026 OpenAI construction, is outside this track (X1a). `frontier.md` flags it as "reported".

**Does it dismiss an external result unfairly?** No instance found.

- Faizal–Shabir: reasons given, checked above, and stated with the rescue attempt included.
- Jacobsen, arXiv:2506.00284: "v2 is a withdrawal notice" is correct. arXiv shows "[v2] 13 Jun 2025 (withdrawn)" with an admin note that the submission "does not meet arXiv's research content quality standards". The project's linked technical check of v1 was not examined by me.
- Meurice, arXiv:2612.06189v1: the abstract does say a gap "could be established by showing that the zeros of the partition function do not pinch the real axis". The project's caveat uses a toy transfer `diag(1, e^{−1/L})` that is not a local lattice model, and the project says so ("tests the inference alone"). A caveat, not a dismissal.
- Bhattacharjee et al.: described by their conditional content.
- Dybalski et al.: neutral.

**Credit and citation deficiencies found** (none changes a verdict above):

1. The Liu comment on Faizal–Shabir (1 November 2026) is not cited, although it contains the square-sum objection the project presents as a finding of its own audit.
2. The project's local block-variance criterion (L) is presented as an "independent derivation" while the same condition and the same implication are the main conditional theorem of Hexagon v7 (Def. 62, Thm. 66, Thm. 84). The acknowledgement "close prior art" understates this and points to a later version as "earlier".
3. The source of the purity bootstrap (the OpenAI Haldane-gap preprint, Tasaki's notes) is not cited.
4. "449/450" is attributed to Grover; it is the d = 3 value of his formula.

## Things the project claims that the sources do not support

None among the six targets. The only overstatement is implicit: that the Faizal–Shabir square-sum defect and the cube-resampling reduction are the project's own findings.

## Scripts run

Both under `ym/external-review/fable/scripts/C2/`, standard library only, run from the repository root with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`. Outputs are also saved next to the scripts as `*.out`.

### `python3 ym/external-review/fable/scripts/C2/c2_faizal_shabir_scale.py` (0.8 s)

```
A. One-step change of g implied by (10.57), exact one-loop solution
   beta0 = 0.069658 (N=3), b = 2, beta0*log b = 0.048283
   g        (g'-g)/g^3 for mu'=mu/b    (g'-g)/g^3 for mu'=mu*b
   0.5      +0.049176                  -0.047426
   0.2      +0.048424                  -0.048144
   0.1      +0.048318                  -0.048249
   0.05     +0.048292                  -0.048275
   0.01     +0.048284                  -0.048283
   -> descending momentum (coarsening): increment is +beta0 log b g^3 > 0;
      ascending momentum (refining):    increment is -beta0 log b g^3 < 0.

B. Recursion g_{k+1} = g_k - B g_k^3 (the sign of (10.55)), B = beta0 log b
   k          g_k           2B k g_k^2    S_k=sum_{j<k} g_j^2   S_k - log(k)/(2B)
   100        2.191940e-01  0.463966      6.4891              -41.1998
   1000       9.629512e-02  0.895441      23.5150              -48.0183
   10000      3.199112e-02  0.988296      46.3357              -49.0421
   100000     1.017010e-02  0.998800      70.0704              -49.1518
   1000000    3.217802e-03  0.999878      93.9037              -49.1630
   10000000   1.017614e-03  0.999988      117.7470              -49.1641
   -> 2B k g_k^2 -> 1 (this is (10.63)); S_k grows like log(k)/(2B): the sum
      of g_k^2 DIVERGES (harmonic), contrary to the sentence after (10.55).

C. Project's exact comparison sequence g_k = (C + 2Bk)^(-1/2)
   k        g_k          (g_k-g_{k+1})/g_k^3   [(g_k-g_{k+1}) - B g_k^3]/g_k^5   -(3/2)B^2
   0        3.015113e-01  0.04796787            -0.003472                        -0.003497
   10       2.890890e-01  0.04799317            -0.003474                        -0.003497
   100      2.200238e-01  0.04811483            -0.003483                        -0.003497
   1000     9.641855e-02  0.04825098            -0.003494                        -0.003497
   100000   1.017041e-02  0.04828310            -0.003497                        -0.003497
   B = 0.048283.  Decrement = B g^3 + O(g^5), yet sum_{k<1e6} g_k^2 = 94.076
   and (1/2B) log((C+2B*1e6)/C) = 94.030: unbounded.

D. Rescue attempt: two trajectories of the SAME scalar recursion
   k          |g_k-g'_k|     k^1.5 |g_k-g'_k|   sum|g-g'|    sum (g^2+g'^2)
   100        2.190221e-02   21.902209           3.289684     11.387
   1000       2.101448e-03   66.453612           8.960892     43.718
   10000      7.930920e-05   79.309205           12.148288     88.954
   100000     2.556438e-06   80.841667           13.245137     136.377
   1000000    8.099953e-08   80.999530           13.595142     184.039
   -> |g_k - g'_k| ~ const * k^(-3/2) IS summable, but the majorant the paper
      actually states, C(g_j^2 + g'_j^2), is NOT. The written inference fails;
      the coupling part of the conclusion might be recoverable by a sharper
      (C^1 / Lipschitz-in-initial-data) argument that the paper does not give.

E. K recursion with additive source: K_{k+1} = theta K_k + c1 g_k^2
   k          K_k           K_k/g_k^2 (limit c1/(1-theta)=2.0)   sum K_j
   100        9.699958e-02  2.018890                            12.784
   1000       1.857882e-02  2.003594                            46.993
   10000      2.047268e-03  2.000395                            92.667
   100000     2.068659e-04  2.000040                            140.140
   1000000    2.070854e-05  2.000004                            187.807
   -> K_k tracks g_k^2 ~ 1/k: polynomial, not exponential, decay, and not
      summable. (10.3)/(10.34) therefore do not give 'K_k -> 0 exponentially'.

F. Absorbing c3 (g|K| + |K|^2) into (beta0/2) g^3 on {|g|<=eps, |K|<=delta}
   delta      g          c3(g*delta+delta^2)   (beta0/2) g^3     ratio
   0.01       0.1        1.100e-03             3.483e-05         3.158e+01
   0.01       0.01       2.000e-04             3.483e-08         5.742e+03
   0.01       0.001      1.100e-04             3.483e-11         3.158e+06
   0.0001     0.1        1.001e-05             3.483e-05         2.874e-01
   0.0001     0.01       1.010e-06             3.483e-08         2.900e+01
   0.0001     0.001      1.100e-07             3.483e-11         3.158e+03
   1e-08      0.1        1.000e-09             3.483e-05         2.871e-05
   1e-08      0.01       1.000e-10             3.483e-08         2.871e-03
   1e-08      0.001      1.000e-11             3.483e-11         2.871e-01
   -> for every fixed delta > 0 the ratio -> infinity as g -> 0: domination
      needs a cone |K| <= A g^2 with c3 A < beta0/2, not a product polydisc.

G. Correctly signed coarsening recursion g_{k+1} = g_k + B g_k^3
   g_0 = 0.05  eps* = 0.3  : leaves |g| <= eps* after 4030 steps (one-loop estimate 4027)
   g_0 = 0.1   eps* = 0.3  : leaves |g| <= eps* after 923 steps (one-loop estimate 920)
   g_0 = 0.2   eps* = 0.3  : leaves |g| <= eps* after 145 steps (one-loop estimate 144)
   -> under blocking the coupling grows and the trajectory EXITS any fixed
      weak-coupling polydisc after about (g_0^-2 - eps^-2)/(2 beta0 log b) steps.
      'Enters and persists' is the behaviour of the reversed (refining) direction.
```

Sections E and F use illustrative constants (`θ = 0.5`, `c1 = c3 = 1`); the paper gives no numerical values, and the conclusions do not depend on them.

### `python3 ym/external-review/fable/scripts/C2/c2_grover_misumi_constants.py` (under 0.1 s)

```
Target 2. Grover's constants at d = 3 (four Euclidean directions)
   a = 2^(d+1)-1 = 15 ; exponent 2^(d+1) = 16 ; powers [8, 4, 2, 1] sum to 15
   threshold 1/(2a^2) = 1/450  -> Q >= 449/450
   recursion coefficient a^2 = 225
   a^2u^2/(2(1-au)^2) <= a^2u^2 at u = 1/(2a^2): True  (2(1-au)^2 = 841/450 >= 1)
   j   u_j exact                      (1/a^2) 2^(-2^j)                 equal
   0   1/450                          1/450                          True
   1   1/900                          1/900                          True
   2   1/3600                         1/3600                         True
   3   1/57600                        1/57600                        True
   4   1/14745600                     1/14745600                     True
   a u/(1-a u) < a^2 u at u = u_0: True  => weight ratio <= 2^(-2^j) => gap > log2/beta_0

   Telescoping identity Q = S_1^8 S_2^4 S_3^2 S_4 for an arbitrary positive array
   exact equality with random rational Z: True
   (so, when every one-axis ratio is a purity <= 1, Q <= S_4 = the project's one-axis P)

   Two-level toy trace Z = 1 + x^V (V = product of the four sides), x^(8 n^4) = t
   t        one-axis P=(1+t^2)/(1+t)^2   Grover Q=(1+t^2)/(1+t^(1/8))^16   P>=.943  Q>=449/450
   0.03     0.943444245                  3.477215e-04                    True     False
   0.0302   0.943089310                  3.459179e-04                    True     False
   0.001    0.998003994                  3.589964e-03                    True     False
   1e-12    1.000000000                  6.076664e-01                    True     False
   1e-25    1.000000000                  9.880778e-01                    True     False
   1e-28    1.000000000                  9.949539e-01                    True     False
   1e-30    1.000000000                  9.971590e-01                    True     False
   -> on this toy the one-axis test at .943 passes from t ~ 0.03, while the total-ratio
      test at 449/450 needs t^(1/8) <~ 1.4e-4, i.e. t <~ 1.4e-31: the same framework,
      a much weaker seed. (Toy illustration only; no lattice data.)

Target 4. Misumi: omega_0 = 2 arcsinh(sin(pi/(2N)))
   N        N*omega_0        (pi - N*omega_0) * N^2     pi^3/12 = 2.583856
   2        2.633915794      2.030707
   4        2.991277606      2.405041
   8        3.101976299      2.535447
   16       3.131547755      2.571494
   64       3.140962019      2.583078
   256      3.141553228      2.583808
   1024     3.141590189      2.583853
   -> N*omega_0 = pi - pi^3/(12 N^2) + ...: the free gap is pi/L in physical units,
      a Kaluza-Klein scale that vanishes as L = aN -> infinity.
```

The toy line for `t = 0.03` reproduces the figure in `purity-short-axis.md` ("Grover's total ratio … < 0.001").

## Source log

All accessed 17 December 2026 with `curl` and a generic browser User-Agent, no personal identifiers. SHA-256 prefixes are of the PDF as downloaded.

| # | Source | URL | Version and date | How read | SHA-256 (first 16) |
| --- | --- | --- | --- | --- | --- |
| 1 | Faizal–Shabir | https://arxiv.org/abs/2606.19362 , https://arxiv.org/pdf/2606.19362v1 | v1, 9 Jun 2026 (only version) | abs page; PDF pp. 109–128 as text, pp. 121, 122, 125, 593 as images; pp. 445, 589–593 as text | `0648f30f67719a6c` |
| 2 | Crossref, Fortsch. Phys. record | https://api.crossref.org/works/10.1002/prop.70097 | published 20 Apr 2026 | JSON | — |
| 3 | INSPIRE record and citations | https://inspirehep.net/api/literature?q=arxiv:2606.19362 ; `refersto:recid:3165984` | — | JSON, 0 citing records | — |
| 4 | Liu, Comment | https://zenodo.org/records/23850671 (DOI 10.5281/zenodo.23850671) | record created 1 Nov 2026 | API metadata; 7-page PDF in full | `34956fa1d00ccc2a` |
| 5 | Grover | https://arxiv.org/abs/2611.07400 , https://arxiv.org/pdf/2611.07400v1 | v1, 5 Nov 2026 | abs page; §§I–IV A and Appendix A in full; remainder by keyword search | `b65b99fcbb8ac994` |
| 6 | Hexagon v7 | https://hexagonmath.org/2610.00341v7 , https://hexagonmath.org/pdf/2610.00341v7 | v7, 6 Nov 2026 (current) | abstract page with version history; introduction, Def. 62, Thm. 66, Def. 83, Thm. 84, Cor. 102, §X N summary, concluding section | `96f56eac2b1b568e` |
| 7 | preprints.org 202611.1282 | https://www.preprints.org/manuscript/202611.1282/v4 (and v1, v3) | — | **blocked** (Akamai challenge page, HTTP 200 with 2.7 kB stub) | — |
| 8 | Crossref, preprints.org v1–v4 | https://api.crossref.org/works/10.20944/preprints202611.1282.v1 … .v4 | v1 12 Nov, v2 20 Nov, v3 26 Nov, v4 8 Dec 2026 | JSON titles, authors, abstracts; `.v5` returns 404 | — |
| 9 | preprints.org v3 PDF | https://www.preprints.org/frontend/manuscript/5d32494805c6a439438e12fb9593307a/download_pub | v3, posted 26 Nov 2026 | PDF: abstract, §§1.1–1.5, (10.2)–(10.3), Thms 11.2, 11.3, 12.1 | `933d1b933e4ab559` |
| 10 | anaxia-research/4Y-M (redirect from creelie/4Y-M) | https://github.com/anaxia-research/4Y-M at commit `8cbd1a5` | pushed 11 Dec 2026 | repository metadata, README excerpts, header of `YangMills/FractionalSteps.lean` | — |
| 11 | Misumi | https://arxiv.org/abs/2612.00849 , https://arxiv.org/pdf/2612.00849v1 | v1, 1 Dec 2026 | abs page; §I, §II C, §III C, Theorems 1–2 statements | `0c429c75352dd1d1` |
| 12 | Shen | https://arxiv.org/abs/2611.39042 , https://arxiv.org/pdf/2611.39042v1 | v1, 28 Nov 2026 | abs page; §1 in full, Theorem 6.1 statement | `51fc469c00ed09ca` |
| 13 | Piazza–Shen | https://arxiv.org/abs/2610.35286 , https://arxiv.org/pdf/2610.35286v1 | v1, 26 Oct 2026 | abs page; §1 in full | `14815da17ded71d5` |
| 14 | Dybalski–Tanimoto–Stottmeister | https://arxiv.org/abs/2612.00046 , https://arxiv.org/pdf/2612.00046v1 | v1, 27 Nov 2026 | abs page; §§1, 2.4–2.7, 3 in full; §§2.1–2.3 skimmed | `6abb8afb7b149165` |
| 15 | Jacobsen | https://arxiv.org/abs/2506.00284 | v2, 13 Jun 2025 (withdrawn) | abs page only | — |
| 16 | Meurice; Tomar; Nissim | https://arxiv.org/abs/2612.06189 ; /2611.38488 ; /2605.16162 | v1 3 Dec 2026; v1 28 Nov 2026; v2 27 Nov 2026 | abs pages only | — |
| 17 | rStation notes 4 and 5 | https://rstation.ai/problems/yang_mills/papers/4 , …/5 | both v1, 2 Dec 2026 | **summarizing fetch only** (a small model's summary of the page) | — |
| 18 | Wiley article page; PubPeer | https://onlinelibrary.wiley.com/doi/10.1002/prop.70097 ; https://pubpeer.com/api/search/?q=10.1002/prop.70097 | — | **blocked**, HTTP 403 both | — |
| 19 | Web searches | two extended and one standard query on criticism of Faizal–Shabir | — | located only source 4 | — |

## Coverage limits

- **Faizal–Shabir.** I read §10 (PDF pp. 109–128) and a few pages of the appended companion parts. I did not audit §§1–9, §11 or the companion papers, and I did not see the typeset journal article. The "new error" classification rests on a limited search for prior criticism; PubPeer and the publisher page were unreachable, and Semantic Scholar rate-limited the citation query.
- **Grover.** Sections IV–VI and Appendices B–E (twists, fermions, PEPS, applications) were only keyword-searched. I did not check Grover's proofs beyond Appendix A.1–A.3, and I did not open the OpenAI Haldane-gap preprint or Tasaki's notes that he cites.
- **Bhattacharjee et al.** Hexagon v7 is 385 pages and preprints.org v3 is 279; I read the statements named above, not the proofs, and replayed no certificate. preprints.org v1 and v4 full texts were not obtained, so the project's "§1.2" reference to v1 and anything in v4 beyond its abstract are unverified.
- **Misumi, Shen, Piazza–Shen.** Statements and scope remarks only. No proof was checked.
- **rStation notes.** Seen only through a summarizing fetch. Quotations attributed to them above are that summary's, not text I read directly.
- **Not examined:** the Magicalliuning/Peng gists, Mondal (arXiv:2301.06996v7), Nissim's GitHub manuscript, Chatterjee, Cao–Nissim–Sheffield, Bałaban and Magnen–Rivasseau–Sénéor as characterized in `lattice-frontier.md` §4, and the project's own "direct obstruction" (the O(4) ferromagnet argument), which I only sanity-checked by hand.
- The correctness of the project's own theorems (purity bootstrap, block-variance criterion, slice and shell tests) is outside this track.
