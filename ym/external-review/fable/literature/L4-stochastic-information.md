# L4 — stochastic-dynamics obstructions, trial-state overlap obstructions, information and entropy results: literature and novelty

Reviewer: Claude (Fable 5.2), 17 December 2026. Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e`
(worktree HEAD `56e1527`, which only adds review files). Question answered here: what part of each result is
new relative to the literature. Correctness is not assessed (see `work/M7-stochastic.md`,
`work/M5b-trial-obstruction.md`; `M9`–`M11` final reports did not exist when this track ran, only their
statement-first notes).

**How sources were read.** Papers marked OPENED were downloaded as PDF (arXiv, AIRR, two author-hosted scans)
and read as `pdftotext` output with my own eyes; quotations are from that text. Items marked ABSTRACT were read
through the arXiv or Inspire API record only. Items marked RECORD have only a verified bibliographic record
(Crossref) and are never used to attribute a theorem unless an OPENED source quotes them. The WebSearch tool
returns machine summaries; nothing in the comparison tables rests on a summary alone.

**Statement files read (statement, hypotheses and prior-art paragraphs; proof bodies only where needed to
identify the mechanism):** `ym/reviews/lsi-claim.md`, `ym/proofs/star-band.md`, `ym/proofs/extensive.md`,
`ym/proofs/trial.md`, `ym/reviews/mesoscopic-markov.md`, `ym/proofs/coarse-shield.md`,
`ym/proofs/phase-area.md`, `ym/proofs/signed-locality.md`, `ym/proofs/entropy-volume.md`,
`ym/proofs/diffusion.md`, `ym/proofs/sweep-propagation.md`, `ym/reviews/scan-entropy.md`,
`ym/reviews/shield-poincare.md`, ledger rows BS, SB, EX, LR, EV, CS, PA, SL, ED, LD, SW.

## Summary table

| Result (ledger ID) | Closest prior work (verified) | What prior work proves | What remains new | Novelty class | Confidence |
| --- | --- | --- | --- | --- | --- |
| BS — centre well: one link times a centre element is a strict local minimum of the fundamental Wilson action for SU(n), n ≥ 5 | Bachas–Dashen 1982 (ABSTRACT) as stated and re-proved by Greensite–Olejník 2002, hep-lat/0209088 §3 and hep-lat/0209138 §1 (OPENED); exact depth m_n in Eriksson, AIRR ARR-2026-7EAAAW7WP28SQBKR, 12 Dec 2026 (abstract page OPENED) | "Thin center vortices are stable local minima of the Wilson lattice action for any SU(N) gauge group with N > 4"; criterion cos(2πn_p/N) > 0. Eriksson: depth β_F[N cos(2π/N) − (N−2) cos(π/(N−2))], identical to the project's m_n | Nothing | Known result | high |
| BS — consequence: Langevin gap ≤ Cβ^p exp(−β m_n/n) uniformly in volume; no β-uniform Poincaré/log-Sobolev constant | Eriksson, AIRR ARR-2026-1EK8XY3VEJ9J78K0 v1, 13 Dec 2026, Thm 1.3 (OPENED); Piazza–Shen arXiv:2610.35286, 26 Oct 2026, §7 (OPENED); Eriksson AIRR ARR-2026-07B3DXCRZ48VHA9G, 1 Dec 2026 (abstract, via catalogue index) | Eriksson: 2ρ_LSI ≤ λ_1 ≤ C β_F^K exp(−m_1(N)β_F) for L ∈ 4ℤ, and exp(−Δ_d(N)β_F) for L ∈ 8ℤ, d ≥ 3. Piazza–Shen: "We do not expect, in general, that the LSI holds with a constant uniform in β", with C_LS ≥ cβ^{1/3} for SU(4k) in 2D | Removal of the divisibility conditions (all periods ≥ 2, resp. ≥ 3); the arithmetic along the asymptotically free trajectory (exponent > 2 iff n ≥ 10 in this proof). The result extended is three days older and not refereed; the proof is different | Incremental extension | high |
| BS — tilt bound: μ exp(uβ Σ_F s(U_p)) ≤ (1−u)^{−n²\|F\|}, all periods ≥ 2, any plaquette set | Fröhlich–Israel–Lieb–Simon 1978 (RECORD; chessboard estimates); Faria da Veiga–O'Carroll arXiv:2205.07376 Thm 4 (OPENED) | Generating function of β^{1/2}-scaled plaquette fields bounded uniformly in L (even), a, g by Hölder plus "multireflection" | No evenness or divisibility; arbitrary plaquette sets with mixed orientations; explicit constant; proof by transfer-matrix Schatten–Hölder and Gaussian kernel domination | Incremental extension | medium |
| SB — a superpolynomial-dimensional slow stochastic subspace has o(1) conditional norm after noisy blocking | Csáki–Fischer 1963 Thm 6.2 as quoted in Peyre arXiv:1004.1602 Thm 1.1.19 (OPENED); Witsenhausen 1975 as quoted in Anantharam et al. arXiv:1304.6133 Thm 2 (OPENED) | Maximal correlation of independent pairs is the supremum of the individual maximal correlations | The application: compensated star functions inside a spectral projection of the Wilson Langevin generator, observed through the 2026 external blocking channel; dimension count. Routine application of standard machinery; depends on the external construction | Potentially novel result | medium |
| EX — slice affinity ≤ exp(−cV_3/(R+1)^3) against every positive density with range-R one-link conditionals | Mechanism: Greensite–Olejník arXiv:0707.2860 eq. (6) (OPENED); Cao–Sheffield arXiv:2406.19321 §8 (OPENED); Lodhia–Sheffield–Sun–Watson arXiv:1407.5598 Thm 7.1, §1.3 (OPENED); Rozanov 1977 as quoted in Bolin–Kirchner arXiv:1711.04333 (OPENED) | Free-field vacuum functional is exp[−½∫B(−∇²)^{−1/2}B]; restriction of a fractional Gaussian (form) field to a hyperplane lowers s by ½; a stationary Gaussian field is Markov iff its spectral density is a reciprocal polynomial | A quantitative, volume-extensive bound for the actual weak-coupling Wilson slice law, uniform over all (non-Gaussian, non-gauge-invariant) finite-range Markov random fields | Potentially novel result | medium |
| LR — patch version; mixtures of J short-range densities | same as EX | same as EX | same as EX, in the weaker single-patch form; an expected consequence of the Gaussian comparison | Potentially novel result | medium |
| EV, `trial.md` (1) — variance test; ⟨ψ,ρψ⟩ ≤ A(W,\|ψ\|²)² | — | Cauchy–Schwarz for positive kernels; Poincaré inequality | The packaging | Immediate corollary of known mathematics | high |
| CS — I(V_A : V_B \| V_rest) ≤ C_k Σ_{a∈A} exp(−c d(a,B)/X²) for the retained (blocked) field | Hammersley–Clifford as recalled in Kuwahara–Kato–Brandão arXiv:1910.09425 (OPENED); Bertini–Cirillo–Olivieri arXiv:1110.5799, 1110.6028 (ABSTRACT); Dimock arXiv:1212.5562 Thm 3.1 (OPENED) | Finite-range classical Gibbs states are exact Markov networks; block-averaged measures are weakly Gibbs under mixing off a sparse set; Balaban-type effective actions are sums of polymer functions with exp(−κ d_M(X)) bounds and suppressed large-field regions | The conditional-information formulation for a blocked lattice gauge law whose log-density is the logarithm of a signed forced sum; conditional on the 2026 external construction | Incremental extension | medium-low |
| PA — exchange moment exp(C\|∂A\|); Rényi divergence between time components ≤ C\|∂A\|; sublinear Gaussian-concentration constant in one component forces a trivial tail | van Enter–Fernández–Sokal hep-lat/9210032 Prop. 2.62 and following remark (OPENED); Wolf–Verstraete–Hastings–Cirac arXiv:0704.3906 eq. (2) (OPENED); Chazottes–Redig arXiv:2112.11326 Thm 3.1 (OPENED); Chazottes–Moles–Redig–Ugalde arXiv:2006.05320 (ABSTRACT) | Gibbs measures for one interaction have zero relative entropy density; I(A:B) ≤ \|∂A\| log d for finite-range classical Gibbs states; a Gaussian concentration bound implies positive lower relative entropy density against every other translation-invariant state, hence uniqueness | Removal of quasilocality with summable interaction, of translation invariance of the components, and passage from entropy density to a positive-order moment for every finite cut; conditional on the external construction | Incremental extension | medium |
| SL — two-copy localisation of normalised source coefficients in a signed gas with compulsory coverage and sparse defects | Fröhlich–Imbrie 1984, eqs. (1.17)–(1.18) and abstract (OPENED), describing the Glimm–Jaffe–Spencer duplicate-system expansion; Bertini–Cirillo–Olivieri arXiv:1110.6028, 1110.6034 (ABSTRACT); Kotecký–Preiss 1986 (RECORD; used by the project) | ⟨A;B⟩ = ½⟨⟨(A−A′)(B−B′)⟩⟩ in a duplicate system; convergent expansions around sparse singular regions ("may be useful in dealing with the so-called large-field problem in real-space renormalization group schemes") | The forced (mandatory) signed sum as input, with positivity and local ratios assumed only on genuine configurations; removal of whole defects | Incremental extension | medium |
| ED — an o(volume) additive log-Sobolev defect forces the tight inequality on invariant cylinders with the same constant | Wang arXiv:1305.4460 (ABSTRACT); Rothaus 1985, Miclo 2014 (RECORD) | For a symmetric conservative irreducible Dirichlet form a defective inequality holds iff a tight one does (constants not preserved) | The thermodynamic (o(volume)) threshold with the same constant, via dilute product tests and the tail argument of PA; new but routine | Potentially novel result | medium-low |
| LD — one uniform one-link log-Sobolev constant on a retained law gives exponential clustering and, under the external reconstruction, a physical gap | Shen–Zhu–Zhu arXiv:2204.12737 Cor. 1.6 and 4.11 (OPENED), using Guionnet–Zegarlinski 2003 §8.3; Kastoryano–Eisert arXiv:1303.6304 Thms 9, 12 (OPENED); Henderson–Menz arXiv:1410.3924 (OPENED in part) | Poincaré inequality plus commutator (finite-speed) bounds give exponential decay of covariances of lattice Yang–Mills at strong coupling, called "mass gap"; gap or log-Sobolev constant of a local generator gives clustering; infinite-range pair interactions handled under uniform hypotheses | Propagation bound for a law with rare, unbounded-range many-body factors; the translation to a physical continuum gap (which rests on the external construction) | Incremental extension | medium |
| SW — hypercontractivity of a fixed number of joint colour sweeps gives exponential clustering | Kastoryano–Eisert Thm 12 (OPENED); Caputo–Parisi arXiv:2004.10574, Blanca et al. arXiv:2103.07459 (ABSTRACT); Blanca–Rafid arXiv:2609.05750 Thms 1.2, 1.7 (OPENED) | Log-Sobolev for local dynamics gives clustering of mutual information; spatial mixing gives block factorisation; approximate tensorisation gives scan contraction under marginal and degree bounds | The converse-type implication for a single law with rare long factors, with the two-copy coupling | Incremental extension | medium |
| `scan-entropy.md` — static entropy factorisation with constant C > 1 does not bound the 2→4 norm of a fixed number of ≥3-colour sweeps | Blanca–Rafid arXiv:2609.05750 (OPENED) | Positive direction only, and only with b-marginal boundedness, total connectivity and bounded commutation degree | The explicit three-label counterexample (minor) | Potentially novel result | low |
| `shield-poincare.md` — heat-bath gap plus exponentially small averaged conditional information does not give exponential covariance decay | none found | — | The explicit quasilocal counterexample (minor) | Potentially novel result | low |

## Result-by-result

### BS — centre wells and the Langevin gap (`ym/reviews/lsi-claim.md` §4)

**Neutral restatement.** For G = SU(n), n ≥ 5, with S = β Σ_p (1 − Re tr U_p/n), the configuration obtained
from the vacuum by multiplying one link by z = e^{2πi/n} (six plaquettes equal to z) is a strict local minimum
modulo gauge. A gauge-invariant bump function on its basin has Rayleigh quotient ≤ Cβ^p e^{−β m_n/n},
m_n = n cos(2π/n) − (n−2) cos(π/(n−2)), uniformly in the periods; hence inf over β of the Poincaré and
log-Sobolev constants is zero. A second bound uses the four 3-cubes through each star face.

**Other vocabularies.** (i) Lattice physics: thin centre vortex / Z_N vortex as a lattice artefact, bulk
transition for N ≥ 5, fundamental–adjoint plane. (ii) Metastability: Arrhenius law, Eyring–Kramers,
Holley–Kusuoka–Stroock depth. (iii) Functional inequalities: failure of uniform log-Sobolev for multi-well
potentials, bottleneck / conductance. (iv) Simulation: exponential critical slowing down, freezing.

**Closest sources.**

1. C. P. Bachas, R. F. Dashen, "Phase transitions and local minima of the action", Nucl. Phys. B 210 (1982)
   583–597, doi:10.1016/0550-3213(82)90181-X. ABSTRACT only (Inspire record 11844; journal paywalled).
   Abstract: "non-trivial, non-degenerate local minima of the one-plaquette action in 4-dimensional lattice
   gauge theories with continuous gauge groups, give rise to a line of first-order 'discreteness' phase
   transitions". The abstract's illustration is an SU(3) fundamental-plus-sextet action; the SU(N > 4) Wilson
   statement is not in the abstract and is attributed to this paper by the next source.
2. J. Greensite, Š. Olejník, "k-string tensions and center vortices at large N", JHEP 09 (2002) 039,
   arXiv:hep-lat/0209088, §3, eqs. (3.1)–(3.9); and "Center vortices at N > 4 colors",
   arXiv:hep-lat/0209138, §1, eqs. (1)–(10). OPENED. "It is a remarkable but little-known fact, pointed out
   by Bachas and Dashen [10] in 1982 … Thin center vortices are stable local minima of the Wilson lattice
   action for any SU(N) gauge group with N > 4. The proof is quite trivial". Expansion
   S = (β/2N) Σ_p {2N[1 − cos(2πn_p/N)] + cos(2πn_p/N) Tr F_p² + O(F³)}; stability iff cos(2πn_p/N) > 0;
   "cannot be satisfied for N ≤ 4, however, beginning with n_P = 1, 4 at N = 5 …". (My remark: the
   project's one-link star, six plaquettes at z, is the smallest closed thin vortex of this kind.)
3. M. Creutz, "Phase transition in SU(5) lattice gauge theory", Phys. Rev. Lett. 46 (1981) 1441,
   doi:10.1103/PhysRevLett.46.1441. ABSTRACT (Inspire): Monte Carlo evidence for a first-order transition
   with Wilson's action, "strongly suggested already with SU(4)". G. Bhanot, M. Creutz, Phys. Rev. D 24
   (1981) 3212. ABSTRACT: SU(2) fundamental–adjoint phase diagram. These precede Bachas–Dashen but concern
   the phase transition, not local minima.
4. L. Eriksson, AIRR ARR-2026-7EAAAW7WP28SQBKR v1, 12 Dec 2026 (abstract page OPENED): "only center elements
   ζ_k I_N can be local minima … exact pure-Wilson formula m_HKS^{Wilson}(SU(N); β_F) =
   β_F [N cos(2π/N) − (N−2) cos(π/(N−2))]". Earlier still, AIRR ARR-2026-07B3DXCRZ48VHA9G v1, 1 Dec 2026
   (abstract read in the catalogue index): "for every N ≥ 5 strict center local minima e^{2πik/N} I_N
   separated from I_N by the exact minimax barrier ΔV_N = cos(2π/N) − ((N−2)/N) cos(π/(N−2)) > 0, forcing
   exponential blowup of both C_P and C_LS even on a single plaquette". Non-refereed, AI-assisted
   manuscripts; the 1 Dec barrier is the project's m_n/n.
5. L. Eriksson, "Volume-Uniform Exponential Mixing Collapse, Non-Abelian Bianchi Dimensional Jump, …",
   AIRR ARR-2026-1EK8XY3VEJ9J78K0 v1, 13 Dec 2026. PDF OPENED (SHA-256 prefix `a86e819be0ad334b4e3c`, the
   same file the project and track M7 record). Theorem 1.3: for d ≥ 2, N ≥ 5, pure Wilson SU(N) on the
   periodic torus, "(Star-cell bound, all L ∈ 4ℤ) … 2ρ_LSI ≤ λ_1 ≤ C_* β_F^{K_*} exp(−m_1(N)β_F)" and
   "(Bianchi-boosted bound for d ≥ 3, all L ∈ 8ℤ) … exp(−Δ_d(N)β_F)", Δ_d = m_1 + 2(d−2)Δ_cube. The
   introduction says the questions were "foreshadowed classically by Bachas and Dashen [7]" and that
   "Standard Holley–Kusuoka–Stroock estimates [8] apply on a fixed finite-dimensional manifold and yield
   prefactors that diverge uncontrollably with the lattice volume". Proof tool: Fröhlich–Israel–Lieb–Simon
   chessboard estimate. A text search of the PDF for "asymptotic freedom", "continuum limit",
   "lattice spacing", "block-spin", "conditional expectation", "renormali" returns no hit.
6. J. Piazza, H. Shen, "Log-Sobolev inequality for 2D SU(N) lattice gauge theory at all couplings",
   arXiv:2610.35286, 26 Oct 2026. OPENED. Theorem 1.1: volume-uniform log-Sobolev constant C_{N,β} for every
   fixed β. §7: "In Theorem 1.1 our LSI constant C_{N,β} → ∞ as β → ∞. While our constant is certainly not
   optimal, this divergence does not appear to be merely a technical condition. We do not expect, in general,
   that the LSI holds with a constant uniform in β." Mechanism shown: a non-minimising critical point with
   vanishing Hessian (plaquettes at iI_4 in SU(4), "any multiple of 4") gives C_LS ≥ cβ^{1/3}; Remark 7.1
   makes the test function gauge invariant; "in general there could be many other possible scenarios".
7. R. Holley, S. Kusuoka, D. Stroock, J. Funct. Anal. 83 (1989) 333–347. RECORD only; its role is as
   described in source 5.
8. T. Rindlisbacher, K. Rummukainen, A. Salami, "Bulk-preventing actions for SU(N) gauge theories",
   Phys. Rev. D 108, 114511, arXiv:2306.14319. OPENED in part: single plaquettes crossing the cut locus
   "can produce metastabilities"; "increasingly strong first order transition for N ≥ 5". B. Lucini,
   M. Teper, U. Wenger, arXiv:hep-lat/0502003 (ABSTRACT): calculations bounded by "the bulk phase
   transition". Physics context only.

**Side by side.**

| | Project (16 Dec 2026) | Eriksson Thm 1.3 (13 Dec 2026) | Piazza–Shen §7 (26 Oct 2026) |
| --- | --- | --- | --- |
| Group, dimension | SU(n), n ≥ 5, d = 4 | SU(N), N ≥ 5, d ≥ 2 | SU(4k), d = 2 |
| Volumes | all periods ≥ 2 (star), ≥ 3 (cubes) | L ∈ 4ℤ (star), L ∈ 8ℤ (cubes) | any L |
| Conclusion | λ_inv ≤ C_n β^{6n²+2} e^{−β m_n/n}; cube version e^{−β(m_n+4J_n)/n} | λ_1 ≤ Cβ_F^K e^{−m_1β_F}; e^{−Δ_dβ_F}, β_F = β/n | C_LS ≥ cβ^{1/3} (log-Sobolev only) |
| Uniform-volume tool | tilt bound (1): transfer-matrix Schatten–Hölder with Gaussian kernel domination | chessboard estimate (reflection positivity) | local test function, no volume issue |
| Trajectory arithmetic β/log D → 11n²/(12π²) | yes (n ≥ 10) | no | no |

**Citation trace.** Backward: Eriksson [7] = Bachas–Dashen, [8] = HKS, [4] = FILS, [16] = Piazza–Shen.
Forward: the 35 Inspire citations of Bachas–Dashen and the 26 of hep-lat/0209088 were listed; none concerns
stochastic dynamics or functional inequalities (they are phase-diagram, multiple-point-principle and centre
vortex papers; Cherman–Jacobson–Neuzil arXiv:2209.00027 lists it as reference [25]). Piazza–Shen is not indexed by
Inspire; its only forward use found is the Eriksson series.

**2025–2026 and AI-generated literature.** A keyword scan of the full AIRR catalogue (1743 records,
7 Feb – 17 Dec 2026, 1712 by one author; script and output below) finds 22 records combining Yang–Mills,
a dynamical gap and metastability, all dated 1–16 Dec 2026, including the three cited above and a 2D
"center-vacuum metastability" paper of 11 Dec (ARR-2026-4MJFWXS04X9WP8TJ) that poses "whether the optimal
volume-uniform LSI constant grows exponentially at weak coupling" as a question left by Piazza–Shen. The
project's own file says of the 13 Dec paper: "I use its star and cube ideas and independently derive both
exponential rates without either divisibility assumption" (`lsi-claim.md` line 85). Ledger row BS carries
no such attribution.

**Verdict.** The well: known since 1982 (written proof 2002). The qualitative obstruction to a β-uniform
log-Sobolev constant: stated as an expectation with a rigorous polynomial instance in Piazza–Shen (Oct 2026)
and as an exponential theorem in non-refereed manuscripts of 1–13 Dec 2026; I found no earlier rigorous
statement about Langevin or heat-bath dynamics of lattice gauge theories at weak coupling. The project adds
the removal of divisibility and the continuum-trajectory arithmetic. A specialist would say: well known to
experts as a mechanism, written down as a theorem only weeks ago, and the project's version is a modest
technical sharpening.

### BS — the tilt bound (`lsi-claim.md` (1))

**Restatement.** For any compact G ⊂ U(n), any periodic rectangular lattice with periods ≥ 2, any set F of
plaquettes and 0 ≤ u < 1: E_β exp(uβ Σ_{p∈F} s(U_p)) ≤ (1−u)^{−n²|F|}. Vocabularies: chessboard estimate for
the plaquette energy; sub-exponential tail of β·(plaquette action) with a dimension-counting constant;
stability bound / generating function of plaquette fields; infrared (Gaussian domination) bound.

**Closest sources.** (a) J. Fröhlich, R. Israel, E. Lieb, B. Simon, Comm. Math. Phys. 62 (1978) 1–34,
doi:10.1007/BF01940327: RECORD; cited by Eriksson for "the gauge chessboard estimate" via "[4, Theorem 2.2]".
(b) P. A. Faria da Veiga, M. O'Carroll, arXiv:2205.07376 (v2 2024), OPENED: lattice with "L (even) sites on a
side"; Theorem 4: "The r-plaquette scaled field generating function is bounded by …", proved by "the
generalized Hölder's inequality" and then "the multireflection method", uniformly in L, a, g. The source is
linear in (a^{d−4}/g²)^{1/2} Im Tr(U−1), not the action itself. (c) Web search also surfaced a 2026 Zenodo
record stating a chessboard estimate "on tori with an arbitrary even number of cells per direction" (not
opened; see unverified leads).

**Comparison.** Prior work needs even side lengths (reflection positivity) and treats reflected arrays or
sources; the project's bound holds for all periods ≥ 2 and arbitrary marked sets, with constant
(1−u)^{−n²} per plaquette. No source was found that removes parity by a transfer-matrix Hölder argument for
this quantity. **Verdict:** Incremental extension; "new but routine" for someone who knows chessboard
estimates, and the most likely piece of BS to be useful elsewhere.

### SB — slow stochastic modes invisible after noisy blocking (`ym/proofs/star-band.md`)

**Restatement.** Let 𝒜 be minus the Langevin generator of the Wilson measure and R f = E[f | V], V the
retained field after k blocking steps with independent final noise of bounded log-oscillation. There is a
subspace of 1_{(0,D^{−a}]}(𝒜)L²_inv of dimension ≥ Σ_{j ≤ c log D} C(⌊c′L⁴⌋, j) on which ‖R‖ = o(1).
Vocabularies: maximal correlation / strong data-processing through a noisy channel; information loss under
real-space renormalisation; lumpability (slow modes orthogonal to the coarse variables); irrelevance of
lattice artefacts.

**Closest sources.** (Track M7 notes that the project's internal audit cites Csáki–Fischer for this step.)
R. Peyre, "Tensorizing maximal correlations", arXiv:1004.1602, OPENED: "1.1.19 Theorem
([13, Theorem 6.2]) … Suppose all the pairs (X_i, Y_i), i ∈ I, are independent, then {X⃗ : Y⃗} = sup_i
{X_i : Y_i}", with [13] = P. Csáki, J. Fischer, Magyar Tud. Akad. Mat. Kutató Int. Közl. 8 (1963) 27–51;
the abstract calls it "a classical result". V. Anantharam, A. Gohari, S. Kamath, C. Nair, arXiv:1304.6133,
OPENED: "Theorem 2 (Witsenhausen [18]) If (X_1,Y_1), (X_2,Y_2) are independent, then ρ_m(X_1,X_2;Y_1,Y_2) =
max{ρ_m(X_1;Y_1), ρ_m(X_2;Y_2)}"; [18] = H. S. Witsenhausen, SIAM J. Appl. Math. 28 (1975) 100–113
(RECORD).

**Comparison.** The classical theorem needs independent pairs. Here the parent stars are dependent under the
Wilson law; the project replaces independence by exact conditional centring of compensated local functions
and a conditionally product channel, then counts products of logarithmic degree inside a spectral
projection. That adaptation and the specific statement were not found anywhere: no AIRR record contains the
phrase "maximal correlation" (13 records match the broader blocking / data-processing query; judged by
title and abstract excerpt none states it), and the 13 Dec Eriksson paper has no blocking content. **Verdict:** Potentially novel result, but a routine application; correct labelling would
be "corollary of maximal-correlation tensorisation for the external blocking channel". A specialist would
say: expected, and reassuring for blocking rather than an obstruction.

### EX and LR — no finite-range Markov random field approximates the Wilson time slice (`extensive.md`, `trial.md` §2, `mesoscopic-markov.md`)

**Restatement.** W = law of the spatial links on one time slice of 4D periodic Wilson theory at large β;
Q = any a.e. positive density whose single-link conditionals depend on links within distance R. Then
∫√(dW dQ) ≤ exp(−cV_3/(R+1)^3) under (1) of `extensive.md`; LR is the single-patch version, also for
mixtures. Since ⟨ψ,ρ_nψ⟩ ≤ A(W,|ψ|²)², no trial state whose modulus squared is such a Q has non-negligible
vacuum overlap.

**Other vocabularies.** (i) Hamiltonian lattice gauge theory: the vacuum wavefunctional is not of
one-plaquette / short-range Jastrow / "dimensional reduction" form at weak coupling. (ii) Quantum
many-body: the state is not close to a Rokhsar–Kivelson or "coherent Gibbs" state (a PEPS built from a local
classical model); fidelity per site < 1; orthogonality catastrophe. (iii) Probability: the restriction of a
Gibbs field to a hyperplane is not a Markov field; non-Gibbsian projection; fractional Gaussian field with
non-local precision; distance to the set of Markov networks. (iv) Information theory: Bhattacharyya
coefficient / Rényi-½ divergence growing like volume.

**Closest sources.**

1. Free-field mechanism (physics). J. Greensite, Š. Olejník, Phys. Rev. D 77, 065003, arXiv:0707.2860,
   OPENED: in the g → 0 limit their proposal becomes eq. (6), Ψ_0[A] = exp[−½∫∫ (∂_1A_2 − ∂_2A_1)(x)
   (δ^{ab}/√(−∇²))_{xy} (∂_1A_2 − ∂_2A_1)(y)], "which is the known ground state solution in 2+1 dimensions,
   in the abelian, free-field case"; of the full proposal they write "Not only is the kernel K_xy
   non-local, it is not even known explicitly for arbitrary A_k(x)". Earlier wavefunctional
   literature (ABSTRACT or RECORD only): Feynman, Nucl. Phys. B 188 (1981) 479; Greensite, Nucl. Phys. B 158
   (1979) 469 ("dimensional reduction"); Kogan–Kovner hep-th/9408081 (trial states that "reduce to simple
   Gaussian states in the zero coupling limit"); Karabali–Kim–Nair hep-th/9804132; Leigh–Minic–Yelnikov
   hep-th/0604060; Greensite et al. arXiv:1102.3941. Lattice variational work: Drell–Quinn–Svetitsky–
   Weinstein, Phys. Rev. D 19 (1979) 619 (ABSTRACT); Heys–Stump, Phys. Rev. D 29 (1984) 1791 (ABSTRACT:
   trial function "for which the magnetic fields on different plaquettes are uncorrelated") and Phys. Rev.
   D 30 (1984) 2674 (ABSTRACT: "The result does not have the proper continuum-limit behavior").
2. Free-field mechanism (mathematics). A. Lodhia, S. Sheffield, X. Sun, S. Watson, "Fractional Gaussian
   fields: a survey", arXiv:1407.5598, OPENED: Theorem 7.1 (restriction of FGF_s(ℝ^d) to ℝ^{d−1} is
   FGF_{s−1/2}); §1.3: long-range interactions "may be viewed as the reason that the Markov property fails
   for FGF_s when s is not an integer". S. Cao, S. Sheffield, "Fractional Gaussian forms and gauge theory:
   an overview", arXiv:2406.19321, OPENED: Definitions 8.7, 8.9 and Lemma 8.8 give the hyperplane
   restriction of fractional Gaussian 1-forms including the divergence-free projection; Remark 8.3 explains
   "why the s parameter decreases by ½ upon restriction". D. Bolin, K. Kirchner, arXiv:1711.04333, OPENED:
   "Rozanov (1977), who showed that a Gaussian random field on ℝ^d is Markov if and only if its spectral
   density can be written as the reciprocal of a polynomial". The 4D lattice Maxwell slice has precision
   symbol √(s(s+4)) ≈ 2|k| (the project's computation in `mesoscopic-markov.md` §1, re-derived by track
   M5b), which is not a polynomial.
3. Non-Gibbsian restrictions. R. Schonmann, Comm. Math. Phys. 124 (1989) 1–7 (RECORD), as discussed in
   van Enter–Fernández–Sokal hep-lat/9210032 §4.5.2 (OPENED: "Schonmann [318] gave another example of a
   non-Gibbsian measure"). These are low-temperature, phase-coexistence pathologies of discrete spins; the
   present mechanism is a massless Gaussian one.
4. Distance to Markov structures. O. Fawzi, R. Renner, arXiv:1410.0664, OPENED: for classical conditioning
   system, D(ρ_ABC‖σ_ABC) = I(A:C|B) with σ the reconstructed Markov chain (their eq. (14)). K. Kato,
   F. Brandão, arXiv:1609.06636 (ABSTRACT): small conditional mutual information ⇔ approximately a Gibbs
   state of a short-range Hamiltonian in 1D.
5. Tensor-network and fidelity context (ABSTRACT only): Verstraete–Wolf–Perez-Garcia–Cirac
   quant-ph/0601075 ("coherent versions of thermal states of any local 2D classical spin model correspond to
   such PEPS", including critical ones); Verstraete–Cirac cond-mat/0505140; Zanardi–Paunković
   quant-ph/0512249; Zhou–Barjaktarevič cond-mat/0701608; Anderson, Phys. Rev. Lett. 18 (1967) 1049
   (RECORD).

**Comparison.**

| | Prior work | Project |
| --- | --- | --- |
| Object | continuum free field, or Gaussian lattice field | the interacting Wilson slice law at large β (via the project's Maxwell comparison UV) |
| Comparison class | Gaussian Markov fields (Rozanov criterion), or one proposed wavefunctional | every positive density with range-R single-link conditionals, no Gaussianity, symmetry or gauge invariance |
| Statement | qualitative non-locality / non-Markov property | affinity ≤ exp(−cV_3/(R+1)^3); mixture and hidden-label versions |
| Rigour | physics folklore plus rigorous Gaussian statements | theorem (asymptotic constants; conditional on internal results audited elsewhere) |

**Citation trace.** Backward: the project cites Besag 1974, Lodhia et al. Thm 7.1 and Adesso–Illuminati as
context (`mesoscopic-markov.md` line 130). Forward: arXiv API queries combining "lattice gauge" with
"Markov random field", "conditional mutual information", "non-Gibbsian", and "vacuum wave functional" with
"non-local" returned zero records; three web searches on Markov-field approximation of ground-state
distributions and on lower bounds for approximating fractional Gaussian fields returned nothing on point.

**2025–2026 and AI literature.** AIRR scan: no record contains "Markov random field" or
"wavefunctional"; 7 records match the broader time slice / affinity / fidelity / trial state query and
none states a Markov-field overlap bound (the nearest, ARR-2026-0G3K2JDS6F93CTZJ v2 of 16 Dec,
proves μ_Eucl ≠ |Ψ_0|² for 2×2 transfer matrices). Neural and tensor-network ground-state papers for lattice
gauge theory (arXiv:2509.12323, 2211.03198, seen in search summaries only) contain no no-go statement that
I could see.

**Verdict.** Mechanism: textbook (the free photon vacuum functional has kernel |k|; restrictions of the free
field to a hyperplane are fractional, hence non-Markov). Theorem: I found no prior statement of an
exponential-in-volume affinity bound against all finite-range Markov random fields for a lattice gauge
measure, nor for the Gaussian model with a non-Gaussian comparison class. Potentially novel result. A
specialist would say: new, moderately interesting as a clean no-go for "square root of a local Gibbs
weight" trial states, with an unsurprising conclusion. The replication lemma (3) of `extensive.md`
(Schatten–Hölder in time) and the hidden-label bound (14) are routine.

### CS — conditional mutual information through a shell (`ym/proofs/coarse-shield.md`)

**Restatement.** For the retained field V at fixed fine depth and any partition A, B, C_0 of the links,
I(V_A : V_B | V_{C_0}) ≤ C_k Σ_{a∈A} exp(−c d(a,B)/X²), uniformly in cutoff and period. Vocabularies:
approximate Markov network / finite Markov length; quasilocality or weak Gibbsianity of a renormalised
measure; exponential localisation of the effective action; recoverability.

**Closest sources.** (a) Kuwahara–Kato–Brandão, Phys. Rev. Lett. 124, 220601, arXiv:1910.09425, OPENED in
part: classical Gibbs states are Markov by "the Hammersley–Clifford theorem"; their Theorem 1 gives
exponential decay of quantum conditional mutual information above a threshold temperature and "power-law
decay for long-ranged interacting systems". (b) L. Bertini, E. Cirillo, E. Olivieri, Comm. Math. Phys. 261
(2006) 323, arXiv:1110.5799 (ABSTRACT): "weak Gibbsianity of the renormalized measure" for block averaging;
Comm. Math. Phys. 258 (2005) 405, arXiv:1110.6028 (ABSTRACT): "the system satisfies a mixing condition in a
subset of the lattice whose complement is sparse enough … convergent multi-scale cluster expansion".
(c) van Enter–Fernández–Sokal, hep-lat/9210032, OPENED: renormalised measures can fail to be Gibbsian
(Griffiths–Pearce–Israel pathologies), so locality of a blocked measure is not automatic. (d) J. Dimock,
"The renormalization group according to Balaban II", arXiv:1212.5562, OPENED: Theorem 3.1 with the
local bounds "|E_k(X)| ≤ λ_k^β e^{−κ d_M(X)}" (212) and "|R_{k,Π}(X)| ≤ λ_k^{n_0} e^{−κ d_M(X)}" (214), and
large-field regions suppressed by a "tiny factor"; scalar φ⁴_3, not gauge fields. (e) Recent "Markov length" literature (ABSTRACT): Sang–Hsieh arXiv:2404.07251; Y.-H. Chen
arXiv:2609.02141 (2 Sep 2026; conditional mutual information under block-spin RG in hierarchical models);
Nishikawa–Kuwahara arXiv:2612.25936 (16 Dec 2026); Chen–Rouzé arXiv:2504.02208.

**Comparison.** For a log-density that is an absolutely summable sum of exponentially local terms the bound
is a two-line calculation, as the project itself says (`coarse-shield.md` line 133). The work is in the
input: the retained density is the logarithm of a signed forced sum with hot regions, handled by SL. No
source states a conditional-information bound for a blocked lattice gauge measure. **Verdict:** Incremental
extension of weak-Gibbs and localised-effective-action results, conditional on the 2026 external
construction (not yet independently validated). A specialist would say: the expected information-theoretic
reading of Balaban-type locality; new as a statement, routine as mathematics.

### PA — surface bound on changing the retained phase (`ym/proofs/phase-area.md`)

**Restatement.** E_{μ⊗μ} exp(q_k|D_A|) ≤ exp(C_k|∂A|) for the log-ratio D_A of exchanging the interior A
between two samples; hence Rényi divergence between any two time components on A is O(|∂A|), and a
sublinearly growing Gaussian-concentration (in particular a log-Sobolev) constant in one component makes the
exterior tail trivial. Vocabularies: finite surface energy / boundary-order relative entropy of DLR states;
area law for mutual information; zero specific relative entropy; concentration implies uniqueness.

**Closest sources.** van Enter–Fernández–Sokal, OPENED: Proposition 2.62 and the remark after it, "i(μ|ν) =
0 also holds whenever μ and ν are translation-invariant Gibbs measures for the same interaction".
Wolf–Verstraete–Hastings–Cirac, arXiv:0704.3906, OPENED: for classical finite-range Gibbs distributions
"I(A:B) = I(∂A:∂B) ≤ H(∂A) ≤ |∂A| log d". Chazottes–Redig, arXiv:2112.11326, OPENED: "THEOREM 3.1. If μ is
translation invariant and satisfies GCB(C) then for all μ′ translation invariant, and μ′ ≠ μ we have
s_*(μ′|μ) > 0"; Chazottes–Moles–Redig–Ugalde arXiv:2006.05320 (ABSTRACT): a Gaussian concentration bound for
an equilibrium state of a uniformly summable potential implies uniqueness. Georgii's book (variational
principle) was not opened. The project cites the second and third of these.

**Comparison.** The implication chain (boundary-order divergence, then concentration, then uniqueness) is
exactly Chazottes–Redig. What is extended: the law is not Gibbs for a summable interaction; components need
not be translation invariant; the entropy-density statement is strengthened to an exponential moment for
every finite cut, using the two-copy comparison of CS/SL. **Verdict:** Incremental extension. New but
routine.

### SL — signed locality (`ym/proofs/signed-locality.md`)

**Restatement.** A background-dependent sum over admissible families of signed activities in which every
flag must be covered ("forced sum"); if the true vacuum weights are positive and removing defects costs at
most e^{u·size}, then on sparse backgrounds normalised mixed source coefficients decay exponentially and a
single coefficient is exponentially insensitive to distant data. Vocabularies: polymer expansion with
large-field regions; replica / duplicate-variable symmetry argument for truncated functions; expansions
through Griffiths (rare) regions; tree decay of semi-invariants.

**Closest sources.** J. Fröhlich, J. Imbrie, Comm. Math. Phys. 96 (1984) 145–180 (author-hosted scan
OPENED): abstract, "a new expansion to prove exponential clustering of connected correlations in a large
class of disordered systems … Our techniques may be useful in dealing with the so-called large-field
problem in real-space renormalization group schemes"; eqs. (1.17)–(1.18) describe Berretti's use of "the
Glimm–Jaffe–Spencer form of cluster expansions": "expectation … of a duplicate system" with
⟨A;B⟩ = ½⟨⟨(A−A′)(B−B′)⟩⟩. Bertini–Cirillo–Olivieri, J. Stat. Phys. 115 (2004) 395, arXiv:1110.6034
(ABSTRACT): "purely combinatorial proof of the exponential tree decay of semi-invariants, supposing that
the logarithm of the partition function can be expressed as a sum of suitable local functions"; and the
graded expansion above. R. Kotecký, D. Preiss, Comm. Math. Phys. 103 (1986) 491 (RECORD; the criterion the
project applies). Dimock II Thm 3.1 (above) for the structure being localised. Originals of Glimm–Jaffe–
Spencer, Ginibre, Lebowitz, Percus, Brydges and Balaban were not opened.

**Comparison.** Duplicate systems and exchange symmetry to kill clusters not connecting the two observables:
classical. Expansions around sparse singular regions: Fröhlich–Imbrie, Bertini–Cirillo–Olivieri. New: the
input is an unnormalised signed sum with compulsory coverage rather than a log-partition function with
local terms, and the denominator is kept by removing whole defects under hypothesis (2). The project makes
this distinction itself and claims no priority. **Verdict:** Incremental extension; new but routine for a
constructive field theorist.

### ED — additive defect of order o(volume) (`ym/proofs/entropy-volume.md`)

**Restatement.** If sup_u [Ent_η(u²) − 2C·E_η(u)]/η(u²) = o(n⁴) on cubes or tori of side n, then
Ent_ν(u²) ≤ 2C·E_ν(u) for invariant cylinders of the limiting law, with the same C. Vocabularies: tightening
a defective log-Sobolev inequality; tensor-power trick; specific entropy versus specific Fisher information;
hyperboundedness implies hypercontractivity.

**Closest sources.** F.-Y. Wang, "Criteria of spectral gap for Markov operators", arXiv:1305.4460
(ABSTRACT): "for a symmetric, conservative, irreducible Dirichlet form on L²(μ), a Poincaré/log-Sobolev
type inequality holds if and only if so does the corresponding defective inequality", strengthening a
result of Miclo (Invent. Math. 200 (2014) 311, RECORD). O. Rothaus, J. Funct. Anal. 64 (1985) 296 (RECORD):
the standard tightening lemma (defective log-Sobolev plus Poincaré). An extended web search for defects of
order o(volume) or "per unit volume" found only uniform-in-N defect removal by Rothaus's lemma
(arXiv:2610.35350, 2408.03283, 2608.24863; summaries only).

**Comparison.** The classical results tighten a bounded defect at the cost of the constant and need
irreducibility or a Poincaré inequality. ED allows a defect growing like o(volume), keeps C, and replaces
irreducibility by the tail analysis; the proof is a dilute product (tensor-power) test plus an entropy
chain rule. No source with this threshold statement was found. **Verdict:** Potentially novel result, new
but routine; modest confidence because the search space (hydrodynamic-limit and specific-entropy
literature) was only sampled.

### LD — one-link log-Sobolev on a retained law implies clustering and a physical gap (`ym/proofs/diffusion.md`)

**Restatement.** A one-link log-Sobolev constant for the retained law, uniform in cutoff and period, gives
|Cov(f,g)| ≤ C‖f‖‖g‖(1+min(|A|,|B|))e^{−c d(A,B)}, and under the external reconstruction a physical gap.
Static sufficient condition: approximate tensorisation of entropy over single links. Vocabularies:
stochastic quantisation route to the mass gap; equivalence of mixing in time and in space; Lieb–Robinson
bound for Markov semigroups; Stroock–Zegarlinski theory.

**Closest sources.** H. Shen, R. Zhu, X. Zhu, Comm. Math. Phys. 400 (2023) 805, arXiv:2204.12737, OPENED:
Corollary 1.6 "(Mass gap)" and Corollary 4.11, Cov(f,g) ≤ c_1 d(g) e^{−c_N d(Λ_f,Λ_g)}(|||f|||_∞|||g|||_∞ +
‖f‖_{L²}‖g‖_{L²}), proved from "our Poincaré inequality" by "an argument essentially from [GZ03,
Section 8.3]" (Guionnet–Zegarlinski lectures, not opened), in the strong-coupling regime
|β| < 1/(16(d−1)). M. Kastoryano, J. Eisert, J. Math. Phys. 54, 102201, arXiv:1303.6304, OPENED: Theorem 9
(gap plus Lieb–Robinson velocity gives covariance clustering), Theorem 12 (log-Sobolev gives clustering of
mutual information). C. Henderson, G. Menz, arXiv:1410.3924 (abstract and Thm 2.7 OPENED): decay of
correlations from a uniform Poincaré inequality for infinite-range pair interactions. Stroock–Zegarlinski
1992, Martinelli–Olivieri 1994, Yoshida 2001, Cesi 2001, Dai Pra–Paganoni–Posta 2002 (RECORD);
Caputo–Menz–Tetali arXiv:1405.0608, Marton arXiv:1507.02803 (ABSTRACT) for the static tensorisation.
Polchinski-flow results (ABSTRACT): Bauerschmidt–Bodineau arXiv:1907.12308; Bauerschmidt–Dagallier
arXiv:2202.02295 ("log-Sobolev inequality uniformly in the lattice regularisation under the optimal
assumption that their susceptibility is bounded") and 2202.02301; survey arXiv:2307.07619. Other
stochastic-quantisation Yang–Mills work (ABSTRACT): Shen–Zhu–Zhu arXiv:2401.13299; Shen arXiv:2611.39042
(28 Nov 2026, anisotropic, "semi-strong couplings"); Cao–Nissim–Sheffield arXiv:2509.04688; Nissim
arXiv:2510.22788; Chevyrev–Shen arXiv:2302.12160.

**Comparison.** "Functional inequality for the measure's own Langevin dynamics, plus finite propagation,
gives exponential decay of correlations, called mass gap" is published for lattice Yang–Mills (Shen–Zhu–Zhu)
and classical in general. In the Polchinski-flow papers the arrow runs the other way: control of
correlations (bounded susceptibility) is the hypothesis and the log-Sobolev inequality the conclusion; none
derives a mass gap from a log-Sobolev inequality for a renormalised measure. The project's additions are
(i) the propagation estimate when the retained law has rare interactions of unbounded range, and (ii) the
statement that clustering of one fixed retained level yields a physical gap, which is a property of the
external 2026 construction and not of the functional inequality. The only other place where "uniform
log-Sobolev on a blocked or multiscale lattice gauge measure implies a transfer-matrix gap" appears is the
Eriksson series (for example ARR-2026-2MF2AYPVBX9V5T7Y v2, 11 Dec 2026, whose abstract retracts the 4D
claims of its first version). **Verdict:** Incremental extension, conditional. A specialist would say: the
easy half of Stroock–Zegarlinski adapted to long factors; the open hypothesis is the whole difficulty.

### SW — sweep propagation (`ym/proofs/sweep-propagation.md`)

**Restatement.** If ‖K_1⋯K_{s_0 l} f‖_4 ≤ ‖f‖_2 for the joint heat-bath updates of l colour classes of
tiles, uniformly, then covariances of bounded tile observables decay exponentially. Vocabularies:
systematic-scan Gibbs sampler; hypercontractivity of block dynamics; temporal mixing implies spatial
mixing; disagreement propagation.

**Closest sources.** Kastoryano–Eisert Thm 12 (above). P. Caputo, D. Parisi, Comm. Math. Phys. 2021,
arXiv:2004.10574 (ABSTRACT): strong spatial mixing implies block factorisations of entropy. Blanca et al.,
arXiv:2103.07459 (ABSTRACT). A. Blanca, M. T. Rafid, arXiv:2609.05750, 4 Sep 2026, OPENED: Theorem 1.2
(variance contraction per scan, factor 1 − 1/(1+CΔ²)) and Theorem 1.7 (T_mix ≤ 2(1+CA) log n + …, for
"totally connected", "b-marginally bounded" measures). Dyer–Sinclair–Vigoda–Weitz, Random Struct.
Algorithms 24 (2004) 461 (RECORD; temporal-to-spatial mixing; not opened). The project cites Caputo–Parisi,
Galves et al. arXiv:1008.2740 and Gandolfi arXiv:1804.04247.

**Comparison.** The direction "fast dynamics implies spatial decay" is standard for finite-range
specifications and all boundary conditions. Here it is proved for one law (no boundary conditions) with
rare long factors, using a paired environment. **Verdict:** Incremental extension; the unproved
hypercontractive input is the content.

### Counterexamples (`ym/reviews/scan-entropy.md`, `ym/reviews/shield-poincare.md`)

`scan-entropy.md`: for every C > 1 and L ≥ 3 colours a law satisfying D(ν) ≤ C Σ_i E_i(ν) whose 2→4 norm
after any fixed number of sweeps diverges with volume. This is consistent with, and complementary to,
Blanca–Rafid Theorem 1.7, whose hypotheses include b-marginal boundedness (a whole colour class has no
dimension-free lower bound on atoms); their paper contains no such example (searched for "counterexample",
"necessary", "hypercontract"). One web search found none elsewhere. The cited 2026 references
(Liu–Courtade–Cuff–Verdú arXiv:1702.06260 for the duality; Blanca–Rafid) exist and say what the file says;
the Alev–Parzanchevski APPROX/RANDOM 2026 reference was not checked. Potentially novel, minor.

`shield-poincare.md`: a positive quasilocal Gibbs field with uniform heat-bath gap and exponentially small
averaged conditional information whose covariances do not decay exponentially. One extended search
(spectral gap without exponential decay, infinite range, conditional mutual information) returned nothing
on point. The elementary reason a gap alone does not force exponential decay without finite range is
familiar, but I did not verify a source; the added conditional-information property is specific to this
note. Potentially novel, minor; low confidence.

## What a specialist referee would say, in one place

* Re-derivations of known mechanisms: the centre well (Bachas–Dashen 1982; Greensite–Olejník 2002); slow
  Langevin dynamics from a non-global strict minimum (Holley–Kusuoka–Stroock 1989; for lattice Yang–Mills
  Piazza–Shen Oct 2026 and Eriksson Dec 2026); non-locality of the equal-time marginal of a massless free
  field (free photon vacuum functional; fractional Gaussian restrictions); boundary-order relative entropy
  and "concentration implies uniqueness" (Chazottes–Redig); "functional inequality plus finite propagation
  gives clustering" (Guionnet–Zegarlinski; Shen–Zhu–Zhu; Kastoryano–Eisert).
* Routine applications of standard machinery to this setting: SB (maximal-correlation tensorisation), CS and
  SL (duplicate-system polymer expansions with sparse large-field regions), PA, LD, SW, ED, EV.
* Apparently new statements: the EX/LR affinity bound against all finite-range Markov random fields (most
  substantive); the parity-free tilt bound; the o(volume) defect criterion; the two counterexamples. None
  was found in the literature or among the 2026 AI-generated manuscripts searched. All are modest in depth,
  and CS, PA, SB, LD, SW, ED are statements about the 2026 external construction.

## Scripts run

Scripts are in `ym/external-review/fable/scripts/L4/`. Environment for all commands:
`export L4_SCRATCH=<session scratchpad>/L4dl`, working directory `ym/external-review/fable/scripts/L4`.

* `python3 lit.py <arxivq|arxivabs|inspire|crossref|s2|pdf|url> …` — one HTTP request per call with a generic
  User-Agent; every call appends a line to `scripts/L4/search-log.tsv` (89 lines; reproduced in the search
  log below). PDFs go to their own directories under the scratchpad and are converted with `pdftotext
  -layout`; nothing downloaded was executed.
* `python3 -I airr_scan.py | tee airr_scan.out` — offline keyword scan of the AIRR catalogue index
  (`https://airr.science/assets/search-index.json`, 5 498 692 bytes). Observed output header:
  `records: 1743 | date range: 2026-02-07 to 2026-12-17`, `top authors: [('Lluis Eriksson', 1712), …]`.
  Hit counts: BS query 22; CS query 6; EX/LR query 7; SB query 13; PA query 2; tilt query 33; scan /
  tensorisation query 3; defective / Rothaus query 15; log-Sobolev + mass gap query 6. Whole-catalogue
  phrase checks: "maximal correlation" 0; "Markov random field" 0; "wavefunctional" 0; "non-Gibbs" 1
  (unrelated); Hellinger / Bhattacharyya / affinity with a gauge-theory term 1 (a Reeh–Schlieder paper,
  unrelated); "invisible to" or "conditional expectation given the block/coarse/retained" 2 (unrelated);
  defect with volume / sublinear 2 (unrelated). Full listing in `scripts/L4/airr_scan.out`. Index SHA-256
  prefix `7218ddfae16ae591`.
