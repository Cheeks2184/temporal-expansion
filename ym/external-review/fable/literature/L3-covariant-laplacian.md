# Track L3 — random covariant (connection / gauge) Laplacians: literature and novelty

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (branch `research/yang-mills`).
Reviewer: Claude (Fable 5.2), 17 December 2026. All searches were run on that date.

Project statements read for this track: `ym/proofs/covariant-green.md` (all),
`ym/proofs/covariant-tail.md` (all), `ym/reviews/covariant-screening.md` (statement §1 and prior-work §7),
`ym/reviews/covariant-moment-audit.md` (§§4–7), prior-work sections of
`ym/reviews/covariant-green-audit.md`, `covariant-tail-audit.md`, `covariant-tail.md`, ledger rows CG and CT,
and the correctness audit `ym/external-review/fable/work/M6-covariant.md` (all). This track does not
re-examine correctness; it takes the statements as audited in M6.

Verification labels used below. **OPENED-FULL**: I downloaded the full text and read the quoted theorem or
passage (not necessarily the whole paper).
**OPENED-ABSTRACT**: only the abstract or metadata was read (arXiv API, INSPIRE, publisher page, zbMATH).
**SECONDARY**: content known only through a source that I opened and that describes it.
**NOT-VERIFIED**: recalled from training or seen only in a search-engine summary; kept out of the comparison
tables.

Failure to find prior work is evidence of possible novelty, not proof.

## Summary table

| Result (ledger ID) | Closest prior work (verified) | What prior work proves | What remains new | Novelty class | Confidence |
| --- | --- | --- | --- | --- | --- |
| **CG**, bare Wilson: annealed bound (E‖G_U(x,y)‖^p)^(1/p) ≤ C(1+r)^-2 exp[−c r sqrt(log(1+p/β)/p)], any connected compact G, any DLR state or boundary | Scalar analogue: Kosygina–Mountford–Zerner 2011 Thm 1, Mountford–Mourrat 2013, David–Gloria–Mayboroda 2023 Thm 3. Gauge side: Kassel–Lévy Prop. 2.16 and Brydges–Fröhlich–Seiler 1979 (diamagnetic/Kato), Simon–Yaffe 1982 and Garban–Sepúlveda 2021 (perimeter decay of Wilson loops), Erdős–Hasler 2011–12 (2D abelian localization). Physics: Greensite et al. 2005 §V, Iida et al. 2007, Csikor–Fodor–Heitger 1998 | Scalar i.i.d. potential γV: quenched and annealed Lyapunov exponents equal sqrt(2dγE V) as γ→0; annealed L^p Green decay at rate c sqrt(λ)/p. Gauge fields: only ‖G_U‖ ≤ G_0 (no gain); first-moment loop decay for rectangular loops (rate e^(−Cβ) in general, C/(2β) for Villain U(1)); quenched localization for 2D i.i.d. abelian fluxes. Physics: one-loop tadpole mass ∝ g² Z_0, numerical short range of E‖G‖² | A theorem that the norm of the covariant Green kernel is screened on average at length O(sqrt β) in a weakly coupled lattice gauge field: non-abelian (and abelian Wilson-action) case, Gibbsian dependent links, uniform in β ≥ 2, volume, boundary condition and DLR state, all moments, no gauge fixing and no dressing | Potentially novel result | Medium |
| CG, stronger moment length C(sqrt X + (q/log(2+q/X²))^(1/4)) (`reviews/covariant-screening.md`) | David–Gloria–Mayboroda 2023 Thm 3 (rate ∝ 1/p for a scalar potential) | p-dependent annealed rates exist in the scalar case | The two-parameter (β, q) envelope and its claimed optimality for q ≥ β² | Potentially novel result | Medium-low (same search as CG; sharpness part not audited by M6) |
| CG, off-diagonal decay of the gauge projection D G D* | — | — | Nothing beyond CG; polar decomposition is textbook | Immediate corollary of known mathematics (given CG) | High |
| sqrt β is the true order (moment audit §5; M6 numerics) | Csikor–Fodor–Heitger 1998 eqs. (48)–(52); Capitani 2003 eq. (15.110); Lepage–Mackenzie 1993; Iida et al. 2007 | One-loop lattice perturbation theory: additive scalar mass² ∝ g² ∫1/k̂² = g² × 0.15493; numerics show a large induced scalar mass at zero bare mass | A rigorous matching lower bound E‖G‖ ≥ c r^-2 at r ≍ sqrt β (project claims it on periodic limits; not audited) | Known result at the level of physics (non-rigorous); rigorous two-sided order: Potentially novel result | High for the physics precedent; low for the rigorous claim |
| **CT**, upper bound N(s) ≤ exp[−c s^-2 log(1/(βs))] | Nakamura 2000 (AHP) Thms 1–2; Nakamura 2000 (CMP) Thm 1; Ueki 2016 Thm 2 and Prop. 5.1; Mine–Nomura 2017 | Lifshitz exponent d/2 for abelian random magnetic fields: Z² with i.i.d. plaquette fluxes (two-sided, double-log); R^d with bounded or Gaussian φ-mixing fields (upper bound on N only) | d = 4 lattice; matrix-valued links; Gibbsian (DLR-conditional) input instead of independence or uniform mixing; explicit two-parameter dependence with the logarithm; pointwise, non-stationary version | Incremental extension | Medium-high |
| CT, coarse lower bound N(s) ≥ exp[−C s^-2 (β + log(1/s))] | Nakamura 2000 (AHP) §4.1 | Dirichlet box with all fluxes forced small; cost per plaquette log(1/E) | Finite-energy version for Gibbs links | Incremental extension | Medium-high |
| CT, sharp lower bound N(s) ≥ exp[−C s^-2 log(1/(βs))] (stationary bare Wilson) | None found | — | Cost log(1/(βs)) per link uniformly as β → ∞ (axial-gauge partition-function comparison plus a flat-core extension lemma) | Potentially novel result | Medium |
| CT, almost-sure law λ_1^Dir([−R,R]^4) ≍ sqrt(log log R / log R); no gap, no zero mode | Biskup–König 2001 (scalar analogue, abstract only) | For scalar i.i.d. potentials: Lifshitz tails with lower-order corrections and almost-sure asymptotics | Nothing beyond the two tail bounds | Immediate corollary of known mathematics (given the tail bounds; Borel–Cantelli) | Medium-high |
| Coexistence of screening (CG) with spectrum down to 0 (CT) | KMZ 2011; Mountford–Mourrat 2013; David–Gloria–Mayboroda 2023 (remarks after Thm 3) | Same phenomenon for −Δ + V, V ≥ 0 i.i.d. | The gauge-field instance | Known result (as a phenomenon); the instance is new | High |
| Retained-law versions of CG and CT (conditional on the November 2026 external construction) | Not applicable | — | Transfer of the same arguments to a law that did not exist in the literature before 2026 | Unable to determine | — |

## Short answers to the four key questions

**(i) Is annealed exponential decay of a covariant Green function in a weakly coupled random lattice gauge
field proved anywhere, with any decay length?** I found no such theorem, abelian or non-abelian. What exists:
(a) the diamagnetic bound ‖G_U(x,y)‖ ≤ G_0(x,y), which gives no decay beyond the free one; (b) decay of the
*mean* of loop holonomies (Wilson loops) along rectangles, with rate e^(−Cβ) per link in general
(Simon–Yaffe) and C_GFF/(2β) per link for Villain U(1) (Garban–Sepúlveda); (c) quenched localization near
spectral edges for two-dimensional abelian i.i.d. random magnetic fields (Erdős–Hasler), in a setting where
the lattice operator has a deterministic gap at zero energy; (d) deterministic decay of covariant
propagators whose mass comes from block-averaging constraints or a Higgs field (Bałaban; Bałaban–Imbrie–Jaffe;
not opened beyond abstracts); (e) the scalar-potential analogue, which is classical.

**(ii) Is the sqrt β screening length rigorously established anywhere, even as a one-sided bound?** Not
found. It is standard in lattice perturbation theory (one-loop additive scalar mass² proportional to
g² × 0.15493 in lattice units) and visible in simulations, both non-rigorous. The scalar counterpart
(Lyapunov exponent sqrt(2dγ E V) for −Δ + γV) is rigorous and sharp.

**(iii) Are Lifshitz tails known for gauge-field randomness with Gibbsian, non-i.i.d. correlations, and does
the random-magnetic-field literature imply CT for U(1)?** Correlated abelian fields are covered in the
continuum under a uniform (φ-)mixing hypothesis, upper bound only (Nakamura CMP; Ueki). I found nothing for
Gibbs measures defined by DLR specifications and nothing non-abelian. For U(1): in d = 2 the Wilson measure
has independent plaquette fluxes (standard fact, not sourced here), so Nakamura's lattice theorem gives the
double-logarithmic form of CT directly. In d = 4 it does not follow: the lattice theorem needs Z² and
independence (in d ≥ 3 fluxes are tied by the Bianchi identity), the continuum theorems need uniform mixing
and concern a different operator, and none gives the factor log(1/(βs)) or uniformity in β. On mixing: the
weakly coupled 4D U(1) theory is in its deconfined phase (perimeter law; Garban–Sepúlveda Thm 1.2, after
Guth and Fröhlich–Spencer), where correlations are expected to decay polynomially (from memory, not
verified) and I know of no uniform mixing bound.

