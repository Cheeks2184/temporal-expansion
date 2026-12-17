# Track M1a (stress-tensor spectral reductions in Wightman QFT): independent audit

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (branch `research/yang-mills`, checked out in the worktree; `git rev-parse HEAD` confirmed). Reviewer: Claude (Fable 5.2), one session on 17 December 2026. Nothing outside `ym/external-review/fable/` was modified; no git state was changed; no Lean build was started.

**Files read.**

| File | How much |
| --- | --- |
| `ym/external-review/fable/work/BRIEF.md` | fully |
| `ym/proofs/stress.md` (ledger D) | fully. Lines 1–45 (statement, input correspondence, statement of the hole lemma and the paragraph citing the completion theorem) before my own attempt; lines 46–108 afterwards |
| `ym/proofs/shear.md` (ledger U) | fully (lines 1–22 first, rest afterwards) |
| `ym/proofs/stress-power.md` (ledger C) | fully (lines 1–16 first) |
| `ym/reviews/stress-flat.md` (ledger TF, first row) | fully (lines 1–30 first) |
| `ym/reviews/momentum-hole.md` (ledger MH) | fully (lines 1–24 first) |
| `ym/formal/MassGap/CausalStrip.lean` | fully, read only, not built |
| `~/.cache/ym-research/borchers.txt` (text extract of Borchers, Fizika 17 (1985) 289) | pp. 289–295 of the extract |
| Internal reviews, read only after my own assessment: `stress-channel-independent.md`, `stress-integrated.md`, `causal-completion.md` | fully |
| `shear-channel.md` | lines 1–134 of 159 |
| `stress-flat-audit.md` | essentially fully (two passes; a few very long paragraphs may have been clipped at 2600 characters) |
| `shear-ward.md`, `reviews/stress-power.md`, `momentum-audit.md` | opening sections only (about the first 5.5 kB of each) |
| `ym/LEDGER.md`, `STATUS.md` | only the rows / lines mentioning D, F, C, U, TF, MH |

Web: the AIP landing page of Bros–Messiah–Stora (BMS), J. Math. Phys. 2 (1961) 639, was fetched through a summarising fetch tool (abstract only, paraphrased by the tool, see D, question 1). The BMS full text was **not** opened.

## Summary table

| Ledger ID / result | Precise statement (1–2 lines) | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| **D** (`proofs/stress.md`, proposition) | Wightman setting, unique vacuum, translations with spectrum in the forward cone, T = centred T_00 local to all fields, [T(f⊗c),B]Ω = HBΩ for every local word B (8), and P_H((0,m))T(g)Ω = 0 for all g (9). Then P_H((0,m/2)) = 0; factor 2 sharp. | **CORRECT** (every step of the abstract proposition checked; the one external theorem can be replaced by two BMS-free proofs in the repository, which I also checked) | B for the implication. C for the claimed correspondence to the 2026 construction. The hypothesis (9) itself is class D (unestablished) | Real but modest: a rigorous "crossing" statement obtained by the Ezawa–Swieca / Kastler–Robinson–Swieca charge method with an asymmetric Jost–Lehmann–Dyson completion. As a reduction it is an equivalence up to the factor 2 (gap m ⇒ (9) with m; (9) ⇒ gap m/2), so it does not make the dynamical problem easier | high | hypothesis list in the statement leaves covariance/adjoint/temperedness of T itself implicit (minor); "input correspondence" and "Wilson target" sections not examined |
| Asymmetric hole lemma (inside D) | F tempered, supp F ⊂ {\|x\| ≤ R+\|t\|}, supp F̂ ⊂ (P*−V) ∪ {p⁰ ≥ m}, 0 ≤ P*⁰ < m/2 ⇒ F̂ = 0 on \|p⁰\| < m−2P*⁰ | **CORRECT** (hyperboloid geometry re-derived by hand and numerically; stronger exact envelope obtained) | A, given the classical completion theorem; A outright via the two internal direct proofs | A genuine special case of JLD completion; not a one-line fact, but classical in method | high | I could not open the BMS full text; I rely on Borchers' printed statement plus the direct proofs |
| **F** (`CausalStrip.lean`) | Every hyperboloid whose two sheets enclose G misses {\|Re z⁰\| + ‖Im **z**‖ < m−2P*⁰} | **NO ERROR FOUND** (read, not built by me) | A | Elementary inequality; covers only the last geometric step of the lemma | high for statement correspondence | none; see "CausalStrip.lean" below for exactly what is and is not covered |
| **U** (`proofs/shear.md`) | With D's hypotheses plus symmetric, conserved, Lorentz-covariant T and local implementation of spatial translations: S(t) = ∫d³x⟨T_12(t,x)T_12(0)⟩_E converges absolutely, is the Laplace transform of a nonzero positive measure with lower edge m_2, and d ≤ m_2 ≤ 2d | **CORRECT** (all steps of the abstract theorem checked, including formula (2), verified three ways on the free scalar) | B (C for the Wilson-limit section, not examined) | Modest: D's argument applied to the curl of the momentum density, plus the Källén–Lehmann tensor decomposition | high | none for the abstract statement |
| **C** (`proofs/stress-power.md`) | Spin-0/spin-2 positive spectral form of the centred ⟨TT⟩ down to the null orbit; C(t) = 2π∫e^{−tE}B(E)dE, B(E)=∫(E²−s)^{5/2}ρ(ds); t⁶C(t) nonincreasing with limit 240πρ({0}) | **CORRECT** | B (holds for any Wightman theory with a conserved symmetric covariant tensor; needs no charge identity except the "strictness" remark) | Routine: a standard consequence of the Källén–Lehmann form for a conserved symmetric tensor, with the zero-mass orbit treated carefully | high | none |
| **TF** (first ledger row; `reviews/stress-flat.md`) | V_B(a₀u,L) ≤ C u^{−N} d(u)^η with d(u) = β((0,u²]); hence a nonzero projection on {H>0, M=0} forces d(u) ≥ c u^K for small u | **NO ERROR FOUND** (every displayed step of §§2–5 re-derived; polynomial bookkeeping for boosted words accepted on inspection) | B | A real estimate (two-constants interpolation with a bounded left inverse of 1+iQ); not a consequence of Källén–Lehmann alone. Exponents unspecified | medium-high | constants depend on the word and on L; §6 is conditional on three extra assumptions (algebra checked) |
| **MH** (`reviews/momentum-hole.md`) | If a future timelike p is outside the joint spectrum, then d > ½√(p²); sharp | **CORRECT** | B | Routine: additivity of the spectrum (textbook) + Lorentz invariance + closedness. The only work is handling unbounded fields | high | none |

No counterexample to any statement was found. No fatal or significant gap was found. The principal caveat is one of framing, not correctness: none of these results supplies the infrared input they convert, and D/U are equivalences up to a factor two with the mass gap itself.

## Result-by-result

### D. A spectral hole (0,m) in T_00 Ω forces no spectrum in (0,m/2)

**Statement as I understand it.** One Hilbert space with a strongly continuous unitary representation U(x) = e^{iP·x} of translations, joint spectrum in the closed forward cone V, vacuum Ω unique among translation-invariant vectors. A family of operator-valued tempered distributions on a common dense invariant domain D, containing the polynomial vacuum vectors BΩ of compactly smeared fields (these are cyclic), with formal adjoints on D, translation covariance, and joint Schwartz continuity of word norms. T(x) is a field of this kind (time-time stress component minus its vacuum expectation), commuting on D with every field at spacelike separation. Hypothesis (8): for every local word B, every real f ∈ C_c^∞(ℝ) with ∫f = 1 and every c ∈ C_c^∞(ℝ³) equal to 1 on a large enough ball (depending on the supports of B and f), [T(f⊗c),B]Ω = HBΩ. Hypothesis (9): for one m > 0 and all g ∈ S(ℝ⁴), the spectral measure of H in the vector T(g)Ω vanishes on (0,m). Conclusion: the spectral projection of H on (0,m/2) is zero. Quantifiers: m is fixed first; nothing is uniform in anything; no constant appears. Lorentz covariance is not assumed.