* SHA-256 of the Eriksson 13 Dec PDF as downloaded: prefix `a86e819be0ad334b4e3c` (command
  `sha256sum $L4_SCRATCH/dl/airr_1EK8_pdf/file.bin`).

## Search log

All on 17 December 2026. "API" rows are from `search-log.tsv`; several ids per row where one call fetched
several records.

| # | Tool/engine | Query or URL | Outcome |
| --- | --- | --- | --- |
| 1 | Inspire API (raw curl, not in the tsv) | `a Bachas and a Dashen and t local minima`; record 11844 fields | 1 hit, abstract read; no scanned full text attached |
| 2 | Inspire API | `a Creutz and t "SU(5)" and t phase transition`; `a Bhanot and a Creutz and t variant actions` | 1 hit each, abstracts read |
| 3 | Inspire API | `refersto:recid:11844` (citations of Bachas–Dashen) | 35 listed, titles and abstracts scanned; none on dynamics |
| 4 | arXiv PDF | hep-lat/0209138, hep-lat/0209088, 2209.00027 | read around every "Bachas" occurrence |
| 5 | direct download | AIRR pages and PDF of ARR-2026-1EK8XY3VEJ9J78K0 v1; page of ARR-2026-7EAAAW7WP28SQBKR | PDF 834 371 bytes read (intro, Thm 1.3, references) |
| 6 | arXiv API | abstracts 2204.12737, 2401.13299, 2610.35286, 2611.39042, 2509.04688, 2510.22788 | all exist; read |
| 7 | arXiv PDF | 2610.35286, 2204.12737, 2611.39042 | Piazza–Shen Thm 1.1 and §7 read; SZZ Cor. 1.6, 4.11 read; 2611.39042 not read beyond abstract |
| 8 | arXiv API | `all:"log-Sobolev" AND (all:"lattice gauge" OR all:"lattice Yang-Mills")` | 2 hits (Piazza–Shen, SZZ) |
| 9 | WebSearch (extended) | lattice gauge theory SU(N) Wilson action N≥5 center vortex metastable local minimum Langevin spectral gap exponentially small log-Sobolev weak coupling | Piazza–Shen bound; an alphaxiv page for a "Pei" paper (not verified); Greensite reviews |
| 10 | WebSearch (extended) | "log-Sobolev" "lattice Yang-Mills" OR "lattice gauge" 2026 uniform in coupling counterexample OR obstruction OR "not uniform in β" | Piazza–Shen; Eriksson GitHub repository `ym2d-all-coupling-lsi`; same "Pei" page |
| 11 | WebSearch | bulk phase transition SU(N) lattice gauge theory N≥5 strong hysteresis metastability local update algorithm "bulk transition" Lucini Teper Wenger | hep-lat/0502003, hep-th/0511081, 2306.14319 |
| 12 | arXiv API | abstracts 2306.14319, hep-lat/0502003, hep-th/0511081; PDF 2306.14319 | read (2306.14319 in part) |
| 13 | WebSearch (extended) | exponential moment bound plaquette action Wilson lattice gauge theory uniform in volume and coupling "chessboard estimate" odd lattice size OR "without reflection" transfer matrix Hölder Schatten | 2205.07376; Zenodo record 24126904; nothing parity-free |
| 14 | arXiv PDF | 2205.07376 | Theorem 4 and proof start read |
| 15 | WebSearch | Witsenhausen maximal correlation tensorization Csáki Fischer 1963 "maximal correlation" product of independent pairs | 1304.6133, 1004.1602 |
| 16 | arXiv PDF; Crossref | 1004.1602, 1304.6133; Csáki–Fischer (no Crossref hit), Witsenhausen 1975 (hit) | Peyre Thm 1.1.19 and ref. [13]; AGKN Thm 2 read |
| 17 | WebSearch | vacuum wave functional non-local kernel \|k\| free Maxwell "ground state wave functional" Yang-Mills "dimensional reduction" Greensite squared wavefunctional not local Gibbs measure | 0707.2860, 1310.6706, 1102.3941, hep-th/9607176 |
| 18 | arXiv API/PDF | abstracts 0707.2860, 1310.6706, 1102.3941, hep-th/9607176, 1407.5598; PDFs 0707.2860, 1407.5598 | eq. (6); Thm 7.1 and §1.3 read |
| 19 | WebSearch (extended) | squared ground state wavefunction as classical Gibbs measure "non-local" OR "quasi-local" Hamiltonian gapless critical "Markov random field" cannot approximate overlap decays exponentially with volume | nothing on point (2504.02208, 2503.01977 as context) |
| 20 | WebSearch | restriction of Gaussian free field or massless Gaussian lattice field to a hyperplane is not a Markov random field non-Gibbsian projection "fractional" precision "long-range" interaction decay rigorous | 2406.19321, 2312.15511, 1601.06408, Schonmann |
| 21 | arXiv API/PDF | abstracts 2406.19321, 2312.15511, 1601.06408, 2504.02208; PDF 2406.19321 | §8 read |
| 22 | WebSearch | Schonmann "Projections of Gibbs measures may be non-Gibbsian" Maes Vande Velde Lörinczi projection to a layer quasilocality | Schonmann record; 2102.10622, 1802.02059; Lörinczi preprint mp_arc 96-94 (not opened); Maes–Vande Velde not found |
| 23 | arXiv API | abstracts 1910.09425, 1609.06636, 1410.0664, 0704.3906, 2112.11326, 1110.5799, 1110.6034, 1110.6028, hep-lat/9210032, 2004.10574, 2103.07459 | read |
| 24 | arXiv PDF | hep-lat/9210032, 2112.11326, 0704.3906, 1410.0664, 1609.06636, 1910.09425 | targeted passages read (vEFS §2.6.2, §4.5.2; CR Thm 3.1; WVHC eq. (2); FR eq. (14); KKB intro) |
| 25 | WebSearch | Glimm Jaffe Spencer cluster expansion "duplicate variables" OR "doubling" truncated correlation exponential decay symmetry exchange two copies P(φ)_2 mass gap | no direct source; Annals 1974 record |
| 26 | WebSearch | Fröhlich Imbrie "Improved perturbation expansion for disordered systems: beating Griffiths singularities" cluster expansion sparse singular regions exponential decay; von Dreifus Klein Perez "Taming Griffiths singularities" | both records; Imbrie-hosted scan located |
| 27 | direct download | `uva.theopenscholar.com/.../improvedperturbation.pdf`, `.../massspectrum.pdf` | Fröhlich–Imbrie abstract and (1.17)–(1.18) read; Imbrie mass-spectrum paper not used |
| 28 | WebSearch (extended) | conditional mutual information exponential decay classical Gibbs measure long-range or non-finite-range interaction renormalized block-spin measure "approximate Markov" "weakly Gibbsian" lattice | 2609.02141, 2612.25936; nothing for lattice gauge |
| 29 | arXiv API | abstracts 2609.02141, 2612.25936, 2404.07251, 2609.05750, 1702.06260 | all exist; read |
| 30 | WebSearch (extended) | cluster expansion truncated two-point function "duplicate variables" OR "duplication of variables" OR "doubled system" OR "two independent copies" exponential decay polymer expansion Glimm Jaffe "Quantum Physics" section | no direct source |
| 31 | WebSearch | Balaban renormalization group lattice gauge theory effective action "large field" regions polymer expansion exponential decay localization Dimock "renormalization group according to Balaban" | 1108.1335, 1212.5562; Balaban 1989 record |
| 32 | arXiv PDF | 1108.1335, 1212.5562, 1304.0705, 0901.4756 | Dimock II Thm 3.1 read; others searched for "duplicat", no hit |
| 33 | WebSearch (extended) | Yang-Mills mass gap 2026 preprint viXra OR "ai.vixra" OR "preprints.org" OR "hexagonmath" "log-Sobolev" OR "Langevin" OR "conditional mutual information" OR "Markov random field" lattice Wilson | Zenodo and preprints.org mass-gap claims (not opened); arXiv:2612.06189 |
| 34 | direct download | `airr.science/search/?q=…` (5 queries) | client-side search, no results in HTML; switched to the index |
| 35 | direct download + script | `airr.science/assets/search-index.json`; `airr_scan.py` | 1743 records scanned; hits listed in `airr_scan.out` |
| 36 | arXiv API | `au:Bauerschmidt AND (ti:"log-Sobolev" OR ti:Polchinski)`; `au:Shen_Hao AND (all:"Yang-Mills")`; abstracts 2202.02301, 2202.02295, 2307.07619, 1907.12308 | 6 and 12 hits; abstracts read |
| 37 | WebSearch (extended) | spectral gap or log-Sobolev inequality of Glauber dynamics for a single Gibbs measure implies exponential decay of correlations "finite speed of propagation" infinite range interactions Yoshida mixing log-Sobolev equivalence unbounded range | 1410.3924; Ledoux; 2009.11817 |
| 38 | WebSearch (extended) | "defective" logarithmic Sobolev inequality tightening Rothaus lemma defect "o(volume)" OR "per unit volume" OR "thermodynamic limit" tensorization removes defect Gibbs measure lattice | only bounded-defect uses (2610.35350, 2408.03283, 2608.24863) |
| 39 | WebSearch | Kastoryano Eisert "Rapid mixing implies exponential decay of correlations"; Dyer Sinclair Vigoda Weitz "Mixing in time and space for lattice spin systems: a combinatorial view" systematic scan hypercontractivity spatial mixing | 1303.6304; DSVW not retrievable |
| 40 | arXiv API/PDF | abstracts 1303.6304, 1410.3924, 0909.4640, 1902.08582, 1305.4460; PDFs 1303.6304, 1410.3924 | KE Thms 9, 12; HM Thm 2.7 read |
| 41 | WebSearch (extended) | Hamiltonian lattice gauge theory variational vacuum wave function "one-plaquette" OR "independent plaquette" trial state fails weak coupling needs long-range correlations "non-local" Gaussian wavefunctional scaling region | Arisue et al., Heys–Stump, hep-lat/0111061 (summaries) |
| 42 | WebSearch | "neural" OR "tensor network" variational ansatz lattice gauge theory ground state weak coupling limitation "finite correlation length" OR "finite range" Jastrow cannot capture gapless photon "fidelity" exponentially small volume | 2509.12323, 2211.03198; no no-go statement |
| 43 | WebSearch (extended) | lower bound divergence OR Hellinger distance between Gaussian field with long-range (fractional) precision and any Markov random field of range R "conditional mutual information" extensive lower bound approximating by local Gibbs measure | 1711.04333 (Rozanov criterion); nothing on point |
| 44 | arXiv PDF | 1711.04333 | Rozanov sentence read |
| 45 | Crossref API | 18 bibliographic queries (HKS 1989; FILS 1978; Schonmann 1989; Kotecký–Preiss 1986; Rothaus 1985; Stroock–Zegarlinski 1992; Feynman 1981; Greensite 1979; DSVW 2004; Cesi 2001; Martinelli–Olivieri 1994; Dai Pra–Paganoni–Posta 2002; Bricmont–Kupiainen–Lefevere 1998; Miclo 2014; Yoshida 2001; Holley–Stroock 1987; Glimm–Jaffe–Spencer; Anderson 1967) | records confirmed with DOIs |
| 46 | arXiv API | abstracts 1405.0608, 1507.02803, 2006.05320, 1008.2740, 1804.04247, 1509.06360; quant-ph/0512249, cond-mat/0701608, cond-mat/0505140, quant-ph/0601075, hep-th/9408081, hep-th/9804132, hep-th/0604060 | read |
| 47 | WebSearch | metastable states or slow modes of fine lattice dynamics invisible to block-spin or coarse-grained observables "conditional expectation" renormalization group "lattice artifact" dislocations decouple under blocking stochastic | nothing on point |
| 48 | WebSearch (extended) | counterexample "spectral gap" Glauber OR heat-bath dynamics does not imply exponential decay of correlations infinite-range interactions Gibbs measure "conditional mutual information" decays exponentially but correlations do not | nothing on point |
| 49 | WebSearch | "approximate tensorization" entropy "systematic scan" hypercontractivity counterexample three blocks "does not imply" OR "fails" block factorization ordered sweep | 2609.05750, 2307.08212, 2011.02075; no counterexample |
| 50 | arXiv PDF | 2609.05750 | Thms 1.2, 1.7 and AI disclosure read |
| 51 | arXiv API | `all:"Yang-Mills" AND (all:"logarithmic Sobolev" OR all:"log-Sobolev" OR all:"Poincare inequality")`; `all:"lattice gauge" AND (all:"Markov random field" OR all:"conditional mutual information" OR all:"non-Gibbsian")`; `all:"vacuum wave functional" AND all:"lattice" AND (all:"non-local" OR all:"nonlocal")`; `(all:"Yang-Mills" OR all:"lattice gauge") AND all:Langevin AND (all:metastab* OR all:"spectral gap" OR all:"slow mixing")` | 2, 0, 0, 0 hits |
| 52 | Inspire API | `refersto:arxiv:2610.35286`, `refersto:arxiv:hep-lat/0209088` | malformed queries (parsed as free text, irrelevant output); discarded |
| 53 | Inspire API | `arxiv:2610.35286` (0 hits: not indexed); `arxiv:2204.12737`; `refersto:recid:594489`; `refersto:recid:2072947 and (t log-Sobolev or t Langevin or t "weak coupling" or t Poincare or t "mass gap")` | 26 citations of hep-lat/0209088 listed, none on dynamics; 3 filtered citations of SZZ |
| 54 | Inspire API | `a Drell and a Quinn and a Svetitsky and a Weinstein and t variational`; `a Heys and a Stump and t variational` | abstracts read |
| 55 | Semantic Scholar API | two paper-search queries (time-slice marginal / Markov random field; Langevin gap / centre vortex) | failed, HTTP 429 |
| 56 | arXiv API | abstracts hep-lat/0403001, 1009.5228 | failed, HTTP 429; not retried |

