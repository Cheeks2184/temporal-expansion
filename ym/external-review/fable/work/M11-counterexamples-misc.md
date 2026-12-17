# Track M11 — the project's own counterexamples and review-only conditional claims: independent audit

Reviewed commit: `c9669cc763c3d613305dfeec9759d7e3b05e153e` (worktree HEAD `56e1527`, which adds only
external-review files). Reviewer: Claude (Fable 5.2), 17 December 2026. No research file was modified.
All scripts are under `ym/external-review/fable/scripts/M11/`; every script named below was run and
its output file sits next to it.

Files read and how (F = fully, P = partly, S = statement/outline only) are listed in "Coverage limits"
at the end. Order of work for every item: statement, own attempt, proof, and only then the internal audit.

## Summary table

| Ledger ID / result | Precise statement (1-2 lines) | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| A1 Static colour entropy (`scan-entropy.md`) | For L >= 3 whole colours and any C > 1, block entropy factorisation with constant C, bounded one-site densities and Doeblin entropy contraction coexist with `||P^s||_{2->4} -> infinity` for every fixed s | CORRECT (sections 1-4) | A | real small construction; instructive | high | visible-block and gauge versions checked by hand only; "evades every fixed number of sweeps" is a statement about uniformity along the family |
| A2 Gap plus shielding (`shield-poincare.md`) | Positive quasilocal field with uniform whole-site heat-bath gap and exponentially small averaged conditional information, but one bounded site reading with stretched-exponential covariance | NO ERROR FOUND (sections 1-5 main chain) | A | real, engineered; infinitely many bits per site | medium | gate-probability estimate, torus details and Gibbs summability not checked; worst-case influence decays only like R^(-1/9) |
| A3 Diagonal reflection (`retained-spatial.md` section 3) | On the square periodic torus, `E[(Theta_R F)F] = 2{C(m-1,m-1) - C(1,1)} < 0` for interior plaquette readings next to the antipodal seam | CORRECT | A (sign); B/C (weak-coupling limit) | elementary; glide seam of the torus, model-independent | high | not a failure of diagonal positivity of the Wilson action; m = 2 degenerate; rest of the file not examined |
| A4 Spectral controls (`bounded-window.md`, `spectral-alternatives.md`) | Cap-D gapless measure passing all tests of order <= D; `:phi chi:` example; countable-set, species, collapsing-gap and `e^{-1/E}` examples | CORRECT | A | routine / folklore | high | positive criteria are equivalences with the gap; November identification (class C) not checked |
| A5 Equal-side purity (`purity-cube.md`) | Permutation-symmetric integer-multiplicity trace array with seed purity > 1 - eps at (2L,L,L,L) and gap log(1+2^-R) at every R > L | CORRECT (sections 1-3) | A | small genuine construction; no locality | high | says nothing about Wilson; ledger "awaits audit" flag can be cleared |
| A6 / FS Bulk pressure (`bulk-comparison.md`) | Exponentially small bulk pressure with X_b(n^3) ~ 3 n^2 log 2 (stacked low-temperature Ising planes); rescue `X_b <= n^3 p_b + 112 F_r^2`; centre-flux cost <= 3 log\|Z(G)\| | negative part CORRECT; rescue NO ERROR FOUND; (7) CORRECT | A; B; A/B | folklore (vacuum degeneracy); rescue a small lemma | high; medium | recurrence imported from `proofs/purity.md` not re-derived |
| B7 / CQ Central quotients (`quotient-vacuum.md`) | Cover's local theory serves every K/Gamma; flat two-form regulator reproduces cover readings in the trivial class; full flux sum is the same phases with density in [\|Gamma\|^-6, \|Gamma\|^6] | CQ-1, CQ-2 CORRECT; CQ-3 NO ERROR FOUND | B; A; C | standard physics re-derived; CQ-3 routine positivity argument | high; medium | three cover inputs unverified; "same spectrum" holds by construction |
| B8 / MI (`information-pressure.md`) | `I(B;D) <= X(2q)` (and `<= 3X(2q)` periodically); with exponential thermal pressure at fixed physical times and a vanishing predictor norm, probe correlations decay at the pressure rate | inequalities CORRECT; implication NO ERROR FOUND | A; B/C with D hypotheses | real modest estimate | high; medium | hypothesis (6) as hard as the gap; passage through November reconstruction unchecked |
| B9 / K (`pressure-route.md`) | Bridge maximal correlation c < 1/2 (averaged additive defect) plus anti-freezing tree test gives decay rate arcosh(1/(2c))/l; high-girth example defeats additive tests alone | NO ERROR FOUND ((5), (6), (10) re-derived); counterexample CORRECT by inspection | A/B; C with D hypotheses | routine-to-moderate L^2 Dobrushin argument, sharp constant | medium-high | (H1) at least as hard as the gap; close prior art credited by the note itself |
| B10 / SF, warm capacity | Specific entropy-Fisher inequality implies tight LSI at one retained depth; warm-chain capacity target open with a noisy spin control | NOT EXAMINED (statement level only) | C/D | reformulation / open target | n/a | stochastic, not physical, gap |


## Result-by-result

### A1. Static colour entropy (`ym/reviews/scan-entropy.md`)

**Statement as I understand it.** `mu` is a law on a product of L "colours" (each colour is a whole
block of variables), `K_i` resamples colour i from its exact conditional, the scan is
`P = K_1 ... K_L`. Static factorisation (1): `D(nu) <= C sum_i E_i(nu)` for all tilts, with
`E_i = D(nu) - D_{-i}(nu)`. Claim: for every L >= 3 and every C > 1 there is a family of laws
(volume parameter n) satisfying (1) with that C, with single-site conditional densities between fixed
bounds, with relative entropy to a product law tending to zero and with uniform entropy contraction
of one sweep, such that `||P^s||_{2->4} -> infinity` as n grows for every fixed number s of sweeps.
At C = 1 the law is a product; for L = 2 any finite C gives the norm bound.

