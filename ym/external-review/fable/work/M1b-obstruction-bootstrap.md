# Track M1b (finite-observation obstruction, sphere bootstrap, bounded-window criterion): independent audit

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (`git rev-parse HEAD`
in the worktree; `git status` shows only `?? ym/external-review/`).
Reviewer: Claude (Fable 5.2), 17 December 2026, 08:44-09:30 CST (about 45
minutes wall-clock, of which about 20 minutes were script runtime).

**Files read fully:** `BRIEF.md`; `ym/proofs/finite-stress.md`;
`ym/proofs/sphere.md`; `ym/proofs/window.md`; `ym/formal/MassGap/Dyadic.lean`;
`ym/experiments/stress_pair.py`; the two dependencies `ym/proofs/stress.md`
(ledger D) and `ym/proofs/stress-power.md` (ledger C); and, only after my own
assessment, `ym/reviews/finite-stress-data.md`, `finite-stress-rank.md`,
`sphere-bootstrap.md`, `bounded-window.md`, `spectral-alternatives.md`,
`phase-selection.md`, `construction-frontier.md`, `stress-triangle-gauge.md`,
`stress-triangle-gauge-audit.md`.

**Files read partly:** `ym/LEDGER.md` (rows S, M, R, N, B, C, D, U and the
dependency graph lines 84-96); `STATUS.md` (line 35 only, by grep);
`ym/proofs/shear.md` (lines 1-12); the lead's
`ym/external-review/fable/work/lean-replay.txt` (grep for `Dyadic`); external
interface files at `~/.cache/ym-research/OpenAI-YM-20261104` (HEAD
`c1bb5a5566b2bad9d593980d470439f815895317`): `lean/YangMills/StressTensor.lean`
and `Phases.lean` in full, `CorrelationHierarchy.lean` lines 20-52 and 110-201,
`VacuumReconstruction.lean` lines 1-152, `Wightman.lean` lines 117-120 and
205-283, `Existence.lean` lines 15-49. These were read as untrusted text; no
external code was executed.

**Independence protocol.** My statement-first notes were written to
`ym/external-review/fable/work/M1b-statement-first-notes.md` before any proof
body or internal review was read. One contamination, disclosed there: the read
call that returned the statement of `finite-stress.md` also returned its lines
6-21, so I saw the "K copies" trick rather than finding it.

**Rule deviation to disclose.** `n_perturb_certificate.py` imports the
project's `ym/experiments/stress_pair.py` as a module. Its first run (09:14:32)
made Python write a bytecode cache
`ym/experiments/__pycache__/stress_pair.cpython-312.pyc` (git-ignored, outside
`ym/external-review/fable/`). Timestamps show the directory and file were
created by that run. I did not delete it, because the brief forbids deleting
anything outside the review directory; the script now sets
`sys.dont_write_bytecode = True`. The lead may remove that one directory. No
tracked file was touched.

## Summary table

| Ledger ID / result | Precise statement (1-2 lines) | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| **N** (a) exact matching, `finite-stress.md` | For every finite list of separated Euclidean total-stress correlator values (any order, component, derivative, connected or full) and every g>0, open I in (g,inf): two families of 1+Kr free real scalars with canonical stress, masses {0}+I and {g}+I, agree exactly on the list; gaps 0 and g | CORRECT (point values and product tests: every step checked). Joint tests of full moments: NO ERROR FOUND (argument is in `reviews/finite-stress-data.md`, checked at the level of logic) | A | Routine exercise (span of the derivative curve + inverse function theorem). More than "finitely many numbers cannot fix a spectrum" only in keeping both sides inside local theories whose stress generates translations | high | Quantifier is "for each panel there is a pair"; species count depends on the panel. Refutes an inference nobody proposes |
| **N** (b) capped matrices | Same pair, after appending enough equal heavy fields, passes every window score matrix of size <= n for the energy density with shifts in [0,b], height t_0, step tau, target m<2g | CORRECT | A | Routine (compactness through node collisions) | high | Number of appended fields grows exponentially with the window (my table: 2e2, 2e4, 9e5 copies at s=6, 8, 10 for g=1, m=1.5) |
| **N** (c) five-field Arb certificate | Existence of a unique x in a box of radius 2^-132 with: (4 pi^2)^2 t^8 <T44(0)T44(te)> equal for masses {0,x1..x4} and {1,1.02,3.06,9.18,27.54} at t=1/8,1/4,1/2,1 | CORRECT as a computer-assisted enclosure (script read line by line, rerun, negative control, independent 66-digit Newton solve) | A | Illustration only | high (conditional on Arb) | Certifies one component's two-point function at four times; nothing else (T11 at the same times differs by 0.3-0.8) |
| **B** sphere bootstrap, `sphere.md` | If L(2^n t_0) <= K 2^{kn} for all n>=0 and q=2^{8+2k}(2 pi^2 K/3)^2 t_0^8 C(t_0)<1, then H has no spectrum in (0, -log q/(2 t_0)) | NO ERROR FOUND. Monotonicity (3), flux identity (4), recurrence, constant and units re-derived independently and confirmed numerically on free fields. The last step (stress hole of width m gives Hamiltonian hole m/2) is ledger D (`stress.md`); I checked its logic and the hyperboloid geometry, not the cited analytic-completion theorem | B for the implication; C for use on the November phase; hypothesis (1) is D (unestablished for Yang-Mills) | A genuine but small conditional estimate, of Simon-Lieb "finite-size criterion" type with the key inequality assumed. NOT vacuous: one free massive scalar satisfies (1) for t_0 >= 2/M | high through the stress hole; medium for the factor-2 transfer | Hypothesis (1a) is an all-scales infrared bound; in the signed form that the proof actually uses it is a statement about the two-point function alone and is, up to threshold regularity, equivalent to a stress-channel gap. "No exponential rate enters" is true only formally |
| `Dyadic.lean` | `double_iterate`, `double_bound`, `dyadic_hole`, `nonlinear_hole` | Statements match the last two lines of `sphere.md` section 3 exactly (A=(2 pi^2 K/3)^2 t_0^8, B=2^{8+2k}, tau=t_0, mu=e^{-t_0 E} rho). Not built by me; the lead's log reports it built with standard axioms only | A | Trivial induction plus a Chebyshev bound; covers none of the physics | high | Ledger wording ("abstract iteration and Laplace exclusion only") is accurate |
| **S** point words total, `window.md` section 2 | In each phase the ordered Euclidean point words define vectors with <v,e^{-sH}v>=C_W(s), and their span (times in (0,b), all spatial points, all labels) is dense | NO ERROR FOUND (every step followed; import statements checked against the external interface text, not against their proofs) | C | Routine technical lemma (standard analytic-continuation argument) | medium-high | Entirely dependent on the imported ordered wave with slice bounds |
| **M** finite edge | Every phase has a nonzero vacuum complement, so inf spec(H restricted to it) is finite | CORRECT given imports | C | Trivial: "the theory is not the vacuum line" | high | Gives no lower bound; needs per-phase faithfulness and two independent labels |
| **R** Theorem 1 | Score (1)>=0 in the ordered limits for all words, all finite node lists from D, iff no phase has spectrum in (0,-log q/tau) | CORRECT given imports | C (abstract core is B) | Classical: localizing-matrix characterisation of the support of a measure plus "a spectral projection killing a total set is zero" | high | "Bounded time" is paid for by unbounded matrix order and arbitrarily ill-conditioned filters |
| **R** Theorem 2 and (7) | Some phase gapped iff max over phases of every finite positive sum of scores is >=0; recoverable from train moments | NO ERROR FOUND | C | Easy compactness exercise on top of an import | medium-high | Selected phase may differ from the designated one (stated) |

