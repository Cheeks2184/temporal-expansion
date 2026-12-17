# Track M6 — covariant (gauge) Laplacians on Z^4 in a Wilson field: independent audit

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (branch `research/yang-mills`).
Reviewer: Claude (Fable 5.2), 17 December 2026. About 80 minutes wall clock plus background numerics.

Files read fully: `ym/proofs/covariant-green.md`, `ym/proofs/covariant-tail.md`,
`ym/reviews/covariant-green-audit.md`, `ym/reviews/covariant-screening.md`,
`ym/reviews/covariant-tail-audit.md`.
Read partly: `ym/proofs/wilson-moments.md` (statement and §§1–2 only, because §1 is imported by
covariant-tail §3), `ym/reviews/covariant-moment-audit.md` (all, but §§3–6 only skimmed),
`ym/reviews/covariant-tail.md` (opening and §1), `ym/reviews/covariant-retained-audit.md` and
`ym/reviews/covariant-quotient-audit.md` (verdict and input sections only), ledger rows CG, CT, WM,
`STATUS.md` line 11. External, read-only: `~/.cache/ym-research/OpenAI-YM-20261104/lean/YM/RG/Block.lean`
lines 20–80 (definition of the blocking density), nothing executed.

Order of work (independence protocol): theorem statements only → own assessment, recorded in
`ym/external-review/fable/work/M6-statement-first-notes.md` → proof bodies → numerics → internal reviews.

## Summary table

| Ledger ID / result | Precise statement (1–2 lines) | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| CG, bare Wilson: kernel bound (1) | G connected compact Lie, rho unitary without invariant vector. For every beta = X >= 2, every DLR state of the Wilson specification (or any box with any tangential boundary), every killed region, all x, y, all real p >= 1: (E‖G_U(x,y)‖^p)^(1/p) <= C(1+r)^-2 exp[-c r sqrt(log(1+p/X)/p)], C, c depending only on (G, action, rho) | CORRECT (every step of §§1–4 checked for the bare law) | A | Real but modest estimate; asymptotic only (see constants) | High | The constant c is astronomically small (guaranteed length >= about 6e8·sqrt(X) sites for U(1), 3e12·sqrt(X) for SU(2) adjoint, 4e21·sqrt(X) for SU(3) adjoint, by my reading of the proof). Not uniform over representations (the internal audit shows this). Two presentation slips |
| CG, gauge projection D G D* | Off-diagonal entries of the projection onto closure(ran D) obey (1) with another C | CORRECT | A | Routine corollary | High | none |
| CG, stronger moment length (reviews/covariant-screening.md, cited in the ledger row) | Same setting; L^q norm of the sum of norms of lazy-walk kernels decays at length C(sqrt X + (q/log(2+q/X^2))^(1/4)) | NO ERROR FOUND (checked §§3–5: small ball, block loss, bad-site density, slab composition; not the standard heat-kernel bounds, not §6) | A | Real estimate; the natural scale by a tube heuristic | Medium-high | Sharpness sections (moment audit §§3–6) not audited |
| CG, retained law | Same bound for the "matched retained law", X = beta-hat_k | Density input (2) follows from the mixture form of the blocking kernel (form confirmed by reading Block.lean); everything else NOT EXAMINED | C | — | Low (not examined) | Imports: positivity and product-of-translates form of the last blocking, schedule bound beta_{Np,k+1} <= 4X, existence and order of the N → ∞, period → ∞ limits |
| CT, upper bound on low spectral weight | For any Wilson Gibbs state (no stationarity), any site: N_X(s) <= exp[-c s^-2 log(1/(Xs))] for 0 < Xs <= c_0 | CORRECT | A | Standard Lifshitz-tail scheme (Neumann bracketing + magnetic Poincaré) with a conditional small-ball input; competent adaptation | High | wording "at fixed distance from the boundary" should be "at least a fixed distance" |
| CT, coarse lower bound | Stationary state: -log N_X(s) <= C s^-2 (X + log(1/s)); conditional favourable-box probability >= exp(-C m^4 (X + log(1/s))) for any exterior | CORRECT | A | Routine | High | none |
| CT, sharp lower bound, stationary bare | Stationary Wilson Gibbs state, any connected G with faithful action: -log N_X(s) <= C s^-2 log(1/(Xs)) | CORRECT (including the imported forest bounds wilson-moments §1 (2)–(3) and the extension estimate (5), both checked) | A | Real estimate; the collapse-map extension lemma is the one non-routine idea | High (medium-high for (5): proof checked, numerics agree) | none found |
| CT, sharp conditional lower bound, arbitrary exterior | Simply connected G: favourable-box probability >= exp(-C m^4 log(1/(Xs))) given any exterior of Q_4m | NO ERROR FOUND in the reduction; rests on the main theorem of wilson-moments.md (ledger WM), not examined in this track | A if WM holds | — | Medium | I note it follows from wilson-moments §1 alone, for every connected G, in the sub-range X <= c s^-1/2; WM is needed only for s^-1/2 << X <= c_0/s |
| CT, almost-sure finite-size law (2) | Any Gibbs state, fixed X: lambda_1^Dir([-R,R]^4) is of order sqrt(loglog R/log R) a.s.; hence inf spec L_U = 0 a.s., no zero eigenvector | CORRECT | A | Standard consequence | High | constants depend on X |
| CT, retained sharp lower bound (§5) | Same two-parameter order for "ordinary matched retained limits" | NOT EXAMINED | C | — | — | Rests on reviews/covariant-tail.md §§4–7 (a review file carrying primary claims) and the external construction |
| Reviewer side claims | tail audit §5 (c s^2 <= E_s(0,0) <= C s^2 on a favourable box; essential spectrum [0,16]); moment audit §§3–6 (sqrt X necessary on periodic limits) | NOT EXAMINED (my numerics support sqrt X being the true order for typical fields) | A | — | — | Labelled "for separate review" by the project itself |

Neither result bears on the Yang–Mills mass gap: L_U is an auxiliary elliptic operator for a
charged probe in a sampled Euclidean field. Both proof files say so explicitly; I agree.

## Short answers to the eight assigned questions