## Bibliography (verified entries only)

OPENED (text read in this session):

* J. Greensite, Š. Olejník, "k-string tensions and center vortices at large N", JHEP 09 (2002) 039, arXiv:hep-lat/0209088.
* J. Greensite, Š. Olejník, "Center vortices at N > 4 colors", Nucl. Phys. B Proc. Suppl. 119 (2003) 679, arXiv:hep-lat/0209138.
* L. Eriksson, "Volume-Uniform Exponential Mixing Collapse, Non-Abelian Bianchi Dimensional Jump, and Weak-Coupling Large-N Decay for Multi-Plaquette d-Dimensional SU(N) Wilson Lattice Yang-Mills Theory", AIRR ARR-2026-1EK8XY3VEJ9J78K0 v1, 13 Dec 2026, https://airr.science/papers/ARR-2026-1EK8XY3VEJ9J78K0/versions/v1/ (not peer reviewed).
* L. Eriksson, "Exact Arrhenius Depth, Permanent Center-Vortex Metastability, …", AIRR ARR-2026-7EAAAW7WP28SQBKR v1, 12 Dec 2026, https://airr.science/papers/ARR-2026-7EAAAW7WP28SQBKR/ (abstract page only).
* AIRR catalogue index, https://airr.science/assets/search-index.json (abstracts of ARR-2026-07B3DXCRZ48VHA9G, -4MJFWXS04X9WP8TJ, -2MF2AYPVBX9V5T7Y, -0G3K2JDS6F93CTZJ, -6RKVSY9K529RTVRV, -3TG8KQ8WTF9M4SP7).
* J. Piazza, H. Shen, "Log-Sobolev inequality for 2D SU(N) lattice gauge theory at all couplings", arXiv:2610.35286.
* H. Shen, R. Zhu, X. Zhu, "A stochastic analysis approach to lattice Yang–Mills at strong coupling", Comm. Math. Phys. 400 (2023) 805, arXiv:2204.12737.
* P. A. Faria da Veiga, M. O'Carroll, "On Yang-Mills stability bounds and plaquette field generating function", arXiv:2205.07376.
* T. Rindlisbacher, K. Rummukainen, A. Salami, "Bulk-preventing actions for SU(N) gauge theories", Phys. Rev. D 108 (2023) 114511, arXiv:2306.14319 (in part).
* A. Cherman, T. Jacobson, M. Neuzil, "1-form symmetry versus large N QCD", JHEP 02 (2023) 192, arXiv:2209.00027 (reference list only).
* R. Peyre, "Tensorizing maximal correlations", arXiv:1004.1602 (Thm 1.1.19).
* V. Anantharam, A. Gohari, S. Kamath, C. Nair, "On maximal correlation, hypercontractivity, and the data processing inequality studied by Erkip and Cover", arXiv:1304.6133 (Thm 2).
* J. Greensite, Š. Olejník, "Dimensional reduction and the Yang-Mills vacuum state in 2+1 dimensions", Phys. Rev. D 77 (2008) 065003, arXiv:0707.2860.
* A. Lodhia, S. Sheffield, X. Sun, S. Watson, "Fractional Gaussian fields: a survey", arXiv:1407.5598.
* S. Cao, S. Sheffield, "Fractional Gaussian forms and gauge theory: an overview", arXiv:2406.19321.
* D. Bolin, K. Kirchner, "The rational SPDE approach for Gaussian random fields with general smoothness", arXiv:1711.04333.
* A. van Enter, R. Fernández, A. Sokal, "Regularity properties and pathologies of position-space renormalization-group transformations", J. Stat. Phys. 72 (1993) 879, arXiv:hep-lat/9210032.
* M. Wolf, F. Verstraete, M. Hastings, J. I. Cirac, "Area laws in quantum systems: mutual information and correlations", Phys. Rev. Lett. 100 (2008) 070502, arXiv:0704.3906.
* J.-R. Chazottes, F. Redig, "Relative entropy, Gaussian concentration and uniqueness of equilibrium states", arXiv:2112.11326.
* O. Fawzi, R. Renner, "Quantum conditional mutual information and approximate Markov chains", Comm. Math. Phys. 340 (2015) 575, arXiv:1410.0664.
* T. Kuwahara, K. Kato, F. Brandão, "Clustering of conditional mutual information for quantum Gibbs states above a threshold temperature", Phys. Rev. Lett. 124 (2020) 220601, arXiv:1910.09425 (in part).
* J. Fröhlich, J. Imbrie, "Improved perturbation expansion for disordered systems: beating Griffiths singularities", Comm. Math. Phys. 96 (1984) 145–180 (scan at uva.theopenscholar.com/files/john-imbrie/files/improvedperturbation.pdf).
* J. Dimock, "The renormalization group according to Balaban II. Large fields", arXiv:1212.5562.
* M. Kastoryano, J. Eisert, "Rapid mixing implies exponential decay of correlations", J. Math. Phys. 54 (2013) 102201, arXiv:1303.6304.
* C. Henderson, G. Menz, "Equivalence of a mixing condition and the LSI in spin systems with infinite range interaction", arXiv:1410.3924 (in part).
* A. Blanca, M. T. Rafid, "Optimal mixing of the systematic scan dynamics via approximate tensorization of entropy", arXiv:2609.05750.