## Result-by-result

### N. Finite stress panels (ledger N)

**Statement as I understand it.** Panel P = finitely many real numbers, each a
value (or position derivative, or smearing with compact tests off partial
diagonals) of a Euclidean correlator of the total stress at separated points.
For all P, g>0 and open I in (g,inf) there exist r, K and masses a_i, b_i in I
such that theory 1 = {one massless scalar, K copies of each a_i} and theory 2 =
{one scalar of mass g, K copies of each b_i}, each with T = sum of canonical
normal-ordered stresses, give the same P. Second claim: the capped window
scores. Third item: an explicit five-species instance.

**Statement-first attempt.** See the notes file. I obtained before reading the
proof: additivity of cumulants over independent species; analyticity in s>0
and continuity at s=0 of the vector f(s); "a functional killing f'(I) is
constant on the whole curve, so f(g)-f(0) lies in V=span f'(I)"; and the
compactness argument for capped matrices via the ODE prod(d/dE+h_i)p=0. I did
not find the K-copies step independently (seen in the same read).

**Step-by-step check.**

1. `finite-stress.md` lines 11-15. D_s(x)=int (4 pi u)^-2 exp(-s^2 u-|x|^2/4u) du
   is the d=4 heat-kernel form; at s=0 it gives 1/(4 pi^2 x^2) (I did the
   integral). Position derivatives on compact separated sets: small u is killed
   by exp(-|x|^2/4u), large u by u^-2; analytic for Re s^2>0, continuous to
   s=0 by dominated convergence. The explicit s^2 phi^2 term only multiplies by
   s^2. Wick products preserve this. Correct.
2. Lines 17-21. V=span{f'(s)}, duality, basis b_1..b_r, the map
   y -> sum[f(b_i+y_i)-f(b_i)] has values in V and derivative y -> sum y_i f'(b_i),
   an isomorphism R^r -> V; inverse function theorem; prescribe
   (f(g)-f(0))/K; multiply by K. Correct. Both theories have 1+Kr species.
3. Full correlators at points: polynomials in cumulants of the total stress
   (one-point function zero), each cumulant additive over species. Correct,
   provided f lists every sub-cumulant (the text says so).
4. Witnesses. A finite family of free scalars with masses >=0 in d=4 is a
   Wightman theory (the massless two-point function 1/(4 pi^2 x^2) is a
   positive tempered distribution in d=4); unique vacuum; spec H = [0,inf)
   with a massless member, {0} U [g,inf) otherwise. The canonical stress is a
   Wick polynomial, local, conserved, and its charges are d Gamma(p_nu); the
   pair-creation coefficient of T_00 is (m^2 - w_p w_q - p.q)/2, which I
   re-derived; it vanishes at q=-p and equals -p^2 at q=p, so the energy
   density sees pairs down to 2m. The massless form-domain details are in
   `reviews/finite-stress-rank.md` lines 123-171; I read them and found no
   error but did not re-derive the estimates near the massless poles.
5. Capped matrices, lines 27-37. w(E)=(1-e^{-tau E})(e^{-tau m}-e^{-tau E})
   matches window score (1). Heavy species have support in [2s,inf) with
   2s>2g>m, so their weighted Gram form is strictly positive on nonzero
   exponential polynomials. Newton divided differences with the
   Hermite-Genocchi simplex formula extend continuously through node
   collisions; independence from the leading Taylor orders 1,-E,... at E=0 is
   a correct and neat argument. Minimum eigenvalue positive on the compact
   ordered simplex; massless Gram bounded below; add copies. Appending the
   same field to both sides preserves all matched cumulants. Correct.
6. Five-species certificate, lines 41-57 and `stress_pair.py`. I re-derived
   C_s(t)=(1/2)[(D'')^2+3(D'/t)^2+s^4 D^2-2 s^2 (D')^2] from
   (1/2) tr(A D A D^T) with A=diag(1,-1,-1,-1,-1), and
   D'=-a/(4 pi^2 t^3), D''=(z^2 h+3a)/(4 pi^2 t^4), hence
   f(z)=z^4 h^2+3 z^2 h a+(6-z^2)a^2, f(0)=24. The script's derivative
   expression matches d f/dz term by term. `k()` takes the hull of endpoint
   values, valid because K_nu decreases on z>0; `certify()` is a standard
   Krawczyk/Newton contraction: ||I-A DF||_inf<1e-30 on the box,
   ||A F(x0)||_inf<1e-50, eta+r d<r, so x -> x-A F(x) maps the box into its
   interior and contracts; A is invertible because ||I-A DF||<1; the fixed
   point is a zero of F. The ordering check gives all four masses >1.

**What the certificate is, and what it certifies.** "Five-field" means five
scalar species on each side. It certifies exactly one thing: the existence of
a unique point in a box of radius 2^-132 at which the normalized two-point
function of the single component T^E_44, at zero spatial separation, agrees
between the two five-species theories at the four times 1/8, 1/4, 1/2, 1.
It is conditional on Arb's ball arithmetic and on the Wick formula (which I
verified against numerically differentiated propagators to 5e-67 relative).
It says nothing about other components, higher-point functions or other
times; my script shows T11 differs at the same four times and T44 differs
off the panel (by 0.18 at t=0.1, by 11.6 at t=2). The text claims no more
than this ("exploratory choices to illustrate the theorem").

