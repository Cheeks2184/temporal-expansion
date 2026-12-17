# Track M5b — overlap obstructions for short-range trial densities: independent audit

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (checked with
`git rev-parse HEAD`). Reviewer: Claude (Fable 5.2), 17 December 2026.
Wall-clock: roughly one hour, of which about 9 minutes script runtime.

Files read.

| File | SHA-256 (first 16) | How read |
| --- | --- | --- |
| `ym/external-review/fable/work/BRIEF.md` | — | fully |
| `ym/proofs/extensive.md` (EX) | `8fd2791e081d75ac` | statement first, then fully; every step checked |
| `ym/proofs/trial.md` (EV, LR) | `4fc03f5a3b210778` | fully; every step checked |
| `ym/reviews/mesoscopic-markov.md` (primary for LR) | `8b8f4e433d92b5cb` | statement first, then fully; every step checked |
| `ym/proofs/maxwell-scale.md` (input UV) | `fecdae7ce0664f64` | statement taken as given; section 2 additionally re-derived in outline because EX imports its (4) and (6); sections 3-5 read, not audited |
| `ym/proofs/maxwell-local.md` | `631a088d593afda5` | statement, sections 1-4 read; (8) of section 3 and the trace formula of section 4 re-derived because EX imports them |
| `ym/reviews/extensive-audit.md`, `mesoscopic-audit.md`, `electric-test.md` | — | fully, only AFTER my own assessment |
| `ym/reviews/slice-markov.md` | — | lines 1-104 after my assessment; logic of its (4) looked at; not audited |
| `ym/reviews/extensive-information.md` | — | statement and start of section 3 only; NOT audited |
| `ym/experiments/replication.py` | — | fully; run |
| `ym/LEDGER.md` rows EV, UV, LR, EX; `STATUS.md` paragraph "Actual Wilson obstruction" | — | read |
| `ym/proofs/purity.md` and everything behind the ".0318/l" sentence | — | NOT read |

## Summary table

| Ledger ID / result | Precise statement (1-2 lines) | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| EX, `extensive.md` (2) | For beta large, if an integer M has log beta <= M <= min of all FOUR periods, M^12 (log beta)^3 <= beta, (R+1)^4 <= eta M, then for every a.e.-positive slice density Q with range-R one-link conditionals, A(W,Q) <= exp[-c V_3/(R+1)^3]. | NO ERROR FOUND. Every step of `extensive.md` checked; the imported estimates (`maxwell-scale.md` (4),(6); `maxwell-local.md` (8) and trace formula) re-derived in outline only. | A | A real estimate (non-routine), but purely asymptotic: by my reading of the proof's own constants c is of order 1e-20 to 1e-25 and "beta large" means beta >~ 1e300. | medium-high | Uses internals of `maxwell-scale.md` section 2, NOT its headline TV statement. Exponent order V_3/R^3 is sharp (numerics). Hypothesis on the time period is necessary. |
| EX (3), time replication | T >= 0 on the raw slice space, P any indicator, L_t = m d + r, p = L_t/d: W(E)^p <= mu{E at 0,d,...,(m-1)d}. | CORRECT | A | Short lemma: chessboard-in-time via Schatten-Hoelder plus one scalar Jensen step for the remainder. | high | none |
| EX (14), hidden label | I(H;U) >= (cN-1)[A(W,Q) - e^{-cN/2}]_+^2 for mixtures over a Borel label of admissible densities. | CORRECT given (2) | A | Routine once (2) holds. | high | none |
| LR, `trial.md` (2) with `mesoscopic-markov.md` | log beta <= M <= beta^(1/6), all four periods >= M, L = max(L_0, ceil(R+1)), C_0 L <= k <= M^(1/4): A(W,Q) <= C k/M^(1/4) + sqrt(J) exp(-c (k/L)^3) for a mixture of J admissible densities; so A -> 0 if (1+log J)(R+1)^3 = o(M^(3/4)). | CORRECT as an implication from the UV statement (2) of `maxwell-scale.md` (every step checked; constants c_0, the Stieltjes formula, the Schatten bound confirmed numerically). | A (conditional on internal theorem UV) | An expected consequence of the Gaussian comparison: the free photon vacuum has a 2 abs(k) kernel. A modest but genuine estimate; the uniformity over all positive Markov Q is the non-obvious part. | high for the implication | "R = o(beta^(1/24))" needs all four periods >= beta^(1/6); in general R = o(min(beta^(1/6), L_min)^(1/4)). Asymptotic only (beta >~ 1e150 by my estimate). |
| `trial.md` (1), kernel inequality | <psi, rho_n psi> <= A(W, abs(psi)^2)^2 for any unit psi. | CORRECT | A | Trivial (Cauchy-Schwarz for a positive kernel). | high | none |
| EV, `trial.md` section 1 | Weighted Poincare inequality for psi^2 with constant C implies 1 - C E <= <psi, rho_n psi> <= p_0 and Tr rho_n^2 >= p_0^2, E a 4D expectation of crossed score mismatches. | CORRECT (the inequality chain). The sentence "would imply a physical gap of at least .0318/l" NOT EXAMINED. | A for the inequality; the gap sentence depends on `purity.md` and continuum hypotheses (C/D, other tracks). | Routine exercise (Poincare inequality applied to K(.,y)/psi); useful only if both C and E are controlled, which nobody has done. | high | Conditional sufficiency; no trial with CE small is exhibited; LR shows the simplest class cannot work. |

## Answers to the six assigned questions