ABSTRACT verified (arXiv or Inspire record read; body not opened):

* C. Bachas, R. Dashen, Nucl. Phys. B 210 (1982) 583, doi:10.1016/0550-3213(82)90181-X. M. Creutz, Phys. Rev. Lett. 46 (1981) 1441, doi:10.1103/PhysRevLett.46.1441. G. Bhanot, M. Creutz, Phys. Rev. D 24 (1981) 3212, doi:10.1103/PhysRevD.24.3212. B. Lucini, M. Teper, U. Wenger, JHEP 02 (2005) 033, arXiv:hep-lat/0502003.
* S. Drell, H. Quinn, B. Svetitsky, M. Weinstein, Phys. Rev. D 19 (1979) 619, doi:10.1103/PhysRevD.19.619. D. Heys, D. Stump, Phys. Rev. D 29 (1984) 1791, doi:10.1103/PhysRevD.29.1791; Phys. Rev. D 30 (1984) 2674, doi:10.1103/PhysRevD.30.2674.
* I. Kogan, A. Kovner, arXiv:hep-th/9408081. D. Karabali, C. Kim, V. P. Nair, arXiv:hep-th/9804132. R. Leigh, D. Minic, A. Yelnikov, arXiv:hep-th/0604060. J. Greensite et al., arXiv:1102.3941. J. Greensite, Š. Olejník, arXiv:1310.6706. M. Kawamura, K. Maeda, M. Sakamoto, arXiv:hep-th/9607176.
* F. Verstraete, M. Wolf, D. Perez-Garcia, J. I. Cirac, arXiv:quant-ph/0601075. F. Verstraete, J. I. Cirac, arXiv:cond-mat/0505140. P. Zanardi, N. Paunković, arXiv:quant-ph/0512249. H.-Q. Zhou, J. P. Barjaktarevič, arXiv:cond-mat/0701608.
* K. Kato, F. Brandão, arXiv:1609.06636. S. Sang, T. Hsieh, arXiv:2404.07251. Y.-H. Chen, arXiv:2609.02141. H. Nishikawa, T. Kuwahara, arXiv:2612.25936. C.-F. Chen, C. Rouzé, arXiv:2504.02208.
* L. Bertini, E. Cirillo, E. Olivieri, arXiv:1110.5799, 1110.6028, 1110.6034. J.-R. Chazottes, J. Moles, F. Redig, E. Ugalde, arXiv:2006.05320. J. Dimock, arXiv:1108.1335, 1304.0705.
* F.-Y. Wang, arXiv:1305.4460. P. Caputo, G. Menz, P. Tetali, arXiv:1405.0608. K. Marton, arXiv:1507.02803. P. Caputo, D. Parisi, arXiv:2004.10574. A. Blanca et al., arXiv:2103.07459. J. Liu, T. Courtade, P. Cuff, S. Verdú, arXiv:1702.06260.
* R. Bauerschmidt, T. Bodineau, arXiv:1907.12308. R. Bauerschmidt, B. Dagallier, arXiv:2202.02295, 2202.02301. R. Bauerschmidt, T. Bodineau, B. Dagallier, arXiv:2307.07619.
* H. Shen, R. Zhu, X. Zhu, arXiv:2401.13299. H. Shen, arXiv:2611.39042. S. Cao, R. Nissim, S. Sheffield, arXiv:2509.04688. R. Nissim, arXiv:2510.22788. I. Chevyrev, H. Shen, arXiv:2302.12160. Y. Meurice, arXiv:2612.06189.
* Y. Gu, J.-C. Mourrat, arXiv:1601.06408. I. Bailleul et al., arXiv:2312.15511. F. Redig, S. Rœlly, W. Ruszel, arXiv:0909.4640. A. Galves et al., arXiv:1008.2740. A. Gandolfi, arXiv:1804.04247.