**(iv) What would remain new?** For CG: the statement itself (annealed, all moments, operator norm, no
dressing), the non-abelian setting, Gibbsian dependent randomness, uniformity in boundary conditions and DLR
state, and the explicit β-dependence. For CT: the d = 4 lattice gauge setting, matrix-valued links, the
conditional small-ball input, the matched logarithm, and the β-uniform sharp lower bound. Not new: the
Lifshitz exponent d/2, the bracketing scheme, the local "energy ≥ flux defect" idea, the diamagnetic
comparison, the random-walk expansion, the order sqrt β as a physical scale, and the coexistence of
screening with a gapless spectrum.

## Result-by-result

### CG — annealed exponential decay of the covariant Green kernel

**Neutral restatement.** Z^4 with unit spacing; a random field of link variables U_e in a connected compact
Lie group G, distributed by any Gibbs measure of the Wilson specification at inverse coupling β ≥ 2 (or in a
finite box with arbitrary boundary links). ρ is a fixed finite-dimensional unitary representation without
invariant vectors. L_U = D*D = 8(I − P_U), with P_U the nearest-neighbour averaging operator with parallel
transport. G_U = L_U^-1 is defined by the absolutely convergent walk series (killed outside a region if
desired). Claim: for all p ≥ 1, (E‖G_U(x,y)‖_op^p)^(1/p) ≤ C(1+|x−y|)^-2 exp[−c|x−y| sqrt(log(1+p/β)/p)],
with C, c depending only on (G, action, ρ). At fixed p the guaranteed decay length is O(sqrt β). L_U has no
spectral gap (CT).

**Alternative vocabularies.**
1. *Random magnetic Schrödinger operators*: annealed Lyapunov exponent, at the bottom of the spectrum, of
   the discrete magnetic Laplacian with a random matrix-valued vector potential; "strict diamagnetic
   inequality on average".
2. *Probability*: a random walk carrying a vector that is multiplied by random unitary holonomies; decay of
   moments of the norm of the resulting matrix-valued Green function; analogue of Brownian motion or random
   walk among soft obstacles (Sznitman, Zerner) with "killing" replaced by interference.
3. *Graph theory / data science*: Green function of the connection (vector-bundle) Laplacian on Z^4 with a
   random O(d)/U(d) connection of small curvature; frustration.
4. *Lattice field theory*: quenched propagator of a colour-charged scalar at the free critical hopping
   parameter; additive (tadpole) mass renormalization; for p = 2 with the Hilbert–Schmidt norm, the quenched
   scalar "meson" correlator E tr[G(x,y)G(x,y)†].
5. *Constructive gauge theory*: random-walk (Symanzik/BFS) expansion of the matter propagator in a
   fluctuating gauge field; perimeter-law self-energy.

**Closest sources.**

1. D. Brydges, J. Fröhlich, E. Seiler, "On the construction of quantized gauge fields. I. General results",
   Ann. Phys. 121 (1979) 227–284, DOI 10.1016/0003-4916(79)90098-8. OPENED-ABSTRACT (INSPIRE record 144848):
   "Diamagnetic inequalities for general lattice gauge theories are proven ... A mass generation mechanism
   is described." Full text not accessible (IHES archive and ScienceDirect returned 403). SECONDARY, via
   Chandra–Chevyrev (item 3): Thm 2.3 is a diamagnetic bound in a general non-abelian setting with periodic
   boundary conditions, Thm 4.1 the abelian case, and Sec. 3 uses "loop expansions and Feynman–Kac formulae".
   I could not check what the "mass generation mechanism" is; the companion abstract (BFS, Nucl. Phys. B 152
   (1979) 521, DOI 10.1016/0550-3213(79)90095-6, OPENED-ABSTRACT) speaks of a Higgs mechanism for the photon,
   i.e. matter giving mass to the gauge field, the opposite direction to CG. The project's internal reviewer
   reports having read §3.1 and "Theorem C"; I could not confirm that.