**Statement-first attempt (written before reading lines 46–108).**

*Plausibility.* Physically: T measures the energy of every state, so ⟨Φ|T|Φ⟩ ≠ 0 for every Φ ≠ Ω; locality plus the spectrum condition (crossing) then force T to create Φ–Φ̄ pairs from the vacuum, at energy about twice that of Φ. So a threshold m in TΩ should forbid states below m/2, and a free field should saturate it. A non-relativistic theory (no pair creation, TΩ = 0) is no counterexample because it violates locality; this tells me that locality must enter in an essential way and that a two-point (Källén–Lehmann) argument cannot suffice.

*Proof sketch I arrived at.* Let Φ have joint spectral support in a small compact K near a point P* with P*⁰ < m/2, and put F(x) = ⟨Φ,[T(x),B]Ω⟩.
(i) F is tempered and supported in |**x**| ≤ R+|t| by locality.
(ii) With F̂(p) = ∫F e^{−ip·x}: the term ⟨Φ,T(x)BΩ⟩ has Fourier support in K−V (momentum of the bra minus momentum of BΩ), and ⟨Φ,BT(x)Ω⟩ has support in the spectral support of TΩ, i.e. in {p⁰ ≥ m} by (9) and centring (uniqueness of the vacuum is needed to exclude a component at p = 0). For the second term the bra never meets an unbounded operator: T(g)Ω = 0 whenever ĝ avoids the support, and B·0 = 0. For the first term use T(k∗g)BΩ-type identities or a two-variable function ⟨U(−a)Φ, T(g)U(b)BΩ⟩, closedness of T(g), and restriction to the diagonal.
(iii) Geometry. F̂ vanishes on G = {p⁰ < m} \ (P*−V). By Jost–Lehmann–Dyson, supp F̂ lies in the union of hyperboloids (p−u)² = κ² that do not meet G. I computed: admissible ⇔ u ∈ P*−V and u⁰+κ ≥ m; then the top of the lower sheet is u⁰−κ ≤ 2u⁰−m ≤ 2P*⁰−m. So F̂ = 0 on 2P*⁰−m < p⁰ < m, a strip containing p⁰ = 0 for every spatial momentum. I also computed the exact real trace of the admissible sheets: supp F̂ ⊂ {p⁰ ≥ m} ∪ {p ∈ P*−V, (p−P*)² ≥ (m−P*⁰)²}.
(iv) Thickening. The classical JLD *representation* needs exact light-cone support and temperedness (its proof uses cos(s√x²), which grows exponentially on a thickened cone). But the *envelope of holomorphy* formulation needs only two functions holomorphic in the opposite tubes with coinciding boundary values on G; splitting F with a smooth time cut-off gives distributions supported in displaced cones, whose Fourier–Laplace transforms are holomorphic in the tubes. So the thickened cone is harmless provided the cited theorem is the envelope statement.
(v) Charge. By (8) and locality, ∫F(t,**x**)f(t−s)c_R(**x**) = ⟨Φ,HBΩ⟩ =: q for all |s| < R−R₀. For h ∈ S(ℝ) with ĥ supported in the strip and ĥ(0) = 1, the pairing of F with (h∗f)⊗c_R vanishes exactly for every R (its Fourier transform sits in the strip), while it tends to q because the part of the s-integral with |s| > R−R₀ is polynomially bounded times a rapidly decreasing weight. Hence q = 0 for all B, so HΦ = 0 by cyclicity, so Φ = 0 because K has positive energy.

*Why the cheaper Goldstone-type argument cannot work.* Without step (iii) one gets, from (9) alone, the identity lim_R T((h∗f)⊗c_R)BΩ = ĥ(0)HBΩ for ĥ supported in (−m,m). This is consistent with any spectrum: at exactly zero momentum transfer the pair-creation amplitude of T_00 vanishes (in the free field A_00 = M²−ω₁ω₂−**k**₁·**k**₂ = 0 at **k**₁ = −**k**₂, because ∫T_00 annihilates the vacuum). The information is at non-zero momentum transfer and has to be transported to zero by analytic completion.

*Counterexample attempts made at this stage.* (a) Free scalar of mass M: m = 2M, gap M, consistent and sharp. (b) Tensor product A⊗B with T = T_A+T_B: thresholds and gaps both take minima, consistent. (c) Massless factor: TΩ is gapless, statement vacuous. (d) Improvement T → T + λ(∂∂−g□)φ: (8) survives (the extra time-time term is ∇²φ, a spatial boundary term), the threshold can only move down, consistent. (e) T confined to one tensor factor: (8) fails on words containing the other factor, so not a counterexample; it shows the coverage hypothesis is necessary. (f) Generalised free field with continuous mass measure: no T with (8) exists. (g) TΩ = 0: then T = 0 on D by the separating property, H = 0, consistent. (h) Several vacua: the argument breaks at "centring" (TΩ may have components along other invariant vectors, giving Fourier support at p = 0), so uniqueness is genuinely used.

**Step-by-step check of the written proof.**

1. *Hole lemma, analytic input* (`stress.md` lines 37–44). The theorem is quoted "as stated in Borchers pp. 290–291". I compared with the local extract. Borchers defines H(G) as the envelope of holomorphy of T⁺ ∪ T⁻ ∪ N(G) for two functions holomorphic in the tubes "with boundary values in the sense of distributions" coinciding on G; Γ(G) = {(u,m) ∈ ℝⁿ×ℝ₊ : (x−u)²−m² < 0 for all x ∈ G}; a J.L.D. domain is an order-convex domain lying between the two branches of some hyperboloid; and states: "Let G be a J. L. D. domain then H(G) are the interior points of the set ℂⁿ \ ∪{h(u,m); (u,m) ∈ Γ(G)}", attributing the tempered case to Dyson, the envelope property to Bros–Messiah–Stora, and a general argument to Pflug. This is exactly the form the note uses, and it carries no growth condition, so the thickened cone is admissible. The split F = χF − (χ−1)F and the displacement R+2 are correct ({t ≥ −1, |**x**| ≤ R+|t|} ⊂ (−(R+2),0)+V). With kernel e^{−ip·x} the future-supported piece is holomorphic in the *past* tube, as the note says ("opposite tubes").

2. *G is a J.L.D. domain* (lines 46–50). G = {P*⁰−|k−**P***| < t < m}. I verified G+V = complement of P*−V and G−V = {t < m}, so G = (G+V)∩(G−V); G lies between the sheets of the mass-m hyperboloid centred at (0,**P***) (if t ≥ 0 use t < m; if t < 0 use |t| < |k−**P***|). Connected, every vertical fibre non-empty.

3. *Admissible hyperboloids* (lines 52–61). From "(p−c)² < M² on G": a+M ≥ m (take k = u, t ↑ m) and a−√(M²+|k−u|²) ≤ P*⁰−|k−**P***| for all k; letting |k| → ∞ along ±e gives a ≤ P*⁰; hence M−|a| ≥ m−2P*⁰ (two cases a ≥ 0, a < 0; uses P*⁰ ≥ 0). On W = {|Re z⁰|+|Im **z**| < m−2P*⁰}: Re(z−c)² ≤ (|x⁰|+|a|)²+|**y**|² ≤ (|x⁰|+|a|+|**y**|)² < M². W is open and connected, meets G at large spatial momentum, and meets both tubes. All correct. I additionally proved the sharper facts: admissible ⇔ a+|u−**P***| ≤ P*⁰ and a+M ≥ m; and the real trace of the admissible sheets below t = m is exactly {p ∈ P*−V, (p−P*)² ≥ (m−P*⁰)²} (checked numerically, script `jld_geometry.py`, C1–C3).