**Errors / gaps.** None found. Presentation: the headline allows "arbitrary
joint compact tests" of full moments, but that case is proved only in a
file under `reviews/`, by a different (constant-rank) argument. I checked that
argument: maximal rank r over all n; (r+1)-minors vanish identically by
analyticity; contraction gives u_N(s) with the r selected outputs fixed; the
tangent (u_N'(s),1) kills the selected rows, which span the row space, so the
whole vector is constant on (0,b] and at 0 by continuity. No error found. I
did not re-derive the O(1/N) C^1 convergence estimate line by line.

**Limiting cases and counterexample attempts.**

* Rank zero (constant curve) is handled. One-number panels work with r=1.
* Could equal species number be forced to fail? No: both sides have 1+Kr.
* The Jacobian of the certificate system is well conditioned (det 4.81,
  cond_inf 38), so the instance is not a near-degenerate accident.
* How artificial is (b)? For g=1, m=1.5, tau=1, heavy mass 1.02, the size-1
  score of the massless field alone is positive up to s=2 t_0+2h about 4 and
  negative beyond; hiding it needs 234, 1.9e4, 8.8e5 heavy copies at s=6, 8,
  10 (table below). The obstruction is real but relies on swamping the
  infrared signal with ultraviolet species inside a fixed window.

**Is it more than the obvious remark?** Slightly. Mere non-injectivity of a map
into R^d would not give two preimages with prescribed gaps 0 and g; the
span/implicit-function argument does, with integer multiplicities and no
adjustable stress coefficient. An expert would call it a routine exercise. It
blocks only a model-free inference from exact finite data, which no serious
approach relies on; it does not touch finite data combined with a priori
bounds (for example a fixed species count), as the note itself says.

**Comparison with internal reviews.** `finite-stress-data.md` and
`finite-stress-rank.md` reach the same verdict by the same route and add the
joint-kernel version, the massless charge check and an explicit pair weight
w_m(E) (I checked only its m=0 limit, E^7/(3360 pi^4), against
C_0=3/(2 pi^4 t^8)). They caught something I had not flagged before reading:
a joint test of a disconnected moment does not factor into finitely many
cumulant numbers. They did not quantify how many copies (b) needs, nor state
plainly that the certificate covers one component only (the proof text does).

### B. Sphere bootstrap (ledger B)

**Statement as I understand it.** In one phase with unique vacuum, Poincare
covariance, a symmetric conserved stress implementing translations locally,
and pointwise separated Euclidean correlators obeying the compact Ward law:
C(r)=sum over 16 ordered components of the reflection-paired stress two-point
function at time separation r; L(t) = (probability average over S^3 of
|u.J(t,u)|)/(C(t) sqrt C(2t)), J the contracted three-point function with
middle insertion T_{mu 0} at tu and outer insertions at 0 and 2te. Fixed
t_0, K>0, k>=0. Hypothesis (1): L(2^n t_0) <= K 2^{kn} for every n>=0, and
q<1. Conclusion (2): spec(H) misses (0, -log q/(2 t_0)).

**Statement-first attempt.** Recorded in the notes file before reading the
proof. I derived the whole chain to a stress hole (0, -log q/t_0) with exactly
the constant q of (1), and identified in advance that the claimed bound is
half of that, so the proof must contain a "stress edge >= 2 x Hamiltonian
gap" step that I could not prove by elementary means. That is where
`sphere.md` cites `stress.md`.

**Step-by-step check.**

1. Units. [Q]=4, [C]=8, [J]=12, so L is dimensionless and q is dimensionless.
   The bound has dimension 1/length. Correct.
2. Section 1, monotonicity. For a conserved symmetric tensor, at invariant
   mass^2 s and v=|p|^2, sum_ab Pi_ab^2 = (s+2v)^2+2 s^2 and the spin-two
   trace is (1/2)(3s+2v)^2+(1/6)(...). I computed both independently with
   lower-index components Pi_00=p^2, Pi_0i=E p_i, Pi_ij=p_i p_j+delta_ij s
   and got 4E^4-4E^2 s+3 s^2 and (8/3)E^4+(4/3)E^2 s+s^2, i.e. the stated
   f_0, f_2 after dividing by E^4 and multiplying by sqrt(1-z). The
   derivative signs (-12+24z-15z^2 has negative discriminant; -5z^2) are
   right. With y=rE, r^6 C(r) is a positive mixture of
   int y^5 f(s r^2/y^2) e^{-y} dy, nonincreasing in r. Hence (3):
   -C'(2t) >= (3/t) C(2t). A null-shell atom contributes a multiple of r^-6,
   consistent. Numerically confirmed for the free scalar (201 grid points).
   6 is the right universal power (a single mass shell gives r^-6 at short
   distance); r^8 C is not monotone in general.
3. Section 2, flux. With a smooth window equal to one near 0 and zero near
   2te, the imported `translation` law gives the first-slot derivative,
   which after the signed sum is -C'(2t); centering does not change the
   flux (constant terms, conservation, one-point Ward). Limit of thin shells
   is fine at separated points. Result (4). I confirmed (4) numerically to 8
   digits at 15 scales for a massive and 7 for a massless free scalar (with
   my opposite sign convention for the Euclidean stress the ratio is -1, as
   the note anticipates). Derivative-of-delta contact terms cannot contribute
   because the window is constant near the insertion.
4. Section 3. (3)+(4) and |int| <= int|.| give
   sqrt C(2t) <= (2 pi^2/3) L(t) t^4 C(t). With c_n=C(2^n t_0):
   c_{n+1} <= A B^n c_n^2, A=(2 pi^2 K/3)^2 t_0^8, B=2^{8+2k};
   w_n=A B^{n+1} c_n gives w_{n+1} <= w_n^2, w_0=q. So
   C(2^n t_0) <= q^{2^n}/(A B^{n+1}), and a positive Laplace measure with
   weight below -log q/t_0 contradicts this. All constants agree with my
   independent derivation.
5. From the stress hole to the Hamiltonian. This is ledger D, not proved in
   `sphere.md`. I read `stress.md` in full. Its mechanism is a
   Jost-Lehmann-Dyson argument for F(x)=<v,[T(x),B]Omega> with v of energy
   below m/2: support of F in a thickened cone, Fourier support in
   (P*-V) U {p^0>=m}, hence vanishing for |p^0|<m-2P*^0, while the local
   charge identity (8) forces a delta at p=0 with coefficient <v,HB Omega>.
   I re-derived the admissible-hyperboloid computation (a<=P*^0, a+M>=m,
   so real points have |p^0|>=m-2P*^0 on both sheets) and checked the
   logic against free fields (edge 2M, gap M: sharp). I did not open
   Bros-Messiah-Stora or Borchers and did not verify the temperedness and
   boundary-value details. The factor 2 in (2) rests on this.
6. Section 4 (mixtures). Averaging (3) and (4) over phases before taking
   absolute values is legitimate (both are linear), and positivity plus
   continuity plus full support then gives every phase. Fubini details not
   checked line by line.
7. Section 5 (free control). |tr(A D1 B D2 C D3)| <= product of Frobenius
   norms, ||D||_F <= sqrt(2C), third side >= t and C decreasing give
   K_0=2 sqrt 2 and L <= 64 sqrt 2 for any masses and any species count.
   Correct.

**Is hypothesis (1) satisfiable in a known gapped theory?** Yes. For one
free real scalar of mass M with canonical stress I computed L(t) directly
(no bound): L decreases monotonically from 0.037821 (massless/short-distance
value) to 3.1e-4 at t=128/M, decaying like t^{-3/2}. It does not grow. So
(1a) holds with k=0 and K=0.0378 (the note's K=64 sqrt 2 = 90.5 is loose by a
factor 2400 for one species). With K=max_n L(2^n t_0):

| t_0 M | q | bound (2)/M |
| --- | --- | --- |
| 1.5 | 1.02 | fails |
| 2 | 0.663 | 0.103 |
| 4 | 0.0567 | 0.359 |
| 8 | 8.9e-5 | 0.583 |
| 32 | 2.3e-24 | 0.851 |
| 64 | 1.5e-51 | 0.914 |

The bound tends to the true gap M (stress edge 2M), slowly. With the note's
K=64 sqrt 2 one needs t_0 >= about 15/M. For the massless scalar L is
scale-independent, t^8 C = 192/(4 pi^2)^2 = 0.12319, and the smallest
admissible q is 1.953 >= 1, as the theorem requires. The whole chain loses
only a factor (4/3 x 1.048)^2 = 1.95 on the free massless field. The criterion
is therefore not vacuous and is asymptotically sharp on free fields.

**How much does the hypothesis assume?** Three points.

* (1a) is needed at every doubling scale out to infinity. No finite
  computation or short-distance expansion can supply it; the note says so.
* The proof uses the three-point function only through
  |int u.J| <= int |u.J|, and by (4) the signed integral is -C'(2t)/(2 pi^2 t^3).
  In its weakest form the hypothesis is the two-point statement
  -C'(2t) <= 2 pi^2 K 2^{kn} t^3 C(t) sqrt C(2t), which with the general
  inequality (3) is the doubling inequality C(2t) <= const 2^{2kn} t^8 C(t)^2.
  For a completely monotone C with a power-like
  threshold at m_T>0 this holds automatically with polynomial constants and
  the seed is small at large t_0; for a scale-invariant infrared it holds
  with q>=1; it fails for stretched-exponential tails (the ratio grows like
  exp(0.59 sqrt t) for a tail exp(-2 sqrt t)). So the signed form of (1),
  which is all the proof uses and which the stated absolute form implies,
  is, up to regularity of the threshold, equivalent to "the stress channel
  is gapped".
  The value of B is exactly the Ward route from a relative three-point bound
  to that doubling inequality. Nothing in the project gives a way to prove
  the three-point bound.
* "No exponential rate enters this bound" is formally true but the
  normaliser C(t) sqrt C(2t) is itself exponentially small in a gapped
  theory; the hypothesis is a relative infrared bound, not a rate-free one.

**Errors / gaps.** None found in the chain. (2) is only as strong as ledger D.

**`Dyadic.lean`.** `double_iterate`: w_{n+1}<=w_n^2, w>=0 gives
w_n<=w_0^{2^n}. `double_bound`: c_{n+1}<=A B^n c_n^2, B>=1 gives
A B c_n <= (A B c_0)^{2^n}. `dyadic_hole`: a finite measure whose dyadic
Laplace samples are <= K e^{-tau m 2^n} gives mu(Iio m)=0. `nonlinear_hole`
combines them with seed 0<A B c_0<1 and concludes
mu(Iio(-log(A B c_0)/tau))=0. With tau=t_0, c_n=C(2^n t_0) and
mu=e^{-t_0 E} rho (samples C(t_0+2^n t_0)<=c_n), A B c_0 is exactly q. The
correspondence with section 3 is exact. Coverage of B: the final arithmetic
only. The tensor representation, (3), (4), the hypothesis and ledger D are
outside it. I did not build it; the lead's `lean-replay.txt` lists
`MassGap.Dyadic` as built and the four theorems as depending only on
`propext`, `Classical.choice`, `Quot.sound`.

**Comparison with internal reviews.** `sphere-bootstrap.md` agrees and
independently has: the massless counter-control, the massive positive
control with bound tending to M (asymptotic argument; I supply numbers), the
remark that the signed flux bound suffices, the Simon and Aizenman-Simon
precedents, and an alternative slope constant L=1 without mass shells that I
did not have. It did not state the near-equivalence of the hypothesis with
the conclusion or compute actual L. `stress-triangle-gauge.md` and its audit
explore whether Wilson switching could give the three-point bound and
conclude it does not; I read both and reran their two embedded Python
replays (all assertions pass) but did not verify their mathematics.

### S, M, R. Bounded-window criterion (`window.md`)

**Statement as I understand it.** For each ordered point word W the limit
C_W(s)=lim_j lim_N C_{N p_j,W}(s) exists and equals int_X C_{chi,W}(s) d nu.
S: C_{chi,W}(s)=<v,e^{-sH_chi}v> for a vector v, and such vectors are total.
M: every phase has excited states. R (Theorem 1): for fixed tau, q and a
countable D in (0,b) with an accumulation point in (0,b), the scores (1) are
nonnegative in the ordered limits for all words, all finite lists from D and
all coefficients iff no phase has spectrum in (0,-log q/tau). Theorem 2: a
phase-existence version.

**Statement-first attempt.** In the notes file. My proof of Theorem 1 is the
same as the paper's except that I went through "nu-a.e. phase, then
continuity and lower semicontinuity of open-set mass", whereas the paper uses
one continuous functional L_W; both are fine.

**Step-by-step check.**

1. Section 2 Lemma. Contour identity for band-limited tests (derivative
   along r eta vanishes; moving tests handled by Banach-Steinhaus on Schwartz
   space, which is valid because the slice functionals converge pointwise).
   Smeared word vectors with tests f_eta have Gram entries given by the wave
   at heights (-eta reversed, eta'); approximate identities converge by
   boundedness and continuity on the fixed slice, so point vectors V(z,x)
   exist for 0<Im z_1<...<Im z_n. (4) follows by Schwarz reflection in the
   common shift. Totality: a vector orthogonal to all imaginary-time point
   words in the box gives a holomorphic function on the ordered tube that
   vanishes on an open piece of the totally real slice, hence everywhere;
   undoing the invertible multiplier on compact frequency supports and
   density of such tests gives orthogonality to all smeared words. I found
   no gap.
2. Finite edge. One-dimensional Hilbert space forces every field to be
   c_v times integration; faithfulness would embed the label space into C;
   but unit and centered trace are independent labels. Correct, and it is
   the whole content of M.
3. Section 3. Score on a phase = int (1-x)(q-x)|p(x)|^2 d lambda, x=e^{-tau E};
   vanishes at the vacuum, negative exactly on (q,1). Density of
   span{x^{h/tau}: h in D} in C_0((0,1]): identity theorem for
   z -> int x^z d lambda on Re z>0, then integer powers. Approximating
   (x-q)_+ gives scores converging uniformly in the phase to -L_W, L_W>=0
   continuous; int L_W d nu=0 and full support give L_W=0 everywhere; the
   projection onto (0,Delta) kills a total set. Converse by positivity. The
   ordered limits exist for each fixed finite test, so liminf liminf equals
   the value at the limit. Correct.
4. Section 4. Finite subcover of {L_W>0}, uniform approximation, sum below
   -delta/2 everywhere. (7): equivalence with max B>=0 for all eps checked in
   both directions. Correct.

**Imported (class C) versus general (class A/B).**

| Ingredient | Where used | Class | Checked against |
| --- | --- | --- | --- |
| Existence of lim_j lim_N of each separated moment (`FixedPointReturns`, `ContinuumLimit.pointwise`) | definition of C_W | C | `Existence.lean` 15-49 (statement only) |
| Compact metric X, full-support probability nu, mixture identity, continuity of each separated value in chi (`Reconstructed`) | Theorem 1, 2 | C | `CorrelationHierarchy.lean` 117-144 |
| Per-phase Wightman W0-W2, unique vacuum, cyclic domain, adjoints | Lemma | C | `Wightman.lean` 205-283 |
| `PhaseSource`: ordered wave, continuity, holomorphy, `sliceGrowth`, tempered boundary, Euclidean values, common adjoint, trivial translation on labels, per-phase `faithful` | Lemma, M | C | `VacuumReconstruction.lean` 92-137 |
| Surjection of tokens onto labels (`covers`, `represents`), `starToken` | totality over all labels | C | `CorrelationHierarchy.lean` 117-125, `Phases.lean` |
| `TraceTest` (unit and centered trace independent) | M | C | `CorrelationHierarchy.lean` 177-197; per-phase `faithful` at `VacuumReconstruction.lean` 95 |
| `ObservablePhases.Law.trains` | (7) | C | `Phases.lean` 43-48 |
| Point vectors from a bounded continuous analytic wave; Schwarz reflection; totality via identity theorem | Lemma | B | my check |
| Density of fractional powers; localizing weight (1-x)(q-x); spectral theorem; compactness | Theorems 1, 2 | A | my check |

"Checked against" means that the interface definition exists at the pinned
revision and says what `window.md` says. I did not verify that the external
submission proves these structures are inhabited, nor that the object is
Yang-Mills theory.

**Is the criterion more than the standard fact?** No. Mathematically it is:
(i) a spectral projection that annihilates a total set vanishes; (ii) a
positive measure on (0,1] has no mass in (q,1) iff all localizing forms with
weight (1-x)(q-x) are nonnegative (Hausdorff/Stieltjes moment theory; the
note cites Lasserre); (iii) Muntz-type density so that exponents from a
bounded set with an accumulation point suffice; (iv) positivity, continuity
and full support to pass from the phase average to every phase. Item (iv) and
the observation that the weight vanishes at E=0, so no vacuum subtraction and
no phase-variance term arises, are the only project-specific points, and both
are short. "Bounded time" buys nothing: the values of C_W on a bounded
interval determine it everywhere by analyticity, and N(b) shows that any cap
on matrix size destroys the criterion. The note's own section 5 says the
same. The alternative (6) is literally the standard exponential-decay
statement.

**Errors / gaps.** None found.

**Comparison with internal reviews.** `bounded-window.md`,
`phase-selection.md`, `construction-frontier.md` agree with my reading and
with each other. They flagged one thing I had examined less closely (the
external `boundary` clause quantifies over fixed tests; they give a Taylor
argument, the proof file a Banach-Steinhaus argument; both work). They
classify the ingredients as standard, as I do. `spectral-alternatives.md`
sections 1-2 and the sufficiency half of section 3 are correct as far as I
checked (Baire argument; normal-family and Rouche argument); I did not check
the necessity half or the random-source corollary.

## Things the project claims that the proofs do not support

I found no overclaim in ledger rows N, B, S, M, R or in `STATUS.md` line 35;
the hedges ("free-field controls only", "would suffice given control",
"Lean proves the abstract iteration and Laplace exclusion only", "no positive
lower bound inferred") are accurate. Qualifications a reader should keep:

1. `sphere.md` (2) is a statement about the full Hamiltonian that `sphere.md`
   itself proves only for the stress spectral measure; the rest is ledger D
   with its external analytic-completion input.
2. The phrase "no exponential rate enters" and the title "would upgrade one
   small value to a gap" understate that hypothesis (1a) is an infinite
   family of infrared bounds essentially equivalent to the conclusion.
3. The joint-test case of N is proved in `reviews/`, not in `proofs/`.
4. "Independent check/audit" in the ledger means a second run of the same
   model family. On these rows my independent derivations agree with them.
5. None of N, B, S, M, R moves the Yang-Mills gap problem: N is a negative
   remark about model-free inference, B a conditional lemma with an unproved
   all-scales hypothesis, R a reformulation, M a nontriviality statement.

## Prior work that looks close (from memory, unverified; sources not opened)

* Simon, "Correlation inequalities and the decay of correlations in
  ferromagnets", Commun. Math. Phys. 77 (1980), and Lieb's refinement in the
  same volume: a separating-surface inequality plus one small value gives
  exponential decay. B has the same architecture with the Ward flux in place
  of the correlation inequality, which here is assumed. The project cites
  Simon.
* Jost-Lehmann (1957), Dyson (1958); Ezawa-Swieca (1967) on Goldstone's
  theorem: JLD support arguments for <[j(x),B]> with a spectral hole. Ledger
  D is this technique with a low-energy bra in place of the vacuum.
* Cappelli-Friedan-Latorre (1991): spin-0/spin-2 spectral representation of
  the stress two-point function (cited by the project).
* Classical moment problem (Hausdorff, Stieltjes, Krein-Nudelman), localizing
  matrices (Curto-Fialkow, Lasserre), Muntz theorem: the content of R.
* Ill-posedness of inverse Laplace reconstruction from finite Euclidean data
  is standard in lattice field theory (Backus-Gilbert methods;
  Hansen-Lupo-Tantalo 2019): the context of N.

## Scripts run (commands + outputs)

All under `ym/external-review/fable/scripts/M1b/`, single-threaded, with
`PY=~/.cache/ym-research/ym-venv/bin/python` (Python 3.12.3, python-flint
0.9.0, mpmath 1.4.1). Raw outputs are saved next to each script as `*.out`.

**1. Project certificate.** `cd <repo root> && $PY ym/experiments/stress_pair.py`

```
defect [1.05741874919e-37 +/- 3.82e-49]
step [3.19860069277e-56 +/- 2.29e-68]
radius [1.83670992316e-40 +/- 1.76e-53]
gapped(10) [5.66850485387e-5 +/- 1.35e-17]
gapless(10) [24.0000000000 +/- 1.69e-12]
```

**2. Negative control.** `cd <repo root> && $PY ym/external-review/fable/scripts/M1b/n_perturb_certificate.py`

```
unperturbed: ['[1.05742e-37 +/- 1.26e-43]', '[3.19860e-56 +/- 6.93e-63]', '[1.83671e-40 +/- 7.71e-48]']
shift 1e-10: rejected (Residual test failed)
shift 1e-20: rejected (Residual test failed)
shift 1e-40: rejected (Residual test failed)
shift 1e-45: rejected (Residual test failed)
shift 1e-60: ACCEPTED  defect [1.0574e-37 +/- 1.88e-42] step [3.1986e-56 +/- 6.94e-63]
```

(A shift of 1e-60 is far inside the box radius 1.8e-40 and below the 1e-50
residual tolerance, so acceptance is the correct behaviour.)

**3. Independent pair check.** `cd scripts/M1b && $PY -u n_check_pair.py` (2m17s)

```
(a) closed profile vs direct Wick contraction, (4 pi^2)^2 t^8 C_s(t) - f(st):
    worst relative difference over 24 (s,t) pairs: 4.888e-67
    massless: (4 pi^2)^2 t^8 C_0(t) = 24.0 (claimed f(0)=24)

(b) independent Newton solve from the 8-digit masses in the text
    root 1.93131624553317796424290023757023927284368581   |root - centre| = 4.0335e-57
    root 2.58629381039330865041326550768755782540622188   |root - centre| = 3.9092e-57
    root 9.4191767476251844702839093137313157494206689   |root - centre| = 2.4554e-57
    root 26.5502507342656522714486960050565159976897155   |root - centre| = 3.1986e-56
    residuals at the four panel times: ['8.3457e-68', '1.9937e-67', '9.0991e-68', '1.5984e-66']
    Jacobian determinant: 4.812496981   cond_inf: 38.387
    gapless masses > g=1 apart from the massless one: True

(c) scope: normalized T44 pair value, gapped vs gapless theory
          t                 gapped                gapless     difference
      0.125       86.2610290547949       86.2610290547949     8.3457e-68
       0.25       70.7270926983517       70.7270926983517     2.0053e-67
        0.5       54.2771810143685       54.2771810143685    -9.0991e-68
          1       34.6697905651417       34.6697905651417    -1.5984e-66
        0.1       91.1232773792753        91.303840847696       -0.18056
       0.33       64.2293160025441       64.3756727250109       -0.14636
       0.75       43.2517287693043       42.7216558430703        0.53007
          2        13.178954784707       24.7379341089965        -11.559
          5      0.227246426268567       24.0000602528301        -23.773
         10    5.66850485386866e-5       24.0000000000017          -24.0
    other component <T11 T11> at the panel times (not part of the panel):
    t= 0.125  gapped     97.8239136478115  gapless     98.2982900590386  diff -0.47438
    t=  0.25  gapped     83.1816099503848  gapless     82.8999322940788  diff 0.28168
    t=   0.5  gapped     67.1268437119031  gapless     67.5044510488136  diff -0.37761
    t=   1.0  gapped     50.6706908964172  gapless     49.8932163490318  diff 0.77747

(d) size-1 window score for the energy density (g=1, target m=1.5, tau=1):
    score(s) = q C(s) - (1+q) C(s+tau) + C(s+2 tau), s = 2 t0 + 2 h
        s   massless score   one heavy (1.02)   copies needed
      0.5          1369.78            1234.24               0
        1          5.24411            3.59962               0
        2        0.0168105          0.0052633               0
        3      0.000429722         5.61831e-5               0
        4       2.08526e-5         1.29564e-6               0
        6      -4.73317e-7         2.02221e-9           234.1
        8      -1.22746e-7        6.54548e-12        1.875e+4
       10      -2.75763e-8        3.13402e-14        8.799e+5
```

The root-centre differences of order 1e-57 are the truncation of the
57-digit decimal strings in the project script, not a discrepancy.

**4. Sphere bootstrap on a free scalar.** `cd scripts/M1b && $PY -u b_free_scalar.py` (1m39s).
Columns: t; t^8 C(t); ratio of successive (2t)^6 C(2t) (must be <1);
-C'(2t)/((3/t)C(2t)) (must be >=1); (-C'(2t))/(2 pi^2 t^3 int u.J) (must be
+-1); L(t); Ward lower bound for L.

```
=== mass M = 1.0 ===
        t      t^8 C(t)  (2t)^6C(2t) ratio   (3)ratio   Ward ratio       L(t)    L lower
   0.0078  1.231898e-01                       1.33336  -1.00000000   0.037821   0.036084
   0.0156  1.231836e-01           0.249950    1.33342  -1.00000000   0.037821   0.036084
   0.0312  1.231592e-01           0.249802    1.33368  -1.00000000   0.037820   0.036084
   0.0625  1.230617e-01           0.249213    1.33473  -1.00000000   0.037815   0.036084
   0.1250  1.226744e-01           0.246911    1.33881  -1.00000000   0.037797   0.036084
   0.2500  1.211584e-01           0.238313    1.35409  -1.00000000   0.037723   0.036078
   0.5000  1.154946e-01           0.209799    1.40736  -1.00000000   0.037426   0.036035
   1.0000  9.692260e-02           0.137610    1.57776  -1.00000000   0.036460   0.035715
   2.0000  5.335013e-02           0.038361    2.07107  -1.00000000   0.033474   0.033364
   4.0000  8.186340e-03           0.001314    3.28374  -1.00000000   0.024993   0.024991
   8.0000  4.302126e-05           0.000001    5.88848  -1.00000000   0.013638   0.013638
  16.0000  1.100285e-10           0.000000   11.19296  -1.00000000   0.005951   0.005951
  32.0000  3.793091e-23           0.000000   21.84611  -1.00000000   0.002322   0.002322
  64.0000  1.801034e-49           0.000000   43.17295  -1.00000000   0.000860   0.000860
 128.0000 1.427134e-103           0.000000   85.83645  -1.00000000   0.000311   0.000311

sup of L over dyadic ladder: 0.037821; over 33 log-spaced t in [0.01,100]: 0.037821
claimed uniform bound 64*sqrt(2) = 90.5097
r^6 C(r) nonincreasing on 201 log-spaced r in [1e-3,1e2]: True
r^8 C(r) nonincreasing on the same grid: True   r^8 C -> 1.231918e-01 as r->0

Hypothesis (1) and bound (2) for the massive free scalar (true gap M = 1, stress edge 2):
     t0     K used              q    bound (2)   bound/M
    1.0     0.0378   1.536546e+00 fails (q>=1)             [actual sup L]
    2.0     0.0378   8.457775e-01     0.041875    0.0419   [actual sup L]
    3.0     0.0378   3.634708e-01     0.168676    0.1687   [actual sup L]
    4.0     0.0378   1.297808e-01     0.255239    0.2552   [actual sup L]
    5.0     0.0378   4.024595e-02     0.321275    0.3213   [actual sup L]
    6.0     0.0378   1.119466e-02     0.374360    0.3744   [actual sup L]
    8.0     0.0378   6.820305e-04     0.455652    0.4557   [actual sup L]
   10.0     0.0378   3.316613e-05     0.515699    0.5157   [actual sup L]
   15.0     0.0378   9.542823e-09     0.615583    0.6156   [actual sup L]
   20.0     0.0378   1.672346e-12     0.677920    0.6779   [actual sup L]
   40.0     0.0378   2.001365e-28     0.797232    0.7972   [actual sup L]
   80.0     0.0378   1.086758e-61     0.877341    0.8773   [actual sup L]
    1.0    90.5097   8.799783e+06 fails (q>=1)             [64*sqrt2]
    2.0    90.5097   4.843758e+06 fails (q>=1)             [64*sqrt2]
    3.0    90.5097   2.081593e+06 fails (q>=1)             [64*sqrt2]
    4.0    90.5097   7.432529e+05 fails (q>=1)             [64*sqrt2]
    5.0    90.5097   2.304881e+05 fails (q>=1)             [64*sqrt2]
    6.0    90.5097   6.411167e+04 fails (q>=1)             [64*sqrt2]
    8.0    90.5097   3.905980e+03 fails (q>=1)             [64*sqrt2]
   10.0    90.5097   1.899420e+02 fails (q>=1)             [64*sqrt2]
   15.0    90.5097   5.465164e-02     0.096893    0.0969   [64*sqrt2]
   20.0    90.5097   9.577504e-06     0.288902    0.2889   [64*sqrt2]
   40.0    90.5097   1.146179e-21     0.602723    0.6027   [64*sqrt2]
   80.0    90.5097   6.223851e-55     0.780086    0.7801   [64*sqrt2]

=== mass M = 0.0 ===
        t      t^8 C(t)  (2t)^6C(2t) ratio   (3)ratio   Ward ratio       L(t)    L lower
   0.1250  1.231918e-01                       1.33333  -1.00000000   0.037821   0.036084
   0.2500  1.231918e-01           0.250000    1.33333  -1.00000000   0.037821   0.036084
   0.5000  1.231918e-01           0.250000    1.33333  -1.00000000   0.037821   0.036084
   1.0000  1.231918e-01           0.250000    1.33333  -1.00000000   0.037821   0.036084
   2.0000  1.231918e-01           0.250000    1.33333  -1.00000000   0.037821   0.036084
   4.0000  1.231918e-01           0.250000    1.33333  -1.00000000   0.037821   0.036084
   8.0000  1.231918e-01           0.250000    1.33333  -1.00000000   0.037821   0.036084

massless: L = 0.037821 (scale independent), t^8 C = 1.231918e-01, smallest possible q = 1.9530 (theorem forces q >= 1)
```

Cross-check of normalisation: 0.1231918 x (4 pi^2)^2 = 192.00 = 24 (T00)
+ 72 (three T_ii) + 72 (six mixed, sign-corrected) + 24 (six spatial
off-diagonal), computed by hand from D = diag(-6,2,2,2)/(4 pi^2 t^4).
An earlier attempt at this script using mpmath Bessel functions throughout
exceeded a 10-minute limit and was killed without producing output; the
version reported uses Arb scaled Bessel functions for the float path.

**5. Quadrature convergence.** `cd scripts/M1b && $PY -u b_quadrature_check.py` (1m48s)

```
M=0.0 t=1.0: L with 24/48/96/384 panels = 0.03782066 0.03782099 0.03782095 0.03782094
M=1.0 t=0.5: L with 24/48/96/384 panels = 0.03742602 0.03742623 0.03742619 0.03742619
M=1.0 t=4.0: L with 24/48/96/384 panels = 0.02499257 0.02499257 0.02499257 0.02499257
M=1.0 t=32.0: L with 24/48/96/384 panels = 0.00232174 0.00232174 0.00232174 0.00232174
massless u.J changes sign near theta = 2.0043 rad (114.84 deg)
```

**6. Best-case constant.** `cd scripts/M1b && $PY -u b_best_constant.py` (4m00s)

```
    t0  K=max_n L(2^n t0)  argmax n             q  bound (2)/M
   1.0           0.036460         0   1.42796e+00         q>=1
   1.5           0.035159         0   1.02124e+00         q>=1
   2.0           0.033474         0   6.62525e-01       0.1029
   3.0           0.029284         0   2.17912e-01       0.2539
   4.0           0.024993         0   5.66720e-02       0.3588
   8.0           0.013638         0   8.86805e-05       0.5832
  16.0           0.005951         0   4.31895e-11       0.7458
  32.0           0.002322         0   2.26609e-24       0.8507
  64.0           0.000860         0   1.47695e-51       0.9144
```

**7. Embedded replays from the gauge reviews** (copied to the session
scratchpad from `reviews/stress-triangle-gauge.md` lines 110-154 and
`reviews/stress-triangle-gauge-audit.md` lines 48-121, run with system
`python3`): both exit 0 with every assertion passing (0.02 s and 0.33 s).
This shows the replays execute as written; it is not a check of the
mathematics they are meant to support.

## Coverage limits

* Lean was not built by me. The build status quoted is from the lead's log.
* No cited paper was opened (Bros-Messiah-Stora, Borchers, Kane, Lasserre,
  Cappelli-Friedan-Latorre, Karateev, Simon, Osborn-Petkou and the arXiv
  numbers in the notes). All bibliographic statements are unverified.
* Ledger D (`stress.md`), on which the factor 2 in B's conclusion rests, was
  read in full and its geometry re-derived, but the analytic-completion
  theorem, the temperedness claims and the treatment of the thickened cone
  were not verified. If D fails, B still gives the stress-channel hole
  (0,-log q/t_0) but not the Hamiltonian statement (2).
* Ledger C (`stress-power.md`): I re-derived the two trace polynomials and
  the monotonicity, not the measure-theoretic construction of the tensor
  spectral representation or the null-orbit argument.
* External construction: only interface definitions were compared with the
  text. Whether the structures are inhabited, and by Yang-Mills theory, is
  outside this track.
* Free-field tests used one real scalar with the canonical (unimproved)
  stress. No interacting or gauge example of hypothesis (1) was tested.
* The |u.J| quadrature is converged to about 7 digits (item 5); the numbers
  are floating point, not interval enclosures.
* In `reviews/`: the O(1/N) C^1 estimate of `finite-stress-data.md`, the pair
  weight w_m(E) of `finite-stress-rank.md` for m>0, the necessity half and
  random-source corollary of `spectral-alternatives.md` section 3, the
  quantitative formula of `phase-selection.md`, and all mathematics of
  `stress-triangle-gauge.md` and its audit were read but not independently
  verified.
* A stray git-ignored `ym/experiments/__pycache__/` was created by my
  negative-control script and left in place (see the disclosure at the top).