1. **Quantifiers.** For all (G connected compact Lie, matrix action, rho unitary, finite-dimensional,
   no invariant vector) there exist C, c such that for all X = beta >= 2, all DLR states (no
   uniqueness, purity, gauge or translation invariance needed) or finite boxes with arbitrary
   tangential boundary links, all killed regions Lambda, all x, y in Lambda and all real
   1 <= p < infinity, (1) holds. Uniform in volume and boundary condition because the only
   probabilistic input is conditional on all other links. C, c depend on the representation
   (through J > 2 dim_C rho + 2) and are not uniform over representations. The rate
   sqrt(log(1+p/X)/p) comes from balancing a per-return loss delta^2 (to the power p) against a
   small-ball probability (delta sqrt X)^alpha: E(1 - cB_z)^p <= (1+p/X)^(-c'), and the p-th root of
   theta^N gives exp(-c' N log(1+p/X)/p). It is non-increasing in p (required), equals about
   X^-1/2 for p <= X, tends to 0 as p → ∞ (required: flat patches have positive probability, so
   the sup norm cannot decay), and tends to 0 as X → ∞ (required: flat limit). Consistent.
2. **Density input.** (2) is elementary for Wilson, and in fact two-sided (bounded incidence,
   bounded second derivative of Re tr along one-parameter subgroups); it holds for every
   conditioning and every starting point. B_z = min over unit v of sum_{i<=J} |(rho(H_i) - I)v|^2, H_i the holonomy
   of the "lollipop" loop: i steps along direction 1, the positive (2,3) plaquette, back; each loop
   has a private edge used once forward. The small-ball bound (3) is uniform over all exterior
   links, including adversarial ones: the argument freezes the configuration, perturbs the J
   private edges independently at scale X^-1/2, bounds a fixed-vector event by O(b) per loop
   through one Lie direction, and takes the union over v with a net in the configuration-adapted
   norm |v| + h^-1 max_i |(rho(H_i) - I)v| (cardinality (C/b)^(2d), no power of X lost); the
   original conditional law is dominated by the perturbed one through the log-Hessian bound. I
   checked each step. Representations trivial on a subgroup, the adjoint of SU(2) (every single
   element has an axis), and U(1) with a charged character are all covered: the only property
   used is inf_{|w|=1} max_{|A|=1} |d rho(A) w| > 0, which is exactly "G connected and no invariant
   vector". Finite groups, and disconnected groups with rho trivial on the identity component,
   are excluded by hypothesis and the theorem is false for them (the rate would be exp(-c beta)).
3. **Local to global.** No gap. The proof first forms the matrix sum inside each block of b_0
   steps (this is where interference between paths produces the loss), bounds each block by a
   scalar: free weight off the diagonal, free weight times (1 - cB_z) on the diagonal (operator
   norm of a positive semidefinite return average, so no choice of direction is needed). Only
   then does it take norms, Minkowski over sampled skeletons, keep one factor per DISTINCT
   return site in a packed set chosen from the skeleton alone, and integrate by successive
   conditioning. The diamagnetic bound enters only as ‖P_U^n(x,y)‖ <= P_0^n(x,y) (unitarity plus
   triangle inequality), which is valid for any unitary transport and any killed region.
4. **Physics.** The theorem bounds the screening length from above by C sqrt X; it would be
   consistent with a shorter true length. But the beta^(1/4) picture is not right for this
   ensemble: it is the magnetic length of a coherent field of strength beta^-1/2. Wilson
   plaquette fluxes are incoherent; the holonomy of an n-step loop has variance of order n/beta
   (perimeter-type self-energy), so decoherence needs n ~ beta steps, length sqrt(beta).
   Equivalently, at the free critical hopping the charged probe acquires the lattice tadpole
   mass m^2 ≈ 3 C_2 g^2 × 0.1549. My numerics give beta·lambda_1 → 0.46 (U(1) charge 1),
   1.42 (SU(2) fundamental), 3.72 (SU(2) adjoint) and xi/sqrt(beta) constant over a factor 32
   in beta. So X^-1/2 is the true order of the rate at fixed p. The bound is non-trivial in the
   asymptotic sense only: the constant delivered by the proof is of order 1e-9 or far smaller.
5. **Tail.** All steps check (details below). It is the standard Lifshitz scheme; the logarithm
   is the small-ball cost (1/2) log(1/(Xs)) per degree of freedom.
6. **Coexistence.** Not surprising: the usual picture at a fluctuation boundary (Anderson
   model at the band edge, Brownian motion among obstacles). The moment-dependent rate
   (→ 0 as p → ∞) is the signature of the same rare flat regions that carry the low modes.
7. **Numerics.** Five scripts, see "Scripts run".
8. **Prior work.** See the end of each result section; all marked unverified unless opened.

## Result-by-result

### CG — exponential decay of the annealed covariant Green kernel (bare Wilson)

**Statement as I understand it.** As in the table. L f(x) = 8 f(x) − sum over the 8 neighbours of
the transported values; G^Lambda_U = (1/8) sum_n (P^Lambda_U)^n with killing outside Lambda; on Z^4
the series converges absolutely by scalar transience.

**Statement-first attempt** (before reading the proof; full text in the notes file). I
expected (i) a conditional density with log-Hessian >= −CX, (ii) a loss in the operator norm of
a closed-loop return kernel unless local holonomies share a nearly fixed vector, (iii)
domination by a positive walk with killing, counting distinct sites, (iv) renewal over slabs of
width lambda^-1/2. I predicted the rate's origin, the monotonicity and limits in p and X, the
sharp order sqrt(beta) from the tadpole, and that connectedness must enter through the Lie
algebra. My worries were: uniformity of the small-ball bound under adversarial exterior links
together with the union over directions; over-counting repeated visits; boundary sites. The
proof handles all three.

**Step-by-step check** (`ym/proofs/covariant-green.md`).

* §1, inequality (2), Wilson. log w = beta × sum of Re tr of plaquette products + const. Second
  derivative along simultaneous left exponentials is bounded in absolute value by
  C beta sum_p (sum_{e in p} |A_e|)^2 <= C' beta sum_e |A_e|^2. Holds at every starting point, hence
  for all s along the curve. Correct.
* §1, loops and (3). Loop i uses stem links (shared, conditioned on) and one private edge
  not used by any other loop; a left shift e^{hA_i} of the private edge turns H_i into
  e^{h Ad(C_i) A_i} H_i, and Ad preserves the uniform law on the invariant ball. Fixed-vector
  bound: phi(A) = Re⟨u, rho(e^{hA}) w − v⟩ with w = rho(H_i)v and u the unit direction of
  d rho(A*)w has derivative >= ch/2 along A* on the whole unit ball for small h_0, so the slab
  {|phi| <= C_1 b h} has probability <= C_2 b. Union over v: a witness for the perturbed tuple
  satisfies |(rho(H_i) − I)v| <= C h for the frozen tuple, so it lies in a ball of fixed radius
  of the norm N(v) = |v| + h^-1 max_i |(rho(H_i) − I)v|; a maximal b-separated subset has at most
  (C/b)^(2 dim_C rho) points and replacing the witness by a net point changes the perturbed
  residuals by <= C b h (I verified: rho(e^{hA'})(rho(H) − I)(v − v') + (rho(e^{hA'}) − I)(v − v')).
  Independence of the J shifts gives C b^(J − 2 dim_C rho). Transfer to the true conditional
  law: g(s) = log w(e^{sA}U) has g'' >= −K with K h^2 = O(1), so g(0) <= (g(h) + g(−h))/2 + K h^2/2
  and by the arithmetic–geometric mean w(U) <= C [w(e^{hA}U) + w(e^{−hA}U)]/2; integrate against
  the bad indicator, change variables by Haar invariance. Correct, and uniform in the
  conditioning because every estimate is for a frozen configuration.
* §2, (4). With all return paths present the normalised return average M is self-adjoint
  (path reversal) and positive semidefinite (diagonal block of an even power of a self-adjoint
  operator), so ‖M‖ = sup_v ⟨v, Mv⟩ = 1 − inf_v average of |rho(hol)v − v|^2/2 <= 1 − B_z/(2M_0),
  M_0 = 8^{b_0} P_0^{b_0}(0,0). If a return path is missing its weight 1/M_0 is lost. Correct.
  **Minor presentation issue:** the text's "c can be chosen to keep 1 − cB_z >= 1/2" must also
  include c <= 1/(4 J M_0) for the missing-path sentence ("its probability alone pays ... using
  B_z <= 4J") to be literally true; c = 1/(8 J M_0) works in both cases.
* §2, moments. E[(1 − cB_z)^p | rest] <= (1 + p/X)^(−c'): for bounded p/X from a fixed
  probability of B_z >= c_0/X; for large p/X from the Laplace integral of P(B_z <= t) <= C (Xt)^alpha,
  alpha = (J − 2 dim_C rho)/2. Verified.
* §2, (5)–(6). Per skeleton: product of block norms; keep one factor per site in a packed
  set of distinct self-return sites (disjoint loop neighbourhoods, chosen from the skeleton);
  successive conditioning is legitimate because every other kept B_z' is measurable with respect
  to links outside the private edges of z. p-th root gives exp(−lambda N_l),
  lambda = c_1 log(1+p/X)/p. Minkowski over skeletons. Boundary handled by the convention
  B_z := 1 when a return path is missing; a prescribed private edge implies a missing return
  path of length <= 2J + 6 <= b_0. Verified.
* §3. Disjoint bands of half-width L = ⌈A lambda^-1/2⌉ around levels (4j+2)L; in each
  attempt, with probability >= 1/2, at least c_3 L^2 distinct self-return sites inside the band
  (independent hold indicators with mean P_0^{b_0}(0,0); second moment of occupation counts
  O(H) by transience; Cauchy–Schwarz; exit probability by the maximal inequality). Sites in
  different bands are distinct, so the rewards add inside N_l; strong Markov gives q^(r/8L); a
  path ending at y has crossed 3r/4 by its last sampled time; the remaining expected number of
  visits to y is <= C(1+r)^-2. Verified, including that an attempt ends before the next begins.
* §4. D(L+t)^-1 D* = DD*(DD*+t)^-1 → projection on closure(ran D) strongly; kernels converge
  entrywise by domination; each entry is four Green entries. Correct.

**Errors / gaps.** None of substance. Two presentation points: the constant c in (4) as noted;
the rate constant is not quantified and is extremely small (next paragraph).

**Constants (my estimate, not in the proof).** Each selected loop contributes weight
8^{−b_0} with b_0 = 2J + 8 >= 4 dim_C rho + 14. Ignoring every later loss (packing, distinct
sites, renewal constants), the certified mass squared is at most 8^{1−b_0}/(8 b_0 X) × kappa with
kappa = X·E|rho(H) − 1|^2 = O(1). Script output:

```
rep (dim_C)            J   b0   M(b0)        P0^b0(0,0)  8^-b0      c=1/(8JM)   certified m^2*X <=   length >= (units sqrt X)
U(1) charge 1 (1)        5   18  4.271e+13  2.371e-03  5.551e-17  5.853e-16  3.084e-18           5.69e+08
SU(2) fund (2)           7   22  1.182e+17  1.602e-03  1.355e-20  1.510e-19  6.160e-22           4.03e+10
SU(2) adjoint (3)        9   26  3.490e+20  1.155e-03  3.309e-24  3.979e-23  1.273e-25           2.80e+12
SU(3) fund (3)           9   26  3.490e+20  1.155e-03  3.309e-24  3.979e-23  1.273e-25           2.80e+12
SU(3) adjoint (8)       19   46  1.306e+38  3.749e-04  2.870e-42  5.036e-41  6.239e-44           4.00e+21
```

M(26) agrees with the integer 349019710593278412800 quoted in the internal audit. The
measured lengths are 1.45·sqrt(beta) (U(1)) and 0.83·sqrt(beta) (SU(2) fundamental). So the
theorem is a correct asymptotic statement with the right power of X, and numerically empty at
any separation one could ever compute. STATUS.md's "length O(sqrt X) lattice sites" is true
with an implied constant of at least 1e9.

**Limiting cases and counterexample attempts.**

* p → ∞ and X → ∞: consistent, see answer 1.
* Sharpness of X^-1/2. Numerics (below): beta·lambda_1 is constant in beta and E‖G(0,r)‖ on the
  axes is fitted by the free massive torus kernel with m^2 ≈ lambda_1 (r.m.s. log residual
  <= 0.013), for U(1) (exact Gaussian sampler and exact heat bath) and SU(2) heat bath.
  Variational reason: a constant section in Landau gauge has energy ≈ ⟨A^2⟩ ≈ 0.465/beta per
  unit charge, so lambda_1 cannot be of order beta^-1/2.
* Finite gauge group (Z_2, large beta): all plaquettes in a ball of radius R are unfrustrated
  with probability >= 1 − C R^4 e^{−c beta}; on that event the field is pure gauge in the ball,
  so no decay up to r ~ e^{c beta/4}. The theorem's hypothesis (positive dimension, connected)
  is therefore necessary; the proof uses it exactly once, in the Lie-direction bound.
* O(2) with the determinant character: no invariant vector but d rho = 0; same failure.
  Excluded by "connected".
* Reducible rho and rho trivial on a normal subgroup of positive dimension: covered, the
  maximising Lie direction simply lies outside the kernel.
* Invariant vector present: the free channel gives c r^-2 from below; excluded by hypothesis.
* Non-uniformity in rho: the internal audit's direct sum of U(1) characters 1..Q^m is a valid
  example; constants must depend on rho.

**Comparison with internal reviews** (read afterwards). `covariant-green-audit.md` checks
the same chain and reaches the same verdict; it also found the c = 1/(8JM) point and the
representation non-uniformity. It did not remark on the size of the constants (it lists M for
J = 9 without drawing the consequence), and it offers no numerical test of the order in X.
`covariant-screening.md` is a genuinely different proof (deterministic good/bad sites at a
threshold, density of bad sites, conditional Minkowski across slabs) and gives the better
moment length; I checked its §§3–5 and found no error. The reviews are from the same model
family as the proof, so their agreement is correlated evidence; mine is independent and
agrees.

**Prior work (from memory, unverified unless stated).** Diamagnetic domination on the
lattice: Brydges–Fröhlich–Seiler, Ann. Phys. 121 (1979). Covariant propagators with
exponential decay in regular backgrounds, mass supplied by block-averaging constraints
rather than by the randomness of the field: Balaban, Commun. Math. Phys. 89 (1983) and the
1984–85 propagator papers. Annealed Lyapunov exponents at the spectral bottom: Sznitman's
monograph (1998); weak-disorder square-root law: Kosygina–Mountford–Zerner (cited by the
project; I did not open it). Covariant Feynman–Kac on graphs: Kassel–Lévy (cited by the
project; not opened). Additive mass renormalisation ∝ g^2/a^2 of a lattice scalar and the
tadpole constant 0.15493 are lattice-perturbation-theory folklore; low modes of the covariant
Laplacian appear in Laplacian gauge fixing (Vink–Wiese 1992) and in Greensite et al. 2005.
I know of no rigorous annealed bound of the form (1) uniform in boundary conditions, but I did
not search.

### CT — low spectral weight and absence of a gap (bare Wilson)

**Statement as I understand it.** N_X(s) = d^-1 E tr 1_[0,s](L_U)(0,0). (a) For every Gibbs state
and site, N_X(s) <= exp[−c s^-2 log(1/(Xs))] when Xs <= c_0. (b) For stationary states,
N_X(s) >= exp[−C s^-2 (X + log(1/s))], and for the bare law N_X(s) >= exp[−C s^-2 log(1/(Xs))].
(c) At fixed X, a.s. lambda_1^Dir(Q_R) is of order sqrt(loglog R/log R).

**Statement-first attempt.** Heuristic: a mode below s needs a box of volume s^-2 in which the
gauge fluctuation variance is reduced from 1/X to s per degree of freedom, cost
(1/2) log(1/(Xs)) each; inverting R^4 N(s) ~ 1 gives (c). I sketched the same upper-bound
scheme the proof uses. I expected two delicate points: a pointwise (non-stationary) upper
bound, since projection kernels are not monotone under bracketing; and X-uniformity of the
lower bound, where a boundary-layer cost beta × surface can exceed s^-2 log(1/(Xs)) once
X >> s^-1/2. Both are handled, the second only by importing another theorem (see below).

**Step-by-step check** (`ym/proofs/covariant-tail.md`).

* §1 Poincaré step. ||u(x+e)| − |u(x)|| <= |D_e u|; the Neumann gap of a path with n vertices is
  4 sin^2(pi/2n) >= 4/n^2, so sum (f − f̄)^2 <= n^2 s/2 <= b^2/2; then three quarters of the sites
  have |u| >= 1/(2 sqrt V). Correct.
* §1 holonomy step. Telescoping around loop i gives |(rho(H_i) − I)u(z)| <= sum_{e in loop} |D_e u|;
  bounded length and overlap give sum_z B_z |u(z)|^2 <= C s. Hence >= V/4 interior sites have
  B_z <= C_1 s. Correct (read "fixed distance" as "distance at least J + 3").
* §1 union bound. 2^V subsets × [C (C_1 X s)^alpha]^(cV) by successive conditioning on the
  complements of private edges; gives (3) with all edges outside Q conditioned. Correct.
* §1 pointwise bound. 1_[0,s](L) <= (1 − s/16)^-h P^h with P = 1 − L/16 >= 0 (operator
  inequality by spectral calculus, then compression to a site); the diagonal of P^h equals
  that of the Dirichlet restriction to a cube of radius h + 1; dropping edges between tiles
  bounds that restriction below by 2s unless a tile fails. Arithmetic with h = ⌈eta A/s⌉
  verified. This is the right way round the monotonicity problem I had anticipated.
* §2 test section. Rayleigh quotient <= 2 pi^2/(m+1)^2 + 8 C^2 delta^2 s <= s/2, hence
  tr(1_Q E_s 1_Q) >= 1/2. Correct. Coarse probability e^{−CXa} × Haar small ball: correct.
* §2 extension estimate (5). Pull U back by x → round(z + theta(x)(x − z)): identity on the
  core, boundary fixed, images of faces are loops of bounded length contractible inside their
  coordinate hull, so the new face energy is bounded by a constant times the sum of old face
  energies nearby (needs energy comparable to squared bi-invariant distance: faithful action).
  Multiplicity: for theta >= 1/2 the map is bi-Lipschitz (I re-derived |x − x'| <= 12 |ΔF|); for
  theta <= 1/2, P_z(F_z(x) near a given point) <= C m^-4 because the coefficient of z is >= 1/2,
  and there are O(m^4) such x. Averaging over z proves (5). Correct, and no topology enters.
  Numerical check below: mean ratio about 3 for constant fields, about 1 for rough fields,
  and for the worst case (all energy on one link in the collapse region) a mean over centres
  of 3–13 that does not grow with m, although a single bad centre costs up to several hundred.
* §3 stationary sharp bound. Mean energy per site <= C/X from the forest bounds: I checked
  wilson-moments §1 (2)–(3): free links 4m(m−1)^3, forest (m−1)^4, h = (3m+1)(m−1)^3 remaining;
  each remaining link is integrated against one retained plaquette in which it occurs once, in
  an order that makes the system triangular (residual first-direction links downward in x_2,
  then transverse links downward in x_1); so Z <= (C b^-g/2)^h for every boundary. The lower
  bound uses balls of radius b^-1/2 around a minimiser. Then Markov gives a boundary of Q_2m
  with a filling of action <= C m^4/X with probability >= 1/2; (5) makes it flat on the core at
  the same order; numerator >= e^{−Cm^4} (c s^{g/2})^h against denominator <= (C X^{-g/2})^h gives
  (6). The powers of X cancel exactly as claimed. Correct, for every connected G with faithful
  action (not only simply connected).
* §3 arbitrary exterior, simply connected. The reduction is correct given
  E[face energy | exterior] <= C(m^-4 + 1/X), which is the p = 2 case of the main theorem of
  wilson-moments.md. I did not audit that theorem. Remark: from wilson-moments §1 alone,
  E[E(Q_4m) | boundary] <= C(m^3 + m^4/X), which is <= C' m^4/X whenever X <= m; so for
  X <= c s^-1/2 the conditional sharp bound needs neither WM nor simple connectivity.
* §4. Union bound over tiles and successive trials: correct. With s = D sqrt(loglog R/log R),
  A and A_* are both ~ log R/(2D^2); summability along dyadic R for small D (first bound) and
  large D (second); monotonicity interpolates. No zero eigenvector because a parallel section
  has constant norm. Correct; valid for non-stationary Gibbs states too.

**Errors / gaps.** None found in the bare-law chain. The ledger row CT does not say that the
lower bound on N_X(s) is for stationary states (the proof file does).

**Limiting cases.** Free probe (invariant vector): N(s) ~ s^2 and lambda_R ~ R^-2, violating
(a), excluded by hypothesis. Deterministic upper bound N_X(s) <= C s^2 always holds by free
domination, so (a) is a genuine gain only because of the exponent. Toy check of the logarithm
(2D U(1), exact i.i.d. plaquettes, fixed Neumann box with k plaquettes): P(lambda_min <= s)
has log–log slope approaching k/2 in s and nearly collapses in the variable Xs (outputs below).

**Comparison with the standard Lifshitz method for random magnetic fields.** The upper
bound is the classical scheme: Neumann bracketing at side s^-1/2, |u| nearly constant, a local
lower bound of the magnetic energy by flux (here: holonomy defect B_z), then a large-deviation
estimate. Differences: non-abelian matrices (handled by min over v in B_z), no independence
(handled by conditional small-ball bounds on private edges), and a power-law small-ball
probability, which is what produces the logarithm. The lower bound is the classical Dirichlet
test in a nearly flat box; the non-standard part is keeping the cost log(1/(Xs)) per link
uniformly as X → ∞, which needs the axial-gauge partition-function comparison and (5).

**Comparison with internal reviews.** `covariant-tail-audit.md` agrees on (1)–(7), also flags
the "fixed distance" wording, and adds a finite enumeration for the collapse map (m <= 3). It
adds two reviewer claims (a deterministic two-sided bound on E_s(0,0) and essential spectrum
[0,16]) that I did not audit. The moment audit contains a simpler route to the flat filling in
the stationary case (estimate each new face separately in expectation, no multiplicity count),
which I agree with. Nothing in the reviews contradicts my reading; none of them reports a
numerical test.

**Prior work (from memory, unverified).** Lifshitz tails for random magnetic fields:
Nakamura (Ann. Henri Poincaré 1, 2000, 2D discrete), Erdős (1998, nonclassical regime), Ueki
(2000 onward), Klopp–Nakamura–Nakano–Nomura (2003), Ghribi–Hislop–Klopp (2007),
Erdős–Hasler (2012). The project cites Nakamura and Ueki; I did not open them. A logarithmic
correction in the Lifshitz exponent for single-site laws with a power-law lower edge is, to my
recollection, known for scalar alloy models; I cannot give a reference with confidence. The
random-centre collapse map is the Federer–Fleming / Hardt–Lin style averaging trick.

### Is "screened Green function with spectrum down to zero" surprising?

No. For −Δ + V with V >= 0 i.i.d. and 0 in the support, the almost-sure spectrum starts at 0,
the density of states has a Lifshitz tail, and the zero-energy Green function has strictly
positive annealed Lyapunov exponents. Zero is in the spectrum only through arbitrarily large
and arbitrarily rare favourable regions; they contribute a stretched-exponentially small
weight to any fixed kernel entry. The present pair CG/CT is the same phenomenon with the
potential replaced by a holonomy defect. The honest reading is: the auxiliary operator has no
gap, and exponential decay of an averaged kernel is not evidence of one.

### Retained-law versions (class C)

What the bare proofs need is only (2) plus, for the sharp lower bound, a partition-function
comparison. For the retained law:

* (2) is derived from the blocking kernel being a positive mixture, over the fine field and
  shared tags, of products over coarse links of translated densities exp(−beta kappa price(V Q^-1))/Z.
  I confirmed by reading `Block.lean` (lines 47–66 of the local copy: `penaltyWeight`, `noise`,
  `density`) that the external definition has this form. The identity "second log-derivative
  of a mixture = tilted mean + variance" is correct, so (2), hence (3) of CG and the CG bound
  and the CT upper bound, follow conditionally on: the construction existing as described, the
  schedule bound beta_{Np,k+1} <= 4X, and the ordered limits. None of these was examined.
* The sharp retained lower bound (CT §5) is not proved in the proof file; it points to §§4–7
  of `ym/reviews/covariant-tail.md` (a review carrying primary claims: a quadratic matching
  identity, a signed density ratio, cluster repairs for central quotients), audited only
  internally. Not examined here. It explicitly does not give a conditional bound for arbitrary
  exterior.

## Things the project claims that the proofs do not support

1. Nothing false was found in the bare-law claims of CG and CT.
2. "The guarantee has length O(sqrt X) lattice sites" (STATUS.md) is correct as an order but
   hides a constant of at least 1e9 (far larger for higher-dimensional representations). No
   quantitative use of the bound is justified.
3. Both proof files are headed "independently reviewed". The reviewers are the same model
   family; the reviews are careful but correlated. The retained sharp tail bound rests on a
   review file as its primary source.
4. Ledger CT states the two-sided order for "the bare covariant Laplacian" without the
   qualifier that the lower bound on the density needs a stationary state (or simple
   connectivity plus WM for prescribed boxes).
5. The sharpness of sqrt X is not claimed in the ledger as established (correctly: it is a
   reviewer argument). My numerics indicate it is true for typical fields.
6. Neither result constrains the physical spectrum. The files say this; any use of CG as
   "screening" evidence for a mass gap would be unsupported.

## Scripts run (commands + outputs)

All under `ym/external-review/fable/scripts/M6/`, system `python3` (numpy 1.26.4), run with
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`. Raw outputs are in `scripts/M6/out/`. Evidence only.

**1. `m6_u1_4d.py`** — U(1), charge 1, periodic N^4. `gauss` = exact non-compact Gaussian
sampler (FFT, Landau gauge); `wilson` = compact Wilson, exact von-Mises heat bath, 40 sweeps
from a Gaussian start. Lanczos for lambda_1, CG for G, on-axis E|G| fitted by the free massive
torus kernel.

```
python3 m6_u1_4d.py 12 6 gauss 2,4,8,16,32,64      > out/u1_gauss_N12.txt
python3 m6_u1_4d.py 12 6 wilson 2,4,8,16,32,64     > out/u1_wilson_N12.txt
python3 m6_u1_4d.py 16 3 wilson 2,4,8,16,32        > out/u1_wilson_N16.txt
```

Summary lines (beta, <1−cos plaq>, lambda_1 mean and sd, beta·lambda_1, sqrt(beta)·lambda_1 | fit):

```
# N=12 nconf=6 mode=gauss
  2.00  0.11767  0.22478 0.00195  0.4496  0.3179 | m2=0.24172 xi=2.034 xi/sqrt(beta)=1.438 xi/beta^.25=1.710 amp=1.098 rms_logres=0.009
  4.00  0.06070  0.11422 0.00105  0.4569  0.2284 | m2=0.11923 xi=2.896 xi/sqrt(beta)=1.448 xi/beta^.25=2.048 amp=1.041 rms_logres=0.003
  8.00  0.03079  0.05756 0.00043  0.4605  0.1628 | m2=0.05881 xi=4.124 xi/sqrt(beta)=1.458 xi/beta^.25=2.452 amp=1.023 rms_logres=0.002
 16.00  0.01541  0.02857 0.00019  0.4571  0.1143 | m2=0.02901 xi=5.872 xi/sqrt(beta)=1.468 xi/beta^.25=2.936 amp=1.014 rms_logres=0.002
 32.00  0.00778  0.01435 0.00002  0.4593  0.0812 | m2=0.01431 xi=8.360 xi/sqrt(beta)=1.478 xi/beta^.25=3.515 amp=1.001 rms_logres=0.002
 64.00  0.00389  0.00721 0.00003  0.4612  0.0576 | m2=0.00720 xi=11.781 xi/sqrt(beta)=1.473 xi/beta^.25=4.165 amp=1.000 rms_logres=0.001
# N=12 nconf=6 mode=wilson
  2.00  0.13547  0.26176 0.00249  0.5235  0.3702 | m2=0.28546 xi=1.872 xi/sqrt(beta)=1.323 xi/beta^.25=1.574 amp=1.111 rms_logres=0.009
  4.00  0.06460  0.12236 0.00037  0.4894  0.2447 | m2=0.12690 xi=2.807 xi/sqrt(beta)=1.404 xi/beta^.25=1.985 amp=1.050 rms_logres=0.005
  8.00  0.03178  0.05954 0.00073  0.4763  0.1684 | m2=0.06130 xi=4.039 xi/sqrt(beta)=1.428 xi/beta^.25=2.402 amp=1.027 rms_logres=0.002
 16.00  0.01569  0.02949 0.00037  0.4718  0.1180 | m2=0.02962 xi=5.811 xi/sqrt(beta)=1.453 xi/beta^.25=2.905 amp=1.007 rms_logres=0.002
 32.00  0.00786  0.01471 0.00013  0.4706  0.0832 | m2=0.01491 xi=8.188 xi/sqrt(beta)=1.448 xi/beta^.25=3.443 amp=1.010 rms_logres=0.003
 64.00  0.00391  0.00729 0.00004  0.4664  0.0583 | m2=0.00736 xi=11.659 xi/sqrt(beta)=1.457 xi/beta^.25=4.122 amp=1.007 rms_logres=0.002
# N=16 nconf=3 mode=wilson
  2.00  0.13553  0.26248 0.00102  0.5250  0.3712 | m2=0.29145 xi=1.852 xi/sqrt(beta)=1.310 xi/beta^.25=1.558 amp=1.118 rms_logres=0.013
  4.00  0.06473  0.12236 0.00022  0.4894  0.2447 | m2=0.12956 xi=2.778 xi/sqrt(beta)=1.389 xi/beta^.25=1.964 amp=1.056 rms_logres=0.005
  8.00  0.03178  0.05951 0.00023  0.4761  0.1683 | m2=0.06004 xi=4.081 xi/sqrt(beta)=1.443 xi/beta^.25=2.427 amp=1.021 rms_logres=0.003
 16.00  0.01576  0.02943 0.00013  0.4708  0.1177 | m2=0.02962 xi=5.811 xi/sqrt(beta)=1.453 xi/beta^.25=2.905 amp=1.010 rms_logres=0.001
 32.00  0.00784  0.01467 0.00006  0.4694  0.0830 | m2=0.01491 xi=8.188 xi/sqrt(beta)=1.448 xi/beta^.25=3.443 amp=1.010 rms_logres=0.003
```

Example of the kernel itself (N=16, wilson, beta=2), E|G(0,r)| against the fitted free massive
kernel, r = 0..8:

```
   E|G|     : 1.516e-01 2.669e-02 5.826e-03 1.612e-03 5.465e-04 2.153e-04 9.406e-05 4.912e-05 3.708e-05
   free m2fit: 1.611e-01 2.725e-02 5.834e-03 1.600e-03 5.397e-04 2.113e-04 9.343e-05 4.932e-05 3.781e-05
```

Reading: beta·lambda_1 is constant (0.45–0.52) while sqrt(beta)·lambda_1 falls by a factor 6;
xi/sqrt(beta) is constant (1.31–1.48) while xi/beta^(1/4) grows by 2.6. The predicted tadpole
value 3 × 0.15490 = 0.4647 (script 3) matches. (E|G|^2)^(1/2) equals E|G| to three digits at
these sizes, so the p-dependence of the rate, which is a rare-event effect, is invisible here.

**2. `m6_su2_4d.py`** — SU(2) Wilson, Kennedy–Pendleton heat bath (40 sweeps from a Gaussian
start), fundamental and adjoint probes.

```
python3 m6_su2_4d.py 12 3 40 3,6,12,24,48,96 > out/su2_N12.txt
# beta <1-tr/2> | lam1_fund beta*lam1 sqrt(beta)*lam1 | lam1_adj beta*lam1 sqrt(beta)*lam1 | fund: fitted m2 (p=1,2,4), xi_1/sqrt(beta), xi_1/beta^.25
  3.00 0.27703 | 0.61853 1.8556 1.0713 | 1.40090 4.2027 2.4264 | m2: 0.75612 0.75612 0.75612  xi/sqrt(beta)=0.664 xi/beta^.25=0.874
  6.00 0.12998 | 0.25927 1.5556 0.6351 | 0.64756 3.8854 1.5862 | m2: 0.28346 0.28346 0.28346  xi/sqrt(beta)=0.767 xi/beta^.25=1.200
 12.00 0.06355 | 0.12225 1.4669 0.4235 | 0.31554 3.7864 1.0930 | m2: 0.12930 0.12930 0.12651  xi/sqrt(beta)=0.803 xi/beta^.25=1.494
 24.00 0.03151 | 0.05978 1.4348 0.2929 | 0.15600 3.7440 0.7642 | m2: 0.06161 0.06161 0.06161  xi/sqrt(beta)=0.822 xi/beta^.25=1.820
 48.00 0.01570 | 0.02948 1.4151 0.2043 | 0.07760 3.7247 0.5376 | m2: 0.03000 0.03000 0.03000  xi/sqrt(beta)=0.833 xi/beta^.25=2.193
 96.00 0.00783 | 0.01475 1.4156 0.1445 | 0.03881 3.7257 0.3803 | m2: 0.01493 0.01493 0.01493  xi/sqrt(beta)=0.835 xi/beta^.25=2.614
```

Leading-order prediction beta·lambda_1 = 4 C_2 × 0.4647: 1.394 (fundamental), 3.718 (adjoint).
Plaquette 3/(4 beta) at weak coupling is reproduced (0.00783 at beta = 96). Caveat: 40 sweeps do
not decorrelate long wavelengths; the Gaussian start supplies them at leading order only.

**3. `m6_constants.py`** — constants of the matrix-return proof and the lattice tadpole.
`python3 m6_constants.py | tee out/constants.txt`; table quoted above, plus

```
N=64: int 1/khat^2 = 0.15490,  3*I = 0.46470  (Landau-gauge <A^2> * beta, predicts beta*lambda_1)
```

**4. `m6_extension_lemma.py`** — collapse-map estimate (5) of covariant-tail §2 for U(1) in
four dimensions, energy sum (1 − cos theta_p), ratio E(W_z)/E(U) over sampled centres z.

```
for m in 4 6 8; do python3 m6_extension_lemma.py $m 60; done > out/extension_lemma.txt
# m=4  cube side 17 vertices, 61 centres z sampled from Q_2 (625 total)
constant F01=0.02            E(U)=    14.7963  E(W_z)/E(U): mean=3.252 min=3.113 max=3.449  core flat=True boundary kept=True max path len=9
constant F01=0.5             E(U)=  9056.9317  E(W_z)/E(U): mean=2.768 min=2.574 max=2.906  core flat=True boundary kept=True max path len=9
iid N(0,0.3^2) links         E(U)= 72961.5605  E(W_z)/E(U): mean=1.000 min=0.981 max=1.020  core flat=True boundary kept=True max path len=9
single hot link at origin    E(U)=     2.7582  E(W_z)/E(U): mean=13.672 min=0.000 max=108.000  core flat=True boundary kept=True max path len=9
smooth random                E(U)= 14267.3522  E(W_z)/E(U): mean=2.225 min=2.091 max=2.291  core flat=True boundary kept=True max path len=9
# m=6  cube side 25 vertices, 61 centres z sampled from Q_3 (2401 total)
constant F01=0.02            E(U)=    71.9976  E(W_z)/E(U): mean=3.223 min=3.110 max=3.382  core flat=True boundary kept=True max path len=9
constant F01=0.5             E(U)= 44070.2777  E(W_z)/E(U): mean=2.779 min=2.676 max=2.882  core flat=True boundary kept=True max path len=9
iid N(0,0.3^2) links         E(U)=355943.1220  E(W_z)/E(U): mean=0.986 min=0.972 max=1.008  core flat=True boundary kept=True max path len=9
single hot link at origin    E(U)=     2.7582  E(W_z)/E(U): mean=12.415 min=0.000 max=221.000  core flat=True boundary kept=True max path len=9
smooth random                E(U)= 30586.3105  E(W_z)/E(U): mean=2.697 min=2.606 max=2.772  core flat=True boundary kept=True max path len=9
# m=8  cube side 33 vertices, 61 centres z sampled from Q_4 (6561 total)
constant F01=0.02            E(U)=   223.0198  E(W_z)/E(U): mean=3.223 min=3.125 max=3.361  core flat=True boundary kept=True max path len=11
constant F01=0.5             E(U)=136512.0923  E(W_z)/E(U): mean=2.798 min=2.726 max=2.882  core flat=True boundary kept=True max path len=11
iid N(0,0.3^2) links         E(U)=1101860.6466  E(W_z)/E(U): mean=0.983 min=0.974 max=0.993  core flat=True boundary kept=True max path len=11
single hot link at origin    E(U)=     2.7582  E(W_z)/E(U): mean=17.481 min=0.000 max=374.000  core flat=True boundary kept=True max path len=11
smooth random                E(U)= 50884.2314  E(W_z)/E(U): mean=2.821 min=2.743 max=2.887  core flat=True boundary kept=True max path len=11
```

In this run the centre z = 0 was forced into each sample, which biases the mean for the
hot-link configuration upward (z = 0 coincides with the hot link and is among its worst
centres; the maxima 108, 221, 374 are that centre and grow roughly like 6 m^2). The core is
exactly flat and the boundary links are exactly preserved in every case. The default path of
the script is unchanged since this run; a third argument `hot` was added afterwards for an
unbiased estimate of the mean over centres in the worst configuration:

```
(python3 m6_extension_lemma.py 2 100000 hot; python3 m6_extension_lemma.py 4 100000 hot; python3 m6_extension_lemma.py 6 300 hot) > out/extension_lemma_hot.txt
# m=2  cube side 9 vertices, 81 centres z sampled from Q_1 (81 total)  [hot-link config only, unbiased centres]
single hot link at origin    E(U)=     2.7582  E(W_z)/E(U): mean=2.568 min=0.000 max=39.000  core flat=True boundary kept=True max path len=9
# m=4  cube side 17 vertices, 625 centres z sampled from Q_2 (625 total)  [hot-link config only, unbiased centres]
single hot link at origin    E(U)=     2.7582  E(W_z)/E(U): mean=12.888 min=0.000 max=124.000  core flat=True boundary kept=True max path len=9
# m=6  cube side 25 vertices, 300 centres z sampled from Q_3 (2401 total)  [hot-link config only, unbiased centres]
single hot link at origin    E(U)=     2.7582  E(W_z)/E(U): mean=9.250 min=0.000 max=75.333  core flat=True boundary kept=True max path len=9
```

m = 2 and m = 4 enumerate all centres; m = 6 is a random sample of 300 of 2401. The mean over
centres does not grow with m (2.6, 12.9, 9.3) while the worst single centre does. This is what
the proof of (5) predicts: a face near the collapse point is charged about (m/|z − y|)^2 times,
which is unbounded for one centre and has bounded average over centres in four dimensions.
The estimate is an existence statement for a good centre, not a bound for every centre.

**5. `m6_smallball_2d.py`** — toy for the logarithm: 2D U(1), exact i.i.d. plaquettes,
fixed n × n Neumann box, 2,000,000 samples each.

```
(python3 m6_smallball_2d.py 3 2000000; python3 m6_smallball_2d.py 4 2000000) | tee out/smallball_2d.txt
# 2D U(1) Neumann box 3x3 sites, k=4 plaquettes, 2000000 samples; predicted slope k/2 = 2.0
X=4.0: median lambda_min = 2.9142e-02  (X*median = 0.117)
   X*s =  0.0500   P(lambda_min <= s) = 1.741e-01  (count 348184)  local slope = 1.29
   X*s =  0.0250   P(lambda_min <= s) = 5.674e-02  (count 113473)  local slope = 1.62
   X*s =  0.0125   P(lambda_min <= s) = 1.637e-02  (count 32735)  local slope = 1.79
X=16.0: median lambda_min = 6.6926e-03  (X*median = 0.107)
   X*s =  0.0500   P(lambda_min <= s) = 1.934e-01  (count 386850)  local slope = 1.27
   X*s =  0.0250   P(lambda_min <= s) = 6.368e-02  (count 127358)  local slope = 1.60
   X*s =  0.0125   P(lambda_min <= s) = 1.833e-02  (count 36658)  local slope = 1.80
# 2D U(1) Neumann box 4x4 sites, k=9 plaquettes, 2000000 samples; predicted slope k/2 = 4.5
X=4.0: median lambda_min = 4.4571e-02  (X*median = 0.178)
   X*s =  0.0500   P(lambda_min <= s) = 2.097e-02  (count 41943)  local slope = 2.95
   X*s =  0.0250   P(lambda_min <= s) = 1.715e-03  (count 3429)  local slope = 3.61
   X*s =  0.0125   P(lambda_min <= s) = 1.110e-04  (count 222)  local slope = 3.95
X=16.0: median lambda_min = 1.0231e-02  (X*median = 0.164)
   X*s =  0.0500   P(lambda_min <= s) = 2.643e-02  (count 52864)  local slope = 2.87
   X*s =  0.0250   P(lambda_min <= s) = 2.106e-03  (count 4211)  local slope = 3.65
   X*s =  0.0125   P(lambda_min <= s) = 1.210e-04  (count 242)  local slope = 4.12
```

(Three largest thresholds omitted here; full output in `out/smallball_2d.txt`.) The slopes rise
toward k/2 and the two couplings nearly collapse in Xs: a small-ball law (Xs)^(k/2) on a fixed
box, i.e. cost (1/2) log(1/(Xs)) per plaquette degree of freedom. The asymptotic slope is not
reached in the accessible range.

## Coverage limits

* Retained-law statements (class C) were not audited beyond confirming the mixture form of
  the external blocking density by reading its definition. Schedule bounds, limits, the
  quadratic matching identity, signed ratios and quotient repairs: not examined.
* The main theorem of wilson-moments.md (ledger WM) was not examined; it is used only for
  the simply connected, arbitrary-exterior sharp bound in covariant-tail §3–§4.
* The moment audit's sharpness arguments (§§3–6) and the tail audit's §5 were skimmed, not
  checked. reviews/covariant-tail.md §§2–8 not read.
* Standard facts were taken as known: local limit and Green bounds for simple random walk on
  Z^4, the maximal inequality, DLR conditioning, Laplace bounds for exp(−b·price) on a compact
  group with faithful action.
* Numerics are small-lattice evidence (N <= 16, beta <= 96, few configurations, no error
  analysis beyond sample scatter, incomplete thermalisation of long wavelengths for SU(2)).
  They test the order in X of typical behaviour only; rare-event statements (moment dependence
  of the rate, the Lifshitz tail itself, the almost-sure finite-size law) are not accessible.
* No literature search was run; all prior-work remarks are from memory unless marked as cited
  by the project, and none of the cited papers was opened by me.
* No Lean was built or replayed.
