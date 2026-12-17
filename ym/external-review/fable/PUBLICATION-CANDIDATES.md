# Publication assessment

Reviewed checkpoint: `research/yang-mills` at `c9669cc763c3d613305dfeec9759d7e3b05e153e`.
Correctness is assessed in [MATHEMATICAL-AUDIT.md](MATHEMATICAL-AUDIT.md) and
novelty in [NOVELTY-REVIEW.md](NOVELTY-REVIEW.md). Nothing in this file has
been submitted, posted or sent to anyone.

## 1. Verdict in brief

- **No result is a major contribution (class A), and none is ready to submit.**
- **One body of work is a credible candidate for a serious specialist journal
  (class B, conditionally):** the weak-coupling regularity theory for
  four-dimensional Wilson lattice gauge fields, uniform in boundary data
  (results WF, WC, WM, then UV, WE, MC). It is independent of the Millennium
  problem and of the external 2026 construction.
- **Two further items could become publishable incremental papers (class C):**
  the covariant Green kernel results (CG, CT), and a short note on the
  stress-tensor criterion (D, U).
- **Everything else is class D or E**, and one framing is class F.

The class B rating is conditional on three things that have not happened: the
proofs written out in full, a human specialist checking them, and a specialist
confirming the novelty findings. My confidence in the rating is medium.

**Classification scale** (from the review brief):
A potentially major; B strong candidate for a serious specialist journal;
C potentially publishable incremental contribution; D interesting note needing
substantial development; E correct but insufficiently novel or significant;
F incorrect, unsupported or unsuitable.

| Item | Results | Class | Ready for expert review? |
| --- | --- | --- | --- |
| Paper 1 | WF, WC, WM (with DF, WB) | B, conditional | No: needs a full write-up |
| Paper 2 | UV, WE, MC, with EX and LR as an application | B−/C+, conditional | No |
| Paper 3 | CG, CT | C | No |
| Note 4 | D, U | C (short note) | Closest: a 6–10 page note could be drafted directly |
| — | EX and LR standalone; LP; ED as a general lemma; HT with ST; RB axiomatised; TF-s; B | D | No |
| — | P, EV, TF-t, NE, BS, SB, MH, C, N, R, WD, CQ, the reductions SG, CL, LD, LO, SW, MI, K | E | — |
| — | "Eriksson's uniform log-Sobolev theorem is false" as a published claim | F | — |

## 2. Paper 1 — interior regularity at weak coupling

**Proposed title.** *Filling inequalities and boundary-uniform plaquette bounds
for four-dimensional lattice Yang–Mills theory at weak coupling*

**Proposed abstract.** We study Wilson's lattice gauge theory on Z⁴ with a
compact, connected, simply connected structure group. First, we prove a filling
inequality: the link field in a box can be replaced, without changing any
boundary link, by a field whose action is at most C min{H, H^{3/4}}, where H is
a scale-invariant measure of the action in a surrounding annulus. As a
consequence every configuration on Z⁴ whose action cannot be lowered by a
finite modification is flat; this fails for quotients by a nontrivial finite
central subgroup.
Second, we prove a gauge-invariant small-energy regularity estimate for
almost-minimisers. Third, for the Gibbs measure at inverse coupling β in a box
of radius n with arbitrary boundary links, we show that the central plaquette
satisfies ‖1 − U_p‖_{L^p} ≤ C(n^{-2} + (p/β)^{1/2}) for all p ≥ 2, uniformly in
the boundary data, and that both terms are necessary. The proof combines the
deterministic estimates with a Schwinger–Dyson identity for a field-dependent
variation built from the covariant Green function. Constants are not
effective.

**Central theorems.** G ⊂ U(d) compact, connected, simply connected;
s(U) = 1 − Re Tr U/d; E(Q) the sum of s over plaquettes of Q; B_R a lattice
cube of radius R.

1. *Filling* (WF (1)). For 1 ≤ w ≤ R and any link field on B_{R+w}, let A be
   the action on plaquettes of B_{R+w} outside the interior of B_R. There is a
   box Q with B_R ⊂ Q ⊂ B_{R+w} and a field on Q with the same boundary links
   and action at most C min{H, H^{3/4}}, H = (R/w)²A.
2. *Ground states* (WF corollary). A field on Z⁴ that no finite modification
   improves is flat. For G/Γ with Γ a nontrivial finite central subgroup,
   nonflat such fields exist. (Review track M3 argues the same for U(1); that
   argument is not in the project and would have to be written and checked.)
   The statement concerns global improvement only: local minima in the usual
   sense need not be flat.
3. *Small-energy regularity* (WC (1)). If E(B_{8R}) ≤ ε, the central plaquette
   chord is at most C R^{-2}E(B_{8R})^{1/2} plus a dyadic sum of energies and
   square roots of available action drops.