1. **Mechanism.** Yes: it is exactly the statement that the equal-time marginal
   of the 4D Gaussian (lattice Maxwell) field is not a finite-range Gibbs
   field. On transverse spatial modes the slice covariance is
   int dq/(2 pi) (s+2-2cos q)^-1 = 1/sqrt(s(s+4)), s the 3D lattice Laplacian
   symbol; the precision sqrt(s(s+4)) ~ 2|k| has a kernel decaying like
   |x|^-4 (it is the square of the free photon ground-state functional). A
   positive density with range-R one-link conditionals makes two sets of
   links at distance > R conditionally independent given the rest, whereas
   the Maxwell slice law has an order-one conditional cross-precision between
   two transverse variations of size ~R at distance ~R — at EVERY scale R,
   by scale invariance of |k|. So each R-block costs a fixed factor and the
   natural exponent is V_3/R^3. LR is an expected consequence of the Gaussian
   comparison plus a two-page argument; what needs care is (a) raw links
   versus tree-gauge logs with a non-gauge-invariant Q, and (b) uniformity
   over all Q, obtained from an operator-norm (Schatten-4) bound instead of a
   fixed test statistic. EX needs real additional work (multiplicative
   comparison on a positive fraction of spacetime).
2. **Planar-curl calculation.** Checked line by line and numerically (section
   "Scripts"). The separating object is the conditional precision block
   between the coefficients of N planar curls u_i (set X) and their vertical
   translates v_i (set Y): its whitened cross matrix D_0 has
   ||D_0||_F^2 >= c N, and for ANY product law across X|Y the affinity with
   the Gaussian conditional is at most det(1 - D_0^* D_0)^(1/8). The bound is
   uniform over all a.e.-positive Q with the locality property: no density
   lower bound, no symmetry, no gauge invariance (raw tree links are kept as
   conditioning variables, which is what makes a gauge-breaking Q harmless).
   Positivity IS needed (block factorization fails with hard zeros). I found
   no counterexample; at the Gaussian level the best finite-range candidates I
   could construct have -log A ~ 0.045 V_3/R^3 per colour, i.e. the same
   power law, so the theorem's exponent is sharp in order and nothing
   decays faster. The proof's constant is, however, astronomically small
   (c_0 ~ 1.3e-6 against a self-precision ~22).
