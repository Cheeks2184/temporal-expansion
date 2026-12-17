# M8 statement-first notes (written before reading proof bodies or internal reviews)

Written 17 December 2026 after reading ONLY: the ledger rows SG, RB, RF, MS;
`ym/proofs/retained-gap.md` lines 1-45 (statement section 1 and, unavoidably,
the first three paragraphs of section 2); `ym/proofs/retained-band.md` lines
1-40 (abstract and section 1, which defines the spaces); `ym/reviews/coarse-source.md`
lines 1-32 (abstract and section 1). For RF I had read only the ledger row.
No internal review had been opened.

## Setting as I understand it

Fine object: periodic Wilson lattice gauge law at level N (spacing l0/D_N).
"Retained" object: the level-k link field V_k obtained from V_N by the
external construction's chain of stochastic blocking kernels K_i (block
averaging plus prescribed noise, shared site/bond choices). nu = law of V_k
after N -> infinity, then period -> infinity. V_k is therefore a noisy,
coarse-grained function of the fine field, and nu is not an explicitly given
Gibbs law.

## SG (retained-gap)

Statement in my words. Let B_ff(n) = nu[(Theta d f)(tau_n d f)], d = 1 - tau_1,
tau_n = time shift by n reference units. Hypothesis (2): there is ONE m > 0
such that for every f in a countable list of gauge-averaged rational
polynomials on finite boxes, liminf_n |B_ff(n)|^(1/n) <= e^(-m). Constants in
front may depend on f; only the rate is common. Conclusion: in every "covered
character phase" the physical Hamiltonian has no spectrum in
(0, (1/(2 l0)) min{m, D_k/(4 X^2)}).

Quantifier order: exists k large (threshold from the construction), then nu
is fixed, then exists m, then for all f. The conclusion's rate is the minimum
of the hypothesised rate and a construction-dependent rate that diverges with k.

My reading of what the hypothesis is. If the retained functions at positive
time form an OS Hilbert space H_k with a self-adjoint positive contraction T
(one reference step), then B_ff(2u+d) = <(1-T)T^u f, T^d (1-T)T^u f>. Because
this is a moment sequence of a positive measure on [0,1] it is nonnegative and
log-convex in d; a liminf rate along any subsequence then gives the bound for
every d with the d=0 value as the only prefactor. Vectors (1-T)T^u f are dense
in the orthocomplement of ker(1-T) modulo ker T. Hence (2) is EXACTLY the
statement "T restricted to H_k minus its invariant vectors has norm <= e^(-m)",
i.e. the retained transfer operator has a spectral gap m above its (possibly
multi-dimensional) invariant subspace. That is a mass gap statement for an
effective lattice gauge law at fixed lattice spacing l0/D_k and large effective
coupling parameter X ~ beta_k (weak coupling), which is the classical open
problem in Balaban-type programmes. My expectation before reading: the
reduction is logically fine but relocates the problem.