4. *Moments* (WM). For the Gibbs measure in B_n with arbitrary boundary links,
   β ≥ 2 and p ≥ 2: ‖M(0)‖_{L^p} ≤ C_G(n^{-2} + (p/β)^{1/2}). Hence
   P(M(0) > t) ≤ C e^{−cβt²} for t ≥ C n^{-2}, with a matching lower bound.

**Original contributions.** The nonlinear filling inequality and the flatness
theorem; a gauge-free lattice regularity estimate; the first pointwise,
all-moment plaquette bound for a nonabelian lattice gauge theory in four
dimensions that is uniform in boundary conditions; the identification of the
two scales n^{-2} and β^{-1/2}.

**Closest prior literature.** Chatterjee, "The leading term of the Yang–Mills
free energy" (arXiv:1602.01222); Faria da Veiga–O'Carroll (arXiv:2205.07376);
Bhattacharjee et al. (30 October and 20 November 2026 manuscripts: single-cube
SU(2) extension lemma; box-averaged bounds for every exterior); Uhlenbeck's
small-energy regularity; Caniato–Parise and Petrache–Rivière for continuum
filling; Lüscher and Phillips–Stone on lattice topology.

**Required corrections.**
- Cite the Bhattacharjee et al. extension lemma and bounds, and state exactly
  what is extended.
- Fix the slip in WC (8) (K ≥ 20).
- State "both scales necessary" precisely: (p/β)^{1/2} up to min(1,·); the
  n^{-2} example for a general group, not only SU(2).
- Say plainly that the constants are non-effective and the theorem is
  asymptotic.
- Remove every dependence on files under `ym/reviews/`.

**Remaining mathematical obligations.**
- Write DF §4 and the rounding conventions of the radial collar filling in full;
  these were checked only in outline.
- Give a complete proof of the lattice Sobolev and covariant elliptic
  estimates, or cite precise sources.
- Decide whether the exponent 3/4 is optimal (numerics suggest so; no lower
  bound is known).
- Consider making the constants explicit for SU(2).

**Recommended verification.** A specialist in probabilistic lattice gauge
theory or geometric analysis reads the full manuscript. A second reader checks
the topological steps (extension over cells using π₁ and π₂). Monte Carlo for
SU(2) and SU(3) on larger boxes than this review used. Optional formalisation
of the combinatorial multiplicity counts.

**Disciplines.** Probability; mathematical physics; geometric analysis.