3. **`extensive.md` section 1 and the extensive exponent.** Inequality (3) is
   correct, including the non-gauge-invariant projection (the full raw
   L^2 space must be used; T >= 0 there with a large null space), the
   Jensen step for the remainder, and positivity of T. The exponent arises as
   follows: the Wilson-to-Gaussian comparison is done once, globally, as a
   one-sided DENSITY bound (cost e^{C V/M}, V the 4D volume), on n m' ~
   V/k^4 patches with gaps 10k; inter-patch Gaussian correlations are removed
   by a Renyi/Hoelder bound at cost e^{C n m'}; the test gains
   e^{-c n m' (k/L)^3}; and (3) with stride d = 16k converts the 4D exponent
   n m' (k/L)^3 into n (k/L)^3 ~ V_3/L^3 after the p-th root, p = L_t/d ~ m'.
   Error control is genuinely multiplicative: a constant factor per patch,
   never a TV error times a number of patches.
4. **Parameter conditions.** Consistent. See "Parameter audit" below.
5. **1 - C E <= <psi, rho_n psi>.** Correct under: T^(n/2) kernel K(x,y)
   gauge invariant in x for each y; psi smooth, strictly positive, invariant,
   unit norm; the variance inequality valid on g_y = K(.,y)/psi; A bounded
   PSD. Derivation re-done independently below.
6. **Significance.** The excluded class is "squared modulus = positive
   finite-range Gibbs/Markov field on the links" with range at most
   o(beta^(1/24)) lattice units (and small mixtures). This contains the
   classic lattice Jastrow/one-plaquette trial states exp(sum of local Wilson
   loops), whose squared modulus is a 3D lattice gauge Gibbs measure; it does
   NOT contain the ansaetze that serious weak-coupling variational work uses,
   which have non-local kernels (free-photon-like abs(k) at short distance):
   gauge-projected Gaussians (Kogan-Kovner, arXiv hep-th/9408081, opened and
   checked: title and abstract), Coulomb-gauge Gaussians, the
   Greensite-Olejnik interpolating functional (arXiv 1310.6706 opened:
   "Numerical study of the Yang-Mills vacuum wavefunctional in D=3+1
   dimensions"). Tensor-network or neural states are hidden-variable models
   with exponentially many labels and are not excluded either. The result is
   therefore a correct, honestly labelled, but narrow no-go statement; an
   expert would regard its qualitative content as folklore ("a strictly local
   Boltzmann-weight ansatz misses the perturbative ultraviolet structure").

## Statement-first record

Order of reading: `BRIEF.md`; then only the statement paragraphs of
`extensive.md` (lines 1-18), `mesoscopic-markov.md` (lines 1-15),
`maxwell-scale.md` (lines 1-16) and `trial.md` lines 1-30. Caveat: in
`trial.md` section 1 the statement and its five-line derivation are
interleaved, so for EV I saw the sketch together with the statement; I
re-derived it but cannot claim a blind attempt. A first version of this
section was written to this file at 09:10 local time, before any internal
review was opened.

### Plausibility and my own mechanism (before reading the proofs)

1. Free-field slice law as in answer 1.
2. Expected exponent V_3/R^3, and expected sharpness: a range-R Gaussian can
   match the symbol |k| only down to |k| ~ 1/R, leaving an order-one
   relative error on a fraction R^-3 of the Brillouin zone.
3. My own proof sketch for the Gaussian model (different from the
   project's): condition on the orbit of the 2N shifts by u_i, v_i; a
   positive range-R Markov Q restricted to an orbit is a product measure on
   {0,1}^(2N) (telescoping of density ratios), the Gaussian is an Ising
   measure with order-one pair couplings and summable (distance^-6)
   inter-pair couplings; peel pairs by the chain rule for affinity on orbits
   with balanced fields; bound the number of unbalanced pairs by a Gaussian
   large-deviation estimate. The project's operator-norm argument is cleaner
   and uniform in the Gaussian mean.
4. Anticipated difficulties: (i) shifts must preserve Haar and the Markov
   structure for a non-gauge-invariant Q, which suggests variations supported
   on chords of a tree gauge with raw tree links retained (hence a PLANAR
   curl: it vanishes on all direction-3 links, which can be the tree);
   (ii) with only a TV comparison the Wilson error is additive, sqrt(TV),
   enough for LR but never for an exponent proportional to V_3. I could not
   guess the multiplicative mechanism of EX in advance (I wrongly expected
   M-separated boxes, which would only give exp(-c V_3/M^3)).
5. Limiting and pathological cases.
   * **Short time period (hypothesis is necessary).** For the Gaussian slice
     at time period L_t the transverse precision is f(s) tanh(L_t kappa/2),
     2 cosh kappa = 2 + s. At L_t = 1 this is exactly s: the 3D Maxwell law,
     a range-1 Markov field. For abelian G and L_t = 1 this is exact for
     Wilson itself: the temporal plaquette is U_e g_{x+e} U_e^-1 g_x^-1 =
     g_{x+e} g_x^-1, the temporal links decouple, W is the 3D Wilson measure
     and Q = W is admissible with R <= 2 and affinity 1. So (2) of EX is
     false without a lower bound on L_t in terms of R; "min over all four
     axes" in (1) supplies it. Numerically (script 4) the best range-(n+2)
     Gaussian has defect 6e-15 per site at L_t = 2, n = 16.
   * **Zeros in Q.** Needed: with hard constraints one-link locality does not
     give block conditional independence (the review's two-pairs/one-bit
     example is correct). Excluded by hypothesis.
   * **R comparable to the torus.** W itself is admissible; excluded by
     (R+1)^4 <= eta M <= eta L_min.
   * **Finite groups, beta -> 0.** Excluded.
   * **U(1), product groups, non-simply-connected groups.** No step uses
     non-commutativity or simple connectivity; on good boxes all chords are
     in a small chart. Statement plausible (free photon phase for U(1)).
   * **Decoupled sectors / gapless examples.** The obstruction is already
     present for massless Maxwell theory; it carries no gap information,
     as the documents say.
   No counterexample to any statement was found.

## Result-by-result

### LR — `trial.md` section 2 and `mesoscopic-markov.md`

**Statement as I understand it.** As in the table. Constants C, c, C_0, L_0
depend only on (G, representation); the bound is uniform in Q, R, the torus.

**Step-by-step check (`mesoscopic-markov.md`).**

* Section 1, slice covariance. With curvature covariance the projection
  d_1 d_1^*/|xi|^2 onto exact 2-forms, a spatial cycle j = d_1^* b has
  variance int |j^(p)|^2/(s+2-2cos q) dq d^3p = <j, C j>, C = 1/f(S). OK
  (identity checked numerically to 10 digits).
* (2): H_D = (B^* C B)^-1 with B the fundamental cycles; B^* u is the chord
  vector of a tree-vanishing u; the variational formula gives
  <u,H_D u> = sup_{j cycle on D} (2<u,j> - <j,Cj>) <= <u,Ku>. OK. Confirmed on
  an actual 14^3 patch (4901 chords): max ratio <w,H_D w>/<w,Kw> = 0.66 over
  40 random chord vectors.
* (3): j = p_n(S) u is a cycle in D when u is divergence free at depth n+2;
  loss = <(K-p_n)u, C (K-p_n)u> <= sup|f-p_n|^2 <u,Cu>. The cosine-series
  truncation has n sup|f-p_n| -> 2.20 (script 5), so C_* ~ 4.8. OK.
* Section 2: f(s) = s + 2 - pi^-1 int_0^4 sqrt(t(4-t))/(s+t) dt. Re-derived
  (multiply the resolvent representation of 1/f by s(s+4)) and checked
  numerically. Local part has zero cross term; the resolvent pairing is a
  non-negative integrand; power count -2+4+2+1-2-3 = 0. Hence
  <u,Kv> <= -c_0 uniformly in L. OK. Numerically <u,Kv> = -1.30e-6 for
  L = 4...16 (scale independent to 5 percent) with <u,Ku> ~ 22, and
  <u,Kv> ~ -0.0055 (L/shift)^6 for shifts 2L...8L (dipole-dipole law).
* (5): |<u,(K-H_D)v>| <= geometric mean of the two losses <= C_*/A^2. OK.
* Section 3: conditional precision of the 2N coefficients is the congruence
  restriction of H_D, independent of the conditioning; J <= C_* by
  f <= 4 sqrt(s) and disjoint supports separated by more than one step;
  ||D_0||_F^2 >= ||B_1||_F^2/(||P|| ||Q_1||). OK.
* (6): affinity with any product density = bilinear form of the kernel
  g = sqrt(density) on two unit vectors <= ||g||_op <= (tr (g g^*)^2)^(1/4) =
  det(1 - D_0^* D_0)^(1/8). I recomputed the Gaussian integral (sum/difference
  rotation) and, independently, the exact operator norm per singular value:
  sqrt(2h/(1+h)), h = sqrt(1-rho^2), attained by a Gaussian product; it is
  <= (1-rho^2)^(1/8) by AM-GM. Confirmed numerically by SVD of the
  discretized kernel. The mean drops out by translation. OK.
* Section 4: tower property for interior links; ratio q(x,y,z)/q(x,y',z)
  invariant under one-coordinate replacements of x (needs a.e. positivity);
  hence X independent of Y given Z. Tree links belong to Z and tree fixing is
  a separate left/right translation of each chord, so conditional
  independence survives; chart success is a product restriction; further
  conditioning on unused coordinates of each side preserves it. Under W raw
  tree links are product Haar independent of gauged chords (root-fixed vertex
  gauges). TV input applied to the 4D k-cube with a tree containing the
  spatial tree (time first, direction 3 last), then projected to spatial
  chords through a maximal coupling; A(W,Q) <= A(W',Q') <= A(Gamma,Q') +
  sqrt(2 TV). OK.
* `trial.md` (2): same with TV <= C k^2/sqrt(M) from `maxwell-scale.md` (2);
  mixtures by sqrt subadditivity and Cauchy-Schwarz on weights, AFTER the TV
  step. OK. Corollary 1 + log J = o(M^(3/4)/(R+1)^3). OK.

**Errors / gaps.** None found. Remarks (not errors):

* The UV statement is used within its hypotheses (log beta <= M <=
  beta^(1/6), 2 <= k <= M^(1/4) <= M/4, all four periods >= M, a prescribed
  rooted tree). Only the ordered-tree case of UV is needed.
* "R = o(beta^(1/24))" (STATUS, LEDGER) silently requires all four periods
  >= beta^(1/6); `trial.md` says "every side at least M", STATUS says
  "sufficiently large tori". Acceptable.
* With only the earlier comparison (`maxwell-local.md`, M <= beta^(1/32) and
  an extra sqrt(log beta)) the range would be R = o(beta^(1/128)/(log
  beta)^(1/4)); the 1/24 exponent rests entirely on `maxwell-scale.md`
  sections 3-5 (other track).
* Constants. With the proof's test functions the whitened pair correlation
  is ~6e-8, so each pair contributes ~4e-16 to the exponent; the proof's own
  depth requirement C_*/A^2 <= c_0/2 gives A ~ 7e2, i.e. one pair per cube of
  side ~1.4e3 L, and c ~ 1e-25 in exp(-c (k/L)^3) (c ~ 1e-20 if the far
  smaller loss actually observed is used). For the right side of (2) to be
  below 1 one needs k/L >~ 1e7, hence M >~ 1e28 and beta >= M^6 >~ 1e150.
  These are my order-of-magnitude estimates from the construction, not
  statements in the files; a better test geometry could gain many orders of
  magnitude (the true per-block defect is ~1e-3, see script 3 (iv)), but the
  power 1/24 keeps any version far from accessible couplings.

**Comparison with internal reviews (read afterwards).** `mesoscopic-audit.md`
checks the same chain and agrees at every step; it also derives the exact
operator norm sqrt(2h/(1+h)) (same as mine) and the exact loss formula as an
infimum. It adds a correct observation I had not made explicitly: (A) needs
only X independent of Y given Z for the raw patch law, and its information
bound (D). Neither internal document quantifies c_0 or the size of beta
required, tests sharpness of the exponent, or discusses necessity of the
time-period hypothesis. Hash check: the audit's recorded hash of
`mesoscopic-markov.md` (8b8f4e43...) equals the file at the reviewed commit.

### EX — `extensive.md`

**Statement as I understand it.** As in the table; c, eta, beta_0 depend
only on (G, representation); no upper bound on any period.

**Step-by-step check.**

* Section 1, (3). T = e^{-V/2} K_0 Pi e^{-V/2} with K_0 the product of link
  convolutions by exp(-beta s(.)), a positive-definite class function, and Pi
  the commuting gauge projection, so T >= 0 on the full raw L^2 space, with
  continuous kernel, Tr T^{L_t} = Z, and the raw 4D law is the product of
  kernels. W(E) = Z^-1 Tr(X T^{L_t-d}), X = T^{d/2} P T^{d/2} >= 0; Hoelder
  with (p, p/(p-1)), (L_t - d) p/(p-1) = L_t, gives W(E)^p <= Z^-1 Tr X^p =
  Z^-1 Tr A^p, A = P T^d P. For a unit eigenvector v of A (in ran P),
  <v,T^{d+r}v> >= <v,T^d v>^{1+r/d} by Jensen on the spectral measure of T;
  multiply by lambda^{m-1} and sum: Tr A^p <= Tr(A^{m-1} P T^{d+r} P) =
  Z mu{E at 0,...,(m-1)d}. OK for every measurable E, m >= 2, non-integer p.
  Independent floating-point test: 20000 random PSD cases (9830
  nondivisible), no violation; 3225 violations among 20000 indefinite
  symmetric T, so positivity is the operative hypothesis. The project's
  exact-integer script reproduces its stated counts.
* Section 2, (4)-(5). Marginalizing Q to the links of any subset A of
  patches keeps the one-link conditionals of X-links (their R-neighbourhoods
  are inside their own patch); X = union of first supports and Y = union of
  second supports over all retained patches are conditionally independent
  given the other retained links; under the PRODUCT Gaussian the conditional
  precision is a direct sum, so ||D_0||_F^2 adds and (4) follows from the
  determinant bound. E_A = {dQ_A >= dGamma_A}; Q_A(E_A^c) + Gamma_A(E_A) =
  int min <= affinity; union over at most 2^n sets gives (5). OK.
* Section 3, (6)-(11).
  - (7): density of all internal links <= Z^-1 prod e^{-beta S_B} sup H;
    with `maxwell-scale.md` (4) and (6) the cut-link logarithms cancel up to
    (h/2) 4b log beta + C q = O(V/M) (b = O(V/M^4), M >= log beta). OK given
    (4), (6). I re-derived both: (6) by integrating leaves of a transverse
    spanning tree on each positive interface (pointwise in the internal
    links); (4) by restricting gauge-transformed cut links to radius
    beta^-1/2 and Jensen against (unit balls on boundary chords) x (pinned
    interior Gaussian), the boundary Schur determinant being >= det of an
    integer positive-definite Gram matrix >= 1. I did not re-verify every
    moment bound inside the Jensen error; in the EX range M^12 <= beta they
    hold with a large margin (crude chord variance C M^4 suffices).
  - Bad boxes: integral <= e^{-K v_B log beta}/J_B, J_B >= e^{-C_G v_B log
    beta}. OK.
  - Good boxes: (8) from the action bound and strips; local trees on 5k
    enlargements contain the global tree edges there (all direction-3);
    (9) from the first-order product expansion and conjugators within
    C k b_0 of the identity; cutoff chi removes the factor k; (10); (11)
    needs beta M^5 delta^3 <= 1/M, i.e. exactly M^12 (log beta)^3 <= beta. OK.
  - Change of variables a -> a + chi h: triangular with the local tree
    coordinates first; each remaining diagonal block is within C k b_0 of
    the identity on the convex product of balls, hence injective, log
    Jacobian <= C v_B k b_0 <= C v_B/M. The Gaussian normalization is exactly
    J_B. OK.
  - Gauge averaging: the mask is gauge invariant; independent Haar vertex
    gauges on the disjoint spatial patches turn the raw tree links into
    product Haar and conjugate each patch's chords by an independent Haar
    element, absorbing the unknown frame at each patch root; the Gaussian
    side is extended to the full space by positivity. OK. Chart failures
    cannot occur on good boxes.
* Section 4, (12)-(13). Sigma, Sigma_0 between cI and I on the direct sum of
  exact patch spaces by simultaneous bounded extensions with disjoint
  collars (`maxwell-local.md` (8), re-derived: co-closed primitive, norm <=
  C k, reflection, cutoff). Open-box projection minus compressed infinite
  projection is a positive contraction of trace m_B - #faces/2 = 1 +
  (1/2) sum v_B/n_j - (1/2) sum v_B/(n_j n_l) = O(v_B/M) per colour
  (recomputed from cell counts). Kernel bound |P(f,g)| <= C(1+|x|)^-4
  (degree-zero symbol in 4D); squared sum over other patches O(k^-4) per
  face, O(1) per patch. Renyi moment: per eigenvalue log E_{g_0}(g/g_0)^{1+e}
  = -(e/2) log lambda - (1/2) log(1+e-e lambda), recomputed; second-order
  zero at lambda = 1; Hoelder gives exponent theta = e/(1+e). Randomizers
  pass through; the product Gaussian is Ad-invariant. OK.
* Section 5. Mask count 2^{C V/M^4}; v_- >= c_2 V handled by (6) alone;
  otherwise at most n m'/4 erased patches, so at least half of the retained
  layers have at least n/2 good patches; product probability <=
  exp[-c_0 (m'/2)(n/2)(k/L)^3]; V/M <= C n m' when k^4 <= M; choose D, then
  eta; p-th root with p = L_t/(16k) ~ m'. W(E) + Q(E^c) <= exp[-c V_3/L^3]
  and A <= sqrt(W(E)) + sqrt(Q(E^c)). OK. (m' >= L_t/(32k) needs M >= 128k
  and L_t >= 64k, both implied.)
* Section 6. (14) and the top-state remarks re-derived. OK.

**Errors / gaps.** None found. Observations:

1. EX does not use the headline TV statement (2) of `maxwell-scale.md` at
   all. It uses that file's internal estimates (4) (partition-function lower
   bound with exact cut-link count) and (6), plus `maxwell-local.md` (8) and
   the trace formula. An audit of UV that only certifies its headline does
   not cover EX. The parts EX needs are the more robust ones.
2. The mechanism for "extensive" is: one global density comparison whose
   cost e^{C V/M} is proportional to 4D volume, amortized by repeating the
   slice event at ~L_t/k times through (3). This is sound and, to my
   knowledge, a non-standard use of a chessboard-type inequality.
3. Constants: with c ~ 1e-20...1e-25 per unit of (k/L)^3 (see LR) the choice
   "D large enough that (k/L)^3 absorbs the positive terms" forces D >~ 1e7,
   k >~ 1e7 L_0, M >= k^4 >~ 1e28 and beta >= M^12 (log beta)^3 >~ 1e340;
   eta ~ D^-4 <~ 1e-28. The theorem is a correct asymptotic statement with
   no quantitative content at any coupling of practical interest. (My
   estimate, not in the files.)
4. Range: (R+1)^4 <= eta M with M <= beta^(1/12)/(log beta)^(1/4) means
   R <~ beta^(1/48); the file says "more restrictive relation" — accurate.
5. Sharpness (not claimed by the project): for the Gaussian slice law the
   optimized gauge-invariant Gaussian with precision curl^T g(S) curl, deg g
   = n (range <= n+2), has -log A / V_3 -> 0.0447/(n+2)^3 per colour. So the
   exponent order V_3/(R+1)^3 cannot be improved.

**Comparison with internal reviews (read afterwards).** `extensive-audit.md`
checks the same steps and reaches the same verdict; its two requested
clarifications (full raw Hilbert space in (3); hypotheses in the last
paragraph) are present in the committed text. It reviewed a pre-commit draft
(hash 2e2a432b...): I located that draft in checkpoint commit `02380dd` and
diffed it against HEAD — the only changes are those two clarifications, the
odd-period Gram remark, the header label and the "Verification" paragraph;
sections 2-5 are unchanged, so the audit applies to the committed proof. The
audit independently re-derives (4)/(6) with cruder moment bounds valid in the
EX range, which supports observation 1. It does not estimate constants, the
necessity of the time-period hypothesis, or sharpness. I found nothing the
audit caught that I had missed; both of us note that the JOINT lower
covariance bound needs the simultaneous extensions with disjoint collars.
`extensive-information.md` (wider range, additive remainder) was not audited
here; the ledger itself marks it as awaiting audit.

### EV — `trial.md` section 1

**Statement.** T the Wilson transfer on the raw slice space (period n even),
K = T^(n/2), rho_n = T^n/Z_n, W(dx) = rho_n(x,x) dx. psi smooth, strictly
positive, gauge invariant, ||psi||_2 = 1, h = D log psi; Var_{psi^2}(g) <=
C int |Dg|_A^2 psi^2 on smooth invariant g. Then with
E = E_mu[(b_+ - h)^T A (b_- - h)]: 1 - C E <= <psi, rho_n psi> <= p_0 and
Tr rho_n^2 >= p_0^2.

**Independent derivation.** The joint law of (x, opposite slice y) is
K(x,y)^2/Z_n; given (x,y) the two halves are independent and each score has
conditional mean D_x log K(x,y) (differentiate the half-torus integral; the
other steps do not depend on x). Hence E = Z_n^-1 iint |D_x K - h K|_A^2 >=
0. For fixed y, g_y = K(.,y)/psi is smooth and invariant (endpoint gauge
projection), E_{psi^2} g_y = (K psi)(y), E_{psi^2} g_y^2 = int K(x,y)^2 dx,
psi D g_y = D_x K - h K. Integrating the variance inequality in y and
dividing by Z_n: 1 - ||K psi||^2/Z_n <= C E, and ||K psi||^2/Z_n =
<psi, rho_n psi> <= ||rho_n|| = p_0; Tr rho_n^2 >= p_0^2. .972^2 = .944784. OK.

**Assessment.** Correct; a routine "Poincare inequality gives a fidelity
lower bound" argument. Honest caveats are in the text (C is a stochastic,
not a Hamiltonian, gap constant; the hypothesis can fail). Its practical
value is nil until some trial has both a known C and a small E; LR shows the
class where C is easiest to control is exactly the class that cannot work.
The sentence about ".0318/l" was not examined (depends on `purity.md`).

**Comparison with internal review.** `electric-test.md` derives the same
chain, adds the spectral form E = sum_i p_i int |D phi_i - h phi_i|_A^2, a
circle example attaining equality (CE = 32/657 = 1 - p_0; I verified the
arithmetic p = (625,16,16)/657 for eigenvalues 1, 2/5, 2/5 at t = 4 but did
not recompute E), and a disconnected-group obstruction to the Poincare
hypothesis. Nothing there conflicts with my check; it caught more side
conditions than I looked for.

## Parameter audit (question 4)

| Where | Requirement | Source | Verdict |
| --- | --- | --- | --- |
| `maxwell-scale.md` (1) | log beta <= M <= beta^(1/6); 2 <= k <= M/4; all periods >= M; useful only if k^4 << M | input | — |
| `trial.md` section 2 | same M range; C_0 L <= k <= T_* = M^(1/4) | k <= M^(1/4) <= M/4 once M >= 7 | within hypotheses |
| `trial.md` corollary | L = o(M^(1/4)); with M = beta^(1/6): R = o(beta^(1/24)) | needs all four periods >= beta^(1/6) | correct with that proviso |
| `extensive.md` (1) | M^12 (log beta)^3 <= beta | used only in (11): beta M^5 delta^3 <= 1/M; implies M <= beta^(1/12) < beta^(1/6), so `maxwell-scale.md` (4),(6) apply | consistent |
| `extensive.md` (1) | (R+1)^4 <= eta M | k = D L, k^4 <= M (trace/HS costs O(V/M) <= C n m'; b_0, k b_0 small) | consistent |
| `extensive.md` (1) | log beta <= M <= min over FOUR axes | partition into M-boxes in all directions; b log beta = O(V/M); d = 16k <= L_t/2 | consistent and necessary (see limiting cases) |

## Things the project claims that the proofs do not support

Nothing material in this track. Points of wording:

1. STATUS: "for every strictly positive local trial density with range
   R = o(beta^(1/24)) on sufficiently large tori, the overlap tends to
   zero" — supported, with "sufficiently large" meaning all four periods
   >= beta^(1/6), and conditional on UV (`maxwell-scale.md`).
2. STATUS: "It rules out a variational strategy" — supported only for the
   specific class (squared modulus a positive finite-range Markov field, or
   a mixture of exp(o(M^(3/4)/(R+1)^3)) of them). It does not touch
   non-local-kernel ansaetze; the files say so ("Nonlocal weak-coupling
   kernels have long been considered"). The phrase should not be read as
   excluding variational approaches in general.
3. `extensive.md` header "independently reviewed": the internal audit is by
   the same model family and examined a pre-commit draft; I confirmed the
   post-audit diff is cosmetic.
4. Neither file states how small c is or how large beta must be. A reader
   could take "exp[-c V_3/(R+1)^3]" as quantitatively meaningful; by the
   proof's construction it is not (see constants above).
5. Citations in these files were not verified by me except arXiv 1310.6706
   and hep-th/9408081 (the latter is my own addition, not cited by the
   project). The Besag DOI, Lodhia et al. "Theorem 7.1", Adesso-Illuminati
   "Eq. (46)", Luescher DESY 76-054, Biskup-Kotecky "Theorem 4.2",
   Hansen-Pedersen, Yu-Tan are UNVERIFIED here.

Prior work that looks close (from memory, unverified unless stated):
transfer-matrix positivity for Wilson's action (Luescher 1977;
Osterwalder-Seiler 1978); chessboard estimates (Froehlich-Israel-Lieb-Simon);
Brook's lemma / Hammersley-Clifford (Besag 1974); fractional Gaussian fields
are not Markov (Lodhia-Sheffield-Sun-Watson survey); one-plaquette / Jastrow
variational states in Hamiltonian lattice gauge theory from the early 1980s
and the known fact that exp(-mu int B^2) describes only long wavelengths
(Greensite 1979; Greensite-Olejnik, arXiv 1310.6706 opened). I know of no
prior statement of the uniform affinity bound itself.

## Scripts run (commands + outputs)

All under `ym/external-review/fable/scripts/M5b/`, system `python3` (numpy
1.26.4), run from the repository root with
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`.

### 1. `python3 ym/external-review/fable/scripts/M5b/holder_replication.py`

```
PSD cases: 20000 (nondivisible: 9830); max relative (lhs-rhs)/rhs = 2.098e-14  (<= ~1e-9 means no violation)
indefinite symmetric T: 20000 admissible cases, 3225 violations; first example (n,N,d,lhs,rhs) = (5, 2, 1, 0.3821267949247649, 0.2609380172486928)
rank-one T, N=11, d=3: W^p = 0.424058311153, rhs = 0.495640039762, W^m = 0.495640039762  (for rank one rhs = W^m exactly; the inequality then reduces to W^p <= W^m, true because W <= 1 and p >= m)
```

Project script, `python3 ym/experiments/replication.py` (5 s):

```
random PSD/nonnegative matrices=120; exact comparisons=60480; nondivisible=21840; failures=0
extreme PSD case: L=1000000, N=5,d=2,m=2,r=1, compressed_commutator_nonzero=True
positive-spectrum condition ratio lower bound=1000000000001/101; exact inequality pass=True
non-PSD counterexample: T=[[0,1],[1,0]], E={0}, N=2,d=1; a=1, b=2, c=0; lhs=1, rhs=0
```

### 2. `python3 ym/external-review/fable/scripts/M5b/planar_curl.py` (14 s, peak 0.74 GB)

```
(a),(b) one-dimensional identities
  s=  0.01: int dq/2pi 1/(s+2-2cos q) = 4.9937616944, 1/f = 4.9937616944;  s+2-Stieltjes = 0.2002498439, f = 0.2002498439
  s=  0.30: int dq/2pi 1/(s+2-2cos q) = 0.8804509063, 1/f = 0.8804509063;  s+2-Stieltjes = 1.1357816692, f = 1.1357816692
  s=  1.00: int dq/2pi 1/(s+2-2cos q) = 0.4472135955, 1/f = 0.4472135955;  s+2-Stieltjes = 2.2360679775, f = 2.2360679775
  s=  5.00: int dq/2pi 1/(s+2-2cos q) = 0.1490711985, 1/f = 0.1490711985;  s+2-Stieltjes = 6.7082039325, f = 6.7082039325
  s= 12.00: int dq/2pi 1/(s+2-2cos q) = 0.0721687836, 1/f = 0.0721687836;  s+2-Stieltjes = 13.8564064606, f = 13.8564064606

(c),(d) scalings and the cross term at separation 4L
   L    N   |u|^2/L   L<u,Su>  <u,Cu>/L^2    <u,Ku>     <u,Kv>   rho=<u,Kv>/<u,Ku>  <u,(S+2)v>  max|div u|
    4   48   0.79362  55.87520   0.038234  19.163463  -1.3095e-06   -6.8332e-08        +5.3e-16   0.0e+00
    6   72   0.96090  82.67607   0.048359  22.209465  -1.2910e-06   -5.8130e-08        -5.3e-16   2.8e-17
    8   96   0.99879  93.47184   0.052182  22.105490  -1.3111e-06   -5.9310e-08        +3.6e-16   5.6e-17
   12  144   1.05148  107.79177   0.056661  22.381432  -1.3044e-06   -5.8281e-08        +4.9e-16   2.8e-17
   16  160   1.06827  112.79805   0.058552  22.198071  -1.3683e-06   -6.1639e-08        -5.7e-17   2.8e-17

(e) separation dependence at L = 8 (torus N = 160): shift, <u,Kv>, <u,Kv>*(shift/L)^6
  shift=2L  <u,Kv>=-9.133653e-05   times (shift/L)^6 = -0.0058
  shift=3L  <u,Kv>=-7.507396e-06   times (shift/L)^6 = -0.0055
  shift=4L  <u,Kv>=-1.304710e-06   times (shift/L)^6 = -0.0053
  shift=6L  <u,Kv>=-1.126719e-07   times (shift/L)^6 = -0.0053
  shift=8L  <u,Kv>=-2.105333e-08   times (shift/L)^6 = -0.0055

   torus-size sensitivity at L=8, shift=4L:
  N=  64  <u,Kv>=-2.463163e-06  <u,Ku>=22.10549046
  N=  96  <u,Kv>=-1.311068e-06  <u,Ku>=22.10549031
  N= 128  <u,Kv>=-1.304192e-06  <u,Ku>=22.10549030
  N= 160  <u,Kv>=-1.304710e-06  <u,Ku>=22.10549029
```

Reading: the claimed scalings (4) hold; the cross term is negative, scale
independent (c_0 ~ 1.3e-6 for the bump exp(4 - 1/(t(1-t)))), exactly zero for
the local precision S+2, and follows a distance^-6 law. An earlier exploratory
run with L = 20, N = 240 gave the same numbers but used 2.3 GB (above the
host guideline); the script was changed to stay below 1 GB.

### 3. `python3 ym/external-review/fable/scripts/M5b/patch_precision.py 14 3` (7 min 17 s, peak 0.90 GB)

```
k=14: edges per direction 2548, chords 4901, torus for C: 128
chord covariance: min eig 7.2958e-02, max eig 6.0021e+02 (positive definite: True)
(i)  max over 40 random chord vectors of <w,H_D w>/<w,K w> = 0.657522  (claim: <= 1)
(ii) L=3, shift=6, u at z0=2: <u,H_D u>=4.473553  <u,K u>=4.473556  loss=2.880e-06  <u,Cu>=0.1626  loss*depth^2/<u,Cu> = 0.0002 (depth~3)
(iii)                 <u,H_D v>=-1.483698e-04  <u,K v>=-1.473156e-04  whitened pair correlation = -3.317e-05
(ii) L=3, shift=9, u at z0=1: <u,H_D u>=4.473547  <u,K u>=4.473556  loss=9.120e-06  <u,Cu>=0.1626  loss*depth^2/<u,Cu> = 0.0002 (depth~2)
(iii)                 <u,H_D v>=-1.232415e-05  <u,K v>=-1.144001e-05  whitened pair correlation = -2.755e-06
(iv) all chords of two boxes X, Y (side Lb, gap g in direction 3), conditional on the rest of the patch
   Lb=3 (vertices 4 per side), link gap=2: |X|=96, |Y|=96, top canonical corr=0.0465, sum sigma^2=0.0096, det-bound on affinity=0.99879, exact best product affinity=0.99879
   Lb=3 (vertices 4 per side), link gap=3: |X|=96, |Y|=96, top canonical corr=0.0193, sum sigma^2=0.0010, det-bound on affinity=0.99987, exact best product affinity=0.99987
   Lb=4 (vertices 5 per side), link gap=2: |X|=200, |Y|=200, top canonical corr=0.0702, sum sigma^2=0.0231, det-bound on affinity=0.99712, exact best product affinity=0.99712
```

(Also run with arguments `10 3`: 1701 chords, same qualitative output.)
Reading: the true marginal chord precision of a finite patch, built from the
exact chord covariance, satisfies H_D <= K, differs from K on interior
divergence-free directions by a relative 1e-6, and has a negative cross
term close to the whole-space value, as (2), (3), (5) assert. Item (iv) is my
own addition: using ALL chords of two small boxes at link distance 2-3, the
best possible product affinity is 0.997-0.9999 per pair of boxes — the real
non-Markov defect per block is of order 1e-3, some 13 orders of magnitude
above the proof's per-pair constant. This finite-patch run is far from the
asymptotic regime (L >= L_0, depth A L) and is a consistency check only.

### 4. `python3 ym/external-review/fable/scripts/M5b/gmrf_sharpness.py` (3 s)

```
quadrature: 2814 spectral bins, total weight 1.00000000 (should be 1), <s> = 5.999949 (should be 6)

Lt = infinity (zero temperature slice): defect per site d(n) = -log A / V_3
    n   range<=n+2      d(n)        d(n)*(n+2)^3   d(n)*(n+1)^3
    0      2     3.082799e-03      0.0247        0.0031
    1      3     1.266232e-03      0.0342        0.0101
    2      4     6.016122e-04      0.0385        0.0162
    3      5     3.228245e-04      0.0404        0.0207
    4      6     1.935442e-04      0.0418        0.0242
    6      8     8.381771e-05      0.0429        0.0287
    8     10     4.350955e-05      0.0435        0.0317
   10     12     2.541156e-05      0.0439        0.0338
   12     14     1.609493e-05      0.0442        0.0354
   16     18     7.616741e-06      0.0444        0.0374
   20     22     4.188796e-06      0.0446        0.0388
   24     26     2.543763e-06      0.0447        0.0397

finite time period Lt (thermal slice): the same defect; Lt = 1 is exactly Markov
    n      Lt=1         Lt=2         Lt=4         Lt=8         Lt=16       Lt=inf
    0   -7.233e-17   8.890e-04   2.409e-03   2.957e-03   3.063e-03   3.083e-03
    1   -2.246e-17   1.665e-04   7.848e-04   1.158e-03   1.248e-03   1.266e-03
    2   -7.233e-17   3.259e-05   2.743e-04   5.115e-04   5.850e-04   6.016e-04
    4   -2.127e-17   1.289e-06   3.921e-05   1.319e-04   1.798e-04   1.935e-04
    8   -1.875e-17   2.172e-09   1.047e-06   1.484e-05   3.413e-05   4.351e-05
   12   -2.214e-17   3.771e-12   3.096e-08   2.160e-06   9.699e-06   1.609e-05
   16   -1.920e-17   6.450e-15   9.219e-10   3.394e-07   3.247e-06   7.617e-06
   24   -1.774e-17   -5.832e-19   8.269e-13   9.038e-09   4.479e-07   2.544e-06
```

Reading (Gaussian caricature, one colour, gauge-invariant translation-
invariant trial with precision curl^T g(S) curl, g a degree-n polynomial
optimized by damped Newton; an upper bound on the minimal defect within this
family, not a proof of optimality over all Markov fields): at zero
temperature the defect is a clean power law 0.045/(range)^3 — no finite-range
Gaussian of this family gets close to the Maxwell slice law, and none beats
the theorem's exponent. At finite time period the defect becomes
exponentially small once the range exceeds L_t and vanishes identically at
L_t = 1, confirming that the lower bound on the time period in (1) of
`extensive.md` is needed.

### 5. `python3 ym/external-review/fable/scripts/M5b/poly_and_opnorm.py`

```
(1) cosine-series truncation of f(6(1-cos theta))
     n    sup|f-p_n|    n*sup    |a_n|*n^2
      4   4.68394e-01   1.8736    1.8282
      8   2.56605e-01   2.0528    2.1261
     16   1.33283e-01   2.1325    2.1876
     32   6.78075e-02   2.1698    2.2010
     64   3.41848e-02   2.1878    2.2042
    128   1.71612e-02   2.1966    2.2050
    255   8.63133e-03   2.2010    2.2052

(2) best product affinity alpha(rho) vs bound (1-rho^2)^(1/8)
   max over grid of alpha - bound = 0.000e+00  (<= 0 required)
   rho    alpha(formula)   top singular value (numerical)   bound
   0.1    0.99874292        0.99874292                  0.99874450
   0.3    0.98814306        0.98814306                  0.98828038
   0.6    0.94280904        0.94280904                  0.94574161
   0.9    0.77918903        0.77918903                  0.81253897
```

### Web checks

`https://arxiv.org/abs/1310.6706` opened: Greensite and Olejnik, "Numerical
study of the Yang-Mills vacuum wavefunctional in D=3+1 dimensions"; the
abstract describes dimensional reduction at long wavelength. (The project's
pointer to "(1)-(2), page 2" was not checked against the PDF.)
`https://arxiv.org/abs/hep-th/9408081` opened: Kogan and Kovner, "A
variational approach to the QCD wave functional: Dynamical mass generation
and confinement" (gauge-invariant states reducing to Gaussians at zero
coupling).

## Coverage limits

* `maxwell-scale.md` headline (2) and its sections 3-5 were taken as given
  (other track). LR is exactly as strong as that input. For EX I re-derived
  the structure of its (4) and (6) but did not re-verify every moment bound
  in the Jensen step of (4).
* `maxwell-local.md` sections 1-2 and the entropy argument (9) were read but
  not audited (not used by EX or by the LR implication).
* `slice-markov.md` and `extensive-information.md` were not audited; the
  latter's wider-range claim is unverified by me.
* The physical-gap sentence in `trial.md` section 1 and everything in
  `purity.md` are outside this audit.
* Numerics are consistency checks in small or Gaussian models; they do not
  certify the theorems. The constant and "beta >~ 1e150 / 1e340" figures are
  my order-of-magnitude readings of the proofs' constructions with one
  specific bump function, not optimized and not rigorous.
* No Lean files were examined; none are claimed for these results.
* Literature novelty was not investigated beyond the two arXiv pages opened.