Independent proof sketch.
(a) Positivity without reflection positivity of nu itself: if the blocking
noise on the two sides of the reflection plane is independent given V_N, and
the kernels commute with reflection and with translations by coarse units,
then for F,G functions of V_k supported at positive time beyond a buffer,
nu[(Theta F)G] = mu_N[(Theta F~) G~] with F~ = E[F | V_N] a function of fine
positive-time links. The right side is a Wilson OS pairing, positive because
the Wilson transfer matrix is positive (Luscher 1977; Osterwalder-Seiler 1978,
from memory). On a periodic lattice the pairing is
Tr(T^a A* T^b A)/Tr T^P = sum |A_xy|^2 lam_x^a lam_y^b >= 0 and is a positive
combination of exponentials in the extra separation, hence log-convex.
(b) Physical vectors are fine-level objects, not functions of V_k. To transfer
decay I need: after time translation by t the fine vector is within
C e^(-g t) of the closed span of retained vectors. That would follow from
exponential conditional mixing of the fine field given V_k (fluctuation field
massive at scale a_k): conditional mean of a far-future observable given V_k
is quasi-local in V_k, and the conditional covariance across the gap decays.
(c) Then S(t) = <F, T^t F>_phys = (retained pairing of conditional means) +
(mean conditional covariance); the first decays at rate m by (2) (after
extending from polynomials to L^2 by density using the prefactor-free bound),
the second at the construction rate. Log-convexity of S upgrades "rate with
F-dependent constant" to spectral support.
(d) The factor 1/2 is claimed to come from passing from energy density to the
Hamiltonian; I do not see at statement level why a threshold for the stress
two-point function gives half of it for the full spectrum; to be checked
(M1a's territory).

Things that could go wrong (to check in the proof):
1. Reflection covariance of the blocking. Blocks [nL,(n+1)L) are compatible
   only with a between-sites reflection; coarse links defined from block
   corners are not obviously reflection covariant. Needs a source.
2. Independence of the blocking randomness across the reflection plane and
   across the separation gap ("shared tags"): buffer size.
3. Extension of (2) from polynomials to all L^2(nu) functions and then to
   conditional means, which are NOT strictly local in V_k.
4. Order of limits N -> infinity, period -> infinity, and j -> infinity for
   the level-j approximants of physical fields; where "physical" correlations
   are defined.
5. Multi-phase: "every covered character phase" needs the invariant vectors of
   the physical space to be controlled.
6. Converse: nothing suggests (2) follows from a physical gap unless every
   low retained mode is physical. So (2) is at least as strong as the
   conclusion.

Limiting cases thought through:
- Free massive Gaussian field with block averaging + independent noise: noise
  is delta-correlated, so OS pairings at separated times are those of block
  averages; these are positive combinations of e^(-E(p_l) t) over the folded
  momenta p_l = P + 2 pi l/(L a). The retained one-particle space therefore
  contains every fine mode whose block form factor is non-zero. With exact
  block averaging the form factor vanishes only at P_i = 0, l_i != 0 where
  E >= 2 pi/(L a) ~ 1/a_k. So the analogue of RB holds, with threshold of
  order 1/a_k = D_k, and (2) holds with m = mass.
- Massless Gaussian field, infinite volume: B_ff decays polynomially, so the
  liminf of |B|^(1/n) is 1 and (2) fails, as it must.
- Decoupled unretained sector (retain phi_1 only, phi_2 massless): the retained
  law is gapped, the full theory is not. So the transfer genuinely needs the
  conditional mixing input (b) for every fine observable generating the
  physical space; it is not a formal consequence of reflection positivity.
- Finite or abelian group: the spectral part does not care; the statement
  restricts to simply connected simple groups "in the repair" (defect removal).

## RB (retained-band)

Statement in my words. For k large, with H_i the OS completion of bounded
gauge-invariant cylinder functions of V_i at times >= b_i = 1/2 + delta_i
under nu_i[(Theta F)G], and T one reference step: H_k < H_{k+1} < ... < H_*
isometrically (pull-back by conditional mean), each reducing for T, and
the spectral subspace of H_* for T > e^(-g_k), g_k = 3 D_k/(8 X_k^2), lies in
H_k. The cyclic space of the "mixed physical point words" embeds
isometrically in H_*; hence its part below g_k sits in H_k. Joint spectrum
with spatial translations folded to the level-k Brillouin zone.

Independent proof sketch. H_k is closed and T-invariant in H_*, T is
self-adjoint, so H_k reduces T. Let Q = 1 - P_k. If for a dense set of psi in
H_* one has dist(T^n psi, H_k) <= C_psi e^(-g n), then ||T^n Q psi|| =
||Q T^n psi|| <= C_psi e^(-g n), so the spectral measure of Q psi sits in
[0, e^(-g)], and by closedness the whole of Q H_* does. That is the exact band
identity; vector-dependent constants are harmless. So the whole content is
(i) the isometric, reducing embedding and (ii) the approximation estimate,
which is conditional mixing of level-j given level-k uniformly in j.
The threshold scale D_k (inverse retained spacing) is what one expects; the
1/X^2 is a loss from the construction's constants.

Concerns: (i) the OS projection onto H_k is not the conditional expectation;
the approximant should be E[tau_n F | V_k at positive times], and one needs
both localisation of the conditional mean and decay of the conditional
covariance across the reflection plane; (ii) "mixed point words embed
isometrically in H_*": physical fields are limits; an isometric embedding
into H_* itself (rather than an ultrapower) needs strong convergence;
(iii) "one missing timelike spectral neighbourhood": I expect this to use
Lorentz invariance of the physical joint spectrum plus additivity of the
energy-momentum spectrum in a local theory (if masses accumulate at zero the
spectrum is the whole closed forward cone). That needs locality and a pure
phase; to check what is actually assumed.

Is the claim plausible? Yes, conditional on the construction. It is the
rigorous form of "the fluctuation field given the block field is massive at
the block scale, so everything below that scale is carried by the block
field". Expert view: expected folklore in the block-spin RG picture, but an
exact Hilbert-space statement with multiplicity is not something I recall in
the literature (from memory, unverified).

## RF (retained-converse section 4), from the ledger row only

Statement. (a) The physical phase label is a measurable function of the
retained invariant sigma-algebra. (b) If the retained energy operator has
finite absolutely continuous multiplicity a.e. on a set B of positive measure
in (0, g_k), then the physical gap is >= ess sup B / l0 in every covered phase.

Sketch. (b): in a Poincare covariant theory a mass shell of mass M
contributes to the spectrum of H alone on [M, infinity) with infinite uniform
multiplicity (the fibre over energy E is L^2 of a 2-sphere of momenta).
So any mass M below ess sup B would give infinite a.c. multiplicity on
B intersect (M, infinity), which has positive measure. Since the physical low
band embeds in the retained band, the physical multiplicity is bounded by
the retained one. Needs: Lorentz covariance of the physical theory (external
claim), positive Lebesgue measure of B intersect (M, infinity), a.c.-ness of
the fibre measure (momentum direction is continuous, fine). (a): invariant
vectors have energy 0 < g_k so they all lie in H_k by RB; phase labels are
spectral data of the invariant subspace. Plausible.

Substance guess: (b) is a nearly trivial consequence of Lorentz covariance
plus RB; the hypothesis (finite multiplicity for a translation-invariant
lattice system on Z^3) is extremely strong: any dispersing band gives
infinite multiplicity, so it essentially says "no spectrum on B".

## MS (coarse-source), from abstract and section 1

Statement. For the external construction's witness history, two bounded
readings F_1, F_2 of V_j (j > k) with nilpotent markers can be pushed through
the kernels K_i down to level k; the result is exp(exponent) times a marked
polymer gas whose support price at k is exp(A_k d), A_k >= 100 independent of
j; marker radius and reading bounds may deteriorate with j.

This is a reading of the external manuscript's inductive polymer
representation with sources. I cannot attempt an independent proof without
the manuscript; the mathematical shape (nilpotent markers = first-order
source derivatives, exact conditional moments = ratio H/W) is standard. The
key risk is whether the external induction is stated for sources inserted at
an intermediate level j with constants at k independent of j, or only for the
vacuum; and whether "term-by-term" bounds survive division by the unmarked
gas W (the file itself says "passing through its denominator is a separate
issue" - so MS alone does not give conditional covariance decay; that is SL).
