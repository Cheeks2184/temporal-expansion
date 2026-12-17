# Track L1 (axiomatic-QFT results D, U, MH, C, TF, N, B, R/S/M): literature and novelty

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e`. Reviewer: Claude (Fable 5.2), one session, 17 December 2026. Nothing outside `ym/external-review/fable/` was modified, no git state was changed.

Statements were taken from `ym/proofs/stress.md`, `shear.md`, `stress-power.md`, `finite-stress.md`, `sphere.md`, `window.md`, `ym/reviews/stress-flat.md`, `ym/reviews/momentum-hole.md` (statement sections and "literature boundary" sections only) and from the summary tables of `work/M1a-stress.md` and `work/M1b-obstruction-bootstrap.md`. This track does not assess correctness.

**Reading conventions.** VERIFIED-OPENED means I opened the full text in this session and read the passage cited. ABSTRACT-ONLY means I saw only the abstract (INSPIRE, arXiv or Zenodo record). SECONDARY means the statement is quoted from another source that I did open. Anything recalled from training and not opened is confined to "Unverified leads".

**The single most important finding.** An arXiv preprint dated three days before the project's stress-tensor notes, K. Xu, *The Chiral Ring and the Mass Gap in Four-Dimensional Super Yang–Mills Theory*, arXiv:2612.20720v1 (13 December 2026; its text "was written entirely by GPT", acknowledging GPT-6.3), contains the same architecture as U and the last step of D: a compactly smeared curl of the stress tensor that reproduces the translation generators on local fields, the observation that this curl annihilates all null-orbit amplitudes, and the conclusion "a spectral gap in the entire vacuum sector" from the translation Ward identity. The project's notes do not cite it (`grep` for `2612.20720`, "chiral ring", "Xu" in `ym/` returns nothing). In this repository the files `stress.md`, `shear.md`, `stress-power.md`, `sphere.md` and their reviews were first committed on 16 December 2026 between 18:03 and 23:04 −0600 (`git log --diff-filter=A`); I cannot exclude earlier unrecorded work. The project's D differs in one substantive respect, described below. I have no means of telling whether the two share a source; both are GPT-6.3 products.

## Summary table

| Result (ledger ID) | Closest prior work (verified) | What prior work proves | What remains new | Novelty class | Confidence |
| --- | --- | --- | --- | --- | --- |
| **D** stress hole (0,m) in T_00 Ω ⇒ no spectrum in (0,m/2) | Ezawa–Swieca 1967 (DESY 66/38); Borchers 2002, Thm 4.1; Xu 2026 (arXiv:2612.20720) §6; Karateev 2020 eq. (6.11); Dybalski 2010, Thm 6.3 | JLD applied to ⟨Ω,[j_0(x),A]Ω⟩ for a conserved current (Goldstone); JLD/edge-of-the-wedge on mixed matrix elements giving "no gap larger than 2m_1"; stress-curl Ward identity ⇒ gap in the whole vacuum sector under a hole in **all** low-energy matrix elements; form-factor normalization F(0) = −2m² | The vacuum-channel-only hypothesis (9) combined with the JLD "crossing" step to reach arbitrary low-energy bras, with the sharp constant 1/2, and no particle assumption. I found no statement of this implication | Potentially novel result | medium |
| **U** shear edge d ≤ m_2 ≤ 2d | Xu 2026 §6, App. D.1, E.1; Karateev 2020 (6.11), KKP 2019 (2.122) | Curl of T as a local translation generator that kills null-orbit and trace amplitudes; spin-two two-particle form factor normalized to −2m² at s = 0 | D's JLD step applied to that curl; the two-sided inequality for the zero-momentum T_12 correlator | Incremental extension (of D, using a construction that appears in Xu 2026) | medium |
| **MH** missing timelike point of mass M ⇒ d > M/2 | Borchers 2002 eq. (1.1) citing Wightman 1964; Bachmann–Dybalski–Naaijkens 2016, Prop. 5.3 citing Haag Thm 5.4.1; Borchers 1985, Thm IV.1 | S + S ⊂ S in a vacuum representation; Lorentz invariance of the support of the spectrum | Only the handling of unbounded Wightman fields in the cluster proof of additivity | Immediate corollary of known mathematics | high |
| **C** t⁶C(t) nonincreasing | Cappelli–Friedan–Latorre 1991 (abstract); Karateev 2020 §§3, 5 | Positive spin-0 and spin-2 spectral densities for ⟨TT⟩ | The specific monotone quantity and the care at the null orbit; I found no statement of it, and it follows from the representation by a one-line scaling | Immediate corollary of known mathematics | medium-high |
| **TF** (stress) nonzero massless projection ⇒ polynomial spin-two weight near zero mass | Borchers 2002, Cor. 4.2 (no hole if m_1 = 0); Xu 2026 App. D.3 (vacuum estimate ⇒ operator bound, by a different mechanism) | Qualitative absence of gaps; a supersymmetric transfer of smallness | The quantitative transfer V_B ≤ C u^{−N} d(u)^η from the stress vacuum measure to all field words, and the resulting power lower bound | Potentially novel result | low-medium (thin search coverage) |
| **N** finite stress panels cannot separate gapless from gapped | Lasserre 2010 (quoting Tchakaloff); Kane 2011 (quoting Seymour–Zaslavsky 1984); Caron-Huot–Pokraka–Zahraee 2023; Mihajlovic 2026 §58; Detmold et al. 2026 (abstracts) | Finite moment data are matched by other measures; averaging sets exist on path-connected spaces; finite correlator data do not certify a gap | Keeping both sides inside local theories with canonical translation-generating stress tensors and equal species number; the capped-matrix version | Immediate corollary of known mathematics | high |
| **B** sphere Ward bootstrap | Simon 1980 / Lieb 1980 type finite-size criteria (SECONDARY via Duminil-Copin–Tassion); Xu 2026 §6 "From small to zero", App. E.2 | Scale-by-scale inequality plus one small value ⇒ exponential decay; a quadratic translation-Ward iteration for the stress tensor in operator norm | The Euclidean compact-sphere flux form with the normalized three-point moment L(t) and explicit constant | Potentially novel result (conditional, routine) | medium |
| **R/S/M** bounded-time score criterion | Lasserre 2010 Prop. 3.2; Cho–Gabai–Lin–Yeh–Zheng 2025 eq. (80); Mihajlovic 2026 Thm 51.2; Smith 2026 and Wang 2026 (abstracts); Jorgensen–Neeb–Ólafsson 2016 (abstract) | supp μ ⊂ [a,∞) iff all localizing Hankel matrices are PSD; gap as a matrix inequality; "decay on a total family ⇔ gap" | The packaging for Euclidean words in the mixed Wilson limit (time shifts from a bounded accumulating set, phase selection by trains) | Immediate corollary of known mathematics (R core, M); S is a standard density lemma | high |

## Result-by-result

### D. Vacuum spectral hole of the energy density controls the full spectrum up to a factor two

**Neutral restatement.** Wightman-type setting, unique vacuum, translations with spectrum in the closed forward cone. T is a local field (relative to all fields of the cyclic polynomial algebra) with [T(f⊗c),B]Ω = HBΩ for all local words B (f of integral one, c = 1 on a large ball). If the vector-valued distribution T(x)Ω has no spectral weight at energies in (0,m), then spec(H) ∩ (0,m/2) = ∅. The constant is attained by the canonical T_00 of a free massive scalar.

**Alternative vocabularies.**
1. *Goldstone/charge language.* "A local conserved density whose charge is the Hamiltonian; if its vacuum channel has threshold m, the charge cannot act non-trivially on states below m/2." A Goldstone theorem with a non-vacuum bra.
2. *Form-factor/crossing language.* "The forward matrix element ⟨p|T_00|p⟩ is fixed by the energy; by crossing, T creates particle–antiparticle pairs from the vacuum, so the stress-tensor spectral density has support at or below the two-particle threshold of every particle; F(s = 0) = −2m²."
3. *AQFT sector language.* "The mass in any sector is at least half the gap of the vacuum sector, since particle plus antiparticle lie in the vacuum sector"; "no gap larger than 2m_1".
4. *Gravitational language.* "Everything gravitates": universality of the coupling to the energy–momentum tensor, gravitational form factors A(0) = 1.
5. *Lattice language.* "The lightest state in the energy–momentum-tensor channel versus the mass gap; two-glueball threshold."

**Closest sources.**

- H. Ezawa, J. A. Swieca, "Spontaneous breakdown of symmetries and zero-mass states", Commun. Math. Phys. 5 (1967) 330–336, DOI 10.1007/BF01646447; opened as preprint DESY 66/38, <http://www-library.desy.de/preparch/desy/1966/desy66-038.pdf>, pp. 1–6 of the scan. VERIFIED-OPENED. Hypotheses (i)–(iv): conserved current, translations with spectrum in the forward cone and a unique invariant vector, translation covariance, locality; "Nothing is assumed about the transformation of the j_μ(x) under the homogenous Lorentz group". Theorem: lim_{R→∞}⟨Ω,[j_0(f_R,t),A]Ω⟩ = 0 "for all operators A ∈ 𝔄 unless there is particle of zero mass in the theory which is connected to the vacuum state by j_0(x)". Proof: "one can write a Jost-Lehmann-Dyson representation [9] for the commutator" ⟨Ω,[j_0(x,t),A]Ω⟩. Only vacuum expectation values occur. The same introduction summarizes Kastler–Robinson–Swieca (1966): automorphisms connected with locally conserved currents "are always unitarily implementable in a representation in which the energy-momentum spectrum has a gap between the vacuum and a lowest mass hyperboloid" (SECONDARY for KRS).
- H. J. Borchers, "On the Gap in the Spectrum of the Translations", Ann. Henri Poincaré 3 (2002) 1–17, DOI 10.1007/s00023-002-8609-6. VERIFIED-OPENED (abstract, §§1–2, Thm 4.1, Cor. 4.2, references). Abstract: "in a positive energy representation without vacuum vector and with lowest mass m1 there is no gap in the spectrum which is larger than 2m1". Thm 4.1: "Let the spectrum of the translations start at m1, then there is no gap with the width larger than 2m1." Method (§2): matrix elements F⁺(a) = (ψ,BT(a)Aψ) and F⁻(a) = (ψ,T(a)AT(−a)BT(a)ψ) with A, B local and "the spectral support of ψ close to the bottom of the spectrum", followed by edge-of-the-wedge and JLD-type completion. Also quotes a theorem of Borchers 1986: isolated masses m_1 < m_2 < … and a continuum starting at m_c imply 3m_1 ≥ m_c. The project cites this paper as "related in method" (`stress.md`, "Literature boundary").
- H. J. Borchers, "Locality and covariance of the spectrum", Fizika 17 (1985) 289–304, <https://hrcak.srce.hr/file/477001>. VERIFIED-OPENED (introduction, §4 Thm IV.1, references; byte-identical in extracted length to the project's cached copy). Thm IV.1: for the unique minimal representation of translations, "for every projection F ∈ 𝒵(π″) the support of the spectrum of 𝒰(a)·F is invariant under Lorentz transformations". This is the source of the completion theorem the project uses and of the technique.
- K. Xu, "The Chiral Ring and the Mass Gap in Four-Dimensional Super Yang–Mills Theory", arXiv:2612.20720v1 [hep-th], 13 December 2026. VERIFIED-OPENED (§§1–7, App. D.1–D.3, E, references). Conditional paper on N = 1 SYM. Introduction: "Every state of positive energy couples to the stress tensor." Abstract: "We recover the translation generators from this derivative and use their Ward identity to prove a spectral gap in the entire vacuum sector." §6, "States that the stress tensor does not create": from the operator hole (6.6), P_{e/2} D_I P_{e/2} = 0, it takes 0 < d < e/2, lets A be "any product of compactly smeared local fields" and obtains "H P_d AΩ = lim_{R→∞} P_d[L_R^{(0)},A]Ω = 0", hence HP_d = 0 by density. No JLD step is needed there because the hypothesis is a hole in all matrix elements between low-energy states, which in that paper is obtained from supersymmetry (App. D.2–D.3).
- D. Karateev, "Two-point functions and bootstrap applications in quantum field theories", JHEP 02 (2022) 186, arXiv:2012.08538v3. VERIFIED-OPENED (abstract, §5, §6 eqs (6.8)–(6.16), (6.52), App. G). Eq. (6.11): "Due to the fact that the stress-tensor enters the definition of the Poincaré generators, one can derive the following normalization conditions": lim_{s→0} s^{−1}F_(0)(s) = const, lim F_(2)(s) = −2m², lim F_Θ(s) = −2m². After (6.52): "the non-trivial result of such a minimization procedure is guaranteed by the presence of the form factor normalization conditions (6.11)", i.e. the stress-tensor spectral densities on [4m²,∞) cannot vanish. Same normalization in D. Karateev, S. Kuhn, J. Penedones, JHEP 07 (2020) 035, arXiv:1912.08940v3, eqs (2.118)–(2.122) (VERIFIED-OPENED) and M. Correia, J. Penedones, A. Vuignier, JHEP 08 (2023) 108, arXiv:2212.03917, eq. (2.9) (VERIFIED-OPENED). These assume one-particle states, crossing and analyticity of form factors.
- W. Dybalski, "Continuous Spectrum of Automorphism Groups and the Infraparticle Problem", Commun. Math. Phys. 300 (2010) 273, arXiv:0912.2013. VERIFIED-OPENED (introduction, §6). Condition T: a pointlike field T^{00} with ∫d^s x ω(β_x(T^{00}(g))) = ω(H) on states of bounded energy. Thm 6.3: under Conditions L^{(1)} and T, for ω with ω(H) > 0 "all the limit points σ_ω^{(+)} are non-zero". Footnote: "The relevance of the stress-energy tensor to particle aspects was first pointed out in [Bu94]."
- D. Buchholz, "On the manifestations of particles", arXiv:hep-th/9511023. VERIFIED-OPENED (§3). "We conjecture that relation (14) holds in all theories admitting a local stress energy tensor", (14) being ω(P) = ∫dμ(λ)p_λ.
- ABSTRACT-ONLY: J. A. Swieca, Phys. Rev. D 13 (1976) 312 ("A general connection between the existence of charge sectors and the mass spectrum is established in Abelian gauge theories"); D. Buchholz, K. Fredenhagen, Nucl. Phys. B 154 (1979) 226 ("based on a detailed analysis of the momentum-space behavior of form factors in the absence of local charge-carrying fields"); M. Requardt, Commun. Math. Phys. 50 (1976) 259; D. Buchholz, S. Doplicher, R. Longo, J. E. Roberts, Rev. Math. Phys. 4 (1992) 49 (abstract and title page of DESY 92-057); H. J. Borchers, D. Buchholz, Commun. Math. Phys. 97 (1985) 169; G. Morchio, F. Strocchi, DOI 10.1063/1.1623928; J. Bros, H. Epstein, hep-th/0204118; H. B. Meyer, JHEP 01 (2009) 071, arXiv:0808.3151 ("matrix elements of the energy-momentum tensor between glueball states and the vacuum").
- NOT OPENED: J. Łopuszański, "The connection between the energy-momentum tensor and the tensor field in presence of a mass gap", Commun. Math. Phys. 38 (1974) 317–330, DOI 10.1007/BF01607951. Title and bibliographic data from Crossref only; Project Euclid refused automated access and Springer is paywalled. A search-engine summary says it assumes a discrete mass separated from the vacuum and concerns vanishing of charges induced by tensor currents. By title it assumes the gap rather than deriving it. It is the one item in this list whose content I could not check and whose title is closest.

**Side-by-side comparison.**

| | Ezawa–Swieca 1967 | Borchers 2002 | Xu 2026 §6 | Karateev/KKP | Project D |
| --- | --- | --- | --- | --- | --- |
| Density | any conserved local j_μ | none (pure spectrum) | curl of T (plus a current term) | T_μν | T_00 |
| Matrix element | ⟨Ω,[j_0(x),A]Ω⟩ | ⟨ψ,[A(x),B]ψ⟩, ψ at bottom of spectrum | ⟨Φ_d,[L_R,A]Ω⟩ | ⟨0\|T\|p_1p_2⟩ and ⟨p_1\|T\|p_2⟩ | ⟨v,[T(x),B]Ω⟩, v below m/2 |
| Spectral hypothesis | none on j-channel beyond the cone; conclusion is about a δ(κ²) | spectrum starts at m_1, hole (m_2,m_3) | P_{e/2}DP_{e/2} = 0 for all low-energy pairs | stable particle of mass m, crossing, analyticity | P((0,m))T(g)Ω = 0 only |
| Analytic tool | JLD representation | edge of the wedge, JLD, double-cone theorem | none at this step (Fourier support only) | assumed analyticity | JLD envelope (Bros–Messiah–Stora form) |
| Conclusion | charge unbroken unless massless state coupled to j_0 | no hole wider than 2m_1 | HP_d = 0 for d < e/2 | F(0) = −2m², ρ_T ≢ 0 above 4m² | P((0,m/2)) = 0 |
| Factor two | no | yes (2m_1) | no (same e/2 in and out) | yes (4m² threshold) | yes, sharp |

D is therefore not in Ezawa–Swieca (wrong matrix element), not in Borchers (no density, no statement about a particular field's vacuum channel), not in Xu (stronger hypothesis, no crossing), and is the rigorous, particle-free counterpart of the form-factor statement. The proof ingredients are all present in the literature: the JLD completion for a region between two spacelike surfaces (Borchers 1985, quoting Bros–Messiah–Stora), the choice of a bra near the bottom of the spectrum (Borchers 2002), the local-charge manipulation (Ezawa–Swieca), and the final density argument (Xu 2026).

**Answer to the key question.** I found no theorem and no explicit remark in the axiomatic or algebraic literature stating that the vacuum spectral support of a local conserved density that generates translations controls the full spectrum up to a factor two. Only the method exists. The closest rigorous statements are (a) Borchers 2002, Thm 4.1, a factor-two bound on gaps obtained by the same analytic technique but with no reference to any field's vacuum channel; (b) Xu 2026 §6, the same conclusion from the stronger operator-level hole; (c) Dybalski 2010, Thm 6.3, the qualitative statement that T^{00} detects every state of non-zero energy. The closest non-rigorous statement is the normalization F_Θ(0) = F_(2)(0) = −2m² of the stress-tensor two-particle form factor.

**Backward/forward trace.** Backward: Ezawa–Swieca → KRS 1966, Jost–Lehmann 1957, Dyson 1958; Borchers 2002 → Wightman 1964, Borchers 1985/1986/1996, Bros–Messiah–Stora 1961, DHR 1969. Forward (titles inspected, none opened unless listed above): INSPIRE `refersto:recid:50989` (Ezawa–Swieca, 52 records), `refersto:recid:7318` (Buchholz–Fredenhagen 1979, 23), `refersto:recid:840188` (Dybalski 2010, 9), `refersto:recid:1836856` (Karateev 2020, 42); Semantic Scholar citations of Borchers 2002 (17). No title suggested a statement of D.

**2025–2026 and AI-generated literature.** Xu 2026 as above. Not containing a stress-tensor gap criterion (opened or record read): Y. Meurice, arXiv:2612.06189 (TRG roadmap; no stress-tensor content by `grep`); W. Dybalski, A. Stottmeister, Y. Tanimoto, arXiv:2612.00046 (trace-anomaly matching as a renormalization condition, no spectral criterion); the nLab status note of 30 November 2026; A. Mihajlovic, arXiv:2611.11534 (no occurrence of "stress"); Zeng Chunping, hexagonmath.org/2611.00543v1 (stress tensor and Ward identity appear as constructed objects; fetched as a tool summary only); A. T. Smith, Zenodo 10.5281/zenodo.24094978 (decay hypothesis equivalent to a gap); P. Y. Wang, Zenodo 10.5281/zenodo.24648417; Bhattacharjee et al., Zenodo record 24117822. The 2026 arXiv listing `abs:"Yang-Mills" AND abs:"mass gap"` (18 records) has no other candidate.

**Verdict.** Potentially novel result. A specialist would say: new as a stated theorem, routine in method, folklore in physical content; suitable as a lemma or short note. Two cautions for the lead. First, as M1a records, a gap m trivially implies (9) with the same m, so D is an equivalence up to the factor two and not a reduction in difficulty. Second, the earliest public statement I found of "stress-tensor Ward identity ⇒ gap in the whole vacuum sector" is arXiv:2612.20720, three days before the project's first commit of D; any write-up of D or U should cite it and state the difference (vacuum-channel hypothesis, JLD step, factor two).

### U. Zero-momentum shear channel: d ≤ m_2 ≤ 2d

**Neutral restatement.** With a symmetric conserved covariant T_μν implementing all translations locally, the spatially integrated Euclidean correlator of T_12 is the Laplace transform of the spin-two Källén–Lehmann measure; its lower edge m_2 satisfies d ≤ m_2 ≤ 2d.

**Alternative vocabularies.** "Tensor (2⁺⁺) channel threshold versus the mass gap"; "spin-two spectral density ρ_2 of the stress tensor"; "shear viscosity correlator at zero momentum"; "the spin-two gravitational form factor is normalized at zero momentum transfer".

**Closest sources.**
- Xu 2026, VERIFIED-OPENED. Eq. (6.1): D_{αβγ} = Π(∂_αT_{βγ} + c∂_γF_{αβ}) where "The projection Π antisymmetrizes the first two indices and removes the trace"; eq. (6.2): L_R^{(μ)} = ∫d⁴x f_{μI}(x/R)D_I(x) with i[L_R^{(μ)},A] = ∂_μA; "It is unnecessary to invert a derivative at zero momentum." §6: "A null momentum contribution to J_μΩ is longitudinal, and one to T_μνΩ is proportional to p_μp_ν. Both disappear from (6.1)." App. E.1 constructs the test tensor. §6 ends with a boost argument ("any timelike momentum can be boosted to rest. The conclusion is therefore a gap in invariant mass"); `shear.md` also finishes with a boost. This matches the project's section "A local derivative retrieves the generator" (curl of the momentum density, first spatial moment gives P_j, null orbit invisible).
- Karateev 2020 eq. (6.11) and KKP 2019 eq. (2.122), VERIFIED-OPENED: F_(2)(s→0) = −2m² while F_(0)(s) ∼ s. In particle language this is exactly "the spin-two part alone suffices".
- Cappelli–Friedan–Latorre 1991, ABSTRACT-ONLY: "the spectral densities for spin-zero and spin-two intermediate states".
- Meyer 2008, ABSTRACT-ONLY, and S. Caron-Huot, A. Pokraka, Z. Zahraee, arXiv:2309.04472 (VERIFIED-OPENED, abstract and introduction): the stress-tensor spectral density "consists of two" parts "corresponding to spin-0 and spin-2 exchanges"; the paper tests "the notion that its Borel transform is saturated at low energies by the lowest glueball state(s)". My inference from these two sources: in Yang–Mills the expected threshold of the stress channel is a one-glueball mass, so the factor two of D and U is not expected to be saturated there.

**Comparison.** Prior work supplies the tensor decomposition, the curl generator and the physics-level normalization. U adds D's JLD step for that curl and the clean two-sided statement for the one-variable function S(t).

**2025–2026 check.** Xu 2026 only.

**Verdict.** Incremental extension. Given D, a specialist would regard U as a corollary obtained with a device that is already on arXiv.

### MH. A missing timelike point of mass M forces d > M/2

**Neutral restatement.** In a vacuum representation the support Σ of the joint spectrum is a closed, Lorentz-invariant, additive subset of the forward cone. If 0 ≠ k ∈ Σ has mass below M/2, two boosted copies sum to (M,0), so the whole mass-M shell is in Σ.

**Alternative vocabularies.** "Additivity of the energy–momentum spectrum"; "Σ is a semigroup"; "the spectrum fills everything above twice the lowest mass"; "shape of the spectrum".

**Closest sources.**
- Borchers 2002, VERIFIED-OPENED, §1: "If the representation is generated from a vacuum state then Wightman's result [Wi64] implies that the spectrum is an additive set, i.e. it fulfils S + S ⊂ S" ([Wi64] = Wightman, Ann. Inst. Henri Poincaré A 1 (1964) 403–420).
- S. Bachmann, W. Dybalski, P. Naaijkens, Ann. Henri Poincaré 17 (2016) 1737, arXiv:1412.2970v2, VERIFIED-OPENED. Prop. 5.3: "Suppose that q1, q2 ∈ Sp U. Then q1 + q2 ∈ Sp U"; the proof "follows closely the proof from relativistic QFT, see Theorem 5.4.1 of [32]", [32] = Haag, *Local Quantum Physics* (SECONDARY for Haag).
- Borchers 1985, Thm IV.1, VERIFIED-OPENED: Lorentz invariance of the support, including holes.

**Comparison.** MH is S + S ⊂ S plus Lorentz invariance plus closedness. The project says so ("Additivity is classical", "I make no priority claim") and cites Haag and Bachmann–Dybalski–Naaijkens. Its own contribution is a version of the cluster argument that never applies an unbounded field to a spectrally filtered vector; the project reports that it could not find a proof for unbounded fields in Wightman 1964. I did not open Wightman 1964 or Haag.

**Verdict.** Immediate corollary of known mathematics. The unbounded-field proof of additivity is at most a known result with an alternative proof. A specialist: well known to experts.

### C. t⁶C(t) is nonincreasing for the centred energy-density correlator

**Neutral restatement.** In four dimensions a conserved symmetric covariant Hermitian tensor has ⟨TT⟩ spectral matrix Π_abΠ_cd α(ds) + [½(Π_acΠ_bd + Π_adΠ_bc) − ⅓Π_abΠ_cd]β(ds), α, β ≥ 0. Then C(t) = ⟨T_00(0)T_00(te_0)⟩ = 2π∫e^{−tE}B(E)dE with B(E) = ∫(E²−s)_+^{5/2}ρ(ds), so t⁶C(t) = 2π∫e^{−x}(x²−st²)_+^{5/2}ρ(ds)dx is nonincreasing, with limit proportional to the atom at s = 0.

**Alternative vocabularies.** "Källén–Lehmann representation of the stress-tensor two-point function"; "c-function from the spectral density c(μ)"; "the correlator is bounded by, and decays at least as fast as, the massless (dilaton-pole) contribution ∂⁴(1/x²) ∼ x^{−6}"; "complete monotonicity / reflection positivity".

**Closest sources.**
- Cappelli, Friedan, Latorre, "C theorem and spectral representation", Nucl. Phys. B 352 (1991) 616, DOI 10.1016/0550-3213(91)90102-4. ABSTRACT-ONLY (the project-linked scan downloaded truncated and has no text layer). Abstract: the c-theorem "is reformulated by using the spectral representation for the two-point function of the stress tensor"; above two dimensions "There are two candidate c-functions, the spectral densities for spin-zero and spin-two intermediate states. The latter one is ruled out by means of examples."
- Karateev 2020, VERIFIED-OPENED. §5: "in the case of the stress-tensor T^{μν}(x) there are two components of the spectral density, namely the trace part ρ_Θ(s) and the Little group spin two part"; "We will consider only the continuous part of the spectral densities excluding the s = 0 point from the discussion." Abstract: "We re-derive 'c-theorems' in 2d and show the absence of their direct analogs in higher dimensions." No monotone position-space statement of the project's kind (`grep` for "monoton", "decreas").
- Xu 2026 App. D.1, VERIFIED-OPENED, treats the null orbit as the project does: the covariant matrix measure on the punctured cone "has a smooth density relative to invariant cone measure, as follows by averaging its covariance identity with a smooth compactly supported function of integral one on the Lorentz group", and null amplitudes of T are multiples of p ⊗ p and the metric.

**Comparison.** The representation is standard (the project cites both CFL §3 and Karateev §3.1). The monotone statement is the stress-tensor analogue of the elementary fact that a scalar two-point function ∫ρ(ds)Δ_s(x) decays at least like the massless propagator. I did not find it written down; the c-theorem literature looks for dimensionless RG monotones and reports that the two-point function does not supply one above two dimensions, which is a different question.

**Verdict.** Immediate corollary of known mathematics. A specialist: routine; the project's own ledger says "The bound is insufficient."

### TF (stress). A nonzero massless projection forces polynomial spin-two weight near zero mass

**Neutral restatement.** With d(u) = β((0,u²]) and V_B(a,L) = ‖1{0 < H ≤ L, M ≤ a}BΩ‖, for each L there are a_0, C, N, η with V_B(a_0u,L) ≤ Cu^{−N}d(u)^η. Hence if the projection on {H > 0, M = 0} is nonzero, d(u) ≥ cu^K for small u.

**Alternative vocabularies.** "Massless particles couple to the stress tensor with at least power-law soft-pair spectral density"; "the infrared stress-tensor two-point function of a theory with massless states is not flatter than a power (C_T-like lower bound)"; "quantitative Goldstone/charge theorem"; "quantitative unique continuation (two-constants theorem) in place of an exact spectral hole"; "infraparticle spectral regularity".

**Closest sources.**
- Borchers 2002, Cor. 4.2, VERIFIED-OPENED: "assume the spectrum starts at m1 = 0, then there is no gap in the spectrum." Qualitative, no reference to T.
- Xu 2026 App. D.2–D.3, VERIFIED-OPENED: promotes ‖P_E D_I Ω‖ = o(E⁵) to an operator bound B(E) = o(E⁵) ("A uniform form of vacuum separation"). The mechanism is supersymmetry plus locality, not analytic interpolation, and the direction of use is opposite (smallness is derived, then iterated to zero).
- Karateev 2020 excludes the point s = 0 from its discussion (quoted above) and states only the conformal asymptotics of ρ at small s under the assumption of an IR fixed point.

**Comparison.** I found nothing stating a lower bound on the stress-tensor spin-two measure near zero mass from the mere existence of a massless spectral projection, and nothing using a two-constants interpolation to transfer small vacuum weight of a charge density to all local words.

**2025–2026 check.** Nothing beyond Xu 2026.

**Verdict.** Potentially novel result. A specialist would probably call it new and mildly interesting as a quantitative companion to D, with unspecified exponents. My search for this item was thinner than for D (two web queries, two INSPIRE abstract queries, the citation traces above), so confidence is low-medium.

### N. Finite panels of stress correlators cannot separate a gapless from a gapped free theory

**Neutral restatement.** For any finite list of separated Euclidean stress correlator values there are two finite families of free scalars, with canonical total stress and the same number of species, one containing a massless field and one with gap g, that agree exactly on the list; the same holds for all window score matrices of bounded size.

**Alternative vocabularies.** "Truncated moment problem is indeterminate"; "Tchakaloff cubature / averaging sets on a curve"; "spectral reconstruction from Euclidean data is ill-posed"; "a finite-time correlator fit cannot certify a gap".

**Closest sources.**
- J. B. Lasserre, "Bounding the support of a measure from its marginal moments", arXiv:1011.0138, VERIFIED-OPENED: "By Tchakaloff's theorem (see e.g. [1, 8], [7, Theorem B.12]) there exists a measure ν supported on finitely many points … with same moments as μ, up to degree 2d + 1."
- D. M. Kane, "Small Designs for Path Connected Spaces and Path Connected Homogeneous Spaces", arXiv:1112.4900v3, VERIFIED-OPENED (introduction, Thm 4). Quoting Seymour–Zaslavsky 1984: on a path-connected space with a full-support measure and continuous f_j, averaging sets (1/N)Σf_j(p_i) = mean of f_j "necessarily exist". The project's "K copies" step with the inverse function theorem is an argument of this type, and the project cites Kane.
- Caron-Huot, Pokraka, Zahraee, arXiv:2309.04472, VERIFIED-OPENED (introduction): for the stress-tensor two-point function of 3d Yang–Mills, "essentially any low-energy spectral density can be compatible with perturbative asymptotics".
- A. Mihajlovic, arXiv:2611.11534v1 (8 November 2026), VERIFIED-OPENED (§58): "Why a finite-error correlator fit cannot certify the missing gap", a three-level example with C_ε(t) = εe^{−mt} + (1−ε)e^{−Mt}.
- W. Detmold et al., arXiv:2601.22272 and 2601.22273, ABSTRACT-ONLY: Lanczos "residual bounds" need no spectral assumption, tighter "gap bounds" require "an explicit assumption about an energy gap". S. Lawrence, arXiv:2408.11766, ABSTRACT-ONLY: bounds from Euclidean data and positivity are "information-theoretically complete".

**Comparison.** The mathematical content is classical. The project's additions are the insistence that both witnesses be genuine local theories whose stress tensor generates translations, with equal species count, and the simultaneous passing of bounded-size score matrices. The project claims no priority.

**Verdict.** Immediate corollary of known mathematics. A specialist: true, routine, a useful sanity control and not a publishable theorem.

### B. Sphere Ward-identity bootstrap

**Neutral restatement.** With C(r) the signed sum of diagonal stress two-point functions and J the corresponding three-point function with one T_{μ0} on a sphere of radius t, the translation Ward identity gives −C′(2t) = 2π²t³∫_{S³}u·J dω, and C gives −C′(2t) ≥ (3/t)C(2t). If the normalized moment L(t) = ∫|u·J|dω/(C(t)√C(2t)) obeys L(2ⁿt_0) ≤ K2^{kn} for all n, then c_{n+1} ≤ ABⁿc_n² for c_n = C(2ⁿt_0), and q = AB C(t_0) < 1 forces a spectral hole below −log q/(2t_0).

**Alternative vocabularies.** "Finite-size criterion"; "Simon–Lieb / Hammersley inequality"; "renormalization inequality C(2L) ≤ K C(L)²"; "broken Ward identity relating a two-point function to an integrated three-point function with a stress tensor"; "OPE-coefficient bound at comparable distances".

**Closest sources.**
- B. Simon, Commun. Math. Phys. 77 (1980) 111–126 and E. H. Lieb (1980), SECONDARY via H. Duminil-Copin, V. Tassion, arXiv:1502.03050v3 (VERIFIED-OPENED, Lemma 2.7 and its preamble): "The original inequality can be found in [Sim80], see also [Lie80] for an improvement"; Lemma 2.7 is ⟨σ_0σ_z⟩ ≤ Σ_{x∈S,y∉S} tanh(βJ_{xy})⟨σ_0σ_x⟩_S⟨σ_yσ_z⟩. In those results the scale inequality is a theorem of the model; in B it is the hypothesis.
- Xu 2026 §6 "From small to zero" and App. E.2, VERIFIED-OPENED: "Apply (6.2) to A = D_I itself … The estimate is quadratic because the field being translated is the field used to translate it"; iteration b_{n+1} ≤ CL^{12/5}2^{24n/5}b_n^{6/5} + … on a sequence of energy cut-offs, leading to exact vanishing. This is a Minkowski, operator-norm version of the same idea (translate T by T, obtain a superlinear recursion, iterate).

**Comparison.** I found no Euclidean statement of B. The flux identity is the standard integrated Ward identity; the recursion is of finite-size-criterion type; the idea of a quadratic stress-Ward recursion is in Xu 2026.

**Verdict.** Potentially novel result in its formulation; a specialist would call it new but routine, and would note with M1b that the all-scales hypothesis is close to the conclusion.

### R/S/M. Bounded-time positive-definite score tests

**Neutral restatement.** For a vector v with spectral measure μ of H, the form Σc̄_ic_j{qC(h_i+h_j) − (1+q)C(h_i+h_j+τ) + C(h_i+h_j+2τ)} equals ⟨ψ,(e^{−τH}−q)(e^{−τH}−1)ψ⟩ with ψ = Σc_ie^{−h_iH}v. It is nonnegative for all finite lists from an accumulating set of shifts iff μ has no mass in (0,−log q/τ). With a total family of v (S) this is equivalent to a gap; M says the excited spectrum is non-empty.

**Alternative vocabularies.** "Localizing (moment) matrices for g(x) = (x−q)(x−1), x = e^{−τE}"; "Hausdorff/Stieltjes moment conditions"; "positive definite functions on a semigroup, Bernstein–Widder"; "operator inequality H² ≥ γH for the transfer matrix"; "GEVP / Lanczos two-sided bounds"; "exponential decay on a total set ⇔ gap".

**Closest sources.**
- Lasserre, arXiv:1011.0138, VERIFIED-OPENED. Prop. 3.2: "supp μ ⊆ [a,+∞) if and only if H_d(θ_a y) ⪰ 0, ∀d ∈ ℕ", with the remark that this "is well-known and can be found in e.g. Lasserre [7, Theorem 3.2]".
- M. Cho, B. Gabai, H. W. Lin, J. Yeh, Z. Zheng, "Bootstrapping Euclidean two-point correlators", JHEP 08 (2026) 147, arXiv:2511.08560v3, VERIFIED-OPENED (§4.4). Eq. (80): the gap bound as the matrix inequality Ñ(0) ⪰ ΔM̃(0); used for upper bounds.
- Mihajlovic 2026, Thm 51.2 "Gap transfer on a total family", VERIFIED-OPENED (statement, first half). A. T. Smith, Zenodo 10.5281/zenodo.24094978 (9 November 2026), ABSTRACT-ONLY: the decay hypothesis "is equivalent to a positive spectral gap of the Hamiltonian". P. Y. Wang, Zenodo 10.5281/zenodo.24648417 (29 November 2026), ABSTRACT-ONLY: "A common rate … eliminates every spectral projection below that rate on a total set and hence on the whole vacuum orthogonal complement."
- P. Jorgensen, K.-H. Neeb, G. Ólafsson, arXiv:1608.04010, ABSTRACT-ONLY (positive definiteness on intervals, generalizing Bernstein); C. O. Nancarrow, Y. Xin, arXiv:2211.03819, ABSTRACT-ONLY plus `grep` (rigorous bounds on a lattice gap from positivity and equations of motion); M. L. Wagman, arXiv:2406.20009, ABSTRACT-ONLY.

**Comparison.** The project's `window.md` §5 already says "No priority is claimed for the underlying moment problem or the spectral theorem" and cites Lasserre, Jorgensen–Neeb–Ólafsson, Lawrence and Cho et al. Its project-specific parts are the handling of words in the two-step Wilson limit and the phase selection by trains, which depend on the 2026 external construction and are bookkeeping from the literature's point of view.

**Verdict.** Immediate corollary of known mathematics for the criterion (R core) and for M; S is a standard density lemma of Osterwalder–Schrader type. A specialist: well known to experts.

## Search log

All entries 17 December 2026. Helper scripts (run as shown, stored in `ym/external-review/fable/scripts/L1/`): `insp.py` (INSPIRE literature API), `inspurl.py` (INSPIRE record links and abstract), `arx.py` (arXiv API search), `arxabs.py` (arXiv API by id), `oalex.py` (OpenAlex search), `s2.py` (Semantic Scholar search).

| # | Date | Tool/engine | Query or URL | Outcome (hits inspected, relevance, access failures) |
| --- | --- | --- | --- | --- |
| 1 | 2026-12-17 | WebSearch (extended) | energy-momentum tensor vacuum spectral support mass gap theorem "Jost-Lehmann-Dyson" stress tensor "mass gap" half threshold axiomatic quantum field theory | Surfaced Łopuszański 1974 and Kuckert math-ph/0002040; no D-type statement |
| 2 | 2026-12-17 | WebSearch | Ezawa Swieca "Spontaneous breakdown of symmetries and zero-mass states" Jost-Lehmann-Dyson Goldstone theorem proof | Located sources; Schroer review arXiv:0712.0371 |
| 3 | 2026-12-17 | WebSearch | Dybalski "stress-energy tensor" "asymptotic functionals" non-trivial particle content infraparticle | arXiv:0912.2013, opened |
| 4 | 2026-12-17 | WebSearch (extended) | "stress tensor" OR "energy-momentum tensor" "couples to" every particle two-particle form factor normalization … "4m^2" | arXiv:1912.08940, 2012.08538, 2212.03917 opened; 2407.10692, 2312.14960 not opened |
| 5 | 2026-12-17 | WebSearch (extended) | Yang-Mills mass gap criterion "stress tensor" OR "energy-momentum tensor" two-point function spectral gap Wightman axioms theorem 2026 preprint "factor of two" OR "m/2" | Zenodo and preprints.org claims, arXiv:2612.06189, 2309.04472; no stress criterion |
| 6 | 2026-12-17 | WebSearch (extended) | "yang-mills-group" OpenAI-YM continuum Yang-Mills theory Lean 2026 stress tensor mass gap discussion | News coverage only |
| 7 | 2026-12-17 | WebSearch (extended) | viXra OR "ai.vixra" OR preprints.org 2026 Yang-Mills mass gap proof "energy-momentum tensor" correlator "spectral gap" "Ward identity" "two-particle threshold" | **Found Xu, arXiv:2612.20720**; also Zenodo 24117822, hexagonmath 2611.00543, Smith |
| 8 | 2026-12-17 | WebSearch (extended) | "stress-energy tensor" local quantum field theory theorem "spectrum" "vacuum" "every state" … twice lowest mass rigorous | Nothing matching |
| 9 | 2026-12-17 | WebSearch | hexagonmath.org Yang-Mills mass gap AI generated proof 2026 stress tensor | nLab status note (opened), news |
| 10 | 2026-12-17 | WebSearch (extended) | "every state of positive energy couples to the stress tensor" OR "stress tensor couples to every state" OR … | Only arXiv:2612.20720 and 2012.08538 |
| 11 | 2026-12-17 | WebSearch | lattice QCD "energy-momentum tensor" correlator glueball "two-glueball" threshold … | arXiv:0808.3151 (abstract), 2410.02706 (not opened) |
| 12 | 2026-12-17 | WebSearch | Borchers "On the Gap in the Spectrum of the Translations" … preprint | Index entry; paper then obtained from Springer |
| 13 | 2026-12-17 | WebSearch | "additivity of the energy-momentum spectrum" OR "additivity of the spectrum" Wightman fields … Haag II.5 | Pointers only |
| 14 | 2026-12-17 | WebSearch (extended) | massless particles imply stress tensor spin-two spectral density power law infrared lower bound "C_T" … | Nothing matching |
| 15 | 2026-12-17 | WebSearch (extended) | stress tensor Ward identity derivative of two-point function … integrated three-point function over sphere "finite-size criterion" OR "Simon-Lieb" … | JHEP12(2023)186 and others, not opened; nothing matching B |
| 16 | 2026-12-17 | WebSearch | finitely many Euclidean correlator values cannot distinguish gapped from gapless … | arXiv:2611.11534 (opened), 2601.22272/3 (abstracts) |
| 17 | 2026-12-17 | WebSearch | Greenberg "Heisenberg fields which vanish on domains of momentum space" Robinson … | Secondary mentions only |
| 18 | 2026-12-17 | WebSearch | Swieca 1976 "Charge screening and mass spectrum" theorem statement … | Secondary mentions only |
| 19 | 2026-12-17 | WebFetch | projecteuclid.org …/cmp/1103860087.pdf; projecteuclid.org/euclid.cmp/1103840121 | Empty page (bot protection). ACCESS FAILURE |
| 20 | 2026-12-17 | WebFetch | jaswieca.if.uff.br … Swieca_CommMathPhys_5_1967-330.pdf | DNS failure |
| 21 | 2026-12-17 | WebFetch (3-step) | idp.springer.com → link.springer.com/content/pdf/10.1007/s00023-002-8609-6.pdf | PDF obtained, text extracted with `pdftotext`, read |
| 22 | 2026-12-17 | WebFetch (3-step) | same route for 10.1007/BF01607951, BF01609406, BF01773346 | Redirected to article page (paywall). ACCESS FAILURE |
| 23 | 2026-12-17 | WebFetch | research.draconitic.com/paper/etk5525y0yhp9 | HTTP 530; paper then taken from arXiv |
| 24 | 2026-12-17 | WebFetch | hexagonmath.org/2611.00543v1; zenodo.org/records/24117822 | Tool summaries only |
| 25 | 2026-12-17 | curl | arxiv.org/pdf/{1912.08940, 2012.08538, 2212.03917, 2612.06189, 0712.0371, math-ph/0002040, 2309.04472, 0912.2013, hep-th/9511023, 2612.20720v1, 1011.0138, 2511.08560, 2211.03819, 1412.2970, 1112.4900, 1502.03050, 2611.11534, 2612.00046} | All retrieved; `pdftotext -layout`; math-ph/0002040 not read |
| 26 | 2026-12-17 | curl | www-library.desy.de/preparch/desy/1966/desy66-038.pdf; inspirehep.net/files/34eb1db0…; hrcak.srce.hr/file/477001; ncatlab.org/nlab/files/YM-Mass-Gap-Status_2026-11-30.pdf; andrea-cappelli.github.io/…/cfl.pdf | Ezawa–Swieca scan read as images (pp. 1–8); BDLR scan pp. 1–3; Borchers 1985 text; nLab note; CFL download corrupt |
| 27 | 2026-12-17 | curl | archive.org/wayback/available and web.archive.org/cdx for Project Euclid URLs | Snapshot was the bot-block page; CDX "temporarily offline". ACCESS FAILURE |
| 28 | 2026-12-17 | `insp.py` | `title "Spontaneous breakdown of symmetries and zero-mass states"`; `title "Charge screening and mass spectrum"`; `t "energy-momentum tensor" and t "mass gap"` (0 hits); `a Lopuszanski and t "energy-momentum tensor"`; titles of Buchholz–Fredenhagen 1982, Requardt 1976, Borchers–Buchholz 1985, CFL 1991, Buchholz 1994 | Records and abstracts |
| 29 | 2026-12-17 | `insp.py` | `refersto:recid:50989` (52); `refersto:recid:7318` (23); `refersto:recid:840188` (9); `refersto:recid:1836856` (42) | Titles inspected |
| 30 | 2026-12-17 | `insp.py` | `abstracts.value:"energy-momentum tensor" and abstracts.value:"mass gap" and abstracts.value:"spectrum condition"` (0); `…"stress tensor"…"mass gap"…"two-particle"` (1: Karateev); `…"energy-momentum tensor"…"Jost-Lehmann-Dyson"` (0); `…"stress tensor"…"massless"…"spectral density"…"lower bound"` (0) | As stated |
| 31 | 2026-12-17 | `insp.py` | `refersto:arxiv:0912.2013`, `refersto:arxiv:2012.08538 and (…)` | Malformed (returned unrelated recent records); incidentally surfaced arXiv:2612.00046 |
| 32 | 2026-12-17 | `arx.py` | `abs:"stress tensor" AND abs:"mass gap" AND abs:Wightman` (0); `abs:"energy-momentum tensor" AND abs:"mass gap" AND (abs:axiomatic OR abs:Wightman OR abs:"algebraic quantum field theory")` (1: Verch math-ph/9904036, not opened); `all:"Jost-Lehmann-Dyson"` (6); `abs:"stress tensor" AND abs:"mass gap" AND abs:"spectral"` (1); stress/Yang–Mills/mass gap/rigorous (0) | As stated |
| 33 | 2026-12-17 | `arx.py` | `abs:"Yang-Mills" AND abs:"mass gap" AND submittedDate:[202601010000 TO 202612172359]` (18); `ti:"Chiral Ring" AND ti:"Mass Gap"`; `abs:"stress tensor" AND abs:"spectral gap" AND abs:"Ward identity"`; `abs:"stress tensor" AND abs:"spectral gap" AND abs:"vacuum sector"` | Last three return only arXiv:2612.20720 |
| 34 | 2026-12-17 | `oalex.py` | "energy-momentum tensor mass gap spectrum locality Jost-Lehmann-Dyson" (31); "stress tensor two-point function threshold twice lightest mass spectral condition axiomatic" (22); "energy-momentum tensor local charge time translations mass gap vacuum axiomatic quantum field theory Goldstone" (178); "stress tensor Ward identity spectral gap vacuum sector", from 2025 (544) | First page of each inspected; surfaced Smith, Wang, arXiv:2612.00234 (abstract read, unrelated) |
| 35 | 2026-12-17 | Semantic Scholar | paper and citations for DOI 10.1007/s00023-002-8609-6 (OK); three keyword searches via `s2.py` | Keyword searches failed with HTTP 429 |
| 36 | 2026-12-17 | zbMATH API | three `search_string` queries on energy-momentum tensor / mass gap / JLD / Wightman | "No results found"; I am not sure the query syntax was accepted |
| 37 | 2026-12-17 | Crossref, OpenAlex | DOI lookups for 10.1007/BF01607951, BF01773346, BF01609406, BF01208370, s00023-002-8609-6 | Bibliographic data |
| 38 | 2026-12-17 | Zenodo API | records 24094978, 24648417 | Descriptions read |
| 39 | 2026-12-17 | local `grep` | `2612.20720`, "chiral ring", "Kai Xu", "Swieca", "Goldstone", "Ezawa" in `ym/`; "mass gap" in `~/.cache/ym-research/continuum.txt` | Project does not cite Xu; cites KRS, BDL, Morchio–Strocchi, Borchers 2002, Bros–Epstein; external manuscript proposes no criterion |

## Bibliography (verified entries only)

Opened in full text:
- H. Ezawa, J. A. Swieca, Commun. Math. Phys. 5 (1967) 330–336, DOI 10.1007/BF01646447; preprint DESY 66/38, <http://www-library.desy.de/preparch/desy/1966/desy66-038.pdf>.
- H. J. Borchers, Fizika 17 (1985) 289–304, <https://hrcak.srce.hr/file/477001>.
- H. J. Borchers, Ann. Henri Poincaré 3 (2002) 1–17, DOI 10.1007/s00023-002-8609-6.
- W. Dybalski, Commun. Math. Phys. 300 (2010) 273, arXiv:0912.2013.
- D. Buchholz, "On the manifestations of particles", arXiv:hep-th/9511023.
- D. Karateev, JHEP 02 (2022) 186, arXiv:2012.08538.
- D. Karateev, S. Kuhn, J. Penedones, JHEP 07 (2020) 035, arXiv:1912.08940.
- M. Correia, J. Penedones, A. Vuignier, JHEP 08 (2023) 108, arXiv:2212.03917.
- K. Xu, arXiv:2612.20720v1 (13 December 2026).
- S. Bachmann, W. Dybalski, P. Naaijkens, Ann. Henri Poincaré 17 (2016) 1737, arXiv:1412.2970.
- J. B. Lasserre, arXiv:1011.0138.
- D. M. Kane, arXiv:1112.4900.
- M. Cho, B. Gabai, H. W. Lin, J. Yeh, Z. Zheng, JHEP 08 (2026) 147, arXiv:2511.08560.
- S. Caron-Huot, A. Pokraka, Z. Zahraee, arXiv:2309.04472.
- H. Duminil-Copin, V. Tassion, arXiv:1502.03050.
- A. Mihajlovic, arXiv:2611.11534v1.
- W. Dybalski, A. Stottmeister, Y. Tanimoto, arXiv:2612.00046v1.
- Y. Meurice, arXiv:2612.06189v1.
- nLab, "Is the Yang–Mills Millennium Problem solved?", status 30 November 2026, <https://ncatlab.org/nlab/files/YM-Mass-Gap-Status_2026-11-30.pdf>.
- B. Schroer, Eur. Phys. J. H 35 (2010) 53, arXiv:0712.0371 (searched by keyword only).

Abstract or record only:
- A. Cappelli, D. Friedan, J. I. Latorre, Nucl. Phys. B 352 (1991) 616, DOI 10.1016/0550-3213(91)90102-4.
- J. A. Swieca, Phys. Rev. D 13 (1976) 312, DOI 10.1103/PhysRevD.13.312.
- D. Buchholz, K. Fredenhagen, Nucl. Phys. B 154 (1979) 226, DOI 10.1016/0550-3213(79)90512-1.
- M. Requardt, Commun. Math. Phys. 50 (1976) 259, DOI 10.1007/BF01609406.
- H. J. Borchers, D. Buchholz, Commun. Math. Phys. 97 (1985) 169, DOI 10.1007/BF01206185.
- D. Buchholz, S. Doplicher, R. Longo, J. E. Roberts, Rev. Math. Phys. 4 (1992) 49, DOI 10.1142/S0129055X92000157.
- D. Buchholz, K. Fredenhagen, Commun. Math. Phys. 84 (1982) 1, DOI 10.1007/BF01208370.
- G. Morchio, F. Strocchi, DOI 10.1063/1.1623928, arXiv:hep-th/0301111; J. Bros, H. Epstein, arXiv:hep-th/0204118.
- H. B. Meyer, JHEP 01 (2009) 071, arXiv:0808.3151.
- P. Jorgensen, K.-H. Neeb, G. Ólafsson, arXiv:1608.04010; S. Lawrence, arXiv:2408.11766; C. O. Nancarrow, Y. Xin, arXiv:2211.03819; M. L. Wagman, arXiv:2406.20009; W. Detmold et al., arXiv:2601.22272, 2601.22273.
- A. T. Smith, DOI 10.5281/zenodo.24094978; P. Y. Wang, DOI 10.5281/zenodo.24648417.

## Unverified leads

- J. Łopuszański, Commun. Math. Phys. 38 (1974) 317–330, DOI 10.1007/BF01607951. Not opened; see D. Should be read by someone with Project Euclid access.
- D. Kastler, D. W. Robinson, J. A. Swieca, Commun. Math. Phys. 2 (1966) 108–120. Known here only through Ezawa–Swieca's summary.
- Swieca 1976 and Buchholz–Fredenhagen 1979, full texts. The latter's "momentum-space behavior of form factors" between non-vacuum states is the place where a D-like lemma would most plausibly be hiding.
- Buchholz–Fredenhagen 1982 and Fredenhagen, "On the existence of antiparticles", Commun. Math. Phys. 79 (1981) 141 (title from INSPIRE): equality of particle and antiparticle masses and the relation between sector and vacuum spectra. Recalled from training, NOT verified: Doplicher–Haag–Roberts II (1974) additivity for composed sectors, which gives "sector mass ≥ half the vacuum-sector gap".
- Recalled from training, NOT verified: O. W. Greenberg, J. Math. Phys. 3 (1962) 859; D. W. Robinson, Helv. Phys. Acta 35 (1962) 403; G. F. Dell'Antonio, J. Math. Phys. 2 (1961) 759 (a local field whose Fourier transform vanishes on suitable momentum-space domains is a generalized free field, by JLD). A search engine confirmed only that these references exist.
- Recalled from training, NOT verified: Haag, *Local Quantum Physics*, II.5.4; Wightman 1964; Widder's and Bernstein's theorems; Curto–Fialkow; Schmüdgen's and Lasserre's books; Simon 1980 and Lieb 1980 originals; Weinberg–Witten 1980; Meineri–Penedones–Spirig 2023 and Hartman–Mathys 2023–24 (seen as titles in a citation list).
- R. Verch, arXiv:math-ph/9904036 (returned by an arXiv query on energy-momentum tensor and mass gap in the axiomatic setting; not opened).
- JHEP12(2023)186 on broken Ward identities as integrated correlators (search result only), relevant to B's flux identity.
- B. Kuckert, arXiv:math-ph/0002040 (downloaded, not read): a modern statement of the JLD theorem.

## Coverage limits

- Project Euclid blocked automated access, and its Wayback snapshot was the block page. Old Communications in Mathematical Physics papers (KRS 1966, Łopuszański 1974, Requardt 1976, Fredenhagen 1981, Buchholz–Fredenhagen 1982, Borchers–Buchholz 1985, DHR) were therefore not opened. Springer served only Borchers 2002; Physical Review D and Nuclear Physics B papers were not attempted beyond abstracts. I did not attempt to defeat the access controls.
- Books (Haag, Streater–Wightman, Jost, Bogoliubov et al., Strocchi) were not available. A remark equivalent to D in a textbook or lecture note would not have been found by my searches.
- Semantic Scholar keyword search was rate-limited; zbMATH returned nothing and I am not certain its syntax was right; Google Scholar and MathSciNet were not available. No full-text search of the pre-arXiv literature was possible, so the negative result for D rests on title/abstract search, two citation traces and reading of the closest papers.
- Forward citations were inspected by title only.
- For TF and B the search was shallow (a few queries each). For C I did not open Cappelli–Friedan–Latorre.
- viXra, ai.viXra, AIRR and GitHub were reached only through general web search; I did not enumerate them. Of the 2026 self-published manuscripts only those named above were looked at, most by record or tool summary.
- Xu's preprint was read in the sections named; Appendices A–C were not read.
