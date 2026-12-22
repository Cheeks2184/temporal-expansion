# Novelty report: mathematical results of "Scale direction and summability in a proposed Yang–Mills construction"

Referee role: independent prior-art search on the abstract mathematical statements S1–S4, H1–H3, R1–R5, T1–T2.
Manuscript examined: `ym/critique/faizal-shabir/paper.tex` (working tree at commit `8286be6`), with `SOURCES.md` treated as claims to test.
Search date: 22 December 2026. Proof correctness was not assessed. Nothing under `ym/reviews/` or `ym/external-review/` was read.

## Method and access notes

Sources marked **[read]** were downloaded and read in full text at the cited location. Sources marked **[secondary]** were read only through a paper that quotes or summarises them. Sources marked **[memory]** could not be accessed and are recalled; treat those with lower confidence.

Classification key: (A) textbook/classical or essentially verbatim in the literature; (B) immediate corollary of a named classical result; (C) routine but apparently unrecorded application; (D) meaningful refinement; (E) apparently new.

Two structural observations organise most of what follows.

1. **The cubic recursion is the standard quadratic RG recursion in the variable u = x².** If x_{n+1} = x_n − a x_n³ + r_n with |r_n| ≤ C x_n⁵, then u_{n+1} = u_n − 2a u_n² + e_n with |e_n| ≤ M u_n³. This is exactly recursion (6.1.3)–(6.1.4) of Bauerschmidt–Brydges–Slade's book, which the authors say "appears in many applications and has been studied by many authors, e.g., [de Bruijn, Section 8.5]". Much of H3, R4 and the single-trajectory half of R5 is therefore a change of variable away from recorded statements.
2. **The manuscript's sequences are not orbits of one map.** The classical iteration literature (de Bruijn, Szekeres, Takens, Écalle, Resman) treats x_{n+1} = f(x_n) for a fixed germ f. The manuscript assumes only inequalities on a sequence. Where the classical result is stronger in conclusion, it is weaker in scope, and the manuscript's proofs are correspondingly more elementary.

## Verification of the manuscript's own citations