2. A. Kassel, T. Lévy, "Covariant Symanzik identities", arXiv:1607.05201v2 (12 May 2020). OPENED-FULL
   (relevant parts). Thm 3.1 is a covariant Feynman–Kac formula on graphs; Prop. 2.16 ("Discrete Kato's
   lemma") states "σ_h ≥ σ > 0" for the lowest eigenvalue of the bundle Laplacian with boundary. The abstract
   speaks of "holonomies of random paths with respect to an annealed random gauge field". No decay estimate
   beyond Kato, no specific random connection.
3. A. Chandra, I. Chevyrev, "Gauge field marginal of an Abelian Higgs model", arXiv:2207.05443v3 (2 June
   2024). OPENED-FULL (abstract, §3.3, start of §4). Loop expansion valid for non-abelian groups; Cor. 3.34
   (qualitative diamagnetic inequality |Z(M)| ≤ Z(M̃)); Thm 4.6 and Cors. 4.8–4.10 ("quantitative diamagnetic
   inequalities") are Gaussian tail bounds for abelian fields in 2D. About the measure, not Green kernels.
4. B. Simon, L. G. Yaffe, "Rigorous perimeter law upper bound on Wilson loops", Phys. Lett. 115B (1982)
   145–147, DOI 10.1016/0370-2693(82)90815-2. OPENED-FULL (author archive
   `http://www.math.caltech.edu/SimonPapers/153.pdf`). Eq. (14): ⟨W_{l×t}⟩ ≤ (dim χ)(1 − c)^(t+l−2) for
   rectangular loops in "an arbitrary lattice gauge theory", with c a lower bound on a ratio of transfer
   kernels, eq. (12), of the form exp[−const·(ν−1)β dim χ] (numerical factor illegible in my extraction).
   Hypothesis: the infinite-volume state is independent of the order of limits. Method: gauge-invariant
   versus non-invariant transfer-matrix eigenvalues. The rate is exponentially small in β.
5. C. Garban, A. Sepúlveda, "Improved spin-wave estimate for Wilson loops in U(1) lattice gauge theory",
   arXiv:2107.04021v2 (IMRN 2023). OPENED-FULL (abstract, Thms 1.2–1.3). Thm 1.2 (attributed to Guth and
   Fröhlich–Spencer): for large β, |E W_γ| ≥ exp(−c(β)|γ|) uniformly in rectangular loops. Thm 1.3: for
   Villain U(1) on Λ ⊆ Z^4, β ≥ 1, "any loop γ which is sufficiently rectangular":
   |E W_γ| ≤ exp(−(C_GFF/2β)(1 + Cβe^(−2π²β))(|γ| + o(|γ|))).
6. E. Kosygina, T. Mountford, M. Zerner, "Lyapunov exponents of Green's functions for random potentials
   tending to zero", arXiv:0903.4928v2 (PTRF 2011). OPENED-FULL (abstract, Props. A–C, Thm 1). Thm 1: for
   i.i.d. V ≥ 0 with E ln(1+V) < ∞, lim A_{γV}(ℓ)/sqrt γ = lim B_{γV}(ℓ)/sqrt γ = sqrt(2d E[V(0)]) (quenched
   and annealed). Their Theorem C attributes the order sqrt γ to Wei-Min Wang (PTRF 119 (2001) 453–474; Am.
   J. Math. 124 (2002) 851–878; SECONDARY).
7. T. Mountford, J.-C. Mourrat, "Lyapunov exponents of random walks in small random potential: the lower
   bound", arXiv:1206.6568 (CMP, DOI 10.1007/s00220-013-1781-3). OPENED-ABSTRACT: sharp lower bound on the
   annealed exponent without integrability; "can be rephrased in terms of the decay of the averaged Green
   function of the Anderson Hamiltonian −Δ + βV". Companion upper bound: arXiv:1404.7051 (OPENED-ABSTRACT).
8. G. David, A. Gloria, S. Mayboroda, "The landscape function on R^d", arXiv:2307.11182v1 (20 July 2023).
   OPENED-FULL (abstract, Thm 3 and the comments after it). Thm 3: for −Δ + λV with non-negative i.i.d. V,
   E[(∫_Q G_{η,λ}(x, y+y')dy')^p]^(1/p) ≤ C_{λ,p} exp(−(c/p)(sqrt λ ∧ 1)|x−y|), uniformly in η > 0. The
   authors add that the estimates "capture an effect of randomness as opposed to simple spectral gap
   considerations" and that the theorem "is certainly well-known to the experts" although "not stated
   explicitly" in earlier work.
9. L. Erdős, D. Hasler, "Anderson localization for random magnetic Laplacian on Z²", arXiv:1101.2139
   (11 Jan 2011); "Wegner estimate and Anderson localization for random magnetic fields", arXiv:1012.5185;
   "Anderson localization at band edges for random magnetic fields", arXiv:1103.3744. OPENED-FULL
   (abstracts and introductions). Two dimensions, abelian; lattice paper: i.i.d. plaquette fluxes, Wegner
   estimate with bound Cη|Λ|^4, localization near spectral edges, and "the only essential condition on the
   fluxes is that they should be separated away from 0 and π". Remark of mine: under that condition
   Nakamura's Theorem 2 (below) gives a deterministic positive lower bound on the operator, so zero-energy
   decay is trivial there; CG concerns the opposite situation (no gap).
10. J. Greensite, Š. Olejník, M. Polikarpov, S. Syritsyn, V. Zakharov, "Localized eigenmodes of covariant
    Laplacians in the Yang–Mills vacuum", arXiv:hep-lat/0504008v2 (Phys. Rev. D 71 (2005)). OPENED-FULL
    (abstract, §V). Numerical SU(2) study. §V defines K(x−y) = ⟨S_ab(x,y;U) S_ba(y,x;U)⟩, "the quenched
    approximation" to a two-flavour scalar correlator, and argues from localization that "K(x − y) is
    short-range". K is exactly E‖G_U(x,y)‖²_HS with a mass shift. Follow-up: Greensite, Kovalenko, Olejník,
    Polikarpov, Syritsyn, Zakharov, arXiv:hep-lat/0606008 (OPENED-FULL, abstract and §III).
11. H. Iida, H. Suganuma, T. T. Takahashi, "Scalar-quark systems and chimera hadrons in SU(3)_c lattice QCD",
    arXiv:hep-lat/0703019v2 (Phys. Rev. D 75, 114503). OPENED-FULL (abstract, conclusions). Quenched SU(3),
    β = 5.70: hadrons built from scalar quarks "have a large mass even for zero bare scalar-quark mass",
    "due to large quantum corrections by gluons"; the self-energy is cutoff-scale.
12. F. Csikor, Z. Fodor, J. Heitger, "Perturbative and non-perturbative studies of the SU(2)-Higgs model on
    lattices with asymmetric lattice spacings", arXiv:hep-lat/9804026v2 (Phys. Rev. D 58, 094504).
    OPENED-FULL (§II.B). Eqs. (48)–(51): one-loop Higgs self-energy at zero momentum, "independent of the
    gauge chosen", and the critical hopping parameter κ_c as its tree value plus terms proportional to λ and
    to g² J_1(ξ,0); the isotropic case "reproduce[s] the known result of the isotropic SU(2)-Higgs model".
    Their fit (52) gives J_1(1,0) = 0.15493 (my arithmetic).
13. S. Capitani, "Lattice perturbation theory", arXiv:hep-lat/0211036v2 (Phys. Rep. 382 (2003) 113–302).
    OPENED-FULL (eq. (15.110)): ∫ d^4k/(2π)^4 [4 Σ sin²(k_λ/2)]^-1 = Z_0 = 0.15493339, "one of the most basic
    quantities of perturbation theory".
14. G. P. Lepage, P. B. Mackenzie, "On the viability of lattice perturbation theory", arXiv:hep-lat/9209022
    (Phys. Rev. D 48 (1993) 2250). OPENED-ABSTRACT: "a mean-field analysis that explains the large
    renormalizations relating lattice quantities ... to their continuum analogues".
15. A. Maas, "Accessing directly the properties of fundamental scalars in the confinement and Higgs phase",
    arXiv:1007.0729 (Eur. Phys. J. C 71:1548). OPENED-ABSTRACT: gauge-fixed lattice scalar propagators; "the
    scalar's screening mass is larger than the renormalized mass".
16. W. Dybalski, A. Stottmeister, Y. Tanimoto, "Lattice Green functions for pedestrians: Exponential decay",
    Rev. Math. Phys. 36 (2024) 2430005, DOI 10.1142/S0129055X2430005X. OPENED-FULL (first page only):
    exposition of the decay of lattice Green functions in Bałaban's approach via Combes–Thomas and
    Fourier analyticity. A keyword scan of the whole text found "random" only in "random walk expansions".
17. Rigorous gauge–matter works named in the assignment, OPENED-ABSTRACT only: T. Kennedy, C. King, CMP 104
    (1986) 327 (gauge-invariant observable equal to φ(x)φ̄(y) in Landau gauge; symmetry breaking);
    K.-I. Kondo, Prog. Theor. Phys. 74 (1985) 152 ("exponential decay upper bound for the gauge-invariant
    two-point function" in the U(1) gauge–Higgs model); T. Bałaban, J. Imbrie, A. Jaffe, CMP 97 (1985) 299
    (U(1) Higgs, d = 2, 3, mean-field propagators); J. Fröhlich, G. Morchio, F. Strocchi, Nucl. Phys. B 190
    (1981) 553; S. Chatterjee, arXiv:2401.10507 (Higgs-mechanism scaling limit, g = O(ε^(50d)));
    A. Adhikari, S. Cao, arXiv:2202.10375 (finite gauge groups); H. Shen, R. Zhu, X. Zhu, CMP 407 (2026) 27,
    arXiv:2401.13299 (small β and κ). None states a bound on a covariant Green kernel in a weakly coupled
    pure gauge field with a continuous group.

**Side-by-side comparison.**

| | Randomness | Operator, energy | Quantity bounded | Length or rate | Uniformity |
| --- | --- | --- | --- | --- | --- |
| Project CG | Wilson Gibbs links, connected compact G, any DLR state | D*D on Z^4, zero energy (bottom of spectrum, no gap) | L^p norm of ‖G_U(x,y)‖_op, all p ≥ 1 | length ≤ C sqrt β at fixed p; rate sqrt(log(1+p/β)/p) | β ≥ 2, volume, boundary, state |
| Kassel–Lévy Prop. 2.16 (and BFS 1979) | none (any connection) | bundle Laplacian | lowest eigenvalue; kernel domination | no gain over free | deterministic |
| Simon–Yaffe 1982 | any lattice gauge theory, periodic limits | — | mean of rectangular Wilson loop | per-link factor 1 − e^(−Cβ) | needs order-independent limit |
| Garban–Sepúlveda 2021 Thm 1.3 | Villain U(1), Z^4, free or zero boundary | — | mean of nearly rectangular Wilson loop | per-link exponent C_GFF/(2β) | β ≥ 1 |
| KMZ 2011 Thm 1 | i.i.d. scalar V ≥ 0, strength γ | −Δ + γV, zero energy | quenched and annealed exponents | sqrt(2dγ E V), sharp | γ → 0 |
| David–Gloria–Mayboroda 2023 Thm 3 | i.i.d. scalar V ≥ 0 on R^d | −Δ + λV | L^p norm of cell-averaged G | rate c(sqrt λ ∧ 1)/p | all p; constant depends on λ, p |
| Erdős–Hasler 2011 (lattice) | i.i.d. U(1) fluxes on Z², away from 0 and π | magnetic Laplacian near spectral edges | Wegner bound, localization | not a weak-coupling statement | finite boxes |
| Greensite et al. 2005 §V | SU(2) Monte Carlo ensembles | covariant Laplacian + m_0² | E‖G‖²_HS, numerically and heuristically | "short range" | none (numerical) |

Three observations follow from the comparison.

* *The quantity.* For a gauge-invariant measure E G_U(x,y) = 0 for x ≠ y (integrate over the gauge
  transformation at x; Greensite et al. make the same remark). The meaningful annealed objects are dressed
  means, such as E[G_U(x,y)U(path)] (Fredenhagen–Marcu type) or the Kennedy–King Landau-gauge observable,
  and moments of the norm. The norm dominates every dressed mean, so CG is the strongest of these
  statements. The verified loop-decay theorems (items 4 and 5) bound means only, and only for
  rectangular loops, so they do not yield even the dressed-mean version through the walk expansion.
* *The scale.* The order sqrt β is the mean-field (tadpole) value known from perturbation theory and is the
  exact analogue of sqrt(γ E V) for a weak scalar potential. In the scalar case the sharp constant is a
  theorem; here only the order is obtained and, by the M6 audit, with constants at least 10^9 from the truth.
* *The mechanism.* In Simon–Yaffe the loss per link comes from transfer-matrix eigenvalue ratios. The
  project's loss comes from conditional anti-concentration of several loop holonomies sharing a base point,
  derived from a lower bound on the Hessian of the log-density, followed by a norm loss on return steps. I
  found no earlier use of this device for gauge fields. Conditional regularity as a replacement for
  independence is standard in random-operator theory (lead: von Dreifus–Klein 1991, bibliographic data
  verified, content NOT-VERIFIED).

*Reviewer's own assessment, not a literature fact.* For Villain U(1) the spin-wave decoupling into a
Gaussian part and a gas of defects (Garban–Sepúlveda abstract and Prop. 5.2; I read the statement only in
part) should give E|G(x,y)|² ≤ a sum over pairs of walks weighted by exp(−c‖j_1 − j_2‖²/β), from which a
sqrt β length for even moments looks like a short exercise. For the
abelian i.i.d. case, Nakamura's inequality H ≥ W_B combined with the Agmon positivity method of
David–Gloria–Mayboroda is another plausible route. Neither is written down anywhere I could find, and
neither covers the Wilson action in d = 4, non-abelian groups, arbitrary boundary conditions or odd moments.

**Backward and forward citation trace.**

* Backward from the project's own citations: Kassel–Lévy cite BFS 1979 for the discrete Feynman–Kac
  formula ("can also be found, in a different guise ... in earlier works of Brydges, Fröhlich, and Seiler");
  KMZ cite Zerner (Ann. Appl. Probab. 8 (1998) 246–280), Flury (Ann. Probab. 36 (2008) 1528–1583), Wang and
  Sznitman's monograph. None of these concerns gauge fields.
* Forward from Simon–Yaffe (INSPIRE `refersto:recid:11937`, 19 records, all titles inspected): Evertz–Jansen–
  Kastrup 1987, Borgs 1987, Bali 2000, Chatterjee 2020, Forsström–Lenells–Viklund 2021, Garban–Sepúlveda 2021
  and unrelated 2026 papers. None on covariant Green functions.
* Forward from Greensite et al. 2005 (INSPIRE `refersto:recid:680284`, 38 records, all titles inspected):
  numerical and phenomenological lattice papers (Bruckmann–Ilgenfritz, de Forcrand, Maas, Giordano–Kovács,
  Höllwieser–Knechtli and others). No rigorous result.
* Not done: forward traces from KMZ and David–Gloria–Mayboroda (Semantic Scholar returned 429).

**2025–2026 and AI-generated literature.**

* arXiv API, sorted by date: "covariant Laplacian" 2025–2026 (6 hits: Chakraborty–Mathur–Basak 2610.23207,
  lattice QCD distillation; Tedesco 2607.13228, Gribov horizon; M. Wilson 2511.03532, deterministic SU(2)
  covariant Laplacian on R³, essential spectrum under curvature decay; three unrelated); lattice-gauge ∧
  (Laplacian ∨ Green ∨ random walk) in math.PR/math-ph 2025–2026 (2 hits, unrelated); diamagnetic/Kato ∧
  gauge 2023–2026 (16 hits, none on Green decay). No annealed covariant Green estimate.
* L. Eriksson, GitHub `lluiseriksson/ym-multiscale-rg-gap`, created 30 November 2026, README OPENED-FULL
  (unrefereed; linked to an "AIRR.SCIENCE" archive; proofs not examined). Its "Theorem 3 (Non-Abelian
  Covariant Frustration-Resistance Spectral Gap & Strict Kato 1-Loop Determinant Domination)" claims the
  deterministic bound λ_0(Δ_U^adj) ≥ (1/16) min_x κ_nc(U_{p12(x)}, U_{p13(x)}) on (Z/LZ)^d, d ≥ 3, with an
  explicit SU(2) non-commutativity constant, plus "pointwise operator-norm Kato resolvent domination". The
  companion repository `magnetic-laplacian-frustration-geometry` (created 29 November 2026) claims a "strict
  discrete Kato diamagnetic domination" for abelian graph Laplacians. These overlap with one deterministic
  ingredient of CG (a local holonomy defect, built from more than one loop because a single adjoint holonomy
  has an axis, forces a loss). They contain no probability estimate, no Green decay under the Wilson
  measure and no dependence on β. My inference: under the Wilson measure the minimum over sites tends to
  zero as the torus grows, because nearly commuting plaquette pairs occur somewhere, so the claimed bound is
  consistent with CT and gives no gap in infinite volume.
* D. Bhattacharjee et al., "Lattice Yang–Mills at Weak Coupling", Preprints.org, posted 20 November 2026,
  DOI 10.20944/preprints202611.1282.v2 (title page read; keyword scan of the full extracted text): no
  occurrence of "covariant Laplacian", "Lifshitz", "diamagnetic", "anti-concentration", "small ball" or
  "tadpole". Its abstract mentions a bound on "the mean plaquette deficit uniformly over exterior fields",
  which is relevant to ledger row WM, not to this track.
* H. Shen, arXiv:2611.39042 (28 Nov 2026) and A. Mihajlovic, arXiv:2611.11534 (8 Nov 2026): abstract pages
  read through the fetch tool's summary; neither concerns covariant Laplacians.
* PhilArchive NIETEO-12 ("The Definitive Proof of the Four-Dimensional Yang–Mills Mass Gap", said by a search
  summary to use "uniform non-concentration" of Wilson measures): access blocked (403). NOT-VERIFIED.
* Local copy of the external construction the project depends on (`~/.cache/ym-research/continuum.txt`,
  5.2 MB, keyword scan only): no hit for "covariant Laplacian", "Lifshitz", "diamagnetic", "Kato",
  "anti-concentration" or "screening length". CG and CT do not duplicate that manuscript at keyword level.

**Verdict and what a specialist would say.** Potentially novel result. A referee from random operators or
probability would say: new as a theorem, unsurprising as physics. It is the first rigorous "gauge" analogue
I could find of the weak-disorder Lyapunov-exponent bounds of Wang and Kosygina–Mountford–Zerner, at the
level of the order of magnitude only. The technique is a competent combination of standard tools (unitarity
domination, walk expansion, renewal over slabs) with one tidy new lemma (conditional small-ball bound for a
bundle of holonomies with private edges, uniform over exterior links). A lattice field theorist would say:
this is the tadpole mass, known since the 1980s, and the quenched scalar correlator is known numerically to
be short-ranged. Both would add that the constants are unusable and that the estimate concerns an auxiliary
operator. "New but fairly routine; of modest independent interest; publishable as a short note if separated
from mass-gap claims."

### CT — Lifshitz-type tail and absence of a gap

**Neutral restatement.** Same operator and laws. N(s) = d^-1 E tr 1_[0,s](L_U)(0,0). For βs ≤ c_0:
(a) N(s) ≤ exp[−c s^-2 log(1/(βs))] for every Gibbs state and site; (b) for stationary states
N(s) ≥ exp[−C s^-2 (β + log(1/s))], and for stationary bare Wilson states N(s) ≥ exp[−C s^-2 log(1/(βs))];
(c) almost surely the lowest Dirichlet eigenvalue in [−R,R]^4 is of order sqrt(log log R / log R) at fixed β.
Hence inf spec L_U = 0 almost surely, with no zero eigenvector.

**Alternative vocabularies.** Lifshitz (Lifschitz, Lifshits) tail of the integrated density of states at
the fluctuation boundary; random magnetic Schrödinger operator with matrix-valued (non-abelian) vector
potential; random connection Laplacian and its frustration; principal Dirichlet eigenvalue in large boxes
and survival asymptotics (parabolic Anderson model); in lattice QCD, the density of low modes of the
covariant Laplacian and the "lowest eigenvalue λ_0".

**Closest sources.**

1. S. Nakamura, "Lifshitz tail for 2D discrete Schrödinger operator with random magnetic field", Ann. Henri
   Poincaré 1 (2000) 823–835, DOI 10.1007/PL00001016. OPENED-FULL in the preprint version mp_arc 99-420
   (8 November 1999); the journal PDF is behind a login. Model: Z², phases on edges, fluxes B(f) on unit
   squares "identically distributed independent random variables". Assumption A: (1) the flux is not
   identically zero; (2) a power-law condition on μ([−ε,ε]) with exponent a (the inequality sign is not
   legible in my extraction; §4.1 uses it as a lower bound). Thm 1: lim_{E↓0} log(−log k(E))/log E = −1,
   "the right hand side of the statement is −d/2". Thm 2: H ≥ W_B with W_B(x) = Σ_{f∋x}(1 − cos(B(f)/4)).
   Proof: Dirichlet–Neumann bracketing and Simon's large-deviation argument. Reading §4, the proof gives
   exp(−C E^-1 log(1/E)) ≤ k(E) ≤ exp(−c E^-1): a logarithmic gap that the double-log statement hides.
2. S. Nakamura, "Lifshitz tail for Schrödinger operator with random magnetic field", Commun. Math. Phys. 214
   (2000) 565–572, DOI 10.1007/s002200000276. OPENED-FULL in the preprint version mp_arc 99-488. R^d, d ≥ 2;
   B a metrically transitive random closed 2-form, bounded, with a uniform mixing condition
   |E(fg) − E f E g| ≤ φ(dist)‖f‖_∞‖g‖_1 and E∫_{C_0}|B| > 0. Thm 1: limsup_{E↓0} log(−log k(E))/log E ≤ −d/2
   (an upper bound on k only). Introduction: "very few results have been obtained on the Lifshitz tail for
   Schrödinger operator with random magnetic field so far".
3. N. Ueki, "Wegner estimates, Lifshitz tails, and Anderson localization for Gaussian random magnetic
   fields", J. Math. Phys. 57 (2016) 071502 (journal data from zbMATH). OPENED-FULL in the author-hosted
   manuscript `gwgrm1.pdf` (§5). Condition (A3): stationary matrix-valued field on R^d, locally L², closed,
   the same uniform mixing condition, and a non-integer flux through some disc with positive probability.
   Thm 2: lim_{E↓0} log(−log N(E))/log E ≤ −d/2. Prop. 5.1: H^N_L ≥ W(·;r), a potential built from the
   distance of disc fluxes to the integers; proof "the same as that of Theorem 2 in Nakamura". The field is
   a real skew-symmetric matrix of 2-form components, i.e. abelian.
4. T. Mine, Y. Nomura, "Schrödinger operators with random δ magnetic fields", arXiv:1604.01573 (Ann. Henri
   Poincaré, DOI 10.1007/s00023-017-0559-0). OPENED-ABSTRACT: R², random Aharonov–Bohm fluxes; spectrum
   [0,∞); Lifshitz tail via the Laptev–Weidl Hardy inequality; "a lower bound for IDS".
5. F. Ghribi, P. Hislop, F. Klopp, "Localization for Schrödinger operators with random vector potentials",
   arXiv:0708.1774. OPENED-ABSTRACT: Lifshitz tails and localization at internal band edges for Anderson-type
   random vector potentials.
6. F. Klopp, S. Nakamura, F. Nakano, Y. Nomura, "Anderson localization for 2D discrete Schrödinger operators
   with random magnetic fields", Ann. Henri Poincaré 4 (2003) 795–811 (zbMATH). SECONDARY (Erdős–Hasler
   1101.2139): valid when "in a fixed domino tiling of Z² the flux on each domino is deterministically zero".
7. L. Erdős, "Lifschitz tail in a magnetic field: coexistence of classical and quantum behavior in the
   borderline case", arXiv:math-ph/0003023 (PTRF 121 (2001) 219–236). OPENED-ABSTRACT: "a homogeneous
   magnetic field and Poissonian impurities". The randomness is a scalar potential; the magnetic field is
   constant. The same holds, by title and zbMATH listing only, for Erdős PTRF 112 (1998), Klopp–Raikov 2006,
   Leschke–Warzel and Hupfer–Leschke–Warzel. These are not gauge-field randomness.
8. H. Boumaza, H. Najar, "Lifshitz tails for matrix-valued Anderson models", arXiv:1111.3121.
   OPENED-ABSTRACT: continuum operator on L²(R^d)⊗C^D with matrix-valued *potential*; exponent −d/2,
   "independent of D". O. Feldheim, S. Sodin, "The umpteen operator and its Lifshitz tails",
   arXiv:2010.01552. OPENED-ABSTRACT: an operator from a random representation of the infinite symmetric
   group; Lifshitz tails for d ≥ 2. Neither is a random connection.
9. M. Biskup, W. König, "Long-time tails in the parabolic Anderson model with bounded potential",
   arXiv:math-ph/0004014 (Ann. Probab. 29 (2001) 636–682). OPENED-ABSTRACT: i.i.d. scalar potential; moment
   and almost-sure asymptotics; "the Lifshitz exponent ranges from d/2 to ∞; the power law is typically
   accompanied by lower-order corrections".
10. A. Bandeira, A. Singer, D. Spielman, "A Cheeger inequality for the graph connection Laplacian",
    arXiv:1204.3873v2. OPENED-FULL (Thm 2.2): for ρ: E → O(d), λ_1(L_1) ≤ η*_G ≤ sqrt(10 λ_1(L_1)), with η*
    the partial frustration constant. Deterministic, any graph.
11. Greensite et al. 2006, arXiv:hep-lat/0606008. OPENED-FULL (§III): numerical fit ρ(λ) = κ(λ − λ_0)^α for
    the adjoint covariant Laplacian with α = 2 and a finite-volume threshold λ_0; abstract: "the interval
    between the lowest eigenvalue and the mobility edge tends to infinity in the continuum limit".
12. Physics, abelian: R. Mazzarello, S. Kettemann, B. Kramer, "Tails of the density of states in a random
    magnetic field", arXiv:cond-mat/0412517 (Phys. Rev. B 71, 193302). OPENED-ABSTRACT: optimum-fluctuation
    method, non-zero mean field. Physics, non-abelian: A. Altland, B. Simons, "Field theory of the random
    flux model", arXiv:cond-mat/9811134, and I. Ichinose, arXiv:cond-mat/0107447. OPENED-ABSTRACT: "maximally
    random link disorder" and Dirac fermions in non-abelian random gauge potentials; band-centre physics,
    not the band edge at weak disorder.

**Side-by-side comparison.**

| | Space, group | Law of the field | Conclusion | Sides | Extra |
| --- | --- | --- | --- | --- | --- |
| Project CT | Z^4, connected compact Lie G, unitary ρ without invariants | Wilson Gibbs measure, any DLR state for (a); stationary for (b) | −log N(s) ≍ s^-2 log(1/(βs)) for βs ≤ c_0 | both | uniform in β; pointwise version; almost-sure box law |
| Nakamura AHP 2000 | Z², U(1) | i.i.d. plaquette fluxes, power-law small ball | log(−log k(E))/log E → −1 = −d/2 | both, double-log | H ≥ W_B |
| Nakamura CMP 2000 | R^d, d ≥ 2, U(1) | stationary bounded 2-form, uniform mixing | limsup ≤ −d/2 | upper bound on k | continuum AHS-type estimate |
| Ueki 2016 | R^d, U(1) | stationary, possibly Gaussian, uniform mixing | lim ≤ −d/2 | upper bound on N | removes boundedness |
| Mine–Nomura 2017 | R², U(1) | random δ fluxes | Lifshitz tail and a lower bound | both | Hardy inequality |
| Boumaza–Najar 2015 | R^d ⊗ C^D | matrix-valued alloy potential | exponent −d/2 | both | not a connection |
| Bandeira–Singer–Spielman 2012 | any graph, O(d) | deterministic | λ_1 ≍ frustration (up to a square) | — | local-energy analogue |

Reading of the comparison:

* The exponent s^(−d/2) = s^-2, the Neumann/Dirichlet bracketing, the passage to |u| (magnetic Poincaré) and
  the use of a local inequality "energy ≥ flux defect" are Nakamura's scheme. The project's proof file
  cites Ueki for precedent; its internal reviews cite Nakamura and Klopp–Nakamura–Nakano–Nomura. This is
  fair but understated: the upper bound in CT is that scheme with three substitutions.
* The substitutions are: (1) flux → holonomy defect B_z = min_v Σ_i |(ρ(H_i) − I)v|² over several loops,
  needed because a single non-abelian holonomy can fix a vector; (2) independence or uniform mixing →
  conditional small-ball bounds given all other links, the natural hypothesis for a Gibbs field and one
  that holds in the massless (Coulomb) regime where uniform mixing is unavailable; (3) a fixed threshold →
  a threshold proportional to s, which is what produces log(1/(βs)) and matches the lower bound.
* Substitution (3) is routine in the scalar theory ("lower-order corrections", Biskup–König); in the
  magnetic literature I opened, the logarithmic gap is left open (Nakamura AHP §4).
* The β-uniform sharp lower bound has no counterpart in the sources found. It is specific to gauge fields:
  forcing links near a pure gauge naively costs β per link, and the proof recovers log(1/(βs)) by a
  partition-function comparison in an axial gauge and a flat-core extension lemma. The M6 audit attributes
  the averaging idea to Federer–Fleming or Hardt–Lin; that attribution is from memory and NOT-VERIFIED.
* The almost-sure law (c) follows from (a) and (b) by Borel–Cantelli along dyadic boxes, as in the scalar
  theory. Its unusual form sqrt(log log R / log R) is only the inversion of R^4 exp(−s^-2 log(1/s)) ≈ 1.
* The numerical literature (Greensite et al. 2006) fits a power-law density above a positive finite-volume
  threshold λ_0. CT says that in infinite volume there is no threshold, only an exponentially thin tail
  that simulations cannot resolve. That reinterpretation appears to be new as a statement, though any
  expert on Lifshitz tails would predict it.

**Is there any non-abelian analogue?** I found no theorem on Lifshitz tails, the density of states or
Green decay for a random non-abelian connection Laplacian. The nearest items are matrix-valued potentials
(Boumaza–Najar), a representation-theoretic operator (Feldheim–Sodin), deterministic frustration bounds
(Bandeira–Singer–Spielman; M. Wilson 2025 for R³; the unrefereed Eriksson README of November 2026), numerics
(Greensite et al.), and physics of maximally random non-abelian flux (Altland–Simons; Ichinose).

**Backward and forward citation trace.**

* Backward: Nakamura AHP relies on Simon (J. Stat. Phys. 38 (1985) 65–76), Higuchi–Shirai and Sunada (as
  cited in the preprint), and cites Ueki's Gaussian paper (Ann. Henri Poincaré 1 (2000) 473–498, zbMATH).
  Nakamura CMP and Ueki 2016 rely on Kirsch–Martinelli, "Large deviations and Lifshitz singularity of the
  integrated density of states of random Hamiltonians", CMP 89 (1983) 27–40 (Theorem 4, as quoted by Ueki).
* Forward from Nakamura AHP (Semantic Scholar citations endpoint, 31 records, all titles inspected):
  Klopp–Nakamura (random vector potential, random hopping), Klopp–Nakamura–Nakano(–Nomura), Ghribi 2007,
  Ghribi–Hislop–Klopp 2007, Mine–Nomura, Erdős–Hasler (three papers), Hasler–Luckett 2013, Veselić and
  Kirsch–Metzger surveys, Mazzarello–Kettemann–Kramer, Morin–Mouzard 2021 (2D white-noise magnetic field,
  arXiv:2101.05020, Weyl law), and unrelated items. No lattice result in d ≥ 3, none non-abelian, none for
  Gibbs fields.
* zbMATH open API: "Lifshitz tail random magnetic field" (7 records) and "random magnetic field integrated
  density of states" (30 records) list only abelian fields or scalar randomness in a constant field;
  "non-abelian random Schrödinger gauge Lifshitz", "connection Laplacian random unitary lattice spectrum",
  "random gauge field Green function exponential decay lattice" and "covariant Laplacian Yang-Mills random
  spectrum" returned nothing relevant.

**2025–2026 and AI-generated literature.** arXiv "Lifshitz tail(s)" June 2024 – December 2026: 21 hits, all
inspected by title (Shou–Wang–Zhang on graphs and fractals; Kern–Pleschberger on fractional operators;
Emilsdóttir–Monakov "Dynamical Lifshitz tails"; Al Hajjar–Capoferri–Najar–Täufer on waveguides;
Fyodorov–Le Doussal; others unrelated). None on magnetic or gauge randomness. arXiv gauge ∧ (Anderson
localization ∨ Lifshitz ∨ IDS) 2018–2026: 48 hits, first 40 inspected, none relevant. The AI-era items
listed under CG contain no density-of-states statement.

**Verdict and what a specialist would say.** Upper bound and coarse lower bound: Incremental extension of
Nakamura's method (extended in dimension, to matrix-valued links, to Gibbsian conditioning, and by matching
the logarithm). Sharp β-uniform lower bound: Potentially novel result, the one part with a non-routine idea.
Almost-sure box law and absence of a gap: Immediate corollary of known mathematics once the tails are in
hand. A referee would say: "the expected Lifshitz picture, correctly adapted to lattice gauge fields; a
reasonable paper for a mathematical-physics journal in combination with CG, with Nakamura's two papers and
Ueki cited as the method's source". No bearing on the mass gap, as the project itself states.

### Coexistence of screening and gapless spectrum

Known as a phenomenon. For −Δ + γV with V ≥ 0 i.i.d. and 0 in the support, the spectrum starts at 0 and the
zero-energy Green function nevertheless has positive quenched and annealed Lyapunov exponents (KMZ Thm 1;
Mountford–Mourrat). David–Gloria–Mayboroda say explicitly that such estimates "capture an effect of
randomness as opposed to simple spectral gap considerations". The gauge-field instance is new only because
CG and CT are. Novelty class: Known result (phenomenon).

### Retained-law versions

CG and CT are also stated for the "matched retained law" of the November 2026 external construction. No
prior literature can exist for that law. Whether the transfer is new mathematics depends on the validity of
that construction, which other tracks assess. Novelty class: Unable to determine.

## Scripts run

All under `ym/external-review/fable/scripts/L3/`; standard library only; downloads went to the session
scratch directory and were only read as text.

* `arxiv_q.py '<query>' [n]` — arXiv API listing. Example and observed output:
  `python3 -I arxiv_q.py 'all:"covariant Laplacian" AND all:lattice' 30` → "total hits: 8": 2610.23207,
  2211.15627, 2112.04556, hep-lat/0606008, hep-lat/0510097, hep-lat/0504008, hep-lat/9803001, hep-lat/9608041.
* `arxiv_ids.py id1 id2 ...` — metadata and abstracts for given identifiers (used for every OPENED-ABSTRACT
  arXiv entry above).
* `fetch_pdf.sh <name> <url>` with `L3_SCRATCH` set — download plus `pdftotext`/Ghostscript extraction (used
  for every OPENED-FULL entry). Example output line:
  `# kmz  HTTP 200  bytes 261902  type: PDF document, version 1.4, 16 page(s)`.
* Inline `curl` calls to the INSPIRE, Semantic Scholar, Crossref and zbMATH APIs, as logged below.

## Search log

All entries dated 2026-12-17. "WS" = WebSearch tool (std = standard, ext = extended); "arXiv" = export.arxiv.org
API via `arxiv_q.py`; "DL" = direct download with `fetch_pdf.sh`.

| # | Tool | Query or URL | Outcome |
| --- | --- | --- | --- |
| 1 | WS ext | exponential decay covariant Green function random lattice gauge field weak coupling annealed "covariant Laplacian" rigorous | Adhikari–Cao; Bałaban 1983; Dybalski et al.; cond-mat/0112202. No annealed result |
| 2 | WS ext | Lifshitz tail random magnetic field non-abelian OR "SU(2)" OR "Yang-Mills" OR "connection Laplacian" integrated density of states | Erdős 1998; Nakamura CMP; Klopp–Raikov; Kirsch–Metzger survey. Nothing non-abelian |
| 3 | WebFetch | export.arxiv.org API, two queries | Unreliable summaries (0 and 5 hits); replaced by direct API calls |
| 4 | arXiv | all:"covariant Laplacian" AND all:lattice | 8 hits; Greensite et al. (three), van der Sijs (two); rest unrelated |
| 5 | arXiv | abs:"random magnetic" AND abs:Lifshitz | 5 hits; only Ghribi–Hislop–Klopp relevant |
| 6 | arXiv | abs:"random magnetic field" AND (density of states OR Lifshitz OR Lifschitz OR Wegner), math categories | 3 hits: Erdős–Hasler |
| 7 | arXiv | abs:magnetic AND (Lifshitz/Lifschitz/Lifshits tail(s)) | 13 hits; Mine–Nomura, Klopp–Raikov, Leschke–Warzel, Erdős 2000 etc. |
| 8 | arXiv | abs:"random vector potential" | 31 hits, 30 shown; Ghribi–Hislop–Klopp; Ichinose (non-abelian Dirac); rest condensed-matter Dirac physics |
| 9 | arXiv | (connection / vector bundle / magnetic Laplacian) AND random AND (Green OR density of states OR Lifshitz OR localization) | 1 hit, unrelated |
| 10 | WS std | Simon Yaffe "Rigorous perimeter law upper bound on Wilson loops" | Indirect only; then found via rows 30 and 41 |
| 11 | WS std | Brydges Fröhlich Seiler "On the construction of quantized gauge fields. I" diamagnetic random walk | IHES links; abstract fragments |
| 12 | WS std | scalar quark lattice QCD "dynamical mass generation" Iida Suganuma Takahashi | hep-lat/0703019, hep-lat/0612019, 0809.0933 |
| 13 | WS std | Nakamura "Lifshitz tail for 2D discrete Schrödinger operator with random magnetic field" | Springer page; mp_arc 99-420 |
| 14 | WS std | Ueki "Gaussian random magnetic fields" Lifshitz tails Wegner | Author PDF; Osaka J. Math. 45 (2008) |
| 15 | WebFetch | link.springer.com PDFs and pages (PL00001016, BF01214744, chapter 978-1-4684-7571-5_5) | Redirect to login; not read |
| 16 | DL | Ueki gwgrm1.pdf; mp_arc 99-420 and 99-488 (gzipped PostScript); arXiv 1012.5185, 1103.3744, 1101.2139 | All read |
| 17 | WebFetch | faepsv.tugraz.at (Evertz–Jansen–Kastrup 1987) | Connection refused |
| 18 | DL | IHES P_78_237 (BFS I), two URLs; Project Euclid cmp/1103922931 (Bałaban 1983) | 403 "Accès protégé"; bot wall. Not read |
| 19 | DL | arXiv 1607.05201, 0903.4928, hep-lat/0504008, hep-lat/0606008, hep-lat/0703019, 2307.11182, 2107.04021, 1204.3873 | All read (relevant parts) |
| 20 | WS std | lattice scalar gauge one-loop mass counterterm "0.154933" tadpole | Not found directly |
| 21 | WS ext | Lyapunov exponent Green function random magnetic field OR "random vector potential" bottom of spectrum annealed | Mourrat; KMZ. Nothing magnetic |
| 22 | WS ext | Brydges Fröhlich Seiler 1979 "mass generation" random walk Wilson loop two-point function | Abstract only |
| 23 | WS std | "diamagnetic" lattice gauge "mass generation" Seiler random walk expansion | Chandra–Chevyrev 2207.05443 |
| 24 | DL | arXiv 2207.05443 | Read abstract, §3.3, §4 opening |
| 25 | arXiv | gauge field AND Green AND (annealed OR exponential decay), math categories | 0 hits |
| 26 | arXiv | covariant Laplacian, 2025-01-01 to 2026-12-17 | 6 hits (see CG section) |
| 27 | arXiv | Lifshitz tail(s), 2024-06-01 to 2026-12-17 | 21 hits, none magnetic or gauge |
| 28 | arXiv | (diamagnetic OR Kato inequality) AND gauge terms, 2023–2026 | 16 hits, none on Green decay |
| 29 | arXiv | (random holonomy / random connection / random gauge field) AND (Laplacian OR random walk OR Green), 2015–2026 | 10 hits, none relevant |
| 30 | INSPIRE | title "perimeter law" and a Yaffe; refersto:recid:11937 | Record 11937; 19 citing records inspected |
| 31 | INSPIRE | BFS I–III; Bałaban propagators I–II; "Regularity and decay of lattice Green" | BFS abstracts; Bałaban I–II abstracts; 1983 paper not indexed |
| 32 | WS ext | 2026 lattice Yang-Mills "covariant Laplacian" Green function exponential decay Wilson Gibbs "random walk" holonomy | Preprints.org 202611.1282; 2611.39042; 2612.06189; Zenodo items. None matching |
| 33 | WS ext | viXra / ai.vixra / preprints.org 2026 Yang-Mills "gauge-covariant Laplacian" Lifshitz annealed | Zenodo, Preprints.org, hexagonmath 2611.00543. None matching |
| 34 | WS ext | "random magnetic" OR "random gauge" Laplacian "annealed" Green decay "Wilson loop" perimeter "random walk representation" | Fröhlich–Spencer material; nothing matching |
| 35 | WebFetch + pdftotext | preprints.org manuscript download; d-nb.info/1390670554/34 | Bhattacharjee et al. (keyword scan); Dybalski–Stottmeister–Tanimoto (first page) |
| 36 | WebFetch | arxiv.org/abs/2611.39042; arxiv.org/abs/2611.11534 | Abstract summaries; unrelated |
| 37 | Crossref, Semantic Scholar | DOI 10.1007/BF01214744 | No abstract available |
| 38 | Semantic Scholar | citations of DOI 10.1007/PL00001016 | 31 records inspected; second call 429 |
| 39 | INSPIRE | refersto:recid:680284 (Greensite et al. 2005) | 38 records inspected. An earlier attempt with `refersto:arxiv:` syntax returned the whole database and was discarded |
| 40 | DL | arXiv hep-lat/0611034 (de Forcrand) | Read; only a passing mention of Laplacian modes |
| 41 | DL | math.caltech.edu/SimonPapers/153.pdf (after probing numbers 138–158) | Simon–Yaffe read in full |
| 42 | DL | arXiv hep-lat/0211036 (Capitani); hep-lat/9804026 (Csikor et al.) | Eq. (15.110); eqs. (48)–(52) |
| 43 | WS ext | Lifshitz tails "random hopping" OR "random unitary" OR "matrix-valued" OR "non-abelian" hopping lattice | Boumaza–Najar; Feldheim–Sodin; Shou–Wang–Zhang |
| 44 | WS std | Lifshitz tails correlated random potential Gibbs measure DLR mixing | Surveys only; nothing on Gibbs fields |
| 45 | WS std | "quenched" scalar propagator additive mass renormalization "critical hopping parameter" one-loop | Csikor–Fodor–Heitger; Lepage–Mackenzie |
| 46 | WS ext | "anti-concentration" OR "small ball" holonomy "lattice gauge" Wilson measure conditional density | PhilArchive NIETEO-12 (blocked); 2610.09147; 2604.16252 |
| 47 | WS ext | rigorous charged scalar two-point function lattice gauge weak coupling gauge-invariant perimeter self-energy | Kondo 1985; Barata–Fredenhagen 1987; Fredenhagen–Marcu 1983; Forsström 2401.09163 |
| 48 | WS ext | arXiv 2026 "lattice Yang-Mills" covariant / vector bundle / connection Laplacian random Green weak coupling | Eriksson GitHub repository; 2611.11534 |
| 49 | WS ext | arXiv 2025 2026 "random magnetic" Schrödinger / "magnetic Laplacian" lattice Lifshitz higher dimension | Nothing new |
| 50 | curl | raw.githubusercontent.com and api.github.com for the two Eriksson repositories | READMEs read; creation dates 2026-11-29 and 2026-11-30 |
| 51 | arXiv | lattice gauge ∧ (Laplacian ∨ Green ∨ random walk), math.PR/math-ph, 2025–2026 | First attempts 429; later 2 hits, unrelated |
| 52 | arXiv | magnetic ∧ random, math categories, 2023–2026; ti:"Lyapunov exponents of random walks in small random potential"; gauge ∧ (Anderson localization ∨ Lifshitz ∨ IDS) 2018–2026 | 3 unrelated; Mountford–Mourrat (2); 48 hits, 40 shown, none relevant |
| 53 | INSPIRE | BFS "Diamagnetic and critical properties"; Kennedy–King; Bałaban–Imbrie–Jaffe; Fröhlich–Morchio–Strocchi; Shen–Zhu–Zhu; Altshuler–Ioffe | Abstracts read; Altshuler–Ioffe not indexed |
| 54 | WebFetch | academic.oup.com PTP 74 (1985) 152 (Kondo); philarchive.org NIETEO-12v14 | Abstract read; 403 |
| 55 | WS std | Bourgain "random vector potential" Wegner subharmonicity | Paper under the title given in the assignment not located |
| 56 | WS std | Kenyon "Spanning forests and the vector bundle Laplacian" random connection | Deterministic connections only |
| 57 | zbMATH | zbmath.org web interface, three queries | 403 (bot wall) |
| 58 | zbMATH API | ten topic queries (listed in the CT trace), plus von Dreifus–Klein and Ueki lookups | Bibliographic confirmations; no non-abelian or Gibbsian hit |
| 59 | local grep | `~/.cache/ym-research/continuum.txt`, `november.txt`, `october.txt` | No overlapping keywords |

## Bibliography (verified entries only)

Unmarked entries: text downloaded and the passages cited in this report read (not necessarily the whole
paper). [A]: abstract or metadata only.

* Adhikari, A., Cao, S., Correlation decay for finite lattice gauge theories at weak coupling, arXiv:2202.10375. [A]
* Altland, A., Simons, B. D., Field theory of the random flux model, J. Phys. A 32 (1999) L353, arXiv:cond-mat/9811134. [A]
* Bałaban, T., Imbrie, J., Jaffe, A., Renormalization of the Higgs model: minimizers, propagators and the stability of mean field theory, Commun. Math. Phys. 97 (1985) 299, DOI 10.1007/BF01206191. [A]
* Bandeira, A. S., Singer, A., Spielman, D. A., A Cheeger inequality for the graph connection Laplacian, arXiv:1204.3873.
* Bhattacharjee, D., et al., Lattice Yang–Mills at weak coupling, Preprints.org (20 Nov 2026), DOI 10.20944/preprints202611.1282.v2. (title page and keyword scan)
* Biskup, M., König, W., Long-time tails in the parabolic Anderson model with bounded potential, Ann. Probab. 29 (2001) 636–682, arXiv:math-ph/0004014. [A]
* Boumaza, H., Najar, H., Lifshitz tails for matrix-valued Anderson models, arXiv:1111.3121. [A]
* Brydges, D., Fröhlich, J., Seiler, E., On the construction of quantized gauge fields. I. General results, Ann. Phys. 121 (1979) 227–284, DOI 10.1016/0003-4916(79)90098-8. [A; theorem numbers via Chandra–Chevyrev]
* Brydges, D., Fröhlich, J., Seiler, E., Diamagnetic and critical properties of Higgs lattice gauge theories, Nucl. Phys. B 152 (1979) 521, DOI 10.1016/0550-3213(79)90095-6. [A]
* Capitani, S., Lattice perturbation theory, Phys. Rep. 382 (2003) 113–302, arXiv:hep-lat/0211036.
* Chandra, A., Chevyrev, I., Gauge field marginal of an Abelian Higgs model, arXiv:2207.05443.
* Chatterjee, S., A scaling limit of SU(2) lattice Yang–Mills–Higgs theory, Prob. Math. Phys. 7 (2026) 339–381, arXiv:2401.10507. [A]
* Csikor, F., Fodor, Z., Heitger, J., Perturbative and non-perturbative studies of the SU(2)-Higgs model on lattices with asymmetric lattice spacings, Phys. Rev. D 58 (1998) 094504, arXiv:hep-lat/9804026.
* David, G., Gloria, A., Mayboroda, S., The landscape function on R^d, arXiv:2307.11182.
* de Forcrand, Ph., Localization properties of fermions and bosons, arXiv:hep-lat/0611034.
* Dybalski, W., Stottmeister, A., Tanimoto, Y., Lattice Green functions for pedestrians: exponential decay, Rev. Math. Phys. 36 (2024) 2430005, DOI 10.1142/S0129055X2430005X. (first page)
* Erdős, L., Lifschitz tail in a magnetic field: coexistence of classical and quantum behavior in the borderline case, arXiv:math-ph/0003023. [A]
* Erdős, L., Hasler, D., Wegner estimate and Anderson localization for random magnetic fields, arXiv:1012.5185; Anderson localization for random magnetic Laplacian on Z², arXiv:1101.2139; Anderson localization at band edges for random magnetic fields, arXiv:1103.3744.
* Eriksson, L., GitHub repositories `lluiseriksson/ym-multiscale-rg-gap` (created 2026-11-30) and `lluiseriksson/magnetic-laplacian-frustration-geometry` (created 2026-11-29). (README files; unrefereed; proofs not examined)
* Feldheim, O. N., Sodin, S., The umpteen operator and its Lifshitz tails, arXiv:2010.01552. [A]
* Fröhlich, J., Morchio, G., Strocchi, F., Higgs phenomenon without symmetry breaking order parameter, Nucl. Phys. B 190 (1981) 553, DOI 10.1016/0550-3213(81)90448-X. [A]
* Garban, C., Sepúlveda, A., Improved spin-wave estimate for Wilson loops in U(1) lattice gauge theory, arXiv:2107.04021.
* Ghribi, F., Hislop, P. D., Klopp, F., Localization for Schrödinger operators with random vector potentials, arXiv:0708.1774. [A]
* Greensite, J., Olejník, Š., Polikarpov, M. I., Syritsyn, S. N., Zakharov, V. I., Localized eigenmodes of covariant Laplacians in the Yang–Mills vacuum, arXiv:hep-lat/0504008.
* Greensite, J., Kovalenko, A. V., Olejník, Š., Polikarpov, M. I., Syritsyn, S. N., Zakharov, V. I., Peculiarities in the spectrum of the adjoint scalar kinetic operator in Yang–Mills theory, arXiv:hep-lat/0606008.
* Ichinose, I., Lattice Dirac fermions in a non-Abelian random gauge potential, Mod. Phys. Lett. A 17 (2002) 1355, arXiv:cond-mat/0107447. [A]
* Iida, H., Suganuma, H., Takahashi, T. T., Scalar-quark systems and chimera hadrons in SU(3)_c lattice QCD, Phys. Rev. D 75 (2007) 114503, arXiv:hep-lat/0703019.
* Kassel, A., Lévy, T., Covariant Symanzik identities, arXiv:1607.05201.
* Kennedy, T., King, C., Spontaneous symmetry breakdown in the abelian Higgs model, Commun. Math. Phys. 104 (1986) 327, DOI 10.1007/BF01211599. [A]
* Kenyon, R., Spanning forests and the vector bundle Laplacian, Ann. Probab. 39 (2011) 1983–2017, arXiv:1001.4028. [A]
* Kondo, K.-I., Order parameter for charge confinement and phase structures in the lattice U(1) gauge-Higgs model, Prog. Theor. Phys. 74 (1985) 152–169. [A]
* Kosygina, E., Mountford, T. S., Zerner, M. P. W., Lyapunov exponents of Green's functions for random potentials tending to zero, arXiv:0903.4928.
* Lepage, G. P., Mackenzie, P. B., On the viability of lattice perturbation theory, Phys. Rev. D 48 (1993) 2250, arXiv:hep-lat/9209022. [A]
* Maas, A., Accessing directly the properties of fundamental scalars in the confinement and Higgs phase, Eur. Phys. J. C 71 (2011) 1548, arXiv:1007.0729. [A]
* Mazzarello, R., Kettemann, S., Kramer, B., Tails of the density of states in a random magnetic field, Phys. Rev. B 71 (2005) 193302, arXiv:cond-mat/0412517. [A]
* Mine, T., Nomura, Y., Schrödinger operators with random δ magnetic fields, arXiv:1604.01573, DOI 10.1007/s00023-017-0559-0. [A]
* Mountford, T., Mourrat, J.-C., Lyapunov exponents of random walks in small random potential: the lower bound, arXiv:1206.6568, DOI 10.1007/s00220-013-1781-3; the upper bound, arXiv:1404.7051. [A]
* Nakamura, S., Lifshitz tail for 2D discrete Schrödinger operator with random magnetic field, Ann. Henri Poincaré 1 (2000) 823–835, DOI 10.1007/PL00001016. (preprint mp_arc 99-420 read)
* Nakamura, S., Lifshitz tail for Schrödinger operator with random magnetic field, Commun. Math. Phys. 214 (2000) 565–572, DOI 10.1007/s002200000276. (preprint mp_arc 99-488 read)
* Shen, H., Zhu, R., Zhu, X., Langevin dynamics of lattice Yang–Mills–Higgs and applications, Commun. Math. Phys. 407 (2026) 27, arXiv:2401.13299. [A]
* Simon, B., Yaffe, L. G., Rigorous perimeter law upper bound on Wilson loops, Phys. Lett. 115B (1982) 145–147, DOI 10.1016/0370-2693(82)90815-2.
* Ueki, N., Wegner estimates, Lifshitz tails, and Anderson localization for Gaussian random magnetic fields, J. Math. Phys. 57 (2016) 071502. (author-hosted manuscript read: `https://www.math.h.kyoto-u.ac.jp/users/ueki/gwgrm1.pdf`)
* Wilson, M., Curvature decay and the spectrum of the non-Abelian Laplacian on R³, arXiv:2511.03532. [A]

## Unverified leads

Bibliographic data confirmed where stated; content recalled from training or seen only in summaries.

* Bałaban, T., Regularity and decay of lattice Green's functions, Commun. Math. Phys. 89 (1983) 571–597,
  DOI 10.1007/BF01214744 (data from Semantic Scholar and Crossref). Abstract unavailable to me; a search
  summary says it treats covariant Laplacians with external gauge fields uniformly in the lattice spacing.
  Also Propagators and renormalization transformations for lattice gauge theories I, II (CMP 95, 96; 1984).
* Brydges–Fröhlich–Seiler 1979, full text: what the "mass generation mechanism" is, and "Theorem C".
* Seiler, E., Gauge theories as a problem of constructive quantum field theory and statistical mechanics,
  Lecture Notes in Physics 159 (1982): loop expansion (Thm 2.6 and Lem. 2.9 per Chandra–Chevyrev).
  Fröhlich's Cargèse 1979 lectures. A walk expansion combined with Wilson-loop bounds to give decay of
  string-dressed matter correlations may be stated there. This is the most likely place for an unnoticed
  partial precedent of CG.
* Fredenhagen–Marcu, CMP 92 (1983) 81; Barata–Fredenhagen, CMP 113 (1987) 403: charged states and
  string-dressed two-point functions in Z_2 theories.
* von Dreifus, H., Klein, A., Localization for random Schrödinger operators with correlated potentials,
  CMP 140 (1991) 133–147 (zbMATH): conditional regularity for correlated potentials.
* Kirsch–Martinelli CMP 89 (1983) 27–40; Simon, J. Stat. Phys. 38 (1985) 65–76; Sznitman's monograph (1998);
  Zerner 1998; Flury 2008; Wang 2001, 2002: cited by sources I opened, not opened themselves.
* Ueki, AHP 1 (2000) 473–498; Nakamura, Proc. Indian Acad. Sci. Math. Sci. 112 (2002) 183–187, DOI
  10.1007/BF02829649; Klopp–Nakamura–Nakano–Nomura, AHP 4 (2003) 795–811; Hislop–Klopp, JFA 195 (2002) 12–47;
  Ghribi, "Internal Lifshits tails for random magnetic Schrödinger operators" (2007); Hasler–Luckett 2013.
* Physics: Altshuler–Ioffe (1992) and Aronov–Mirlin–Wölfle (1994) on particles in random static magnetic
  fields; Wegner's gauge-invariant n-orbital model (1979); Vink–Wiese (1992) Laplacian gauge; Laine (1995)
  and Laine–Rajantie (1998) for the three-dimensional scalar mass counterterm; the references [24, 26] of
  Csikor et al. for the isotropic one-loop κ_c.
* Bourgain, "On random Schrödinger operators with random vector potential": not located under that title.
* PhilArchive NIETEO-12 (2026): "uniform non-concentration" of Wilson measures; blocked.
* The Federer–Fleming / Hardt–Lin attribution of the random-centre extension trick (from the M6 audit).

## Coverage limits

* Not opened: the full text of Brydges–Fröhlich–Seiler I, any Bałaban paper, Seiler's lecture notes, the
  journal versions of Nakamura's papers (preprints read instead), and everything behind Springer, Elsevier,
  Project Euclid or PhilArchive walls. A partial precedent for CG in the 1979–1985 constructive gauge
  theory literature cannot be excluded.
* No MathSciNet. zbMATH only through its open API (keyword search, no reviews). Google Scholar not used.
  Semantic Scholar and the arXiv API were rate-limited part of the time; forward traces from KMZ,
  David–Gloria–Mayboroda, Ueki and Nakamura CMP were not run.
* arXiv keyword searches match abstracts only; a lemma inside a long paper would be missed. AI-generated
  material on viXra, Zenodo, AIRR and hexagonmath was reached only through general web search; I opened one
  such manuscript (keyword scan) and two README files, none in full.
* Japanese-language and conference literature (RIMS Kôkyûroku items by Ueki, Nakamura, Nomura) not examined.
* Statements marked "my assessment" or "my remark" are inferences, not literature facts: independence of
  two-dimensional Wilson plaquettes, the deterministic gap under the Erdős–Hasler flux condition, the
  suggested routes for Villain U(1), and the arithmetic J_1(1,0) = 0.15493.
* Novelty classes rest on absence of evidence from about sixty queries in one session. Confidence is medium
  at best for every "Potentially novel" entry.