RECORD verified through Crossref (existence and bibliographic data only):

* R. Holley, S. Kusuoka, D. Stroock, J. Funct. Anal. 83 (1989) 333, doi:10.1016/0022-1236(89)90023-2. J. Fröhlich, R. Israel, E. Lieb, B. Simon, Comm. Math. Phys. 62 (1978) 1, doi:10.1007/BF01940327. H. Witsenhausen, SIAM J. Appl. Math. 28 (1975) 100, doi:10.1137/0128010.
* R. Schonmann, Comm. Math. Phys. 124 (1989) 1, doi:10.1007/BF01218465. J. Bricmont, A. Kupiainen, R. Lefevere, Comm. Math. Phys. 194 (1998) 359, doi:10.1007/s002200050362. R. Kotecký, D. Preiss, Comm. Math. Phys. 103 (1986) 491, doi:10.1007/BF01211762.
* O. Rothaus, J. Funct. Anal. 64 (1985) 296, doi:10.1016/0022-1236(85)90079-5. L. Miclo, Invent. Math. 200 (2014) 311, doi:10.1007/s00222-014-0538-8. D. Stroock, B. Zegarlinski, Comm. Math. Phys. 144 (1992) 303, doi:10.1007/BF02101094. F. Martinelli, E. Olivieri, Comm. Math. Phys. 161 (1994) 447 and 487, doi:10.1007/BF02101929, 10.1007/BF02101930. N. Yoshida, Ann. Inst. H. Poincaré Probab. Stat. 37 (2001) 223, doi:10.1016/S0246-0203(00)01066-9. F. Cesi, Probab. Theory Related Fields 120 (2001) 569, doi:10.1007/PL00008792. P. Dai Pra, A. Paganoni, G. Posta, Ann. Probab. 30 (2002) 1959, doi:10.1214/aop/1039548378. R. Holley, D. Stroock, J. Stat. Phys. 46 (1987) 1159, doi:10.1007/BF01011161. M. Dyer, A. Sinclair, E. Vigoda, D. Weitz, Random Struct. Algorithms 24 (2004) 461, doi:10.1002/rsa.20004.
* R. Feynman, Nucl. Phys. B 188 (1981) 479, doi:10.1016/0550-3213(81)90005-5. J. Greensite, Nucl. Phys. B 158 (1979) 469, doi:10.1016/0550-3213(79)90178-0. P. W. Anderson, Phys. Rev. Lett. 18 (1967) 1049, doi:10.1103/PhysRevLett.18.1049.