| Citation | What it says [read] | Fits the manuscript's use? | Better or more standard reference |
| --- | --- | --- | --- |
| Higham 1989, §2 ([author PDF](https://webhomes.maths.ed.ac.uk/~dhigham/Publications/P5.pdf), scanned, read as image) | Eq. (2.1): p is the unique Hermite interpolating polynomial with p(ξ_i) = u_i, p′(ξ_i) = u′_i; "We insist that ξ_1 = x_n, … ξ_r = x_n + h … ensuring that the piecewise polynomial interpolant is continuously differentiable over the range of integration and hence that the defect is properly defined." | Yes, as a methodological precedent. Higham's interpolants are of general degree and the small parameter is the step h, not the coupling. | Shampine, "Interpolation for Runge–Kutta methods", SIAM J. Numer. Anal. 22 (1985) 1014–1027; Enright, "A new error-control for initial value solvers", Appl. Math. Comput. 31 (1989) 288–301; Hairer–Nørsett–Wanner, *Solving ODEs I*, §II.6 "Dense output" (cubic Hermite from y_n, f_n, y_{n+1}, f_{n+1}) **[memory for all three]**. |
| Jiang–Li–Milzarek–Qiu, Lemma 2.4 ([arXiv:2406.05637v2](https://arxiv.org/pdf/2406.05637v2), p. 8) | For a_{k+1} ≤ (1 − c/(k+γ)^ν) a_k + d/(k+γ)^{ν+q}: case (b), ν = 1, c > q, γ ≥ c gives a_{k+1} ≤ (d/(c−q))(k+1+γ)^{−q} + γ^c (a_0 − …)^+ (k+1+γ)^{−c}. | Yes. With c slightly below 3/2 and q = p/2 − 1 it yields the p > 4 corollary of R1 directly (see R1). | Chung, Ann. Math. Statist. 25 (1954) 463–483, Lemmas 1–4 ([Project Euclid](https://projecteuclid.org/journals/annals-of-mathematical-statistics/volume-25/issue-3/On-a-Stochastic-Approximation-Method/10.1214/aoms/1177728716.full), paywalled PDF not obtained); restated as "Chung's lemma" in Fabian (1967) Lemma 4.2 and in [Renlund, arXiv:1102.4741](https://arxiv.org/pdf/1102.4741), Lemmas 1 and 3 **[read]**. |
| Resman, Prop. 3 ([arXiv:1207.2954v3](https://arxiv.org/pdf/1207.2954v3), Appendix, p. 19) | For f(z) = z + a_1 z^{k+1} + …: z_n = g_1 n^{−1/k} + … + g_k n^{−1} + g_{k+1} n^{−(k+1)/k} log n + o(·), with g_{k+1} = −(1/k) A^{k+1}(a_{k+1}/a_1 − a_1(k+1)/2 + h). Proof "mimics … [de Bruijn], Chapter 8.4". | Yes. For k = 2, a_1 = −a, a_3 = 0 it gives g_3 = −(3/8)(2a)^{−1/2}, i.e. h(x_n) = 2an + (3a/2) log n + …, which is exactly H3's divergence. The manuscript cites it only as "related asymptotic expansions"; it in fact contains the H3 conclusion. | de Bruijn, *Asymptotic Methods in Analysis*, ch. 8; Stević 1996; Eynard-Bontemps–Navas 2024 Cor. 3.4 (see H3). |
| BBS, eq. (1.6) and Lemma 2.3 ([arXiv:1211.2477v3](https://arxiv.org/pdf/1211.2477v3)) | (1.6): ḡ_{j+1} = ḡ_j − β_j ḡ_j². Lemma 2.3: ḡ_j′ = O(ḡ_j²/ḡ_0²), ḡ_j″ = O(ḡ_j²/ḡ_0³) for derivatives in the initial condition; proof gives ḡ_j′ = (ḡ_j/ḡ_0)²(1+O(ḡ_0)). | Yes, as "initial-data sensitivity for a quadratic reference flow". | The closer items in the same paper are **Lemma 2.1(iv)** (two solutions with \|g̊_0 − ḡ_0\| ≤ δ g̊_0 satisfy \|g̊_j − ḡ_j\| ≤ δ g̊_j(1+O(ḡ_0))) and **eq. (2.12)** (sum–integral identity, see R5), and BBS book Prop. 6.1.3 with (B.6.12). |

---

## Item-by-item assessment

### S1. Decrement ⇒ x_n → 0; weak-coupling inequality ⇒ f bounded below toward the infrared

- **Closest prior statements.**
  - BBS, *Introduction to a Renormalisation Group Method* (Springer LNM 2242, 2019; [arXiv:1907.05474](https://arxiv.org/pdf/1907.05474)), Exercise 6.1.1 **[read]**: for g_{j+1} = g_j − a_j g_j² + e_j, \|e_j\| ≤ M g_j³, small g_0 gives 0 < ½g_j < g_{j+1} < g_j and limit zero.
  - Pólya–Szegő, *Aufgaben und Lehrsätze* I, Problem 174 **[secondary]**, quoted as "Theorem P" in Stević, Mat. Vesnik 48 (1996) 99–105 ([PDF](https://vesnik.matf.bg.ac.rs/vol/mv963406.pdf)) **[read]**: 0 < f(x) < x, f(x) = x − a x^k + b x^{k+p} + o(·) ⇒ x_n ~ ((k−1)an)^{−1/(k−1)}.
  - The lower bound on f is the statement that an asymptotically free coupling grows toward the infrared, i.e. the sign of the β-function. Mitter's review ([arXiv:math-ph/0505008](https://arxiv.org/pdf/math-ph/0505008), §"Unstable fixed points") **[read]** describes the Gaussian fixed point of YM₄ as having "only marginal unstable directions" under coarsening.
- **What differs.** Only that the hypothesis is a two-sided differential inequality valid where f is small, with no assumption at strong coupling. The proof is a minimum-principle argument of a few lines.
- **Classification: A/B.** Confidence high.

### S2. One-step map of the continuous flow, both directions, with explicit fifth-order error

- **Closest prior statements.**
  - Lüscher–Weisz–Wolff, Nucl. Phys. B 359 (1991) 221 **[memory for the original]**; Lüscher–Sommer–Weisz–Wolff, [arXiv:hep-lat/9309005](https://arxiv.org/pdf/hep-lat/9309005), eq. (3.24) and following text **[read]**: for u = ḡ²(L), u′ = ḡ²(sL) "may be computed by integrating the renormalization group equation … the step scaling function is an integrated form of the β-function".
  - Sommer, [arXiv:hep-lat/0611020](https://arxiv.org/pdf/hep-lat/0611020), eqs. (II.2.1)–(II.2.3) **[read]**: "σ(s,u) is a discrete β-function", recursion u_k = ḡ²(s^{−k}L), and σ(s,u) = u + 2b_0 ln(s) u² + …. The same in Lüscher, [arXiv:hep-ph/9711243](https://arxiv.org/pdf/hep-ph/9711243), eqs. (74)–(76) **[read]**.
  - Hasenfratz–Schaich–Veernala, [arXiv:1410.5886](https://arxiv.org/pdf/1410.5886), eq. (2.4) **[read]**: discrete β function β_s = (g²(sL) − g²(L))/log(s²).
- **Relation.** Writing u = g², σ(s,u) = u + 2b_0 ln(s)u² + O(u³) is g′ = g + b_0 ln(s) g³ + O(g⁵) for a length-scale increase by s (momentum decrease), and its inverse g′ = g − b_0 ln(s) g³ + O(g⁵) for a momentum increase. That is S2 with α = B log(v/u), including both signs.
- **What differs.** S2 is a rigorous inequality with explicit constants (E = CL + 9α²/2, factor 32) under a differential *inequality* instead of an exact β-function. The lattice literature states the expansion as a perturbative series without remainder bounds. The proof is Cauchy's mean value theorem, about eight lines.
- **Classification: B** (rigorous explicit-constant form of a standard expansion; B/C borderline). Confidence high for the perturbative content, medium that no explicit-constant version is recorded.

### S3. Finite descending-grid obstruction (2c + B log b) m ≤ 12A; moving-window family

- **Closest prior statements.** None located for the obstruction itself. Its only ingredient is the monotone drift of the inverse square h = x^{−2} in opposite directions for the discrete decrement and for the flow sampled on a descending grid. The inverse-square increment is standard: BBS book (6.1.12) for 1/g **[read]**; Shabir–Gunara–Faizal, [arXiv:2612.30552v1](https://arxiv.org/pdf/2612.30552v1), Lemma I.16 **[read]**: y_{n+1} − y_n = 2β_0 + (3β_0² − 2β_1)/y_n + η_n for y_n = g_n^{−2}.
- **What differs.** The quantitative statement that endpoint matching to cubic accuracy on a descending grid bounds the number of steps, and the moving-window family separating ratio agreement from endpoint matching, are purpose-built for the reviewed text.
- **Classification: C.** No prior statement found, so in the narrow sense unrecorded, but the content is a two-line drift comparison and has no evident independent interest. Confidence medium-high.

### S4. Equivalence: fifth-order step law ⟺ positive C¹ interpolant obeying the fifth-order differential inequality; leading equivalent alone does not suffice

- **Closest prior statements.**
  - *Exact flow embedding of a single germ.* Takens, "Normal forms for certain singularities of vectorfields", Ann. Inst. Fourier 23(2) (1973) 163–195, Theorem 4 ([Numdam](https://www.numdam.org/item/10.5802/aif.467.pdf)) **[read]**: a C^∞ orientation-preserving diffeomorphism Ψ(x) = x + x^k F(x), F(0) ≠ 0, k ≥ 2, is near the origin the time-one map of a C^∞ vector field. Szekeres, Acta Math. 100 (1958) 203–258 and Yoccoz **[secondary]**, as summarised in Eynard-Bontemps–Navas, J. Inst. Math. Jussieu 23 (2024) 1821–1855 ([arXiv:2302.13182v3](https://arxiv.org/pdf/2302.13182), abstract and Remark 1.5) **[read]**: every contracting C² germ is the time-1 map of a C¹ flow; for non-flat C^k germs there is a unique C^{k−1} vector field "whose time-1 map yields the germ".
  - *Defect/backward-error viewpoint.* Higham 1989 §2 **[read]**, with Enright and Shampine **[memory]**: a C¹ Hermite interpolant of a discrete solution satisfies the ODE up to a defect. Hairer–Lubich–Wanner, *Geometric Numerical Integration*, ch. IX (modified equations) **[memory]**.
  - *Discrete versus continuous β-function.* The lattice sources under S2.
- **What differs.**
  - For an orbit of one smooth map f(x) = x − a x³ + O(x⁵), Takens/Szekeres/Yoccoz give a stronger (i)⇒(ii): an *autonomous* vector field X = −a x³ + O(x⁵) whose flow line through x_0 interpolates every iterate. The log term (non-zero iterative residue) obstructs conjugacy to the model flow −a x³∂_x, not embedding.
  - S4 concerns arbitrary sequences satisfying only an inequality, where no map exists. A non-autonomous interpolant is then all one can ask, and cubic Hermite interpolation supplies it. The direction (ii)⇒(i) is S2.
  - The numerical-analysis precedents use small step size as the small parameter; here the log step is fixed and the coupling is small.
  - The alternating-offset example is an instance of the standard fact that an asymptotic equivalence cannot be differenced.
- **Classification: C.** The equivalence as stated was not found; it is a routine combination of the mean value theorem and Hermite interpolation. The manuscript should cite Szekeres/Takens/Yoccoz to delimit it. Confidence medium-high.

### H1. n r_n → d ⇒ partial sums / log m → d

- **Closest prior statements.** Stolz–Cesàro theorem ([Wikipedia](https://en.wikipedia.org/wiki/Stolz%E2%80%93Ces%C3%A0ro_theorem)); in the form "u_n ~ v_n ≥ 0, Σ v_n = ∞ ⇒ partial sums equivalent" it is stated and named in [arXiv:1907.01464](https://arxiv.org/pdf/1907.01464) (search-result excerpt only; the lemma was not located in the downloaded text). Deduction: (S_{m+1} − S_m)/(log(m+1) − log m) = r_{m+k}/log(1+1/m) → d. One line.
  - For the specific application: Liu, [Zenodo 23850671](https://doi.org/10.5281/zenodo.23850671), §5 **[read]**: (10.63) gives Σ g_k² ~ (2β_0)^{−1} Σ k^{−1} = ∞. Shabir–Gunara–Faizal Theorem I.17, eq. (I.68) **[read]**: Σ_{j<n} g_j² = (1/(2β_0)) log(n+1) + O(1) under a seventh-order remainder, which is sharper.
- **What differs.** Nothing of substance; the manuscript proves Stolz–Cesàro by hand for the log weight and already attributes the divergence to Liu.
- **Classification: A/B.** Confidence high.

### H2. Compatibility of the comparison inequalities with divergent and with zero Σ d_n; cost m P_m → d/(1−q)

- **Closest prior statements.**
  - Liu §5 **[read]**: with an additive g_k² = O(1/k) source "this recurrence gives at best ‖K_k‖ = O(k^{−1}), not exponential decay", and for marginal contraction the Chung borderline "D_n → c/α at s = 1".
  - Polyak, *Introduction to Optimization* (1987), Lemma 2.2.3, as reproduced in Franci–Grammatico, [arXiv:2111.11374](https://arxiv.org/pdf/2111.11374), Lemma 3.8 **[read]**: v_{k+1} ≤ γ_k v_k + ε_k, Σ(1−γ_k) = ∞, ε_k/(1−γ_k) → 0 ⇒ limsup v_k ≤ 0.
  - Chung's lemma in Renlund's form, [arXiv:1102.4741](https://arxiv.org/pdf/1102.4741), Lemma 1 **[read]**: b_{n+1} = (1 − A_n/g_n) b_n + B_n/g_n ⇒ b_n → B/A.
- **Relation.** For w_m = m P_m, w_{m+1} = q w_m + c_m with c_m → d; apply Polyak's lemma to ±(w_m − d/(1−q)) (two lines; equivalently Toeplitz's theorem). The log-average is H1. The three-row table of examples (y = x + x², U = x², coincidence) is elementary.
- **Classification: C** for the compatibility examples (routine, purpose-built); **B** for the cost coefficient. Confidence high.

### H3. Fifth-order residual ⇒ h(x_{n+1}) − h(x_n) → 2a and the leading equivalent; for the exact Euler recurrence h(x_n) − 2an → +∞ logarithmically

- **Closest prior statements.**
  - *Leading equivalent.* Pólya–Szegő I, Problem 174 **[secondary]** = Stević's Theorem P **[read]**.
  - *Logarithmic term.* de Bruijn, *Asymptotic Methods in Analysis*, ch. 8 **[secondary: cited for exactly this by Resman ("[1], Chapter 8.4"), by the BBS book ("[38, Section 8.5]"), by Etingof ("[B], p. 159") and by Finch]**.
  - Stević 1996, Theorems 1–2 **[read]**: for f(x) = x − a x^k + (higher than x^{2k−1}), 1/x_n^{k−1} = a(k−1)n + (ak/2) ln n + o(ln n). For k = 3 this is x_n^{−2} = 2an + (3a/2) ln n + o(ln n), i.e. H3's conclusion with the exact coefficient.
  - Thron, Trans. AMS 96 (1960) 38–53, Theorem 5.1 **[secondary via Finch]**; Finch, [arXiv:2501.06065](https://arxiv.org/pdf/2501.06065), p. 1 **[read]**: for x_k = x_{k−1} − a x³ + b x⁴ + d x⁵ the third-order term is ((−3a³ + 2b² + 2ad)/(8√2 a^{7/2})) ln(k)/k^{3/2}; with b = d = 0 this is −(3/8)(2a)^{−1/2} ln(k)/k^{3/2}.
  - Resman Prop. 3 **[read]** (same coefficient, checked above).
  - Eynard-Bontemps–Navas, Cor. 3.4 **[read]**: f(x) = x − a x^{ℓ+1} + b x^{2ℓ+1} + o(·) ⇒ f^n(x_0) = (aℓn)^{−1/ℓ}(1 − [Resit(f) + δ_n] log n/(ℓ² n)); the log term vanishes iff the iterative residue (Écalle's *résidu itératif*) vanishes. Etingof, [arXiv:2506.16364](https://arxiv.org/pdf/2506.16364), Theorem 5 **[read]** gives the same with O(1/n) error.
  - BBS book Prop. 6.1.3, eqs. (6.1.12)–(6.1.15) **[read]**: 1/g_{j+1} = 1/g_j + a_j + O(a_j + M_j)g_j and 1/g_{j+1} = 1/g_0 + β j + O(log j). In u = x² this is h(x_n) = h(x_0) + 2an + O(log n), with the O(log) explicitly not claimed to be O(1).
  - Shabir–Gunara–Faizal Theorem I.17, eq. (I.65) **[read]**: 1/g_n² = 2β_0 n + ((3β_0² − 2β_1)/(2β_0)) log(n+1) + O(1). With β_1 = 0 the coefficient is 3β_0/2, identical to H3.
  - In physics language the Euler map differs from the exact one-loop flow map x(1+2ax²)^{−1/2} = x − a x³ + (3/2)a² x⁵ − … at order x⁵, so it carries an effective two-loop coefficient and hence the familiar (β_1/β_0) log correction to 1/g².
- **What differs.** The two-sided bound a²x_n² ≤ G_n − 2a ≤ 12a²x_n² is an exact elementary computation for one recurrence. The conclusion is weaker than the recorded asymptotic expansions.
- **Classification: A.** Confidence high. The manuscript cites Resman and SGF but understates that both contain the conclusion; de Bruijn and the BBS book are missing.

### R1. Weighted criterion Σ(n+1)|e_n| < ∞ ⇒ Σ|D_n| < ∞; residual power p > 4 suffices, p = 4 fails

- **Closest prior statements.**
  - Deterministic Robbins–Siegmund lemma: Bauschke–Combettes, *Convex Analysis and Monotone Operator Theory*, Lemma 5.31, as reproduced in [arXiv:2111.11374](https://arxiv.org/pdf/2111.11374), Lemma 3.5 **[read]**: v_{k+1} ≤ (1+δ_k)v_k − θ_k + ε_k with Σε_k, Σδ_k < ∞ ⇒ Σθ_k < ∞. Original: Robbins–Siegmund 1971 **[memory]**.
  - Chung's lemma: Jiang et al. Lemma 2.4(b) **[read]**; Renlund Lemma 3 **[read]**; Chung 1954 **[not accessed]**; Polyak 1987 §2.2 Chung-type lemmas **[memory for numbering]**.
  - Liu §5 **[read]** already identifies the marginal-contraction borderline through Chung's lemma ("whose convergence condition is s > 1").
- **Relation.**
  - Main implication: put V_n = n|D_n|. Since (n+1)(1 − d_n) ≤ n − 1/4 eventually, V_{n+1} ≤ V_n − |D_n|/4 + (n+1)|e_n|, and the lemma gives Σ|D_n| < ∞. This is the manuscript's display (eq:reserve). Two lines.
  - Power corollary: |D_{n+1}| ≤ (1 − c/n)|D_n| + d n^{−(1+q)} with any c < 3/2 and q = min(p/2 − 1, c − ε) > 1; Chung's lemma gives D_n = O(n^{−q}), summable. Three lines.
  - p = 4 counterexample y_n = x_n + x_n²: routine sharpness example.
- **What differs.** The exact difference identity D_{n+1} = (1 − d_n)D_n + e_n with (n+1)d_n → 3/2 for two *different* sequences sharing only the leading equivalent, and the identification of p = 4 as the sharp residual power, are not recorded as such.
- **Classification: B** (C for the sharpness example). Confidence high.

### R2. Exact criterion: Σ|D_n| < ∞ ⟺ Σ|E_n| < ∞ for the signed tails E_n = Σ_{j≥n} e_j

- **Closest prior statements.** No statement of this equivalence was located. Structurally, D_n ≈ −E_n + c n^{−c} Σ_{j<n} j^{c−1} E_j with c = 3/2, so the result is summation by parts plus ℓ¹-boundedness of a power-weighted Hardy averaging operator (for c > 1) in one direction and of its Copson dual in the other. General references: Hardy–Littlewood–Pólya, *Inequalities*, ch. IX (Hardy and Copson inequalities) **[memory; theorem numbers not verified]**; survey [arXiv:2006.11818](https://arxiv.org/pdf/2006.11818) (search-result excerpt only, not read). The idea of replacing absolute summability of a perturbation by convergence conditions on iterated tails is characteristic of W. F. Trench's work on difference equations, e.g. Proc. AMS 119 (1993) 431–438 ([AMS](https://www.ams.org/proc/1993-119-02/S0002-9939-1993-1184088-5/)) and his 1992 J. Comput. Appl. Math. paper indexed under "conditional convergence" **[abstract-level only; not read]**. Targeted searches for an "if and only if" ℓ¹ characterisation of solutions of x_{n+1} = (1 − c/n)x_n + e_n returned nothing.
- **What differs.** The scalar iff statement with only the common leading equivalent as hypothesis appears unrecorded. Its proof is two applications of Tonelli and one re-use of R1.
- **Classification: C/D (borderline).** A clean exact criterion that refines R1; routine depth. Confidence medium (negative search result; Trench's papers were not read).

### R3. Coupled system: either fifth-order residual eventually (parabolic rate) or Σ x_n < ∞; polynomial example with both branches

- **Closest prior statements.**
  - Ueda, "Local structure of analytic transformations of two complex variables I", J. Math. Kyoto Univ. 26 (1986) 233–261 **[secondary]**, as summarised in Bedford–Smillie–Ueda, [arXiv:1208.2577](https://arxiv.org/pdf/1208.2577), §0 **[read]**: at a fixed point with eigenvalues 1 and b, |b| < 1, the set of points attracted to O is B ∪ W^ss(O), a parabolic basin together with the one-dimensional strong stable manifold. Also Hakim, Publ. Mat. 38 (1994) (semi-attractive transformations of C^p) **[secondary]**.
  - Centre-manifold "asymptotic phase" theorem for maps: every small orbit is exponentially close to an orbit on the centre manifold; Carr, *Applications of Centre Manifold Theory* (1981), §2.8 **[memory]**.
  - BBS Theorem 1.4 **[read]**: infinite-dimensional analogue with a contracting K-direction and a marginal g-direction; much stronger, but with a source term ψ(0,V) = O(ḡ³) in the contracting direction and a quadratic marginal flow.
- **Relation.** The manuscript's dichotomy is the inequality-level shadow of the centre/strong-stable alternative. In its example (x,k) ↦ (x − x³ − ¾k² + k⁶, k/2), the invariant curve x = k² is tangent to the eigendirection of eigenvalue ½, i.e. it is the strong stable manifold, and orbits on it are geometrically small; the other orbits follow the parabolic rate.
- **What differs.** Hypotheses are inequalities on a pair of sequences, not a map, with a purely multiplicative activity bound. The explicit threshold k_n ≤ x_n⁴ and constant 3C are specific.
- **Classification: C.** Confidence medium-high (Ueda and Carr not read directly).

### R4. Invariant-region lemma from bare data k_0 ≤ D z², |x_0 − z| ≤ F z³; Lyapunov function V_n = x_n + A k_n

- **Closest prior statements.** BBS Lemma 1.3 (domain compatibility, ψ_j(D_j) ⊆ π_K D_{j+1}) and Theorem 1.4 **[read]**; BBS book Exercise 6.1.1 and Prop. 6.1.3(i) (g_{j+1} ∈ [½g_j, 2g_j], g_j = O(g_0)) **[read]**. Standard forward-invariance by induction with a weighted Lyapunov function.
- **What differs.** Cubic scalar recursion and the specific mixed remainder x k + k²; the bookkeeping is original but the method is the standard one.
- **Classification: C.** Confidence high.

### R5. Two trajectories with bare values z, w: |P_m + a A_m − |1/z − 1/w|| ≤ B_*(z+w); a Σ|x_n − y_n| = |1/z − 1/w| + O(z+w); total sum → 0 iff reciprocals match

- **Closest prior statements.**
  - BBS eq. (2.12) **[read]**: for ḡ_{l+1} = ḡ_l − β_l ḡ_l², Σ_{l=j}^k β_l ψ(ḡ_l) ḡ_l² = ∫_{ḡ_{k+1}}^{ḡ_j} ψ(t) dt + O(∫ t²|ψ′(t)| dt). BBS book (B.6.12) **[read]** extends this to the perturbed recursion g_{l+1} = g_l − a_l g_l² + e_l, and Remark B.6.1 takes ψ(t) = t^{−2} to get Σ(a_l − e_l g_l^{−2}) = 1/g_k − 1/g_0 + O(|log g_k|).
  - BBS Lemma 2.1(iv) and Lemma 2.3 **[read]**: sensitivity to the initial condition for the quadratic flow.
  - Liu §5 **[read]**: "δg^{−2} is conserved along the flow"; the marginal direction transports discrepancies with kernel (L_j/L_n)².
  - SGF eq. (I.161) and Lemma I.29 (cited by the manuscript; Lemma I.29 located but not read in detail): inverse-square comparison and backward solutions with common terminal coupling.
- **Relation.** In u = x², taking ψ(t) = t^{−3/2} in (B.6.12) gives, for a single trajectory with fifth-order residual, a Σ_{l=j}^{k} x_l = 1/x_{k+1} − 1/x_j + O(x_j). This is the manuscript's "key identity" and its bound Σ|u_n| ≤ B_* z, without the activity terms. For the continuous flow ẋ = −a x³ the two-trajectory statement is the exact identity a∫_0^T |x − y| dt = |1/x − 1/y|(0) − |1/x − 1/y|(T), since the flow preserves order. I checked numerically that a Σ|x_n − y_n| matches |1/z − 1/w| − P_N to O(z+w) for two Euler orbits.
- **What differs.** The manuscript's statement is for two trajectories of *possibly different* perturbed recursions coupled to decaying activities, controls the sum of *absolute* differences uniformly in the bare values via a reverse-triangle argument, and extracts the criterion "total sum → 0 iff |1/z − 1/w| → 0". The first reciprocal, not the inverse square, is the relevant invariant for the ℓ¹ sum. None of this was found stated.
- **Classification: D.** A modest but real refinement: the ingredients are recorded for the quadratic flow, the two-trajectory ℓ¹ identity and matching criterion are not. Confidence medium.

### T1. Family (m²+n)^{−1/2}, (m²+m+n)^{−1/2}: summable differences, block sum ≥ 1/16

- **Closest prior statements.** None needed. It is an illustration of R5's identity: here a = 1/2, z = 1/m, w = (m²+m)^{−1/2}, so a Σ|x − y| ≈ |1/z − 1/w| → 1/2 ≠ 0. Non-uniformity in the initial data of infinite-horizon sums near a parabolic point is the standard time-shift phenomenon.
- **Classification: C.** Confidence high.

### T2. Two semigroups P(τ_n), P(2τ_n): summable one-step differences but different fixed-time powers; ‖A^J − B^J‖ ≤ J‖A − B‖

- **Closest prior statements.**
  - Lax–Richtmyer equivalence theorem, Comm. Pure Appl. Math. 9 (1956) 267–293 **[memory]**; Chorin–Hughes–McCracken–Marsden, "Product formulas and numerical algorithms", Comm. Pure Appl. Math. 31 (1978) 205–256 ([PDF](https://math.berkeley.edu/~chorin/choma.pdf)), Theorem 2.1, §3 and Corollary 3.2 **[read]**: consistency means the one-step map agrees with the flow to o(ε); "under the assumption of consistency … stability is equivalent to convergence"; the proof telescopes the difference of n-fold products.
  - Chernoff product formula and Trotter–Kato: [arXiv:1911.09480](https://arxiv.org/pdf/1911.09480), e.g. eq. (3.14) ‖F(t/Nn)^{Nn} − e^{−tH}‖ ≤ N‖F(t/Nn)^n − e^{−tH/N}‖ **[read]**; Engel–Nagel, *One-Parameter Semigroups*, ch. III §5; Reed–Simon I, Theorem VIII.30 **[memory]**.
- **Relation.** The identity A^J − B^J = Σ A^k(A − B)B^{J−1−k} and the resulting bound are the textbook stability step. P(2τ) as an approximation to P(τ) has local error O(τ), not o(τ): it is consistent with a different generator, which is the textbook example of an inconsistent scheme.
- **What differs.** Only the dressing (common vacuum and observable, interlacing with (10.78)–(10.81)) is specific to the reviewed text.
- **Classification: A/B.** Confidence high.

---

## Summary table

| Item | Class | Closest reference | Confidence |
| --- | --- | --- | --- |
| S1 | A/B | BBS book Ex. 6.1.1; Pólya–Szegő I.174 (via Stević Thm P); sign of β | high |
| S2 | B (B/C) | Step-scaling function σ(s,u) = u + 2b_0 ln(s)u² + …: LSWW hep-lat/9309005 (3.24); Sommer hep-lat/0611020 (II.2.3) | high / medium |
| S3 | C | none; inverse-square drift as in BBS book (6.1.12), SGF Lemma I.16 | medium-high |
| S4 | C | Takens 1973 Thm 4; Szekeres 1958/Yoccoz (via Eynard-Bontemps–Navas Rem. 1.5); Higham §2 | medium-high |
| H1 | A/B | Stolz–Cesàro; Liu §5; SGF (I.68) | high |
| H2 | C (examples), B (cost) | Polyak Lemma 2.2.3 / Toeplitz; Chung's lemma; Liu §5 | high |
| H3 | A | de Bruijn ch. 8; Stević 1996 Thms 1–2; Resman Prop. 3; Eynard-Bontemps–Navas Cor. 3.4; BBS book Prop. 6.1.3; SGF Thm I.17 | high |
| R1 | B (C for p = 4 example) | Deterministic Robbins–Siegmund (Bauschke–Combettes Lemma 5.31); Chung's lemma (Jiang et al. Lemma 2.4(b)) | high |
| R2 | C/D | none located; Hardy/Copson ℓ¹ bounds; Trench-style conditional convergence | medium |
| R3 | C | Ueda 1986 (via Bedford–Smillie–Ueda); Hakim 1994; centre-manifold asymptotic phase | medium-high |
| R4 | C | BBS Lemma 1.3, Thm 1.4; BBS book Prop. 6.1.3(i) | high |
| R5 | D | BBS (2.12) / BBS book (B.6.12) with ψ = t^{−3/2} in u = x²; BBS Lemma 2.1(iv), 2.3; Liu §5 | medium |
| T1 | C | corollary/illustration of R5 | high |
| T2 | A/B | Lax–Richtmyer; Chorin et al. 1978 Thm 2.1, Cor. 3.2; Chernoff/Trotter | high |

## Overall judgment on novelty

- No item was found to be new in a sense that would stand as an independent mathematical contribution (no class E).
- **R5** has the most independent interest: an ℓ¹ comparison of two marginally contracting trajectories governed by the first reciprocal of the bare couplings, uniform in the bare data and valid for different perturbed maps. Its single-trajectory core is a known sum–integral identity after the substitution u = x².
- **R2** is a tidy exact criterion that I could not find recorded; it is a short Hardy/Copson-type argument.
- **S4** is unrecorded as stated but sits directly beside the Szekeres–Takens–Yoccoz embedding theorem, which the manuscript should cite to make clear what is and is not being claimed.
- **S3, R3, R4, T1, H2 (examples)** are purpose-built, routine and not found elsewhere.
- **S1, S2, H1, H3, R1, T2, H2 (cost)** are classical or immediate corollaries. H3 in particular is contained in sources the manuscript already cites (Resman Prop. 3; SGF Theorem I.17), which the text presents only as "related".
- The manuscript's own disclaimer in `SOURCES.md` ("The literature check cannot establish that any individual lemma is new") is accurate, and the paper's value lies in its application to the reviewed text and its formal verification, not in new analysis.

## References the manuscript ought to cite but does not

1. N. G. de Bruijn, *Asymptotic Methods in Analysis*, ch. 8 (iterated functions; the log term). Supporting: Pólya–Szegő I, Problems 173–174; S. Stević, Mat. Vesnik 48 (1996) 99–105 ([PDF](https://vesnik.matf.bg.ac.rs/vol/mv963406.pdf)); W. J. Thron, Trans. AMS 96 (1960) 38–53. Relevant to H3, S1.
2. R. Bauerschmidt, D. C. Brydges, G. Slade, *Introduction to a Renormalisation Group Method*, LNM 2242 (2019), [arXiv:1907.05474](https://arxiv.org/abs/1907.05474): §6.1.1, Prop. 6.1.3, eqs. (6.1.12)–(6.1.15), and (B.6.12) with Remark B.6.1. In the already-cited BBS paper, Lemma 2.1(ii),(iv) and eq. (2.12) are closer than (1.6)/Lemma 2.3. Relevant to H3, R4, R5.
3. M. Lüscher, P. Weisz, U. Wolff, Nucl. Phys. B 359 (1991) 221; M. Lüscher, R. Sommer, P. Weisz, U. Wolff, Nucl. Phys. B 413 (1994) 481, [arXiv:hep-lat/9309005](https://arxiv.org/abs/hep-lat/9309005); R. Sommer, [arXiv:hep-lat/0611020](https://arxiv.org/abs/hep-lat/0611020) §II.2.1. The step-scaling function is the standard name for the object in S2 and S4, including the sign for each scale direction.
4. G. Szekeres, Acta Math. 100 (1958) 203–258; F. Takens, Ann. Inst. Fourier 23(2) (1973) 163–195, Theorem 4 ([Numdam](https://www.numdam.org/articles/10.5802/aif.467/)); H. Eynard-Bontemps, A. Navas, J. Inst. Math. Jussieu 23 (2024) 1821–1855, [arXiv:2302.13182](https://arxiv.org/abs/2302.13182) (iterative residue, Cor. 3.4). Relevant to S4, H3.
5. K. L. Chung, Ann. Math. Statist. 25 (1954) 463–483 (the original, already cited by Liu); H. Robbins, D. Siegmund (1971) or Bauschke–Combettes Lemma 5.31; B. T. Polyak, *Introduction to Optimization* (1987) §2.2. Relevant to R1, H2.
6. Stolz–Cesàro theorem (any analysis text). Relevant to H1.
7. T. Ueda, J. Math. Kyoto Univ. 26 (1986) 233–261; M. Hakim, Publ. Mat. 38 (1994) 479–499; or a centre-manifold text. Relevant to R3.
8. P. D. Lax, R. D. Richtmyer, Comm. Pure Appl. Math. 9 (1956) 267–293; A. J. Chorin, T. J. R. Hughes, M. F. McCracken, J. E. Marsden, Comm. Pure Appl. Math. 31 (1978) 205–256; P. R. Chernoff, J. Funct. Anal. 2 (1968) 238–242. Relevant to T2.

## Items not accessed (lower confidence)

- de Bruijn's book, Pólya–Szegő, Thron 1960, Chung 1954, Polyak 1987, Robbins–Siegmund 1971, Carr 1981, Ueda 1986, Hakim 1994, Szekeres 1958, Yoccoz's appendix, Lax–Richtmyer 1956, Hardy–Littlewood–Pólya, Kuczma–Choczewski–Ger, Hairer–Lubich–Wanner, Hairer–Nørsett–Wanner, Shampine 1985, Enright 1989, Lüscher–Weisz–Wolff 1991: known only through the secondary sources named above or from memory.
- Balaban's four-dimensional Yang–Mills papers (direction and bounds of g_k across scales) and Dimock's expositions: searches returned no text of the coupling recursion. I rely on Mitter's review for the statement that Balaban fixes the initial coupling by the two-loop asymptotic-freedom formula and that the Gaussian point is marginally unstable under coarsening.
- Gawędzki–Kupiainen and Feldman–Magnen–Rivasseau–Sénéor (Gross–Neveu, φ⁴₄), Hara–Tasaki: full texts not obtained; no claim is made about whether an ℓ¹ two-trajectory statement like R5 appears there. This is the main residual uncertainty for R5.
- W. F. Trench's papers on conditionally convergent perturbations of difference equations: not read; this is the main residual uncertainty for R2.