**Statement-first attempt.** (The file interleaves statement and construction on its first screen, so
I had seen the three-label height function before forming a view; I had not read sections 2-6.)
- Rewriting (1): `sum_i c D_{-i}(nu) <= D(nu)` with `1/c = r = L - 1/C`, i.e. by entropy/Brascamp-Lieb
  duality a Loomis-Whitney inequality `E prod_i f_i(x_{-i}) <= prod_i ||f_i||_r` with r slightly above
  L-1. For L = 2 this *is* hypercontractivity of the cross conditional expectation
  (`L^r -> L^{r'}`, r < 2 < r'), so the two-colour statement is immediate and the L >= 3 question is
  the natural one. For L >= 3 the exterior marginals overlap and nothing controls one conditional
  expectation alone, so a counterexample is plausible.
- Simplest candidate I tried: a mixture `(1-eps) Q_0^{3n} + eps Q_1^{3n}` (one global latent bit). It
  has rare-to-rare transitions of order one, but it violates (1) for every C (a point tilt on the rare
  component has all `E_i ~ 0`). So a correct example needs an "escape" colour with large `E_i` at every
  rare state which the scan never updates at the right moment. That is exactly what the cycle does.
- The inference being refuted is a relative of "MLSI does not imply LSI": Doeblin-type entropy
  contraction never gives hypercontractivity when rare atoms have O(1) transitions among themselves.
  What is not standard is that (1) can hold with C arbitrarily close to the product value.

**Step-by-step check.**
1. Section 1 (cycle). Exact rational arithmetic confirms all six moves have probability exactly 1/3
   and all cycle states have probability `t^M/Z`, `Z = 1+6t+6t^2+2t^3+12t^M`; the reversed scan order
   has the mirror cycle. Verified.
2. Section 2 (constant C for small t). I checked every line by hand: the exponent count
   `T(x) = O(t^{h - sum h_i / r})` (non-conflict: `sum h_i = 2h`; conflict: `2M+2` or `M+2`), the forced
   concentration `f_i(0,0) -> 1`, the pointwise inequality
   `((1+u)^r - 1 - ru)/r >= u^2/2 + c_r(u^2+|u|^r)` on `u >= -1` (integral form, minimum `(r-1)/r > 1/2`
   at u = -1), the bound `|u_i(0,0)| = O(sqrt(d_i W) + W)`, the atom-by-atom treatment of the cross
   terms (the erasable index kills two of the three pair products, the third costs half its squares),
   and the cubic term `O(W^{3/r})`. The contradiction `1 - c_r W + o(W) < 1` is sound. CORRECT.
   The C = 1 endpoint argument (colour tilts force independence) is correct.
3. Section 3 (visible blocks). The lift of (3) with the same r (product Loomis-Whitney with exponent
   2 conditionally on labels, enlarge 2 to r, then the latent inequality) is correct; so are the
   Chernoff sets `A_a` (`Q_a^n(A_a) >= 1 - 2 rho^{n/2}`, `Q_b^n(A_a) <= rho^n`), the posterior odds
   `O(rho^n / t^M) = O(rho^{n/2})`, the rectangle masses `~ t^M`, the Doeblin minorisation
   (`pi(x_i = 0 | x_{-i}) >= 1/3` verified exactly) and hence `D(nu P || mu P) <= (26/27) D(nu || mu)`.
   The gauge-invariant realisation (edge-disjoint plaquettes with class-function densities
   `1 +- delta phi`) I checked only for internal consistency: under product Haar edge-disjoint
   plaquette holonomies are independent Haar, so the block calculation applies. Not checked: the
   "one plaquette per tile suffices" remark.
4. Section 4 (exact criterion (4)). I re-derived it: the minimum path entropy with prescribed
   one-time marginals is `D(nu_0) + sum B_j`, and the two-function duality with weights `1-1/q, 1/2`
   gives `D(nu_0) <= (q/(q-2)) S`. Correct. Sections 4 (defect tightening) and 5 (sufficient
   conditions) were read but not checked line by line.

**Independent computation.** `scan_entropy_check.py` (27-state latent model).
- Dual BL supremum by monotone alternating maximisation from 175 starts per case (numerical evidence,
  not a certificate) and the entropy form on point masses and random tilts:

```
C=2.0   r=2.5      M=5   BL sup = 1.000000000000 for all t in {0.5 ... 0.001}
C=1.25  r=2.2      M=11  t=0.5: 1.0968  t=0.3: 1.0437  t=0.2: 1.0137  t<=0.1: 1.000000000000
C=1.1   r=2.0909   M=23  t=0.2: 1.0621  t=0.1: 1.0130  t=0.05: 1.0000000936  t<=0.02: 1.000000000000
C=1.05  r=2.0476   M=43  t=0.1: 1.0347  t=0.05: 1.0055  t<=0.02: 1.000000000000
control (M=6 < 2/(r-2)=10 at C=1.25): t=0.1: 1.073  t=0.01: 2.136  t=0.001: 4.859
```
  So "sufficiently small t" is a real condition with a threshold that shrinks as C -> 1 (about 0.03
  at C = 1.1), the condition `M > 2/(r-2)` is sharp in the sense that violating it destroys (1), and
  below threshold no start beats the constant functions.
- Scan norm (C = 2, M = 5): `P^s(start,end) = 27^{-s}` to leading order; numerically estimated
  `||P^s||_{2->4}`: t = 0.05: 3.83 (s=1), 1.00 (s>=2); t = 0.01: 27.1, 1.0035, 1.00; t = 0.002:
  200.2, 7.42, 1.00. Consistent with the claim and with its necessary quantifier order: for fixed
  t the norm returns to 1 after finitely many sweeps; for fixed s it diverges as t -> 0.

**Errors / gaps.** None found in sections 1-4. One wording point: the ledger says the cycle "evades
every fixed number of systematic sweeps". For a fixed law the 2->4 norm is 1 after finitely many
sweeps (a few times `log(1/t^M)`), so the statement is about uniformity along the family, exactly as
the note's own "diverge with volume" says.

**What inference it refutes, and would anyone make it.** "Block entropy factorisation with constant C
for L >= 3 whole colours gives a volume-uniform 2->4 bound for a fixed number of systematic sweeps."
For L = 2 the inference is a theorem, and the project's `sweep-propagation` route wanted exactly this
input, so the question was live for the project. A specialist in entropy methods would not expect
hypercontractivity from an MLSI-type input, but would not have the C -> 1 statement to hand.
Judgment: genuine counterexample, satisfies all the hypotheses it claims, instructive (not trivial),
relevant only to the project's own proposed route; it says nothing about the Wilson measure.

**Comparison with the internal audit** (`scan-entropy-audit.md`, read afterwards): see the audit
comparison table near the end of this report.

- Verdict: **CORRECT** (sections 1-4 checked; section 5 NO ERROR FOUND on a read-through).
- Dependency class: **A**. Substance: a real, small construction. Confidence: **high**.

### A2. Stochastic gap plus shielding (`ym/reviews/shield-poincare.md`)

**Statement as I understand it.** There is a strictly positive, continuous, translation-covariant
specification on `Z^4` (and its periodic cubes) with site spin space `{+-1}^N` such that
(1) the whole-site heat-bath Poincare inequality `lambda Var f <= sum_x E Var(f | X_{x^c})` holds with
one lambda for all local f and all periods; (2) `I(X_A : X_B | rest) <= C sum_{x in A} e^{-c d(x,B)}`
for all disjoint finite sets (also the reverse KL); and yet a bounded continuous one-site f has
`limsup |Cov(f, tau_{d e_1} f)|^{1/d} = 1`.

**Statement-first attempt.** I tried the two obvious candidates before reading the construction.
- Independent scales with a *direct* weak pair coupling `J_r = e^{-sqrt r}` at distance r: Dobrushin
  regime, uniform gap, sub-exponential covariance, but `I(sigma_0 : sigma_{r e_1} | rest) ~ J_r^2`, so
  (2) fails.
- Independent nearest-neighbour chains with couplings `J_s -> infinity`: (2) holds trivially (Markov),
  covariances are sub-exponential, but the gap is `~ e^{-4 J_s} -> 0`, so (1) fails.
- So a counterexample must combine long hops (to beat finite propagation speed) with *redundant* local
  evidence about the hidden long object (to make conditional information small), and must avoid the
  bottleneck that redundancy normally creates for single-site dynamics. I expected this to be possible
  only with unbounded local state space; that is what the note does (hidden "runs" of n slots spaced
  r apart, each slot written into `M = r^{5/4}` weakly biased signs; a graded last slot removes the
  bottleneck).

**Step-by-step check** (sections 1-5; I verified the logic of each displayed inequality by hand).
- Section 2, run law and (4): `1-p <= Z_z <= e^{C n M eta}` correct (`n M eta = r^{5/4}`).
  Site comparison (5): data change touches at most one positive-gate slot (competitor rule includes
  other labels at the same centre), one sign, cost `O(eta)`; mark change moves each score by at most
  2 and each margin by at most 4, positive gates change by `e^{+-4 eta}`, gates crossing zero are at
  most `e^{-eta(T-4)}` and `eta T = r^{21/16}` beats the worst density ratio `e^{C r^{5/4}}`. Correct.
  This is the reason for the graded gate (3).
- Section 3, product lemma with simultaneous updates: correct (Hoeffding decomposition; on each
  subspace the whole-site projection is dominated by the projection that refreshes one chosen
  component).
- `T_*` gap: score variance `1/(1-u^2/M)`, the weighted Hardy inequality
  `int_0^b e^{-u}|F(u)-F(0)|^2 du <= 4 int_0^b |F'|^2 e^{-v} dv` (I redid the Cauchy-Schwarz with weights
  `e^{+-v/2}`), and "conditioning on u only lowers the averaged conditional variance". Correct.
- Length mixture: `pi_{j+1}/pi_j <= 2a`, the bridge law `H^{j} L^{n-j}` is dominated by
  `2 e^b P^{(j)}` and by `2 P^{(j+1)}`, hence `|F_{j+1}-F_j|^2 <= 4 e^b V_j + 4 V_{j+1}` and
  `a e^b <= 1`. Correct.
- Marks: Efron-Stein over iid marks, split (7); first term by the bounded density ratio (5); second
  term by `rho_{m'}(R-1)^2 <= C n r^3 p` and the counting of run subsets (`(n r^3)^2 p` bounded).
  Correct.
- Section 4: the four-replica swap identity equals twice the sum of forward and reverse conditional
  divergences (re-derived). The injection on "good" ordered length pairs is valid (slots outside
  `[j,k+1]` enter symmetrically; inside, the pair is kept or exchanged according to which of
  `A_*`, `B_*` the interval misses), giving `Z^3 Z^4 >= (1-u) Z^1 Z^2`. The estimate of `E u` uses only
  each replica's own marginal and the fact that the untouched slots carry *identical* exterior data,
  so one of the two length hypotheses must have made a large-deviation error:
  `E u <= 2 n^2 e^{-(h-2) r / 8}`. Correct. Summation over runs and scales is fine.
- Section 5: `Cov(f_s, tau f_s) >= eta^2 [p a^{n-1} r^{-Cn} - 4 p^2] >= e^{-2r}` at `d_s = (n-2) r`;
  earlier scales independent at this displacement, later scales cost `O(p_j^2)`. Correct given the gate
  lower bound `P(g = 1) >= r^{-C}`.
- Not verified line by line: the Stirling/union estimate for the gate probability in section 1, the
  torus embedding remarks, the variation-summable interaction and local weak convergence at the end of
  section 2, the appended single-sign variant at the end of section 5, and section 6 (a separate
  positive sufficient condition).

**Independent computation.** The real scales (`r = 2^{8s}`) cannot be enumerated. `shield_run_toy.py`
tests the mechanisms on one run with all gates open, lumped exactly to slot plus-counts (the
permutation-symmetric sector only):

```
T_* alone, eta=1/2:  b=1: 0.883  b=2: 0.697  b=3: 0.572  b=4: 0.483  b=6: 0.377  b=8: 0.325
   (my hand constant from the note's proof at eta=1/2 is a gap of order 0.1, between about 0.09 and 0.11
    depending on how the atom at u=b is charged, so no conflict)
start probability 0.2, a=e^{-2b}:   graded law          all-or-nothing mixture
   n=1  b=1,2,3,4                   0.964 0.894 0.805 0.656     0.887 0.564 0.284 0.122
   n=2  b=1,2,3,4                   0.950 0.882 0.798 0.653     0.761 0.324 0.096 0.019
screening (p=e^{-b^2}):  n=3 b=2: Cov(A,B)=3.3e-07, I(A:B|rest)=9.5e-11
```
The graded law keeps an O(1) gap where the naive two-component mixture collapses, which is the point
of `T_*`. The screening regime of (8) (`h >= 4`, and conditional information below `Cov^2`) needs
roughly `(n-2) b^2/8 > b^2 + 2b(n-1)`, far outside enumeration; in the reachable range the toy only
confirms the note's small-`h` bound `O(r^{5/4} p)`. So the computation supports (1) at toy scale and
is silent on (2) at large separation; (2) rests on my hand check of section 4.

**Assessment.** The counterexample is, as far as I can check, correct, and it satisfies the hypotheses
it claims. Two qualifications the ledger line under-states:
1. The specification is strictly positive and quasilocal, but its *worst-case* one-site influence at
   range `R ~ n r = r^{9/8}` is only `O(eta) = O(R^{-1/9})` (equation (5) is the only uniform bound). So
   this is a slowly (polynomially) decaying interaction in the Dobrushin sense. Failure of exponential
   clustering for such an interaction is not surprising by itself; the content is that the *averaged*
   conditional information (2) and the Poincare inequality (1) are both blind to it.
2. The moral (averaged or typical-boundary mixing plus a gap does not replace mixing uniform in the
   boundary condition) is the standard lesson of the Dobrushin-Shlosman / Stroock-Zegarlinski /
   Martinelli-Olivieri theory (from memory, unverified). The explicit example is new to me.
The inference refuted ("heat-bath gap + exponentially small conditional information given the whole
exterior => exponential decay of a bounded local reading") is one the project itself proposed
(`coarse-shield`, `retained-gap`); an expert would have asked for uniform-in-boundary control and
would not have made it for unbounded local state spaces.

- Verdict: **NO ERROR FOUND** (sections 1-5 main chain checked by hand; items listed above not
  checked). Dependency class: **A**. Substance: a real, engineered construction; instructive but with
  infinitely many bits per site, non-finite range, and no claim about reflection-positive or gauge
  measures. Confidence: **medium** (long construction, no machine check possible).

### A3. Diagonal reflection on periodic Wilson cubes (`ym/reviews/retained-spatial.md`, section 3)

**Statement as I understand it.** On the `n^4` periodic lattice, n = 2m, with `R(t,x) = (x,t)` and
`q = t - x mod n`, take `A_z = exp(-beta s(U_23(z)))`, `z = (m-1, 0)`, `z' = z + (m,m)`,
`F = A_z - A_{z'}` (all links on `q = m-1`, strictly inside `0 < q < m`). Then
`E[(Theta_R F) F] = 2{C_n(m-1,m-1) - C_n(1,1)}`, which tends to a strictly negative constant along
the matched weak-coupling trajectory.

**Statement-first assessment.** This is true for a structural reason that has nothing to do with
Wilson's action. On the square periodic torus the fixed-point set of R is the single line `q = 0`.
On `q = m` the map R acts as the glide `(t,x) -> (t,x)+(m,m)`. So the "half" `0<q<m` and its image
are glued along `q = m` by a glide, and the coupling across that seam is not of the form
`sum_i C_i Theta(C_i)`. A point z next to the seam has `Rz` next to `z + (m,m)`, not next to z, so
`F = A_z - A_{z+(m,m)}` gives `E[(Theta F)F] = -2 Cov(near) + 2 Cov(far) < 0` for any model with
positive short-range correlations. Reflection positivity through a site diagonal is a known property
of the Wilson action where the geometry allows it: the plaquettes cut by the diagonal are of the form
`Tr(W Theta(W))` (from memory: Kazakov-Zheng's lattice Yang-Mills bootstrap uses site, link and
diagonal reflections; the note itself cites their section 3.2, which I did not open). The classical
Osterwalder-Seiler/Luscher statements concern coordinate hyperplanes. So nobody claims diagonal
positivity on the square periodic torus as a whole, and its failure near the glide seam is what an
expert would expect.

**Step-by-step check.**
- Equation (4): verified by enumeration of the four displacement classes for m = 2,3,4,7
  (`+C(m-1,m-1) - C(1,1) - C(1,1) + C(m-1,m-1)`); z and z' are on `q = m-1`. Note m = 2 is degenerate
  (`(m-1,m-1) = (1,1)`, the expression vanishes identically); the claim needs `m >= 3`.
- Far term: `|C_n(t,x)| <= C_n(t,0)` and monotonicity of `C_n(t,0)` on `0 < t <= m` from the positive
  coordinate transfer matrix, a simultaneous eigenbasis with the spatial shift, and log-convexity plus
  symmetry about m. Correct (uses only standard coordinate positivity).
- Near term: `C_n(1,1) -> C_inf(1,1) > 0`. The formula for `C_inf` (two-point Gaussian determinant per
  colour with `v_0 = c(0,0) = 1/2`) is right; positivity of `c(1,1)` by the Bessel representation is
  right. The convergence `C_n -> C_inf` at fixed lattice separation along the trajectory is imported
  from `proofs/maxwell-local.md` (track M5a), which I did not audit; the *sign* of (4) does not
  depend on it in any model with `C(1,1) > C(m-1,m-1)`.
- "Another failed shortcut" (4x4 matrix): all arithmetic verified in exact integers.

**Independent computation.** `diagonal_rp_check.py`:

```
free Maxwell on periodic n^4 (exact Fourier sums), E[(Theta_R F)F] for h = dim G = 1, 3, 8:
 n= 4:  0 (degenerate, m-1 = 1)
 n= 6: -1.142e-04  -1.523e-04  -5.357e-05
 n= 8: -1.165e-04  -1.554e-04  -5.460e-05
 n=16: -1.175e-04  -1.567e-04  -5.505e-05
 n=32: -1.176e-04  -1.568e-04  -5.509e-05
n=48 proxy for the infinite symbol: c(0,0)=0.49999991, c(1,1)=+0.01992253, c(16,0)=+1.6e-06
4x4 example: minors of R(X) = [2, 3, 4, 12]; middle block of R(X^3) = [[57,66],[66,57]], det -1107,
             least eigenvalue of R(X^3) = -9
2D Ising, same F with spins, exact transfer matrix: n=6: -0.1451 (beta .2), -0.0952 (.44), -9.4e-05 (.8)
                                                  n=8: -0.1657, -0.1567, -9.5e-05
```
The Ising line shows the violation is a property of the glide seam of the square torus for any
nearest-neighbour model, as argued above. Conversely, `diagonal_rp_rotated_torus.py` checks that on
the torus `Z^2/<(2,2),(2,-2)>`, where the diagonal reflection fixes two lines pointwise, the
reflection kernel of the two-dimensional Z_2 Wilson action is positive semidefinite
(least/largest eigenvalue -1.5e-15, -1.7e-15, -1.7e-15 at beta = 0.3, 1, 2.5), and likewise for
Ising. This is a small abelian check of the structural statement, not a proof for compact simple
groups in four dimensions.

**Answer to the lead's question.** Failure of *diagonal* reflection positivity for the Wilson action
is not standard knowledge, because diagonal positivity is not false: it holds in infinite volume and
on tori on which the diagonal reflection has two pointwise-fixed hypersurfaces. What fails here is
global positivity of the diagonal reflection on a *square* periodic torus, whose second "mirror" is a
glide line. The note says this itself ("the counterexample moves with the antipodal seam", "does not
show discontinuity of a fixed retained vector"). The ledger heading "Diagonal reflection ... violating
global positivity across a diagonal" is accurate but could mislead a reader into thinking the Wilson
action lacks diagonal positivity.

- Verdict: **CORRECT** for (4) and its sign (class **A** for the sign in any model with decaying
  positive correlations; the quantitative weak-coupling limit is class **B/C**, resting on the
  project's Maxwell comparison). Substance: elementary; a correct warning against one specific
  proof shortcut, not a discovery. Confidence: **high**.
  Sections 1, 2, 4, 5 and 6 of the same file (conditional positive results) were **NOT EXAMINED**.

### A4. Gapless measures passing bounded tests; probes missing a sector (`ym/reviews/bounded-window.md`, `ym/reviews/spectral-alternatives.md`)

Both files were read in full. Their counterexamples are elementary spectral-measure facts; all are
correct. I list them with the inference each refutes.

| Example | Where | Refutes | Check |
| --- | --- | --- | --- |
| For any cap D on the matrix order and any bounded window, `mu = sum_{j<D} delta_{A+j delta} + eps rho` with `rho` on (0,m) passes every principal test of order <= D of `K(h,k) = q C(h+k) - (1+q) C(h+k+tau) + C(h+k+2 tau)` | bounded-window, control 1 | "a fixed bound on the size of the time matrices certifies a spectral hole" | re-derived: `g(E) = sum_k Q_k(E) g(E_k)` with Q the degree < D interpolant of `u^{(E-A)/delta}` at the nodes `u_i = e^{-delta h_i}`; coefficients bounded by divided differences on a compact positive interval. Numerically confirmed, and order D+1 detects the soft part (below) |
| Phase-averaged test with one exceptional phase, or without full support | bounded-window, control 2 | dropping continuity or full support of the phase law | trivial, correct |
| Tensor factor carrying a massless field, probes on the other factor | bounded-window, control 3; spectral-alternatives 4 | single-channel tests without a completeness theorem | trivial, correct |
| `H e_n = e_n/n`, `W(z) = sum 4^{-n} prod_{i<n}(z - z_i) e_n`: `h(W(z_k)) = 1/k` on a dense countable set, edge 0 | spectral-alternatives 2 | "positive observable-dependent rates on a dense (countable) set of sources suffice" | exact rationals, k <= 12 |
| Free fields `A = phi` (mass M), `B = :phi chi:` (chi massless): every linear combination of single insertions has edge >= M, yet `A(f)B(g) Omega` has a one-chi component with weight at arbitrarily small energy | spectral-alternatives 4.1 | "the two-point matrix of a finite generating list bounds the mass gap of the generated sector" | checked by hand: the contraction gives `int g(y)[int f(x) Delta^+_M(x-y) dx] chi(y) Omega`; for spacelike separated supports `Delta^+_M = M K_1(M rho)/(4 pi^2 rho) > 0`, so the effective smearing has non-zero integral. Correct |
| Countably many species of masses M/n | 4.2 | "every finite polynomial gapped => gap" | trivial, correct |
| `C_k(t) = (1-1/k) e^{-Mt} + e^{-t/k}/k` | 4.3 | exchange of cutoff and long-time limits | trivial, correct |
| density `e^{-1/E}` on (0,1) | 4.4 | "no massless pole / finite inverse moments => gap" | moments are `Gamma(n-1,1)`, n-th root unbounded |

The positive statements in the same files (Baire criterion; the analytic-curve criterion; the
"moving set of sources" equivalence (2) with its Rouche argument; the Muntz-type density argument and
the "p_-^3" trick in bounded-window) were checked by hand and are correct. They are conditional
reformulations: each hypothesis is *equivalent* to the gap (the files prove "if and only if"), so they
reduce nothing; the files say so ("the missing Yang-Mills input is a long-distance estimate ... at a
fixed positive rate"). The first half of bounded-window (the reconstruction of point vectors from the
November Lean interface, equations (1)-(4)) is class C and was read but not checked against the Lean
sources.

`spectral_controls_check.py` output:

```
D=1: C_D ~ 4.0e+02, eps = 2.5e-03; orders <= 1: least/largest eigenvalue = +1.0;   order 2 null direction: -1.47e-07
D=2: C_D ~ 3.3e+04, eps = 3.1e-05; orders <= 2: +1.2e-13;                           order 3: -3.11e-11
D=3: C_D ~ 1.5e+06, eps = 6.8e-07; orders <= 3: -3.2e-16 (rounding);                order 4: -7.75e-14
D=4: C_D ~ 5.0e+07, eps = 2.0e-08; orders <= 4: -3.9e-16 (rounding);                order 5: -5.1e-16
W(z_k) has top non-zero coordinate exactly k for k = 1..12: True
two-atom diagonal, k = 1e6: exponent at t=k: 1.5e-05; at t = sqrt(log k): 1.0000
int E^{-n} e^{-1/E}: n-th roots 0.61, 1.43, 2.89, 6.17, 13.12 at n = 2, 5, 10, 20, 40
```
(4000 random and nearly coalescing node sets per order; the constant C_D grows fast, so the admissible
soft weight eps shrinks geometrically with the cap, as expected.)

Judgment: all correct; none is deep. The cap-D example is the only one with a small idea in it
(a Prony/interpolation argument); the free-field `:phi chi:` example is a clean textbook-level
illustration. They are worth keeping as a checklist against over-reading numerical or finite-order
evidence, not as results.

- Verdict: **CORRECT** (counterexamples and the elementary criteria). Dependency class **A**
  (bounded-window's identification with the November witness: **C**, not checked).
  Substance: routine exercises / folklore. Confidence: **high**.

### A5. Equal-side purity does not propagate (`ym/reviews/purity-cube.md`) — the audit the ledger asks for

**Statement.** For every integer L >= 2 and eps in (0,1) there is a permutation-symmetric array
Z >= 1 on positive integer four-tuples which, for every fixed transverse triple, is an ordinary trace
`sum_i lambda_i^t` with finitely many positive levels of positive integer multiplicity and a simple
top, such that `Z(2L,L,L,L)/Z(L,L,L,L)^2 > 1 - eps` and `log(lambda_0/lambda_1) = log(1+2^{-R})` at
every spatial side R > L. So no bound `gap >= c/L` on larger cubes follows from an equal-side purity
seed under the abstract trace hypotheses of `proofs/purity.md` section 1.

**Statement-first.** The hypothesis class in `proofs/purity.md` section 1 is exactly "permutation-
invariant positive array with an ordinary trace representation in every direction" (I checked the
wording), with the seed at time n on spatial side 2n. Nothing in that class ties the spectrum at
transverse side R to the spectrum at side L, except through the symmetry `Z(t,s) = Z(s,t)`. With time
strictly shorter than the side one can rotate and use the recurrence; at equal sides the rotated box
is the same box and the recurrence has no slack (the note quotes the division by `m_0 - T` in the
external source). So a counterexample is plausible, and I expected it to exploit multiplicities that
are invisible at time L and enormous one step earlier. That is what it does.

**Step-by-step check (all of sections 1-3).**
- (2): `B(t,s) = d u^{t+s-j} D^{-(t-j)(s-j)}` is symmetric and equals `m(s) x(s)^t` with
  `x = u D^{j-s}`, `m = d (u D^j)^{s-j}`. Correct.
- Induction of section 1: before step k every existing term has j > k, integer bases >= q that are
  distinct at each s <= k, coefficients in (0,1). The repair term `(k, 1-m_i(k), x_i(k), D)` makes the
  coefficient at s = k exactly one, has integer coefficient and base below q at every s > k when D is
  a large multiple of the denominators, and at s < k has new larger distinct integer bases with
  coefficients in (0,1). Checked; the induction closes. Hence (1): top level q with multiplicity
  `q^{s-L}` for s >= L, simple top for s < L, integer multiplicities after collecting.
- (3): `W(t,s) = (1+2^{-s})^t + sum_{j<s} C(s,j) 2^{-jt}` is symmetric, with simple levels
  `1+2^{-s}` and 1 on top. Correct.
- `G = A + K^{2ts} W`: for s <= L the W-levels are below `q = K^{2L+1}`; for s > L both top W-levels
  exceed q. Correct. Seed: `G(L,L) < (1+2 eta) q^L` needs `K^{-L} W(L,L) < eta` (stated).
- (5): for `n_1 = t` the pairs containing 1 give tensor powers of plane transfers and the other pairs
  give scalars to the power t. So Z is a trace in every direction with a simple top,
  `Z(t,R,R,R) = G(t,R)^{3R^2} G(R,R)^{3Rt}`, the seed purity is `(G(2L,L)/G(L,L)^2)^{3L^2}` and the gap
  at side R is that of one copy. Correct.
- "One time step matters" (`G(L-1,L) >= q^L`, so the time-(L-1) trace at side L is far from pure):
  correct, and it is the reason the example does not contradict the shorter-time theorem.
- Not checked: the "exact equality is different" paragraph and the entropy remark in section 4.

**Independent computation.** `purity_cube_check.py` rebuilds the array from the text with its own
choice of repair integers (not the note's) for L = 2, 3, 4 in exact rational arithmetic and asserts
symmetry, positive integer multiplicities, simple tops, the multiplicity `q^{s-L}`, the two-level
ratio `1+2^{-s}` for s > L, agreement of the collected spectrum with the closed formula, the seed
bounds, permutation symmetry of Z and the trace factorisation of `Z(t,1,1,2)`:

```
L=2 K=100  eta=1e-02: 2 terms, repair integers of [1, 23] digits;           1 - purity(4D seed) = 7.3e-03
L=3 K=1000 eta=1e-08: 4 terms, repair integers of [1, 45, 131] digits;      1 - purity = 1.5e-07
L=4 K=100  eta=1e-06: 8 terms, repair integers of [1, 39, 152, 511] digits; 1 - purity = 2.4e-06
all assertions passed for 1 <= s,t <= L+4; gaps log(1+2^-R): 0.118, 0.061, 0.031 (L=2) ... versus 1/L
```
(My first run used K too small for the stated requirement `K^{-L} W(L,L) < eta` and correctly failed
the seed assertion; with the requirement met everything passes.)

**Assessment.** The counterexample is correct and satisfies every hypothesis of the abstract class.
It is a multiplicity trick with astronomically large integers and no locality: the transfer operators
at different transverse sizes are unrelated except through the symmetry of the array, and the
"transfer" at side L has `(q-1) D^{L-1}` levels equal to `q/D`. Its value is narrow but real: it shows
that the shorter-time seed in `proofs/purity.md` (and the restriction `m_0 > T` in the cited external
work) cannot be relaxed to an equal-side seed *by the abstract trace argument alone*. It says nothing
about Wilson's action, where locality might supply the missing relation. The ledger's wording
("concerns abstract ordinary traces ... leaves the shorter-period test intact") is accurate; the
"awaits independent audit" flag can be cleared.

- Verdict: **CORRECT** (sections 1-3 fully examined; section 4 remarks partly). Dependency class
  **A**. Substance: a small but genuine construction; instructive for the scope of the purity method.
  Confidence: **high**.

### A6. What the bulk thermal pressure misses (`ym/reviews/bulk-comparison.md`, ledger FS)

**Statement.** With `X_t(A) = log Tr T_A^t - t log lambda_0(A)` and `p_t = lim R^{-3} X_t(R^3)`:
exponential decay of `p_b` does not imply that `X_b(n^3)` is bounded (or `L^{o(1)}`) at
`b ~ c log n`, even for permutation-symmetric ordinary traces with reflection positivity, strictly
positive weights and a simple top. Positive part: one spatial purity `F_r <= 1/16` at the same b gives
`X_b(n^3) <= n^3 p_b + 112 F_r^2`; projecting to zero electric centre flux changes `X_b` by at most
`3 log |Z(G)|`.

**Statement-first.** Obviously true, for a standard physical reason: the vacuum-normalised log trace
counts near-degenerate vacua, and the bulk pressure does not. A finite number of degenerate vacua
costs O(1); to get growth one needs a number of near-vacua growing with the volume, which decoupled
lower-dimensional sheets with a broken discrete symmetry supply (2^{number of sheets}). I wrote down
"stack of independent 2D low-temperature Ising models, one per lattice plane" before reading
section 4; that is the note's example.

**Check.**
- (1): `X_b = n^3 p_b + Y_b - b Y_infty` with `Y >= 0` from monotonicity of `f/volume`. Correct, and
  the sign observation (the finite-size term `Y_b` has the wrong sign to discard) is the real point.
- Section 2: `W(t,n,n) = (1+q^{n^2})^t + 2(1+q^{tn})^n` and
  `X_t(n^3) = 3n log(1 + 2(1+q^{tn})^n/(1+q^{n^2})^t)`: correct; `p_t = 0`, `X_b -> 3n log 3`. The local
  realisation uses hard equality constraints (so not strictly positive), as the note says. The
  parent-tuned geometric example (`delta = a^4 e^{-L}`) is correct arithmetic but is a tuned family
  on an unbounded alphabet; it shows only that parent-indexed families are unconstrained.
- Section 4: the model is a product over the six coordinate planes of independent 2D Ising models
  (weights 1, q), so `Z(r) = prod_{i<j} I(r_i,r_j)^{prod_{h not in {i,j}} r_h}` and (5)
  `X_t(n^3) = 3 n^2 X_t^I(n)` are exact. Small q is the *low*-temperature phase: two nearly
  degenerate tops, so `X_t^I -> log 2`, while the excitation density is exponentially small in t.
  The route through the even-subgraph sum H, the identity `I = 2 H_0`, `H/2 <= I <= 2H`, and the
  winding-cycle bound is correct as far as I checked it (I did not verify the constant 1008 chain
  beyond `F_3 <= 72 log(1+q)`, which is immediate from `1 <= H <= (1+q)^{bonds}`).
- Section 3: I verified the pointwise inequality (`1 - e^{-g} = 2 e^{2x} sum_{i<j} p_i^2 p_j^2
  <= (e^x-1)^2/2`, hence `g <= 3x^2/4` for `x <= 0.30`). The recurrence `A_{j+1} <= 2A_j + g_j` is
  imported from `proofs/purity.md` section 3 (track M2) and was not re-derived here.
- Section 5, (7): correct (each `Tr(U_z T^b) >= 0` because the kernel is pointwise non-negative; `P_0`
  commutes with T; the Perron vector is invariant).

**Independent computation.** `bulk_area_check.py`:

```
low-temperature plane, exact transfer matrix (log 2 = 0.693147):
 q=0.05 n=12: X_t = 0.693563 (t=2), 0.693147 (t=4,8,16,64);   log(l0/l1) = 2.2e-15
 bulk slope (X_t(12)-X_t(10))/2 at t = 2,3,4: 6.6e-05, 1.7e-07, 4.3e-10   (then rounding floor)
 4D at q=0.05, n=12, t=8: X_t(n^3) = 3 n^2 X_t^I = 299.44   versus   n^3 p_t ~ 2.5e-09
exact rational torus identity sum_{u,v} H_{u,v} = 2I: True on 3x3, 3x4, 4x4 at q = 1/5 and 3/7
section 2: n=32, b=7: X_b = 105.466780 = 3 n log 3
2D form of (3)=>(4), weak-coupling Ising, h from Onsager: e.g. q=0.8 r=3: F_r = 1.77e-02,
 Y(2r) = 3.2e-05 <= 14 F_r^2 = 4.4e-03; all 16 cases consistent (9 with the hypothesis satisfied)
```

**Assessment.** The negative statement is correct and physically obvious: it is the statement that
the thermal pressure cannot see vacuum degeneracy, plus the observation that stacked decoupled
sheets make the degeneracy entropy scale like an area. A lattice field theorist would not have
inferred LP from the bulk pressure alone; the project's own packing argument needed the finite-size
term, so recording the gap is reasonable. The example is not a gauge theory and the note says so.
The positive "one-measurement rescue" is a genuine small lemma conditional on the purity recurrence.

- Verdict: negative part **CORRECT** (class **A**; substance: folklore, cleanly presented);
  rescue (3)=>(4) **NO ERROR FOUND** (inequality checked, recurrence imported, numerical test passed;
  class **B**); centre-flux bound (7) **CORRECT** (class A/B, routine). Confidence: **high** for the
  negative part, **medium** for (4).

### B7. Central quotients (`ym/reviews/quotient-vacuum.md`, ledger CQ)

**Statement as I understand it.** K simply connected compact simple, Gamma <= Z(K), G = K/Gamma.
- (CQ-1, section 1) If a complete solution of the Jaffe-Witten local problem exists for K in one
  vacuum, the same Hilbert space, fields and vacuum solve it for G; the spectrum of H is literally the
  same because nothing is changed.
- (CQ-2, section 2) Lattice regulator: K-valued links, a flat Gamma-valued two-cochain B
  (`delta B = 1` on cubes), weight `prod_f w(B_f^{-1} U_{boundary f})`, counting measure on B. In the
  class `[B] = 0`, and for gauge-invariant cylinders in a contractible box, the expectations equal the
  cover's exactly. On T^4 the classes are `H^2(T^4; Gamma) = Gamma^6`.
- (CQ-3, section 3, "candidate theorem") Under three "cover inputs" taken from the November 2026
  construction (ordered convergence and a compact phase space X with full-support mixture nu;
  uniform clustering (4) in every phase along every axis; bounded local substitutes with untwisted
  chessboard bounds), every common accumulation of the class readings `Z_alpha(F)/Z_0` is
  `int f_alpha sigma_F d nu` with `0 <= f_alpha <= 1`, `f_0 = 1`. Hence the full flux sum converges to
  the same family of phases with a reweighted mixture `nu'`,
  `|Gamma|^{-6} <= d nu'/d nu <= |Gamma|^{6}`.

**Statement-first assessment.**
- CQ-1 is a remark about the problem statement, not a theorem about a construction: the local
  gauge-invariant polynomial fields depend only on the Lie algebra with its invariant form, and on
  R^4 every bundle and gauge map lifts. It is the standard physics statement that K and K/Gamma gauge
  theories have the same local operators and differ in line operators and in sums over bundles on
  non-trivial manifolds (Aharony-Seiberg-Tachikawa 2013, cited by the note; from memory, consistent).
  Correct, and trivial once one accepts that the Clay tests are local. The note is explicit that
  this is "not an advance ruling by CMI".
- CQ-2 is the standard lattice form of "gauge the Gamma one-form symmetry" (K theory with a flat
  two-form gauge field, i.e. summed 't Hooft twists; the note cites De Forcrand-Jahn and
  Abe-Morikawa-Onoda, which I did not open). The flatness constraint is essential: without it one
  gets the theory with Gamma-monopoles (for SU(2): the Z_2-monopole-rich SO(3) adjoint action), and
  the note says so in section 4. Correct.
- CQ-3: I expected the mechanism "twisted sectors are dominated by the untwisted one by reflection
  positivity, so their local states are sub-mixtures of the cover's phases", with
  `Z_alpha <= Z_0` by three successive cuts. The exponent 6 can only come from counting classes,
  `1 = f_0 <= sum_alpha f_alpha <= |Gamma|^6`. I could not see in advance how positivity of the
  limiting twisted functional would be obtained for unbounded renormalised fields; the note needs
  its input 3 exactly there.

**Step-by-step check.**
- Section 2: the change of variables `U -> b^{-1} U` in the trivial class, independence of the local
  primitive (two primitives differ by a one-cocycle, a vertex coboundary on a contractible box),
  the count `|im delta_1|` of cocycles per class. Correct.
- (5): with axis i as "time", the components of alpha containing i are put on one seam as a flat
  transverse one-cochain lambda; the half-torus kernels are `K_F(x,y)` and `conj K_G(x, lambda y)`;
  Haar invariance under central multiplication and flatness (seam plaquettes unchanged) give
  `|l_alpha((Theta G)F)|^2 <= l_{alpha^(i)}((Theta G)G) l_{alpha^(i)}((Theta F)F)`. Correct; this is
  the standard twist/Cauchy-Schwarz inequality (the note credits Kanazawa for twist inequalities).
- `0 < Z_alpha <= Z_{alpha^(i)} <= Z_0`: three axes erase all six components. Correct.
- (6) `|l_alpha(F)|^8 <= l_0(D_3 D_2 D_1 F)` and, after the three planes are sent to infinity using
  (4), (7) `|L_alpha(F)| <= ||sigma_F||_{L^8(nu)}`. Correct given input 2.
- Representation by a measure `mu_alpha` with `-nu <= mu_alpha <= nu` (Stone-Weierstrass, square
  roots): correct given inputs 1-2.
- Non-negativity: the averaged modulus squared of r far translates of the bounded substitutes
  against the genuinely positive twisted measure, diagonal `<= C^2/r`, off-diagonal replaced by (8)
  and clustered. Correct given input 3. This is the only place where input 3 is used, as stated.
- (3): `nu' = (sum f_alpha / int sum f_alpha d nu) nu` and `1 <= sum f_alpha <= |Gamma|^6`. Correct.
- Section 4 (the faithful SO(3) Wilson weight is not the two-lift density): correct.
- Section 5 (disconnected groups) was read; the restriction argument is plausible and the "objection
  left open" is a fair statement of what is missing. Not checked in detail.

**Independent computation.** `quotient_flux_check.py`:

```
periodic 4-torus cochains over GF(p):  side 3, Z_2: rank d1 = rank d2 = 240 of 486 plaquettes,
   dim H^2 = 6;  side 3, Z_3: dim H^2 = 6;  side 2, Z_2: dim H^2 = 6.  Cocycles per class = p^rank(d1).
2D SU(2) torus with centre twist (character expansion, one two-plane):
   beta=2, A=2: Z_-/Z_+ = 0.687, <F>_cover = 0.5046, l_-(F) = 0.2502, full sum 0.4473
   beta=2, A=64: Z_-/Z_+ = 1.000000, all three readings 0.433127
   beta=6, A=16: Z_-/Z_+ = 0.974, readings 0.7634 / 0.7423 / 0.7627
Q_8 (centre Z_2) brute force, 2-plaquette torus: Z_+ = 1.9014071573, Z_- = 1.5408442944 = character formula
one plaquette: log cosh(beta u) is not c + beta'(4u^2-1)/3 (sup residual 0.096 at beta=2)
```
The 2D model has a single phase, so it tests only `0 < Z_- <= Z_+` and the convergence of twisted
local readings to the cover's; it cannot test the reweighting in a genuine mixture.

**Answers to the lead's questions.**
- Is it standard, re-derived? Yes for CQ-1 and CQ-2 ('t Hooft twisted sectors, the
  Aharony-Seiberg-Tachikawa classification, one-form gauging on the lattice). The note claims no
  novelty for "the regulator, seam method or local physics principle". CQ-3 is a careful functional-
  analytic packaging of "twisted sectors are dominated by the untwisted one"; I do not know it in
  this form in the literature, but every ingredient is standard and it is conditional.
- Is it correct as stated? I found no error. The exponent 6 is the number of two-planes of T^4 and
  enters only through counting classes; the bounds are crude (they cannot be improved without
  information on `Z_alpha/Z_0`, which can tend to 0 or 1 depending on the phase).
- What the ledger line should not be read as: (i) "transfers ... with the same spectrum" is true by
  construction in CQ-1 because the quotient "theory" is defined to be the cover's local theory; it is
  not a statement about an independently defined G-theory (the note's section 4 says this; the ledger
  says "independent faithful quotient runs ... remain separate"). (ii) CQ-3 is conditional on three
  properties of the unvalidated November construction, including uniform clustering in every phase
  along every lattice axis and phase-wise covariance under signed coordinate transformations, none of
  which I verified in the Lean or informal sources.

- Verdict: CQ-1 **CORRECT** (a reading of the problem; class **B**: needs a complete cover
  solution as input, which does not exist yet). CQ-2 **CORRECT** (class **A**, standard). CQ-3
  **NO ERROR FOUND** (every displayed step checked; the three inputs not verified; class **C**).
  Substance: CQ-1/2 folklore; CQ-3 a routine but careful positivity argument. Confidence: **high**
  for CQ-1/2, **medium** for CQ-3.

### B8. Information between slabs and a pressure test (`ym/reviews/information-pressure.md`, ledger MI)

**Statement as I understand it.** `A = T/lambda_0` is the Perron-normalised one-step Wilson transfer
on the full gauge-invariant slice space, `X(k) = log Tr A^k` (vacuum level kept). Hypotheses:
(i) (6): in the ordered limits (mesh first, then period), `V^{-1} X(2 q_s) <= exp(-2ms + o(s))` on an
unbounded set of physical times s, with `a q_s -> s`, the parent coupling frozen;
(ii) a "prediction test": for translates `f_i` of a bounded time-difference probe on a grid of fixed
positive density, the averaged squared predictor `D_N = N^{-1} sum_i E[E[f_i | f_1..f_{i-1}]^2]` can be
made arbitrarily small by changing the grid (or the two-copy condition (9), a vanishing right
derivative at zero of an overlap pressure; this is the "small-noise" form, with noisy binary records
of mean `gamma f_i`, `gamma -> 0`). Conclusion: the reflected two-point function of the probe decays
at rate m, hence (with the November reconstruction and coverage hypotheses) no spectrum in (0, m).

**Statement-first.**
- Spectral counting alone gives `e^{-t E_1} <= e^{X} - 1`, so `E_1 >= m - log(V)/t` in finite volume: the
  hypothesis contains the finite-volume gap only at times `t >> log V`. At *fixed* physical time and
  `V -> infinity` the bulk pressure is blind to o(V) contributions (item A6), so something beyond
  counting is needed. The heuristic is the dilute-gas bound: if a local probe creates energy E, then
  about V/v independent copies give `log Tr >= c (V/v) e^{-tE}`. To make this rigorous one needs
  (a) an extensive lower bound for the trace in terms of local correlations and (b) some approximate
  independence of far probes. I expected (a) to come from relative entropy and (b) to be an
  unavoidable extra hypothesis; a system whose cells are exact far copies of each other should be a
  counterexample without (b). The note has exactly this structure and this counterexample
  (section 7).
- Rate bookkeeping: information between the two halves is bounded by the Renyi-2 quantity at time
  2q, and the squared correlation at separation q is `e^{-2qE}`, so no factor two is lost.

**Step-by-step check.**
- (1) `I(B;D) = I(U_0;U_q) <= log E_joint k_q = X(2q)`: correct (Markov property, Jensen,
  `|| P^q ||_HS^2 = Tr A^{2q}`).
- (3) conditional Pinsker along a filtration of past observations plus the chain rule and data
  processing: `sum_i |E[r_i b_i]|^2 <= 2 B_0^2 I(B;D)`. Re-derived (`E[r_i b_i]` is the mean conditional
  covariance of `f_i` and `b_i` given the earlier reveals). Correct. (4) follows.
- (5) on the periodic parent torus: `I(B;D) <= X(2q)+X(2q')+X(2h)-2X(M) <= 3X(2q)`. I re-derived the
  product reference Q, `dJ/dQ`, the identity `int (dJ/dQ)^2 dQ = a^2 e^{-2X(M)} Tr(A^h L_q A^h L_{q'})`
  and `||L_j|| <= 1` (Schur test with the eigenfunction `rho_j`). Correct.
- Section 5: `C_bar_r(q_s) <= K e^{-ms+o(s)}`; log-convexity of the periodic pairing from (7);
  the chord `C_bar_r(q_t) <= 4^{1-t/s} C_bar_r(q_s)^{t/s} -> 4 e^{-mt}` removes K; (8) by the triangle
  inequality for the positive reflected form. Correct. The removal of the cap-dependent constant by
  a second chord is plausible; I did not check the order-of-limits bookkeeping against the November
  approximation lemmas.
- Section 6, (10): `(gamma^2/2) sum E[a_i^2] <= KL(Q || Q_0) <= log E prod(1 + gamma^2 f_i f~_i)`.
  Checked (binary Pinsker per reveal, chi-square bound, two-copy identity). Correct.
- Section 2 counterexample (majority kernel): verified by reasoning and by enumeration (below).
  It refutes only the *full-exterior* form of the extensive bound; note that the violation is
  asymptotic (per-cell signal tends to `rho/16`, so `N C^2/8` exceeds `X(2) = log(1+rho^2)` only for
  N above roughly 1.8 thousand at `rho = 1/2`). Section 7 counterexample (periodically repeated
  cells): correct by inspection.

**Independent computation.** `info_pressure_bridge_check.py`, 400 random symmetric entrywise-positive
PSD transfers on 2-6 states:

```
min of X(2q) - I(U_0;U_q)                               = -2.9e-15   (claim >= 0)
min of [X(2q)+X(2q')+X(2h)-2X(M)] - I(B;D), periodic    = -1.2e-15   (claim >= 0)
min of 3X(2q) - [X(2q)+X(2q')+X(2h)-2X(M)]              = -1.4e-14   (claim >= 0)
majority kernel, N = 3..11: eigenvalues 1, 0.5, 0, ...; X(2) = 0.22314 = log(1+rho^2);
   P(tie) = 0.583, 0.488, 0.442, 0.415, 0.396 >= (N+1)/(4N); C_g(1) = rho E[g h]^2 exactly
```
(the negative values are rounding; near-rank-one transfers saturate the inequalities).

**Is the hypothesis as hard as the gap? Is the implication more than counting?**
- (6) is an exponential bound on the low-temperature thermal pressure, uniform along the continuum
  limit. For free fields it is equivalent to the mass gap; for a confining theory it is the
  glueball-gas statement. I know of no method that would prove it for Yang-Mills without controlling
  the spectrum at least as well as a direct gap proof. So yes, it is as hard as the gap, and the
  ledger says both inputs are open.
- (ii) is not a gap hypothesis (it can hold in gapless theories with decaying spatial correlations),
  but it is a genuinely non-trivial many-body statement (nonlinear predictability from the rest of a
  grid), and section 7 shows it cannot be dropped.
- The implication is more than spectral counting: it converts a *bulk* thermodynamic bound at fixed
  physical time into a spectral bound for local probes, using mutual information <= Renyi-2,
  an ordered chain rule, and a log-convexity interpolation that kills all constants. It is a clean
  small theorem at the level of abstract positive transfers (class A). From memory I do not know it
  in the literature in this form; the physical content (a particle of mass E contributes `e^{-E/T}`
  to the pressure) is folklore.

- Verdict: finite inequalities (1), (3)-(5), (10) **CORRECT**; conditional implication **NO ERROR
  FOUND** (main chain checked; the passage through the November reconstruction and bounded
  approximants not checked). Dependency class: inequalities **A**; implication **B** as abstract
  statement, **C** for the physical conclusion, with hypotheses of class **D**.
  Substance: a real, modest estimate. Confidence: **high** for the inequalities, **medium** for the
  full conditional statement.

### B9. Four-slice bridge criterion (`ym/reviews/pressure-route.md`, ledger K)

**Statement as I understand it.** View the periodic Wilson law as a Markov chain in time whose state
is the entire spatial slice, sampled at seams spaced by a physical length l. Hypotheses:
(H1) for every four consecutive seams, with outer pair (x,y) distributed by the actual thermal law,
the defect `delta_c = E sup_{|h|,|k|<=1} {|Cov(h(z),k(z'))| - c sigma(h) sigma(k)}` of the two inner
slices is small, with a fixed `c < 1/2` (conditional maximal correlation at most c, up to an averaged
additive error); (H2) the same with some `c_* < 1` on a binary tree of longer bridges ("test against
freezing"), with `A_M delta -> 0`, `A_M` polynomial in `M ~ L/(2l)`. Conclusion: for a time-difference
source F and any bounded G at time separation s,
`limsup |Cov(F,G)| <= C exp(-m_l s)`, `m_l = arcosh(1/(2c))/l`; with bounded approximants of the stress
tensor and the November reconstruction, spectral threshold `m_l` in that channel (`m_l/2` overall).

**Statement-first.** For a Gaussian (oscillator) chain the two inner points of a three-step bridge
have correlation `1/(2 cosh(omega l))` regardless of the endpoints, and 1/2 in the massless case; so
the threshold and the rate are the Gaussian ones and the statement is an `L^2` Dobrushin-type
theorem for the Gibbs sampler on a path, whose interdependence matrix is c times the path adjacency
(spectral radius below 1 iff `c < 1/2`, Green function `e^{-alpha|i-j|}/sqrt(1-4c^2)`). I expected it
to be true with the sharp rate, and expected the additive error to be dangerous when conditional
variances are tiny (a nearly deterministic bridge passes any additive test). Both expectations
match the note (sections 3 and 6).

**Step-by-step check.**
- (5) `||Q_i P_j f|| <= ||Q_i f|| + c ||Q_j f|| + sqrt(delta)/c`: I re-derived every line
  (`Cov(h, Ph) = Var(Ph)` in each fibre; `x^2 <= c x y + d` implies `x^2 <= c^2 y^2 + 2d`; the operator
  identity `(1-A)(A-c^2) = (1-c^2)(A-c^2) - (A-c^2)^2`; the identity
  `||z||^2 = <z,(1-P)f> - <(1-R)z,(1-R)f>`; the two-case root). Correct.
- (6) tree recurrence `(1-c_*) D_[u,v] <= D_[u,j] + D_[i,v] + 2 delta`: re-derived. Correct.
- (7)-(8): the layered propagation and the walk-sum bound; I checked the Green function formula and
  the row sum, and the structure of (8); I did not re-derive the within-layer ordering argument.
- (9)-(10): the half-period term for a time-difference source, `||P_[0,M] F|| <= 2 C_B k/R`: checked
  the eigenvalue multiplier bound `|1 - z^k| <= (k/R)(z^R + z^{-R})`. Correct.
- Section 5 (bounded approximants, the chord that removes `C_k`): read, not checked against the
  external manuscript (class C).
- Section 6 counterexample (random walk on a high-girth Cayley graph of
  `SL_2(Z/q) x (Z/2)^r` with `2^{r+2}` signed generators, plus a tiny reset): the reset probability
  bound, the adjacent-inverse-pair probability `<= |X|^{1/P}/(2d)`, uniqueness of the reduced word,
  hence `delta_0 <= 4 p_h`, and the gapless bit signal (12) are all correct by inspection. The idea
  is simple (a bridge that is determined by its endpoints has no conditional variance), and it is
  the right warning about additive defects. I did not machine-check it (the parameters are far
  beyond enumeration).

**Independent computation.** `info_pressure_bridge_check.py`:

```
Gaussian three-step bridge: correlation 0.497510, 0.443409, 0.324027, 0.132901 at u = 0.1, 0.5, 1, 2
   = 1/(2 cosh u) to 6 digits
path Green function (M = 60): max(G - e^{-alpha|i-j|}/sqrt(1-4c^2)) <= 1.4e-17 for c = 0.1 ... 0.49
zero-defect criterion on finite chains (sup over endpoint pairs of the bridge maximal correlation = c):
   random PSD positive transfers: 19996 chains with c < 1/2, 0 violations of
        lambda_1/lambda_0 <= exp(-arcosh(1/(2c)));
   heat kernels of random weighted graphs: 15364 chains (4813 with c in [0.4,0.5)), 0 violations;
   two-state chain: c = 0.3000, lambda_1/lambda_0 = 0.3333 = bound exactly (also at eps = 0.9, 0.2)
```
So the sharp rate is confirmed on finite chains and is attained by two-state chains as well as by
Gaussians. (Two cases with c of order 1e-11 were flagged at the level of SVD rounding and are
excluded by a 1e-6 floor; see the script.)

**Is the hypothesis as hard as the gap? Is the implication more than counting?**
- (H1) is a bound on the second singular value of a pinned-bridge transfer operator acting on
  functions of the *entire* slice, required uniformly in volume and cutoff for all but a
  polynomially rare set of boundary pairs. Unconditionally, the maximal correlation between whole
  slices at separation l *is* `e^{-l gap}`; (H1) is the bridge version of the same statement, and in
  the Gaussian case it is equivalent to a mass `>= m_l`. It implies the gap and I see no reason it
  should be easier; it may be strictly harder (a gap does not obviously give a conditional bound
  for typical pinned endpoints in a non-Gaussian theory, and in my random heat-kernel family about a
  quarter of gapped chains have `c >= 1/2`). The note says no derivation is known.
- The implication is a correct `L^2` Dobrushin / Gibbs-sampler argument with the sharp constant and
  a careful treatment of averaged additive defects. An expert in Markov-chain mixing would call it
  routine with one good observation (the freezing obstruction). The note itself credits
  Bhattacharjee et al. (November 2026, which I could not verify exists) with the threshold 1/2, the
  massless Gaussian obstruction and the connection to overlapping updates.

- Verdict: finite inequality (5)-(8) and (9)-(10) **NO ERROR FOUND** ((5), (6), (10) fully
  re-derived; (7)-(8) checked structurally and numerically in the zero-defect case); section 6
  counterexample **CORRECT** by inspection. Dependency class: **A/B** for the abstract statement,
  **C** for the physical conclusion, hypotheses class **D**. Substance: routine-to-moderate; no
  reduction in difficulty. Confidence: **medium-high**.

### B10. Statement-level only: `ym/reviews/specific-fisher.md` (ledger SF) and `ym/reviews/warm-capacity.md`

I stopped detailed work here. Only the verdict paragraphs, the conventions section and (for
warm-capacity) the description of the control example were read.

- **SF.** Claim: at one retained depth of the matched refinement, a per-site ("specific") inequality
  `D <= (C/2) I` between relative entropy and relative Fisher information for (a) every stationary
  joint law of the field with one binary record per site, or (b) a diagonal family of randomised
  posterior products, or (c) all homogeneous smooth exponential tilts, with one constant C, implies
  the tight log-Sobolev inequality for invariant cylinder functions of the retained law.
  Assessment: plausible as a statement (the standard way to pass between a cylinder inequality and
  a specific one is to tile independent copies of a local tilt and control boundary terms); the note
  itself says the diagonal condition is *equivalent* to the target, so nothing is reduced, and the
  ledger says neither inequality is proved. This concerns a stochastic (Langevin-type) functional
  inequality for a retained law of the unvalidated November construction, not the physical gap.
  Verdict: **NOT EXAMINED** (proofs). Class **C/D**. Substance: reformulation.
- **Warm capacity.** Claim: the target estimate (1), `r mu(f^2 1_E) <= C_k {E_mu(f) + mu f^2}` for the
  warm-chain event E of length r, is open; a single-face test suffices; and a compact noisy spin
  field built from stacked low-temperature Ising planes with SU(2) noise has the same array
  rarity, derivative bounds and sparse comparison yet violates (1) (a smooth tilt of bounded
  energy creates a macroscopic cut). Assessment: the mechanism of the control (a slowly varying
  tilt buys a macroscopic interface at O(1) Dirichlet cost in a phase-coexistence model) is
  standard and plausible; I did not verify the estimates. The note is explicit that the target is
  open and that the control "does not refute the estimate for Wilson".
  Verdict: **NOT EXAMINED**. Class **C/D**.

## Comparison with the internal audits (read only after the assessments above)

I read the verdict paragraph and section headings of each named audit, plus targeted searches and
a few passages; none was read in full.

| Audit | Its verdict | Agreement with mine | What it has that I do not / what it lacks |
| --- | --- | --- | --- |
| `scan-entropy-audit.md` | example, criterion (4), tightening and sufficient conditions pass | agree | adds (for "independent review") that the example defeats every predetermined order and needs of order n sweeps; I did not check this. In the parts I read and searched I saw an enumeration of the cycle states but no numerical test of the constant C; my script supplies one and locates the t-threshold |
| `shield-poincare-audit.md` | counterexample passes, no change of exponents needed | agree | adds stronger claims (uniform variance inequality for arbitrary block partitions; unbounded 2->4 norm for tile sweeps) not checked by me. My targeted search did not find in it the caveat that the worst-case one-site influence decays only like `R^{-1/9}` |
| `retained-spatial-audit.md` | "the strictly interior Wilson obstruction is real"; conditional results pass | agree on (4) | its section 7 cites a 9 December 2026 preprint that "already identifies the antipodal glide ... and excludes diagonal blocks", i.e. the internal audit itself records prior art for the structural point I make. My targeted search did not find the degenerate case m = 2 or the model-independence of the sign discussed |
| `bulk-audit.md` | (1)-(7) pass; adds sharpness of the centre cost | agree | I did not check its additions |
| `quotient-audit.md` | no invalid step in (2)-(3) conditional on the three cover inputs; includes a two-character control showing the weights can change | agree | consistent with my reading that (3) preserves support only |
| `information-pressure-audit.md` | finite estimates, counterexample and conditional implication pass; includes an exactly soluble massive Gaussian control | agree | I did not check its Gaussian computation |
| `pressure-audit.md` | (3)-(12) sound; claims to discharge the bounded-approximation input for the published run | agree on (3)-(12) | its discharge claim is class C and unverified by me |
| `specific-fisher-audit.md`, `warm-capacity-audit.md` | "no blocking error"; both add new arguments "for separate adversarial review" | not comparable (I did not examine the proofs) | — |

General observation: every internal audit passes its target and most of them append further
unreviewed results ("for independent review"). In this track I found no case where an internal
audit passed something false, but the pattern means the amount of unaudited material grows with
every audit, and the audits are not independent of the notes in method or in reading of the
external sources.

## Things the project claims that the proofs do not support

Nothing in this track is claimed beyond what the notes prove, but four ledger phrasings deserve
tightening.
1. "Diagonal reflection ... violating global positivity across a diagonal" (failed-shortcuts list):
   the result is that the diagonal reflection of the *square periodic torus* is not reflection
   positive near its glide seam `q = m`; this holds for any nearest-neighbour model (verified for
   Ising) and is not a property of the Wilson action. On a torus where the diagonal reflection has
   two pointwise-fixed lines the Z_2 Wilson action is reflection positive across the diagonal
   (`diagonal_rp_rotated_torus.py`, least/largest eigenvalue of the reflection kernel `-1.7e-15`).
   The note says this; the ledger heading should too. The case m = 2 is degenerate.
2. "Stochastic gap plus shielding": "exponential conditional information" is an *averaged*
   statement; the example's specification has only polynomially decaying worst-case dependence.
   The lesson is "averaged information plus a gap is not uniform mixing", not "shielded positive
   fields can cluster slowly".
3. CQ: "a complete identified cover vacuum transfers to its connected central quotients with the
   same spectrum" is true by definition of what is transferred (the local theory). It is not a
   statement about an independently regularised K/Gamma theory, and the flux-sum statement is
   conditional on three unverified properties of the November construction.
4. MI and K: "imply a gap" / "would imply a physical gap". Both implications are correct as
   abstract statements, but each hypothesis is at least as strong as the gap (equivalent to it for
   free fields). They are reformulations with some analytic content, not reductions. The ledger does
   say the Wilson inputs are open.

## Scripts run (commands and outputs)

All commands were run from `ym/external-review/fable/scripts/M11/` with
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`; full outputs are in the `.out` files beside the scripts
and the relevant lines are quoted in the sections above.

| Command | Output file | Runtime | Item |
| --- | --- | --- | --- |
| `python3 scan_entropy_check.py` | `scan_entropy_check.out` | ~30 s | A1 |
| `python3 shield_run_toy.py` | `shield_run_toy.out` | ~70 s | A2 |
| `python3 diagonal_rp_check.py` | `diagonal_rp_check.out` | < 5 s | A3 |
| `python3 diagonal_rp_rotated_torus.py` | `diagonal_rp_rotated_torus.out` | < 30 s | A3 |
| `python3 spectral_controls_check.py` | `spectral_controls_check.out` | ~5 s | A4 |
| `python3 purity_cube_check.py` | `purity_cube_check.out` | ~1 s | A5 |
| `python3 bulk_area_check.py` | `bulk_area_check.out` | ~90 s | A6 |
| `python3 quotient_flux_check.py` | `quotient_flux_check.out` | ~2 s | B7 |
| `python3 info_pressure_bridge_check.py` | `info_pressure_bridge_check.out` | ~15 s | B8, B9 |

Things that went wrong on the way and how they were resolved (so the outputs are not over-read):
- `scan_entropy_check.py`: my first parameter rule chose M = 10 at C = 1.25, the excluded boundary
  case `M = 2/(r-2)`; fixed to M = 11. The boundary case also passed numerically.
- `purity_cube_check.py`: the first run used K too small for the note's stated requirement and the
  seed assertion failed; with the requirement satisfied all assertions pass. An explicit assertion
  of the requirement was added.
- `diagonal_rp_check.py`: n = 4 is degenerate (the expression vanishes identically); the Ising
  check was moved to n = 6, 8 by transfer matrix.
- `info_pressure_bridge_check.py`: two flagged "violations" of the bridge criterion had c of order
  1e-11 and 1e-9 with absolute excess of order 1e-17; they are rounding artefacts and a floor
  `c > 1e-6` was added. This was a judgement call; the raw flag lines are not in the final output.
- The alternating maximisation in `scan_entropy_check.py` and the power-type iteration for the
  2->4 norm are local searches from many starts. They give evidence, not certificates.

## Coverage limits

- Read fully: `scan-entropy.md`, `shield-poincare.md` (sections 1-5; section 6 read to line 179),
  `spectral-alternatives.md`, `bounded-window.md`, `purity-cube.md`, `bulk-comparison.md`,
  `quotient-vacuum.md`, `information-pressure.md` (sections 1-7), `pressure-route.md` (sections 1-6).
- Read partly: `retained-spatial.md` (header and section 3 only; sections 1, 2, 4, 5, 6 not
  examined), `specific-fisher.md` (first 40 lines), `warm-capacity.md` (first 30 lines and the start
  of section 4), `proofs/purity.md` (first 40 lines, for the hypothesis class), `LEDGER.md` (the
  rows named in the assignment and the failed-shortcuts section).
- Internal audits: verdict paragraphs, headings and targeted passages only.
- Not opened: any external source (`~/.cache/ym-research/`, arXiv, the cited 2026 preprints, the
  Lean trees). Every statement above about the November construction, about Kazakov-Zheng,
  Aharony-Seiberg-Tachikawa, De Forcrand-Jahn, Kanazawa, Caputo-Parisi or Bhattacharjee et al. is
  from the notes or from memory and is unverified. No literature search was run for novelty.
- Not machine-checkable here and resting on hand checks: the large-scale regime of the
  shield-poincare example (conditional information at `h >= 4`), the visible-block version of the
  scan-entropy example, the high-girth example in pressure-route section 6, the flux-sum theorem
  CQ-3, and the passage of MI and K through the November reconstruction.
- Wall-clock time spent: about 45 minutes of tool time in one session. This is a small budget for
  roughly 300 KB of primary text; the verdict "NO ERROR FOUND" should be read with that in mind,
  and the items marked NOT EXAMINED are genuinely unexamined.