## Unverified leads

* P. Csáki, J. Fischer, Magyar Tud. Akad. Mat. Kutató Int. Közl. 8 (1963) 27–51: known here only through
  Peyre's citation "[13, Theorem 6.2]"; no Crossref record.
* Yu. Rozanov (1977), Markov criterion for Gaussian fields: known only through Bolin–Kirchner's sentence.
  Pitt (1971) and Künsch (1979) on Gaussian Markov fields: recalled from training, NOT verified.
* Guionnet–Zegarlinski, "Lectures on logarithmic Sobolev inequalities" (2003), §8.3: known through
  Shen–Zhu–Zhu's citation.
* Content of Bachas–Dashen beyond the abstract; content of Holley–Kusuoka–Stroock; Georgii's "Gibbs measures
  and phase transitions" (boundary-order relative entropy); Glimm–Jaffe–Spencer, Ginibre, Lebowitz, Percus
  (duplicate variables); Brydges' Les Houches course; Balaban's Comm. Math. Phys. papers; Griffiths–Pearce
  and Israel (known through van Enter–Fernández–Sokal); Kennedy, Haller–Kennedy; Maes–Vande Velde;
  Lörinczi (mp_arc 96-94): recalled from training or seen in search summaries, NOT verified.
* A paper attributed to "Pei" (submitted 11 Nov 2026), "Log-Sobolev inequality for two-dimensional lattice
  gauge theories at all couplings, including U(1) and U(N)", appeared in two web-search summaries with an
  alphaxiv URL; the arXiv API query `all:"log-Sobolev" AND (all:"lattice gauge" OR …)` does not return it.
  NOT verified.