4. *From envelope to vanishing of F̂.* On W the common extension is single-valued and analytic at real points and coincides with both tube functions, so the two boundary values agree and F̂ = 0 on the real strip. Correct (the envelope given by Borchers is a schlicht domain in ℂⁿ).

5. *Fourier supports with unbounded fields* (lines 65–78). Second term: correct and clean (the test function gives the zero vector before B acts). First term: G(y,z) = ⟨v,U(y)AU(z)BΩ⟩ with A = T(g); support in y within K by the spectral theorem; support in z within V because for w ∈ D, ⟨w,∫k(z)AU(z)BΩdz⟩ = ⟨A†w, k̃(P)BΩ⟩ = 0, and D is dense; then the diagonal G(x,−x) has support in the closed set K−V. Signs: phase e^{i(p−q)·x} with p ∈ K, q ∈ V, kernel e^{−ik·x}, so k = p−q ∈ K−V ⊂ P*−V. Correct. No operator is applied to the spectrally projected bra.

6. *Charge* (lines 80–86). The cone cut-off Θ (equal to 1 near the thickened cone, supported in |**x**| ≤ C(1+|t|)) makes h ↦ F(hΘ) a tempered distribution in time which equals ĥ(0)⟨v,HBΩ⟩ for compact h by (8) and locality, hence for Schwartz h by density. For ĥ supported in the strip, F(h⊗c_n) = 0 exactly for every compact c_n, and hΘ(1−c_n) → 0 in S. Hence ⟨v,HBΩ⟩ = 0. Correct. This is a neater version of my step (v). It needs (8) only for cut-offs equal to 1 on the causal shadow of supp B over supp f, which follows from (8) for one large ball plus locality.

7. *Conclusion* (lines 86–88). v ∈ Dom H; cyclicity gives Hv = 0; a countable cover of {0 < p⁰ < m/2} ∩ V by small patches inside regions P*−V with P*⁰ < m/2 finishes. Correct; the patch step is what keeps the constant at m/2.

**Explicit answers to the seven questions.**

**Q1. Is the analytic-completion step valid as used?** Yes.
- *Hyperboloid geometry*: re-derived independently, agrees, and is sharp: the completion is {2P*⁰−m < p⁰ < m} and more precisely the complement of {p⁰ ≥ m} ∪ {p ∈ P*−V, (p−P*)² ≥ (m−P*⁰)²}. The modulated Pauli–Jordan function e^{−iP*·x}Δ_{m−P*⁰}(x) saturates it.
- *Thickened cone*: harmless, because the theorem needed is the envelope-of-holomorphy statement (no growth condition), not the JLD integral representation. The classical representation proof would indeed fail for a thickened cone in the tempered class.
- *Is the cited theorem of the needed form?* Borchers' printed statement (opened, local extract) is exactly of the needed form and covers G (order convex, between two sheets). For BMS I could only obtain the abstract through a summarising fetch tool; according to it, BMS consider functions analytic in the future tube, the past tube and a complex neighbourhood of a real domain "limited by two space-like surfaces" and show they continue into the larger domain predicted by the JLD formula. That is the right type of statement. I did not open the BMS text, so I cannot confirm the internal reviewers' remark that BMS p. 648 defers the final identification by admissible hyperboloids to an unpublished reference. The lower boundary of G is null, not strictly spacelike; if one insists on strictly spacelike boundaries, shrinking G to the lower boundary P*⁰+ε−(1−ε)√(|k−**P***|²+ε²) shrinks the completed strip by O(√ε) only (script `jld_geometry.py`, C4), so the open strip is recovered as ε → 0.
- *Independence from the citation.* The repository contains two proofs that avoid the envelope theorem. (a) `reviews/stress-integrated.md`: a configuration-space proof (glue the two pieces through the spacelike region, maximum principle with weight e^{−iβz+α√(L²−z²)}, a harmonic majorant on a rectangle in the rapidity variable, then a moment/Cauchy-transform argument). I checked every step: the exponents (d−β = a+β = α), the behaviour of √(L²−z²) on the slits and at infinity, the harmonic function b_S, the limit (C), the support recovery and the bootstrap a ≥ (a+d)/2 ⇒ a ≥ d. It proves supp F̂ ⊂ (P*−V_{m−P*⁰}) ∪ {p⁰ ≥ m}, which is exactly the envelope I had computed by hand. (b) `reviews/causal-completion.md`: explicit polynomial analytic discs whose boundary alternates four times between the two tubes. I verified the constants numerically (U(±1) = D, U(±i) = −A, W(±i) = ∓B, ρ_n = (2n+1)/(2(2n+4))) and that, for 2337 random admissible parameter sets with the flat upper boundary, every boundary point of every disc of the family is in a tube or in G (script `disc_check.py`). The Cauchy-integral argument that excludes a sheet ambiguity is correct.
- There is also a non-sharp but fully elementary route in `reviews/stress-flat.md` §3 (two-constants theorem in two null variables). With an exact hole it gives ‖e^{−2RH}P_jBΩ‖ ≤ CR^k e^{−b₁Ru}, i.e. a gap ≥ c·m with a small universal c instead of 1/2.

**Q2. Fourier supports with unbounded fields and a bra outside the domain; signs.** Correct, see step 5. The conventions U(x) = e^{iP·x}, kernel e^{−ip·x}, first term in K−V, second in {p⁰ ≥ m}, and the sign of (8) ([T,B]Ω = +HBΩ for ∂_tB = i[H,B]) are mutually consistent; the sign of (8) is confirmed on the free field (script `free_scalar_numpy.py`, part C). Uniqueness of the vacuum is used exactly once (no p = 0 component in TΩ after centring).

**Q3. Is (8) satisfiable; sharpness.** Yes.
- Free real scalar, T_00 = ½:(π²+|∇φ|²+M²φ²):. With [φ(x),φ(y)] = iΔ(x−y): [T_00(x),φ(y)] = i[π(x)∂₀Δ(x−y)+∇φ(x)·∇Δ(x−y)+M²φ(x)Δ(x−y)]. Integrating over a time slice on which c = 1 on the support of Δ(·−y), integrating by parts and using the Klein–Gordon equation gives i∫d³x[π∂₀Δ−φ∂₀²Δ], the conserved Klein–Gordon pairing of φ with ∂₀Δ; evaluated at x⁰ = y⁰ it is −iπ(y) = [H,φ(y)]. Time smearing with ∫f = 1 changes nothing, the Leibniz rule extends it to words, normal ordering does not affect commutators with φ. So (8) holds exactly, and spacetime-smeared Wick squares are defined on the finite-particle domain.
- Numerical confirmation of the full identity on the one-particle component in 1+1 dimensions, including the pair-creation term ⟨k'|φ(g)T(f⊗c)|0⟩: with a plateau of half-width 5, each of the two terms deviates from ω'⟨k'|φ(g)|0⟩ at the 10⁻³ level while their difference agrees to 3·10⁻¹¹; with the field at the edge of or outside the plateau the identity fails as it should (script output below). So the cancellation is a locality effect, not a trivial limit.
- Sharpness. ⟨k₁k₂|T_ab(0)|0⟩ = −(k₁ₐk₂_b+k₂ₐk₁_b)+η_ab(k₁·k₂+M²) = −½Π_ab(P)+½q_aq_b with P = k₁+k₂, q = k₁−k₂ (conserved since P·q = 0). Hence A_00 = M²−ω₁ω₂−**k**₁·**k**₂ = −½|**P**|²+½(ω₁−ω₂)², which vanishes if and only if **P** = 0 and equals −2|**k**|² at **k**₁ = **k**₂ = **k**, where the pair mass is exactly 2M. T_00 is quadratic, so T_00Ω has no one-particle component. Therefore the threshold in (9) is exactly m = 2M while the spectrum of H has its edge at M = m/2. The factor 2 is attained. (My hand computation agrees with the coefficient quoted in the note.)