**Plausible venues.** Communications in Mathematical Physics or Annales Henri
Poincaré (rigorous lattice gauge theory is core to both); Probability Theory
and Related Fields or Journal of Functional Analysis (Chatterjee's free-energy
paper appeared in the latter); Probability and Mathematical Physics (which
published Chatterjee's Yang–Mills–Higgs scaling limit).

**Readiness.** Not ready. The material is four terse notes totalling about
50 KB that refer to each other and to review files. A complete manuscript would
run to an estimated 40–70 pages.

## 3. Paper 2 — the local Maxwell limit

**Proposed title.** *A local Gaussian limit for lattice Yang–Mills theory at
weak coupling, and the thermal boundary scale*

**Proposed abstract.** For Wilson's lattice gauge theory in four dimensions at
inverse coupling β, we show that the fluctuation field β^{1/2} log(holonomy),
read in a tree gauge on a fixed finite patch, converges in total variation to
lattice Maxwell theory: a centred Gaussian whose covariance is the projection
onto exact two-forms, with independent colour components. On a periodic torus
with sides at least M, log β ≤ M ≤ β^{1/6}, the distance on a k-cube is at most
C(k⁴/M)^{1/2}, for every compact matrix group of positive dimension. In a box of radius n with
arbitrary boundary links and a simply connected group, the limit holds
uniformly in the boundary if and only if n/β^{1/4} → ∞; at any fixed ratio the
boundary can sustain a coherent curvature of the size of thermal fluctuations.
As an application, the law of the field on one time slice is asymptotically
singular, with affinity at most exp(−cV/(R+1)³), with respect to every positive
density whose single-link conditional laws have range R.

**Central theorems.** UV (`maxwell-scale.md` (2)); MC including the converse;
EX. Supporting: WE, the restriction lemma and entropy projection inequality,
the time-replication inequality, the planar-curl test.

**Original contributions.** A total-variation limit to the massless Gaussian
theory for a nonabelian lattice gauge theory; uniformity in boundary data with
an exact threshold; the scale β^{1/4} as a sharp threshold; the quantitative
non-Markov property of the time-slice law.

**Closest prior literature.** Chatterjee (arXiv:1602.01222, arXiv:2401.10507);
Brennecke (arXiv:2511.07297); Rajasekaran–Yakir–Zhou (arXiv:2603.24555);
Misumi (arXiv:2612.00849, Lemma 9); Bhattacharjee et al. for the scale
(β/log β)^{1/4}; Greensite–Olejník and Cao–Sheffield for the non-Markov
mechanism.

**Required corrections.**
- Move the "only if" half of MC and its free-energy asymptotic from
  `reviews/wilson-centered-independent.md` into the paper with a full proof.
- Replace the convenience exponent 1/1000, or state the threshold it implies
  (content begins near β ≈ 10^301).
- Cite Misumi, Rajasekaran–Yakir–Zhou and the face-moment precedent.
- State that the time-period hypothesis in EX is necessary, and that the
  excluded class of trial states is narrow.

**Remaining obligations.** A written proof of MC §5 or its removal; an explicit
adverse boundary for the converse (at present it is an existence statement by
conditioning); a decision on whether the quarter-power variants are included.

**Recommended verification.** As Paper 1, plus an expert on Gaussian
approximation of Gibbs measures.

**Disciplines and venues.** As Paper 1. If Paper 1 is accepted, a sequel in the
same journal is natural. Standing alone the rating is lower (C+), because the
rate is extremely weak and the result is what experts expect.

**Readiness.** Not ready. It depends on Paper 1.

## 4. Paper 3 — covariant Laplacians in a Wilson gauge field

**Proposed title.** *Annealed screening and Lifshitz tails for covariant
Laplacians in weakly coupled lattice gauge fields*

**Proposed abstract.** Let L_U be the covariant Laplacian on Z⁴ twisted by a
unitary representation, without invariant vectors, of a connected compact Lie
group, where the link variables U are distributed by a Wilson lattice gauge
measure at inverse coupling β. We prove that the Green kernel decays
exponentially in every moment, (E‖G_U(x,y)‖^p)^{1/p} ≤ C(1+|x−y|)^{-2}
exp(−c|x−y|(log(1+p/β)/p)^{1/2}), uniformly in the volume, the boundary
condition and the Gibbs state, with constants depending on the group and the
representation; in particular the annealed screening length is
O(β^{1/2}). The operator nevertheless has no spectral gap: its integrated
density of states N(s) satisfies −log N(s) ≍ s^{-2} log(1/(βs)), and its lowest
Dirichlet eigenvalue in a box of side R is of order (log log R/log R)^{1/2}.
The proofs use a conditional anti-concentration estimate for local holonomies
that requires only a lower bound on the Hessian of the log-density.

**Central theorems.** CG (1) and its corollary for D G D*; CT (1) and (2).

**Original contributions.** The first annealed decay estimate for a covariant
Green kernel in a weakly coupled gauge field with the correct order of the
length; a Lifshitz tail for matrix-valued, Gibbs-distributed connections with
matched β-dependence; a small-ball argument that needs no mixing.

**Closest prior literature.** Kosygina–Mountford–Zerner; Mountford–Mourrat;
David–Gloria–Mayboroda (scalar weak killing); Kassel–Lévy (Kato inequality for
connection Laplacians); Nakamura and Ueki (random magnetic Lifshitz tails);
Brydges–Fröhlich–Seiler; Greensite et al. (numerics on covariant Laplacian
eigenmodes); the lattice tadpole mass in perturbation theory.

**Required corrections.** The condition on the constant in (4); the wording in
CT §1; state that the lower tail bound needs a stationary state; move the
stronger moment length from review files into the paper or drop it; state that
the proof's constant is numerically empty and compare it with the measured
length (about 1.45 β^{1/2} for U(1)).

**Remaining obligations.** Read Brydges–Fröhlich–Seiler I and Bałaban's
propagator papers in full for a possible precedent (this review saw abstracts
only). A matching lower bound on the screening length would raise the paper
considerably; the project claims one in an unaudited review file.

**Disciplines.** Random operators; probability; mathematical physics.

**Plausible venues.** Annales Henri Poincaré; Journal of Statistical Physics;
Journal of Mathematical Physics; Journal of Spectral Theory; Letters in
Mathematical Physics for a shortened version.

**Readiness.** Not ready, but the closest of the three papers: the two notes
are self-contained apart from one input from Paper 1 (the sharp tail with
arbitrary exterior), which can be dropped.

## 5. Note 4 — a stress-tensor criterion

**Proposed title.** *The vacuum channel of the energy density controls the mass
gap up to a factor two*

**Proposed abstract.** In a Wightman quantum field theory with a unique vacuum
and a local energy density T₀₀ whose smeared integrals implement time
translations on the polynomial field algebra, suppose the vectors T₀₀(g)Ω have
no spectral weight at energies in (0,m). We show that the Hamiltonian has no
spectrum in (0,m/2). The constant is attained by the free massive scalar field.
The same holds with the zero-momentum shear channel. The proof applies the
Jost–Lehmann–Dyson analytic completion to matrix elements of a commutator
between a low-energy vector and the vacuum, in the manner of the
Ezawa–Swieca proof of Goldstone's theorem. No particle interpretation is
assumed.

**Central theorems.** D; U (d ≤ m₂ ≤ 2d); possibly TF-s after a full check.

**Original contributions.** A rigorous, particle-free form of the statement
that the stress tensor couples to every state, with a sharp constant.

**Closest prior literature.** Ezawa–Swieca 1967; Borchers 1985 and 2002; Xu
(arXiv:2612.20720), which must be cited with the difference stated; Karateev
and Karateev–Kuhn–Penedones for the form-factor normalisation; Dybalski 2010;
Buchholz (hep-th/9511023).

**Required corrections.** List the covariance, adjoint and temperedness
assumptions on T. Say explicitly that the result is an equivalence up to the
factor two, not a reduction of the mass gap problem.

**Remaining obligations.** Open and read Łopuszański, Commun. Math. Phys. 38
(1974) 317, and Buchholz–Fredenhagen 1979; give a self-contained proof of the
completion step or cite Borchers precisely.

**Disciplines.** Axiomatic and algebraic quantum field theory.

**Plausible venues.** Letters in Mathematical Physics; Annales Henri Poincaré;
Journal of Mathematical Physics.

**Readiness.** A draft could be prepared directly from `stress.md`,
`shear.md` and the two internal proofs of the completion step. A referee may
well judge it folklore. The overlap with Xu, written by the same model family
three days earlier, needs a frank statement.

## 6. Items rated D

| Item | What would be needed |
| --- | --- |
| EX, LR on their own | Best folded into Paper 2. Alone, the excluded class (strictly finite-range positive Gibbs densities) is too narrow |
| LP | A converse to known forward results. Needs an instance where the hypothesis can be verified |
| ED as a general lemma | Restate for any translation-invariant Gibbs measure with a surface-order exchange bound: a log-Sobolev defect of order o(volume) tightens with the same constant. If that holds in generality it is a clean statement for the functional-inequality literature; it must be separated from the external construction and compared with the Rothaus-lemma literature |
| HT with ST | A rigorous lattice Stefan–Boltzmann law in a microscopic window. Correct; of limited interest by itself |
| TF-s | A full verification (it was only partly checked) and a proper literature search |
| B | Its hypothesis is close to its conclusion; of interest only if the hypothesis can be verified somewhere |
| RB | Axiomatise the properties of a blocked lattice law that are used, prove the band statement from them, and test on a solvable model |

## 7. Items rated E or F

- **E.** P (only a better threshold constant over the earlier 2026 purity
  manuscripts); EV, TF-t, NE (known or elementary); BS (self-published by Eriksson
  about four days earlier, classical input from 1982); SB (routine once BS and the
  blocking channel are given); MH, C, N, R (standard); WD (the bound is never
  small); CQ (standard physics); SG, CL, LD, LO, SW, MI, K (restatements of the
  gap or stronger).
- **F.** Presenting the centre-star bound as a refutation of Eriksson's
  theorem. The external paper, read as a whole, does not claim β-uniformity, and
  it was retracted by its author before the project's review. A comment on Faizal–Shabir §10 would
  be accurate but should cite Liu's earlier comment and is of low value.

## 8. AI disclosure, verification and accountability

The mathematics was generated by GPT-6.3 Astra and reviewed internally by the
same model family. This external review was carried out by Claude. No human
has checked any proof. Before anything is submitted:

1. **Human authorship and responsibility.** A named human author must
   understand and vouch for every step. To my knowledge the major publishers
   and arXiv do not accept an AI system as an author and require disclosure of
   AI use; policies were changing during 2026, so check each venue's current
   rules.
2. **Full disclosure.** State in the paper that the results and first proofs
   were produced by an AI system, which one, that internal checks were by the
   same model family, and that an independent AI review found no error. Do not
   describe AI review as peer review.
3. **Specialist human verification before submission.** At least one expert in
   the field should read the complete manuscript. For Paper 1 the topological
   extension steps and the compactness arguments deserve the closest reading.
4. **Novelty confirmation by people.** Several of the closest precedents are
   unrefereed 2026 manuscripts that a search may miss. Ask specialists.
5. **Provenance.** Keep the repository history. Publish the reviewed revisions
   so that an editor can see what was checked.
6. **Expect scepticism.** The year 2026 produced many AI-written Yang–Mills
   manuscripts, several withdrawn. Do not put "mass gap" or "Millennium" in the
   title or abstract of any of these papers. They are papers about lattice
   gauge theory at weak coupling, random operators and axiomatic field theory.