* Zenodo record 24126904 (2026), chessboard estimate "on tori with an arbitrary even number of cells per
  direction": search summary only.
* Wheeler / Hatfield-type textbook statements of the free Maxwell vacuum functional; Arisue–Kato–Fujiwara
  1983; Halliday–Schwimmer and Brower–Kessler–Levine on Z_N monopoles: recalled or summary only.
* Alev–Parzanchevski, APPROX/RANDOM 2026, Theorem 9 (cited in `scan-entropy.md`): not checked.
* Eriksson GitHub repository `lluiseriksson/ym2d-all-coupling-lsi`: search summary only.

## Coverage limits

* Bachas–Dashen 1982 is paywalled; the SU(N > 4) statement is verified only through Greensite–Olejník's
  two accounts and their explicit proof.
* The Eriksson manuscripts are non-refereed and AI-assisted; I read theorem statements, not proofs. Dates
  are those shown by AIRR. The ai.viXra series (2602.00xx) was not searched by this track beyond what
  `lsi-claim.md` and track M7 record.
* viXra, preprints.org, hexagonmath.org and GitHub were reached only through web search; no keyword scan
  comparable to the AIRR one was possible. Semantic Scholar was rate-limited (no results); zbMATH was not
  queried. arXiv API phrase queries are narrow, so zero hits are weak evidence.
* Books and pre-arXiv papers (Georgii, Glimm–Jaffe, Seiler, Balaban, Rozanov, Holley–Stroock,
  Stroock–Zegarlinski, Martinelli–Olivieri, Cesi, Rothaus) were not opened; where a classification depends
  on them it says so.
* For CS, PA, SL, ED, LD, SW I compared statements and hypotheses, not proofs, and the specific-entropy /
  hydrodynamic-limit literature relevant to ED was only sampled. The classifications "Incremental extension"
  and "Potentially novel result (routine)" for these are judgements with medium or lower confidence.
* The two counterexample notes received one search each.
* Not covered: `lsi-claim.md` §3 (frozen-boundary counterexamples, including its use of
  Fröhlich–Simon–Spencer), its winding/toron bound (4), `reviews/extensive-information.md`,
  `reviews/slice-markov.md`, `reviews/bare-star-information.md`.
* Failure to find prior work is evidence of possible novelty, not proof.