**Q4. Attempts to break the proposition.** None succeeded. Tensor products with T = T_A+T_B, massless sectors, improvement terms, generalised free fields, charged or odd lightest particles (pairs at 2d, bound saturated), TΩ = 0, absence of Lorentz covariance (not needed for D; Borchers' theorem even makes the spectrum Lorentz invariant automatically) were all examined; see the list above. The hypotheses that are really needed are (i) T implements time translation on *every* field of the cyclic algebra (otherwise a spectator sector is a counterexample, as the internal review also found), (ii) uniqueness of the vacuum, (iii) locality of T relative to all fields. I know of no reason for (8) to be inconsistent in interacting theories: it is the standard local-generator property of a stress tensor, is preserved by improvements, and holds in free and in two-dimensional conformal theories. Whether the 2026 construction provides it is outside this track (class C).

**Q5. Can D, U or MH be had in a few lines from textbook theorems?**
- *MH: yes.* Additivity of the energy–momentum spectrum (Σ+Σ ⊂ Σ; Haag, *Local Quantum Physics*, II.5.4, from memory) and Lorentz invariance of Σ. If 0 ≠ k ∈ Σ with k⁰ < M/2, then μ = √k² < M/2, the orbit of k contains (M/2, ±√(M²/4−μ²) e₁), their sum is (M,**0**), and its orbit is the whole mass-M shell. So a missing p with p² = M² forces d ≥ M/2, and closedness of Σ gives the strict inequality. The note is this argument plus a correct adaptation of the cluster proof of additivity to unbounded fields. It is folklore-level.
- *D and U: not from additivity, Reeh–Schlieder or Källén–Lehmann alone*, for identifiable reasons: Källén–Lehmann sees only ⟨TT⟩ and knows nothing about other states; additivity shows 2p is in the spectrum but not that T couples the vacuum to it; the Ezawa–Swieca / KRS charge argument by itself yields only the zero-momentum identity, which is blind (see above). What is needed is crossing, i.e. a JLD-type completion. Given the JLD theorem in its envelope form the derivation is short. Here it is:

  1. Take Φ with spectral support in a small K ⊂ P*−V, P*⁰ < m/2, and F(x) = ⟨Φ,[T(x),B]Ω⟩; F vanishes for |**x**| > R+|t|.
  2. supp F̂ ⊂ (P*−V) ∪ {p⁰ ≥ m} by the spectrum condition, (9) and centring.
  3. JLD: every hyperboloid avoiding the gap region has centre u ≤ P* and mass κ ≥ m−u⁰, so its lower sheet lies below 2P*⁰−m. Hence F̂ = 0 for 2P*⁰−m < p⁰ < m.
  4. By (8), ∫F(t,**x**)d³x ≡ ⟨Φ,HBΩ⟩ for all t; its time-Fourier transform is a multiple of δ(p⁰) carried by F̂(p⁰,**0**), which vanishes near p⁰ = 0. So ⟨Φ,HBΩ⟩ = 0 for all B, HΦ = 0, Φ = 0.

  For U replace T by D_ij = ∂_iT_0j−∂_jT_0i (whose vacuum vector sees only the spin-two measure), take the first spatial moment to obtain P_j, and finish with a boost. So D and U are about fifteen lines for a reader who accepts JLD for displaced cones and the usual local-charge manipulations. I regard them as correct, carefully executed applications of a classical method to a statement that is physically folklore ("the stress tensor couples to every particle–antiparticle pair; its form factor is normalised at zero momentum transfer"), not as new mathematics. I did not search for a prior statement of D (literature tracks do that); the closest items I know, **from memory, unverified**, are Ezawa–Swieca (1967) and Kastler–Robinson–Swieca (1966) on Goldstone's theorem, Swieca's and Buchholz–Fredenhagen's charge-screening arguments, and the classical JLD proofs of analyticity of current form factors in the momentum transfer with a cut starting at the lowest threshold of the current channel.

**Q6, Q7** are answered under U, C and TF below.

**Errors / gaps found.** None affecting the proposition. Minor presentation points: (i) hypothesis 1 does not say explicitly that T itself is translation covariant, has a formal adjoint on D and belongs to the jointly tempered family, although all three are used (they are supplied in "Input correspondence"); (ii) the statement of (8) should say that it holds for every cut-off equal to one on the causal shadow, or note that this follows from locality; (iii) the header sentence "reduces the dynamical target to one scalar function per theory" is true but should be read with the converse in mind: a physical gap m implies (9) with the same m, so (9) is the mass gap itself up to the factor 2, tested on one correlator.

**Not examined in `stress.md`:** the paragraph "Input correspondence" (matching to the November Lean definitions, including the Wick sign −(−i)² = +1) and the section "The actual Wilson target" (depends on `window.md` and the external construction).

**Comparison with internal reviews (after the fact).** `stress-channel-independent.md` reaches the same conclusion with one hyperbola (BMS Theorem IV, which I could not open) and found the same necessary coverage hypothesis and the same free-field coefficient. `stress-integrated.md` caught a sign in the correspondence paragraph and the two implicit domain assumptions I list under (i); these were fixed at the reviewed commit except that the statement is still terse. It also derived the exact support inclusion (A), identical to my hand-computed envelope, by a method independent of BMS. `causal-completion.md` supplies the disc proof. The internal reviews did not miss anything I found. What I add: an independent numerical test of (8) including the pair term; an independent numerical check of the disc constants and of the admissible-hyperboloid characterisation; the observation that the classical JLD *representation* proof would fail and only the envelope form applies (the note says this too); and the plain statement that D is an equivalence up to a factor two rather than a reduction in difficulty.

### F. `ym/formal/MassGap/CausalStrip.lean`

- `Encloses P m p a M u` is: for all k, t with P−‖k−p‖ < t < m, (t−a)²−‖k−u‖² < M². This is exactly membership of (centre (a,u), mass M) in Borchers' Γ(G) for G = {P−|k−p| < t < m}.
- `lower_sheet`, `center_le` (a ≤ P), `upper_center` (m ≤ a+|M|) are the three inequalities of step 3.
- `misses_complex_strip`: under 0 ≤ P, 2P < m, `Encloses` and |t|+‖y‖ < m−2P, one has (t−a)²−s²−‖x−u‖²+‖y‖² < M². For a Euclidean norm this is Re(z−c)² < M² with z = (t+is, x+iy). So the Lean statement corresponds to the geometric step it is said to verify.
- Coverage: only this elementary inequality. It does not cover the definition of the complex Minkowski square (the expression is the real part only for inner-product norms; the file works in an arbitrary normed space, which is harmless), the fact that G is a J.L.D. domain, the completion theorem, the Fourier supports, the Ward identity, or the proposition. As a fraction of D it is a few lines of a one-page proof. The file has no `sorry`, `axiom` or `admit`. I did not build it. A replay log left by another track of this review (`ym/external-review/fable/work/lean-replay.txt`) records it as built with axioms `propext, Classical.choice, Quot.sound`; that is not my verification.
- The ledger row F describes it accurately ("proved-formal geometry"; the analytic theorem is a separate input).

### U. Zero-momentum shear edge: d ≤ m_2 ≤ 2d

**Statement as I understand it.** Hypotheses of D for all four translation generators, T_μν symmetric, conserved, Hermitian and Lorentz covariant, vacuum unique, theory non-trivial (Hilbert space ≠ ℂΩ). S(t) = ∫d³x⟨T_12(t,**x**)T_12(0)⟩_E for t > 0. Claims: absolute convergence; S is the Laplace transform of a positive non-zero measure; its lower edge m_2 satisfies d ≤ m_2 ≤ 2d, where d = inf spec(H on Ω^⊥) (possibly 0).

**Statement-first attempt.** At rest, Π_μν = p_μp_ν−sη_μν has Π_00 = Π_0i = 0 and Π_ij = sδ_ij, so T_12 at zero momentum sees only the spin-two coefficient: S(t) ∝ ∫s^{3/2}e^{−t√s}β(ds). The lower bound d ≤ m_2 is trivial. For m_2 ≤ 2d one needs a *local* field whose vacuum vector sees only β and which still generates a symmetry. The curl of the momentum density works: in the T_0jT_0l block all terms carry p_jp_l except ½β·Π_00Π_jl ∋ ½β|**k**|²sδ_jl, so D_ij = ∂_iT_0j−∂_jT_0i sees only β (and nothing on the null orbit), while ∫x^i D_ij = −P_j. D's argument then gives P_jΦ = 0 below m_2/2 and a boost finishes. Non-triviality gives β ≠ 0 (otherwise D_ijΩ = 0, D_ij = 0, all momenta vanish, and boosts kill the energy too).

**Check of the written proof.** It follows exactly this route.
- Shell transform (lines 16–21): ∫d³k/(2E)e^{−tE+i**k·x**} = (π/2)∫u^{−2}e^{−R²/4u−su}du = 2π√s K₁(√sR)/R. Verified analytically and numerically.
- Bound (lines 22–28): ∫u^{−4}e^{−R²/8u−su/2}du ≤ 8192 R^{−6}e^{−R√s/4} (split and AM–GM); numerically the supremum over a grid is 1872. Gives absolute convergence and Fubini.
- Formula (2): S(t) = ((2π)³/4)∫_{(0,∞)}s^{3/2}e^{−t√s}β(ds). Derived independently (only ½s²β survives at **k** = 0, divided by 2√s), and verified on the free scalar three ways (below). The null orbit contributes nothing (its spatial Fourier density is O(|**k**|³)).
- Curl fields: ⟨D_ijD_kl⟩ density = ½s|**k**|²β × (transverse structure); verified numerically on pair states at boosted total momentum (ratio 1.000000000000).
- Integration by parts D_ij(x^icf) = −T_0j(cf)−T_0j(x^if∂_ic)+T_0i(x^if∂_jc): correct. First moment vanishes because the test x^ic_n h has the same time-frequency support.
- P_jv = 0, then Lorentz covariance of the spectral measure removes the rest axis; β = 0 contradicts non-triviality; d ≤ m_2 as above. Correct.
- Low-frequency version: G(z) = ∫cos(√z v)S(t*+v)dv = c∫s²e^{−t*√s}β(ds)/(s+z) is a Stieltjes transform; analytic at 0 iff β has a hole at 0, radius m_2². Correct.

**Q6 on examples.** Free massive scalar: T_12 = ∂₁φ∂₂φ, S(t) = (60π²)^{−1}∫k⁶e^{−2ωt}ω^{−2}dk = (60π²)^{−1}∫_{2M}^∞(E²/4−M²)^{5/2}E^{−1}e^{−tE}dE. The measure has lower edge 2M although its density vanishes like (E−2M)^{5/2}; d = M; so m_2 = 2d and d < m_2: both inequalities hold, the upper one with equality. The x-space Wick integral, the momentum integral and formula (2) with β(ds) = N√w w²/30 ds (w = 1−4M²/s, N = π/(4(2π)⁶)) agree to 15 digits; the local decay rate tends to 2M as 2+3.5/t+O(t^{−2}). Free massless scalar: β(ds) = (N/30)ds on (0,∞), S(t) = 1/(80π²t⁵), m_2 = 0 = d; 0 ≤ 0 ≤ 0. m_2 = d would require a spin-two state at the bottom of the spectrum coupled to T.

**Errors / gaps.** None in the abstract theorem. The section "Exact target on the Wilson witnesses" (order of limits, continuity in the character, the mixture argument) was not examined.

**Comparison with internal reviews.** `shear-channel.md` gives a different local field (D_i = ∂_jA_ij with A_ij = δ_ij(T_00−Θ/3)−T_ij, trace 2T_00, transverse on the scalar polarisation), which yields the energy charge directly and avoids the boost; I checked its algebra (ΣA_ii = 2T_00; A_ij = |**k**|²δ_ij−k_ik_j on the scalar part). It also notes that the tensor hypotheses are essential and are not among D's three numbered assumptions. Consistent with my reading.

### C. Sixth-power decay of the centred energy-density correlator

**Statement as I understand it.** For a Wightman theory with unique vacuum and a symmetric conserved Lorentz-covariant Hermitian T_μν, the centred two-point spectral matrix is dM = ∫dλ_s{Π_abΠ_cd α(ds)+[½(Π_acΠ_bd+Π_adΠ_bc)−⅓Π_abΠ_cd]β(ds)} with α, β ≥ 0 locally finite on [0,∞), polynomially bounded, β({0}) = 0; consequently C(t) := ⟨T_00(t,**0**)T_00(0)⟩_E^{centred} = 2π∫e^{−tE}B(E)dE with B(E) = ∫_{[0,E²]}(E²−s)^{5/2}ρ(ds), ρ = α+⅔β; t⁶C(t) is nonincreasing (x³C(√x) completely monotone) with limit 240πρ({0}); so C(t) ≤ C(t*)(t*/t)⁶.

**Statement-first attempt.** Standard. At rest, conservation leaves a symmetric spatial tensor = spin 0 ⊕ spin 2, each with multiplicity one, giving two positive coefficients per mass shell. On the null orbit the little group ISO(2) must act unitarily on the range of the positive matrix, null rotations are unipotent hence trivial there, and the only invariant in Sym²(p^⊥) is p⊗p; so the null contribution is a·p_ap_bp_cp_d δ₊(p²), which is the common limit of both massive structures. M_00,00 = |**k**|⁴ρ(ds)dλ_s; local finiteness of ρ at 0 follows from integrating over 1 ≤ |**k**| ≤ 2. Then C(t) = 2π∫ρ(ds)∫_{√s}^∞e^{−tE}(E²−s)^{5/2}dE and ∫_z^∞e^{−y}(y²−z²)^{5/2}dy = 15z³K₃(z), which is a decreasing function of z with value 120 at 0. So t⁶C(t) = 30π∫ρ(ds)z³K₃(z), z = t√s, decreasing to 240πρ({0}). An atom at s = 0 corresponds to T creating a single massless scalar from the vacuum (linear improvement c(∂∂−η□)φ on a massless free field), giving an exact t^{−6} law.

**Check of the written proof.** The five bullets (matrix measure from one Gaussian test, disintegration over p², smooth equivariant density, rest-frame and null-orbit classification, local finiteness) are a careful version of the above; I found no error. Formula checks: (2) equals 30π z³K₃(z) (verified numerically); C(t)−C(t+τ) ≤ (2τ/(et))C(t/2) (sup_E Ee^{−tE/2} = 2/(et)); the massless value 3/(2π⁴t⁸) agrees with my Wick computation and with the spectral formula using ρ = N(1/9+1/45)ds; the linear improvement gives (∇²)²(4π²(t²+r²))^{−1}|_{r=0} = 120/(4π²t⁶). On the massive free scalar the Wick expression ½[S″²+3S′²/t²−2M²S′²+M⁴S²] agrees with the spectral formula to 18 or more digits and t⁶C(t) decreases.

**Q7, first half.** Yes: C is a standard consequence of the Källén–Lehmann form for a conserved symmetric tensor (Cappelli–Friedan–Latorre-type decomposition, from memory) together with one Bessel identity. The careful treatment of singular mass measures and of the null orbit is correct and tidy but routine. The "strictness" remark additionally uses the local charge identity (same mechanism as U). The note itself says the bound is insufficient for the project's purposes; I agree.

**Comparison.** `reviews/stress-power.md` (opening read only) reaches the same formulas by differentiating boosts; nothing to add.

### TF. A massless projection forces polynomial spin-two weight (`reviews/stress-flat.md`)

**Statement as I understand it.** Full hypotheses of U. d(u) = β((0,u²]). For a local word B and L > 0, V_B(a,L) = ‖1{0 < H ≤ L, M ≤ a}BΩ‖. Claim (1): there is a universal a₀ > 0 and, for each B and L, constants C, N, η > 0 with V_B(a₀u,L) ≤ C u^{−N}d(u)^η for small u. Corollary: if the projection on {H > 0, M = 0} is non-zero then d(u) ≥ c u^K for all small u. Claim (2): the squared norm A(E) of one fixed T_00(g)Ω below energy E satisfies A(2u) ≥ c u⁶d(u).

**Statement-first attempt.** The qualitative version (massless states ⇒ β has no hole at 0) is U. A quantitative version cannot come from Källén–Lehmann and cannot come from the envelope theorem (which needs an exact hole). I expected a quantitative unique-continuation argument and could not see in advance how to control an unbounded charge off the real boundary. Counterexample attempt: free massless scalar, β = const·ds, d(u) ∝ u², polynomial; Goldstone-type derivative couplings give polynomially suppressed but non-zero pair weight; a decoupled massless factor contributes its own β. No counterexample.

**Check of the written proof.**
- §2. f is an n-fold convolution with n = ⌊Ru⌋, so |f̂(E)| ≤ q^{n−1}|ĥ(RE/n)| for E ≥ u and seminorms are polynomial in R (n/R ≤ u < 1). Q = −D_ij(x^ic_Rf) is symmetric on D; ‖QΩ‖ ≤ CR^k(d(u)^{1/2}+e^{−bRu}) because the D_ij vacuum measure contains only β on s > 0 and E ≤ u forces s ≤ u². Correct. The left inverse Y of 1+iQ on (1+iQ)D is a contraction since ‖(1+iQ)ψ‖² = ‖ψ‖²+‖Qψ‖². Correct, and this is the idea that avoids continuing an unbounded operator.
- §3. I re-derived both boundary identities: on I×I, (1+iQ)B_xΩ = U(x)B′Ω+iB_xQΩ so G = −iYB_xQΩ; on J×(−J), [Q,B′_x] = 0 so F = −iYB′_xQΩ. Spacelike margins: inner 5R−3R−R = R, outer 10R−R−6R−R = 2R, both positive. G−F = iU_R(z,w)P_jBΩ, equal to ie^{−2RH}P_jBΩ at (i,i). Two-constants estimate applied in z and then in w, exponents multiply: ω([−1,1]) = 1/2, ω([5,10]) = 0.0311, δ = 9.7·10⁻⁴, σ = δ/4. Cauchy–Schwarz (4). Estimate (5) follows.
- §4. Cap geometry re-derived: p′₊ ∈ [8l,32l], p′₋ ≤ 5l/8, p′⁰ ≤ 17l, |**p′**| ≥ l, including the rest case. Choice R = C/l+u^{−1}log(1/d(u)) with 34a₀ < min(σ,b₁)/2 gives Cl^{−k}d(u)^{η₁}. Infrared bound (7), ‖1{0 < H ≤ t}BΩ‖ ≤ C_Bt, from the compactly supported commutator derivative: correct (bounded density of the p⁰-weighted spatial marginal, forward cone, dyadic sum). Interpolation with weight 1/(2(k+1)) gives l^{1/2}, summable.
- §5 corollary and (2): correct ((2): |**k**|⁴ ≥ (25/16)u⁴ and shell volume ∼ u² on the strip).
- §6 (conditional on three explicit extra assumptions): the conformal map, the boundary change of variables and inequality (9) are algebraically correct.

I accepted on inspection, without re-deriving, the claim that all polynomial bounds are uniform for words transformed by Lorentz matrices of norm O(R) (conjugating the whole norm back to the fixed word).

**Q7, second half.** The stress-flat conclusion is *not* a consequence of the Källén–Lehmann form: the two-point function of T alone is compatible with any spectrum elsewhere. It uses the full spatial Ward identity on all local words, locality, the spectrum condition and Lorentz covariance. The tensor decomposition enters only to say that the curl field's vacuum vector sees β alone.

**Substance and limits.** This is the one result in the track with a real estimate and a technique (the bounded left inverse) I have not seen used this way. Its content is nevertheless modest: exponents and constants are not computed, they depend on the word and on L, and, as the note itself stresses, it says nothing about a gapless continuum without a null projection. It also gives, as a by-product, an envelope-free proof of a weak form of U.

**Comparison.** `stress-flat-audit.md` re-derives the same steps, corrects two link ranges, and adds the caveat about growing word families (now in the ledger wording). It also notes that a₀ does not recover the sharp factor 1/2. Agrees with my reading; I found nothing it missed.

### MH. A missing timelike momentum

**Statement.** Σ = closed joint spectral support. If a future timelike p ∉ Σ then d > ½√(p²), where d = inf(σ(H)∩(0,∞)); sharp; if d = 0 then Σ = V.

**Statement-first attempt.** Additivity + Lorentz invariance + closedness, as written under Q5. Sharpness from the free field (no spectrum with mass in (M,2M)).

**Check.** The cluster/convolution proof of Σ+Σ ⊂ Σ is correct: (1) uses locality to move B_z^♯ across A^♯A_a for large spacelike z; the four-dimensional average ∫ρ(u)U(Ru)du → E({0}) strongly; the uniform bound (2) permits integration against the Schwartz function h; (3) follows; no operator is applied to a spectrally filtered vector. Uniqueness of the vacuum is essential (rank one). The orbit computation and the closedness argument for strictness are correct.

**Substance.** Textbook theorem, adapted to polynomial domains. The note says so itself and claims no priority. Whether any such missing point exists for Yang–Mills is the whole problem, as the ledger states.

## Things the project claims that the proofs do not support

I found no claim in these files that goes beyond what is proved, provided the stated scope is respected. Points a reader could over-read:

1. `stress.md` opening: "reduces the dynamical target to one scalar function per theory". Supported as an implication. It is not a reduction in difficulty: a gap m implies (9) with m, so the hypothesis is equivalent to the conclusion up to the factor two. The same applies to U (d ≤ m_2 ≤ 2d is a two-sided equivalence). STATUS.md line 35 words this correctly ("under the full local translation and coverage hypotheses").
2. The citation "Bros, Messiah and Stora … in its Jost–Lehmann–Dyson domain form as stated in Borchers". Borchers' statement is as quoted. According to the project's own internal review, BMS defer the final identification by admissible hyperboloids to an unpublished reference; I could not check this. The safe citation is Borchers (and Pflug), or the two self-contained proofs in `reviews/`.
3. Everything that connects D, U, C, TF, MH to Yang–Mills (the "input correspondence" paragraphs, the "Wilson target" sections, continuity in the character, the order of the two Wilson limits) depends on the 2026 external construction and was not examined here. Those are class C statements; the abstract implications are class B.
4. The Lean file establishes an inequality, not the lemma. The ledger and the notes say this accurately.

## Scripts run (commands + outputs)

All under `ym/external-review/fable/scripts/M1a/`. Environment: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`, system `python3` with numpy 1.26.4, and `~/.cache/ym-research/ym-venv/bin/python` with mpmath 1.4.1.

### 1. `python3 jld_geometry.py`

```
C1: characterisation of admissible hyperboloids
    mismatches between closed form and brute-force search: 0
    admissible samples: 1216
C2: consequences for admissible hyperboloids
    min over samples of (M-|a|) - (m-2P0) = 6.952e-05  (claim: >= 0)
    max over samples of Re(z-c)^2 - M^2 on W = -2.174e-03  (claim: < 0)
C3: real trace of admissible lower sheets = {q in -V, q^2 >= (m-P0)^2}
    points tested inside / outside the claimed set: 1035 / 1964
    disagreements with numerical search: 0
    top of the claimed set is t = P0-(m-P0) = 2P0-m, so 2P0-m < t < m is free of admissible sheets
C4: strictly spacelike lower boundary (slope 1-eps); m=1, P0=0.3, target 2P0-m = -0.4
    eps=0.1     sup top of admissible lower sheets (on-axis centres) = +0.15677
    eps=0.03    sup top of admissible lower sheets (on-axis centres) = -0.07832
    eps=0.01    sup top of admissible lower sheets (on-axis centres) = -0.21104
    eps=0.003   sup top of admissible lower sheets (on-axis centres) = -0.29580
    eps=0.001   sup top of admissible lower sheets (on-axis centres) = -0.34048
    eps=0.0003  sup top of admissible lower sheets (on-axis centres) = -0.36693
```

(The script was run twice; the first run had only generic sample points in C2 and gave a slack margin of −2.3; I added boundary-tight samples. Output above is the second run. C4 scans centres on the axis only; it converges to −0.4 like √ε, as my hand estimate (m−P*⁰)·2√(2ε) predicts.)

### 2. `python3 free_scalar_numpy.py`

```
A. two-particle amplitude of the canonical stress tensor
   max |P^a A_ab|                      = 2.27e-13
   max |A_00 - (M^2 - w1 w2 - k1.k2)|  = 1.42e-14
   max |A - (-Pi/2 + q q/2)|           = 2.84e-14
   opposite momenta: A_00 = +0.000e+00   (claim 0: total energy annihilates the vacuum)
   equal momenta |k|=0.6534: A_00 = -8.538000e-01, -2|k|^2 = -8.538000e-01, pair mass^2 = 6.760000 (4M^2 = 6.760000)
   equal momenta |k|=0.0653: A_00 = -8.538000e-03, -2|k|^2 = -8.538000e-03, pair mass^2 = 6.760000 (4M^2 = 6.760000)
   equal momenta |k|=0.0065: A_00 = -8.538000e-05, -2|k|^2 = -8.538000e-05, pair mass^2 = 6.760000 (4M^2 = 6.760000)
B. spin-0 / spin-2 decomposition of the stress spectral matrix (free scalar pair states)
   s=  1.9602 rapidity=0.0: max rel. deviation over all 256 components = 6.47e-15;  M_0000/(|k|^4 (a'+2b'/3)) = nan
        rest frame: M_1212/(s^2 b'/2) = 1.000000000001   (zero-momentum shear sees only the spin-two coefficient)
   s=  2.5000 rapidity=0.0: max rel. deviation over all 256 components = 5.26e-15;  M_0000/(|k|^4 (a'+2b'/3)) = nan
        rest frame: M_1212/(s^2 b'/2) = 1.000000000000   (zero-momentum shear sees only the spin-two coefficient)
   s=  2.5000 rapidity=0.9: max rel. deviation over all 256 components = 9.61e-16;  M_0000/(|k|^4 (a'+2b'/3)) = 1.000000000000
        curl of time row: <D_12 D_12>/(s|k|^2(k1^2+k2^2) b'/2) = 1.000000000000
   s=  9.0000 rapidity=1.7: max rel. deviation over all 256 components = 2.48e-15;  M_0000/(|k|^4 (a'+2b'/3)) = 1.000000000000
        curl of time row: <D_12 D_12>/(s|k|^2(k1^2+k2^2) b'/2) = 1.000000000000
   s= 40.0000 rapidity=0.3: max rel. deviation over all 256 components = 3.45e-15;  M_0000/(|k|^4 (a'+2b'/3)) = 1.000000000000
        curl of time row: <D_12 D_12>/(s|k|^2(k1^2+k2^2) b'/2) = 1.000000000000
   worst relative deviation: 6.47e-15
   => alpha(ds) ~ sqrt(w)(3-w)^2/36 ds, beta(ds) ~ sqrt(w) w^2/30 ds, both with lower edge s = 4M^2
C. hypothesis (8) on the one-particle component, 1+1 dimensions, M=1
   columns: k', |T1 - T2 - w'G|/|w'G|, |T1 - w'G|/|w'G|, |T2|/|w'G|   (T1 = <k'|T phi|0>, T2 = <k'|phi T|0>)
   plateau half-width L=1.0, g at x0=0   : k'=+0.0  1.484e-01  2.151e-01  6.669e-02
   plateau half-width L=1.0, g at x0=0   : k'=+0.6  1.392e-01  2.096e-01  7.032e-02
   plateau half-width L=1.0, g at x0=0   : k'=-1.7  7.373e-02  1.150e-01  4.129e-02
   plateau half-width L=2.0, g at x0=0   : k'=+0.0  3.830e-03  3.838e-02  3.455e-02
   plateau half-width L=2.0, g at x0=0   : k'=+0.6  3.108e-03  2.407e-02  2.096e-02
   plateau half-width L=2.0, g at x0=0   : k'=-1.7  1.272e-03  2.120e-02  1.993e-02
   plateau half-width L=3.0, g at x0=0   : k'=+0.0  1.416e-05  1.147e-02  1.146e-02
   plateau half-width L=3.0, g at x0=0   : k'=+0.6  9.367e-06  1.449e-04  1.355e-04
   plateau half-width L=3.0, g at x0=0   : k'=-1.7  1.537e-05  7.076e-04  6.923e-04
   plateau half-width L=5.0, g at x0=0   : k'=+0.0  3.283e-11  1.254e-03  1.254e-03
   plateau half-width L=5.0, g at x0=0   : k'=+0.6  3.292e-11  1.062e-03  1.062e-03
   plateau half-width L=5.0, g at x0=0   : k'=-1.7  3.393e-11  1.945e-04  1.945e-04
   L=5.0, f shifted to t0=1.5      : k'=+0.0  2.523e-07  1.693e-03  1.693e-03
   L=5.0, f shifted to t0=1.5      : k'=+0.6  2.166e-07  1.441e-03  1.441e-03
   L=5.0, f shifted to t0=1.5      : k'=-1.7  2.876e-07  3.470e-04  3.473e-04
   control L=3.0, g at the edge x0=3: k'=+0.0  5.000e-01  5.002e-01  2.130e-04   (identity must fail)
   control L=3.0, g at the edge x0=3: k'=+0.6  5.073e-01  5.023e-01  3.562e-02   (identity must fail)
   control L=3.0, g at the edge x0=3: k'=-1.7  5.618e-01  5.458e-01  3.725e-02   (identity must fail)
   control L=3.0, g outside   x0=7 : k'=+0.0  1.000e+00  9.981e-01  1.872e-03   (commutator ~ 0, so ratio ~ 1)
   control L=3.0, g outside   x0=7 : k'=+0.6  1.000e+00  1.001e+00  1.685e-03   (commutator ~ 0, so ratio ~ 1)
   control L=3.0, g outside   x0=7 : k'=-1.7  1.000e+00  9.989e-01  1.087e-03   (commutator ~ 0, so ratio ~ 1)
D. harmonic measures of stress-flat.md section 3 (seen from i in the upper half-plane)
   omega([-1,1]) = 0.500000, omega([5,10]) = 0.031107, delta = 9.677e-04, sigma = delta/4 = 2.419e-04
```

(The two `nan` entries are a 0/0 at zero total momentum where M_0000 vanishes identically; not a failure. Part C uses Gaussian f, g and an erf plateau, so the identity is exact only up to Gaussian tails; the residual decays faster than exponentially in the plateau width while the two individual terms stay at the 10⁻³ level.)

### 3. `~/.cache/ym-research/ym-venv/bin/python -u free_scalar_mpmath.py`

```
E. zero-momentum shear correlator of the free scalar, M = 1
   t= 0.5: x-space 0.0336936340383317  momentum 0.0336936340383317  eq.(2) 0.0336936340383317  rel.diff 0.0, 0.0
   t= 1.0: x-space 0.000677846242115839  momentum 0.000677846242115839  eq.(2) 0.000677846242115844  rel.diff 6.88e-15, 6.88e-15
   t= 3.0: x-space 1.79242418353339e-7  momentum 1.79242418353339e-7  eq.(2) 1.79242418353339e-7  rel.diff 5.44e-16, 1.13e-20
   local decay rate -d log S/dt (edge 2M = 2; threshold density (E-2M)^{5/2} gives 2 + 3.5/t + O(1/t^2)):
   t=   5.0: rate = 2.72351024703   rate - 3.5/t = 2.02351024703
   t=  10.0: rate = 2.35541016785   rate - 3.5/t = 2.00541016785
   t=  20.0: rate = 2.17624918603   rate - 3.5/t = 2.00124918603
   t=  40.0: rate = 2.08779491617   rate - 3.5/t = 2.00029491617
   t=  80.0: rate = 2.04382118999   rate - 3.5/t = 2.00007118999
   t= 320.0: rate = 2.01094181854   rate - 3.5/t = 2.00000431854
F. centred energy-density correlator C(t) at zero spatial separation
   M=1 t= 0.5: Wick 3.56461506197392  spectral 3.56461506197392  rel.diff 9.5e-22  t^6 C = 0.05569711
   M=1 t= 1.0: Wick 0.0105847451032431  spectral 0.0105847451032431  rel.diff 1.25e-21  t^6 C = 0.010584745  decreasing
   M=1 t= 2.0: Wick 1.68423013805994e-5  spectral 1.68423013805994e-5  rel.diff 1.53e-21  t^6 C = 0.0010779073  decreasing
   M=1 t= 4.0: Wick 5.19333365301897e-9  spectral 5.19333365301897e-9  rel.diff 1.05e-18  t^6 C = 2.1271895e-5  decreasing
   M=1 t= 8.0: Wick 3.82479760108141e-14  spectral 3.82479760108141e-14  rel.diff 2.64e-20  t^6 C = 1.0026477e-8  decreasing
   M=0 t=1.0: Wick 0.0153989733820265  spectral 0.0153989733820265  3/(2 pi^4 t^8) = 0.0153989733820265
   M=0 t=3.0: Wick 2.3470466974587e-6  spectral 2.3470466974587e-6  3/(2 pi^4 t^8) = 2.3470466974587e-6
   linear improvement on the massless field: (Laplacian)^2 prop at r=0, t=2: numeric 0.04749425406, 120/(4 pi^2 t^6) = 0.04749430483  (exact t^-6 law, null atom)
G. identities quoted in the notes
   int_z^inf e^-y (y^2-z^2)^(5/2) dy = 86.8359777129159,  15 z^3 K_3(z) = 86.8359777129159
   120 pi int a^2 e^(-a - z^2/4a) da = 545.606539300367,  2 pi 15 z^3 K_3(z) = 545.606539300367
   shell transform (shear.md): k-integral 1.11675456634, subordination integral 1.11675456634, 2 pi sqrt(s) K_1/R 1.11675456634
   sup over a grid of R^6 e^(R sqrt(s)/4) int u^-4 e^(-R^2/8u - s u/2) du = 1872.4095  (claim: bounded; 2*16^3 = 8192 is the hand bound)
H. massless free scalar: S(t) t^5 (spin-two density constant, edge 0)
   t=1.0: x-space S t^5 = 0.00126651479166, eq.(2) S t^5 = 0.00126651479553, closed form 1/(80 pi^2) = 0.00126651479553
   t=4.0: x-space S t^5 = 0.00126651467238, eq.(2) S t^5 = 0.00126651479553, closed form 1/(80 pi^2) = 0.00126651479553
```

Honest history of this script: a first version (30 digits, numerical differentiation of Bessel functions inside the quadrature) produced no output in about seven minutes and I killed it; no result was taken from it. The version in the directory uses closed-form derivatives. Its first complete run exposed two errors of mine in *labels*, not in the project: I had printed 24/(4π²t⁶) (the equal-time value) where the zero-separation value is 120/(4π²t⁶), and 3/(160π²) where the correct closed form is 1/(80π²). Both were corrected by hand calculation and the output above is from the corrected script. The decay-rate block was also changed from a finite difference to an exact ratio of integrals because the finite difference lost accuracy at t ≥ 40. In part H the x-space value at t = 4 differs from the closed form at the 10⁻⁷ level because the radial integral is truncated at r = 120 and the massless integrand has a power tail.

### 4. `python3 -u disc_check.py`

```
1. the four real evaluations and rho_n
   n=0: degree 5, max deviation of the 8 evaluations 2.4e-16, rho_n = 0.125000000000, (2n+1)/(2(2n+4)) = 0.125000000000
   n=1: degree 7, max deviation of the 8 evaluations 2.5e-16, rho_n = 0.250000000000, (2n+1)/(2(2n+4)) = 0.250000000000
   n=2: degree 9, max deviation of the 8 evaluations 2.5e-16, rho_n = 0.312500000000, (2n+1)/(2(2n+4)) = 0.312500000000
   n=3: degree 11, max deviation of the 8 evaluations 2.5e-16, rho_n = 0.350000000000, (2n+1)/(2(2n+4)) = 0.350000000000
   n=4: degree 13, max deviation of the 8 evaluations 2.5e-16, rho_n = 0.375000000000, (2n+1)/(2(2n+4)) = 0.375000000000
   n=5: degree 15, max deviation of the 8 evaluations 2.5e-16, rho_n = 0.392857142857, (2n+1)/(2(2n+4)) = 0.392857142857
   n=6: degree 17, max deviation of the 8 evaluations 2.5e-16, rho_n = 0.406250000000, (2n+1)/(2(2n+4)) = 0.406250000000
   max |g(s)| on |s|<1 sampled: 1.000000000  (must be < 1)
2. boundary of the moving discs stays in tubes or in G (flat upper boundary b = m)
   parameter sets tested: 2337, failures: 0, smallest margin of a real crossing inside G: 2.930e-04
```

(A first, unoptimised version timed out after 300 s without output; the version in the directory precomputes the boundary values. The printed "1.000000000" is a rounding of sampled values such as 1−2·10⁻¹² at grid points adjacent to s = ±1; g(s) = (3s−s³)/2 is strictly increasing with g(±1) = ±1, so |g| < 1 on |s| < 1 exactly. The test skips parameter sets that would need n > 6.)

## Coverage limits

- Not examined: the "Input correspondence" paragraphs (matching of hypotheses to the November 2026 Lean definitions, Wick signs, the `implements` law, coverage and injectivity), the "actual Wilson target" / "exact target on the Wilson witnesses" sections, `proofs/window.md`, and anything about whether the external construction exists. Every Yang–Mills-facing use of these results is therefore unassessed here.
- The BMS paper itself was not opened; only an abstract paraphrase through a fetch tool. Borchers (1985) was read in a local text extract of a scan (OCR quality is poor in places; the passages I quote are legible).
- `CausalStrip.lean` was read, not built.
- TF: the uniformity of polynomial bounds under Lorentz transformations of words (stress-flat §3, fifth paragraph) was accepted on inspection. §6 was checked algebraically only; its three hypotheses were not assessed.
- Internal reviews `shear-ward.md`, `reviews/stress-power.md` and `momentum-audit.md` were read only in their opening sections; the additional results they announce (a three-point Ward test, a boost derivation, a weaker retained test) were not audited.
- The numerical checks are on free fields only (massive and massless scalar). They test formulas, normalisations, signs and sharpness, not the general theorems.
- Prior-art remarks are from memory and marked as such; no literature search was done beyond the BMS abstract.
