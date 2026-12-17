# Track R2 — second, adversarial referee for the random covariant Laplacian results

Reviewed commit `c9669cc763c3d613305dfeec9759d7e3b05e153e` (branch `research/yang-mills`).
Reviewer: Claude (Fable 5.2), 17 December 2026. About 2 hours wall clock including numerics.

Files read fully, in this order: `ym/proofs/covariant-green.md`, `ym/proofs/covariant-tail.md`,
`ym/proofs/wilson-moments.md` (all read; only §1 audited, because covariant-tail §3 imports its
(2)–(3)). Only after my own pass was finished and the numerics had run:
`ym/external-review/fable/work/M6-covariant.md` (first referee), `ym/reviews/covariant-green-audit.md`,
`ym/reviews/covariant-tail-audit.md`. Not read: `ym/reviews/covariant-screening.md`,
`ym/reviews/covariant-moment-audit.md`, `ym/reviews/covariant-tail.md`, the retained-law audits, the
M6 scripts, anything under `~/.cache/ym-research/`.

Brief: assume there is an error and hunt for it line by line. Outcome stated plainly: **I did not
find one in the bare Wilson statements.** Every display and every "indeed / hence / it follows" of
the two files is reproduced below with the computation written out, or marked. Eight specific
attacks (listed in "Attacks that failed") were tried and each is answered by a step that is
actually in the text. Retained-law variants were not examined.

## Summary table

| Result | Precise statement | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| CG (1), bare Wilson | G connected compact Lie, rho unitary, finite-dim, no invariant vector. Exist C, c (depending on G, action, rho) such that for every beta = X >= 2, every Wilson DLR state or finite box with arbitrary tangential boundary, every killed region, all x, y, all real p >= 1: (E‖G_U(x,y)‖^p)^(1/p) <= C(1+r)^-2 exp[-c r sqrt(log(1+p/X)/p)] | CORRECT (every step of §§1–3 reproduced) | A | Real estimate of moderate difficulty; the conditional small-ball argument is the non-routine part | High | Rate constant c is not quantified; the per-return gain it is built from is at most 1/M(b0) <= 2.3e-14: asymptotic statement only. Not sharp for p >> X. Constants depend on rho. |
| CG, D G D* | Entries of the projection onto closure(ran D) obey (1) with another C (prefactor r^-2, not r^-4) | CORRECT | A | Routine corollary (triangle inequality on four Green entries) | High | none |
| CT (1), upper bound on N | Any Wilson Gibbs state, no stationarity: N_X(s) <= exp[-c s^-2 log(1/(Xs))] for 0 < Xs <= c_0 | CORRECT | A | Standard Lifshitz scheme with a conditional small-ball input | High | wording "at fixed distance" |
| CT (1), coarse lower bound | Stationary state: -log N_X(s) <= C s^-2 (X + log(1/s)) | CORRECT | A | Routine | High | needs stationarity (stated) |
| CT (1), sharp lower bound | Stationary Wilson Gibbs state, connected G, faithful action: -log N_X(s) <= C s^-2 log(1/(Xs)) | CORRECT, including the imported wilson-moments §1 (2)–(3) and the extension estimate (5), both checked here | A | Real estimate; (5) is the one new idea | High; medium-high for (5) | none found |
| CT §3 last paragraph | Simply connected G: favourable box has probability >= exp[-C m^4 log(1/(Xs))] given any exterior of Q_4m | Reduction VERIFIED; input (main theorem (1) of wilson-moments.md) NOT EXAMINED | A if that theorem holds | — | Medium | rests on an unaudited import |
| CT (2), almost-sure law | Any Gibbs state, fixed X: first Dirichlet eigenvalue of [-R,R]^4 is of order sqrt(loglog R/log R) a.s. | CORRECT | A | Standard consequence | High | "eventually in R", threshold depends on X and the sample |
| Retained-law variants of all of the above | — | NOT EXAMINED | C | — | — | see "Hidden assumptions", last item |

## Statement-first notes (written before reading either proof body)

**Statement.** L f(x) = 8 f(x) − sum over the eight neighbours of the transported values;
G^Lambda = (1/8) sum_n (P^Lambda_U)^n. Quantifier order as in the table: constants first, then
X, measure, boundary, region, points, p.

**Plausibility.** p → ∞: rate → 0, bound → C r^-2, the deterministic diamagnetic bound. X → ∞ at
fixed p: rate → 0, flat limit. Rate decreasing in p, as L^p norms require. At fixed p the rate
X^-1/2 corresponds to a local loss of order 1/X per unit time, i.e. a squared holonomy defect of
order 1/X: the natural size. (My first heuristic was a Landau-level picture with mass beta^-1/4;
that is wrong for incoherent plaquette fluxes. The scalar-QED tadpole gives m^2 = c/beta. The
numerics below give m^2·beta = 0.45–0.51 for U(1) and lambda_1·beta ≈ 4 for the SU(2) adjoint.)

**What I expected to be the crux.** "Hessian of log density >= −CX" alone does not give
anti-concentration. I worked out three naive routes and why each fails:

1. *sup of density × volume of the sublevel set.* Semi-convexity plus normalisation gives
   sup w <= C X^(k/2) on a k-dimensional fibre. The zero set of any reasonable B_z is positive
   dimensional (SU(2) adjoint: all holonomies on one maximal torus, dimension 2 + J inside 3J), so
   vol{B <= eps} ~ eps^(codim/2) with codim < k, and the product X^(k/2) eps^(codim/2) is not a
   function of X·eps. This route loses a power of X and would destroy the X^-1/2 rate.
2. *One fixed shift direction per edge.* For SU(2) with fixed non-commuting A_1, A_2 of equal norm there are
   H_1 = H_2^-1 with Ad(H_2^-1)A_2 = −A_1, and then e^{tA_1}H_1 = (e^{tA_2}H_2)^-1 for all t: the two
   adjoint rotations share an axis along the whole curve. So fixed directions cannot work.
3. *Net over the unit sphere of directions at scale sqrt(eps).* Costs eps^-(2d−1)/2 points against
   (X eps)^(J/2), leaving a stray power X^(d−1/2).

So the proof needs: a comparison that never uses a sup of the density, random shift directions,
and a net whose cardinality does not see X. It has all three (steps G6–G12).

**Expected mechanism for (1).** Bound ‖G‖ by a scalar sub-Markov chain with killing at sites
where the return kernel loses norm; Minkowski puts the p-th root on each path, so a killed site
costs (1+p/X)^(−c'/p): an effective killing rate lambda = c log(1+p/X)/p per newly visited site;
in four dimensions the range of the walk grows linearly, so the mass is sqrt(lambda). This is
what the proof does. My consistency check of the three p-regimes against the tail theorem is in
item (b) below.

**Tail theorem.** Expected Neumann bracketing at side s^-1/2 plus the same small-ball bound for
the upper bound on N; a nearly flat box for the lower bound. Two points I expected to fail:
(i) with an arbitrary exterior and X as large as c_0/s ~ m^2, a frustrated boundary layer costs
up to X·m^3 >> m^4 log(1/(Xs)); (ii) Borel–Cantelli in the "there is a flat box" direction
without mixing. (i) is handled by a good-boundary event (needs stationarity, or an import);
(ii) is handled by a conditional lower bound uniform in the exterior.

## Step ledger — `ym/proofs/covariant-green.md`

Notation: d = dim_C rho, g = dim G, M(b0) = 8^b0 P_0^b0(0,0) = number of closed b0-step walks.

| # | Line / claim | Status | Derivation or reason |
| --- | --- | --- | --- |
| G0 | l.6, L = D*D = 8(I − P_U) | VERIFIED | (D_i* g)(x) = rho(U_i(x−i))* g(x−i) − g(x). Sum over i of D_i* D_i f(x) = sum_i [2f(x) − rho(U_i(x−i))* f(x−i) − rho(U_i(x)) f(x+i)] = 8f − 8P_U f. P_U self-adjoint, ‖P_U‖ <= 1, so 0 <= L <= 16. |
| G1 | l.8, full-grid kernel exists | VERIFIED | ‖P_U^n(x,y)‖ <= P_0^n(x,y) (unitary factors, triangle inequality); sum_n P_0^n(x,y) < ∞ in four dimensions. |
| G2 | (2) for Wilson | VERIFIED | Conditional density of finitely many free links is exp(beta sum_p Re tr U_p)/Z over plaquettes touching them, Z constant in those links. Along U_e → e^{sA_e}U_e each plaquette is a product with at most four inserted exponentials; second derivative bounded by C (sum_{e in p} |A_e|)^2 <= 4C sum_{e in p}|A_e|^2; each link is in six plaquettes. Two-sided, valid at every starting point, hence along the whole curve. No lower bound on X needed here. |
| G3 | l.33, loops and private edges | VERIFIED | Loop i: i steps along e_1, the plaquette in the 2–3 plane at z + i e_1, back. Length 2i+4 <= 2J+4. Private edge: (z+ie_1 → z+ie_1+e_2), first edge of the plaquette, in no other loop of z (other plaquettes sit at other stem positions; stems are direction-1 edges). |
| G4 | "each holonomy becomes e^{hA'_i}H_i, A'_i same law" | VERIFIED | H_i = S_i U_{e_i} R_i S_i^-1 with S_i, R_i free of private edges. U_{e_i} → e^{hA_i}U_{e_i} gives e^{h Ad(S_i)A_i} H_i. Ad(S_i) is an isometry of the invariant inner product, S_i is frozen, so the A'_i are independent and uniform on the unit ball. |
| G5 | "for each unit w, max_{abs A = 1} abs(d rho(A) w) >= c" | VERIFIED | If d rho(A)w = 0 for all A then rho(exp A)w = w, and exp(g) generates the identity component = G (connectedness), so w is invariant: excluded. Continuity on the compact unit sphere gives c > 0. This is the only use of "connected" and of "no invariant vector". |
| G6 | "chance of abs((rho(e^{hA'}H_i) − I)v) <= C_1 b h is at most C_2 b" | VERIFIED | w = rho(H_i)v, A_0 a maximiser in G5, n = d rho(A_0)w/abs(...). phi(A) = Re⟨n, rho(e^{hA})w − v⟩. d/dt phi(A + tA_0) = Re⟨n, rho(e^{hA}) d rho(h A_0 + O(h^2)) w⟩ = h abs(d rho(A_0)w) + O(h^2) >= ch/2 for all A in the unit ball once h <= h_0/sqrt 2 is small. On each line parallel to A_0 the set {abs(phi) <= C_1 b h} is an interval of length <= 4C_1 b/c. Fubini: probability <= C_2 b. |
| G7 | "the unperturbed tuple satisfies abs((rho(H_i) − I)v) <= Ch" | VERIFIED | Bad perturbed event: sum_i abs((rho(e^{hA'_i}H_i) − I)v)^2 <= b^2/X = b^2 h^2/h_0^2, so each term <= bh/h_0; and abs(rho(e^{hA'})rho(H)v − rho(H)v) <= C_rho h. Sum: (1/h_0 + C_rho) h. |
| G8 | net in the norm N(v) = abs(v) + h^-1 max_i abs((rho(H_i) − I)v), cardinality (C/b)^(2d) | VERIFIED | N is a norm on R^(2d). The eligible set lies in the N-ball of radius R_0 = 1 + 1/h_0 + C_rho. A maximal b-separated subset has at most (1 + 2R_0/b)^(2d) points (disjoint b/2-balls inside the (R_0 + b/2)-ball; volumes scale as radius^(2d) for any norm). No X appears. Net depends only on the frozen tuple. |
| G9 | "replacing a witness by its net point changes each perturbed residual by at most Cbh" | VERIFIED | u = v − v', N(u) <= b: abs((rho(e^{hA'}H) − I)u) <= abs((rho(e^{hA'}) − I)rho(H)u) + abs((rho(H) − I)u) <= C_rho h b + h b. So the net point has all residuals <= C_1 b h with C_1 = 1/h_0 + C_rho + 1. |
| G10 | (3) for the random shifts | VERIFIED | Union over the net, independence in i, G6: (C/b)^(2d) (C_2 b)^J = C b^(J−2d). Uniform in the frozen configuration. |
| G11 | w(U) <= C [w(e^{hA}U) + w(e^{−hA}U)]/2 | VERIFIED | g(s) = log w(e^{sA}U), g'' >= −K, K = C X J. Taylor with integral remainder: g(±h) >= g(0) ± h g'(0) − K h^2/2. Average: (g(h)+g(−h))/2 >= g(0) − K h^2/2. AM–GM: (w_+ + w_−)/2 >= sqrt(w_+ w_−) >= w(U) exp(−C J h_0^2/2). Needs w > 0 (true for Wilson) and nothing else: no upper Hessian bound, no sup of w. |
| G12 | (3) for the conditional law | VERIFIED | Multiply by the bad indicator, integrate dU dmu(A), substitute U' = e^{±hA}U (Haar invariance), use A → −A symmetry: P(bad given rest) <= C ∫ w(U') P_A(e^{hA}U' bad) dU' <= C b^(J−2d). |
| G13 | passage to local limits | VERIFIED for bare DLR states (nothing to pass: the conditional law of the private edges given all other links is the finite specification). Not examined for retained limits. |
| G14 | "disjoint loop neighbourhoods can be charged successively" | VERIFIED | For packed sites z_1..z_k, B_{z_i} (i ≠ j) is measurable with respect to links off the private edges of z_j. E[prod f_i] = E[prod_{i≠j} f_i · E(f_j given those links)] <= sup E(f_j given ...) · E[prod_{i≠j} f_i]. Any order. |
| G15 | ‖(P^Lambda_U)^b0(z,w)‖ <= P_0^b0(z,w) | VERIFIED | as G1; killed paths only remove terms. |
| G16 | (4) | VERIFIED | All return paths present: M = (P^Lambda_U)^b0(z,z)/P_0^b0(z,z) is the average of rho(hol) over the M(b0) return paths; self-adjoint by reversal; M = sum_y K_y K_y* with K_y = (P^Lambda_U)^(b0/2)(z,y), so M >= 0 and ‖M‖ = max_v ⟨v,Mv⟩ = 1 − min_v avg (1/2)abs(rho(hol)v − v)^2. The J padded loops and their reverses are 2J distinct paths, so the deficit is >= B_z/M(b0) (the text's argument gives B_z/(2M(b0)); either is fine). Missing path: norm <= P_0^b0(z,z) − 8^-b0. |
| G17 | constant c in (4) | MINOR PRESENTATION ISSUE | "c can be chosen to keep 1 − cB_z >= 1/2" must also include c <= 1/(4J·M(b0)) for the missing-path sentence, or one uses the stated fallback B_z := 1 with c <= 1/M(b0). Harmless. |
| G18 | boundary layer convention | VERIFIED | If all b0-step return paths from z stay in Lambda, every site within l^1 distance J+4 of z is in Lambda. Loop vertices are within J+2 of z, so all their neighbours are in Lambda ⊂ box: no loop edge is a tangential boundary link. Hence "private edge prescribed" implies "a return path is missing", where B_z := 1. |
| G19 | conditional p-th moment <= (1+p/X)^(−c') | VERIFIED | (1 − cB)^p <= e^{−cpB}. Large p/X: E e^{−cpB} = ∫ cp e^{−cpt} P(B <= t) dt <= C Gamma(1+alpha)(X/(cp))^alpha + e^{−cp/X}, alpha = (J−2d)/2. Bounded p/X: (3) with small b gives P(B >= c_0/X) >= 1/2, so E <= 1 − (1/2)(1 − e^{−c c_0 p/X}) <= (1+p/X)^(−c'). Deterministic B = 1: (1−c)^p <= (1+p/2)^(−c') for small c'. |
| G20 | packing has size >= c N_l; (5) | VERIFIED | Conflict graph of loop neighbourhoods has bounded degree; greedy. One factor per packed site, G14, G19, p-th root: weight exp(−c' c N_l log(1+p/X)/p). lambda <= c_1/X <= 1. Packing is a function of the free skeleton only. |
| G21 | (6) | VERIFIED | (P^Lambda_U)^(b0 l + i)(x,y) = sum over skeletons of products of b0-blocks times an i-step remainder. Norm submultiplicative; diagonal blocks get (4); Minkowski in L^p over skeletons with positive weights; skeletons leaving Lambda contribute zero and may be added. G = (1/8) sum_n. |
| G22 | §3 levels and attempts | VERIFIED | Bands [(4j+1)L, (4j+3)L] disjoint. Overshoot <= b0. An attempt ends (exit or H steps) at a sampled position < level + L + b0 < next level for L > 2b0, so attempts are nested in order and each reward is measurable at the next start. |
| G23 | ">= c'H distinct return sites with probability >= 3/4" | VERIFIED | Hold indicators i.i.d. Bernoulli(P_0^b0(0,0)): Chebyshev gives >= cH holds with probability >= 7/8 for H large. E sum_z n_z^2 = sum_{k,k'} P(Z_k = Z_k') <= H(1 + 2 sum_{i>=1} P_0(S_{b0 i} = 0)) <= CH (transience); Markov: <= 8CH with probability >= 7/8. Cauchy–Schwarz: #sites >= (sum m_z)^2 / sum n_z^2. |
| G24 | exit probability <= CH/(L − b0)^2 | VERIFIED | First coordinate of the sampled walk is a martingale with increment variance b0/4; Kolmogorov/Doob. With H = c_2 L^2, c_2 small: <= 1/4. Net success probability >= 1/2. |
| G25 | q < 1 and e^{−cr/L} | VERIFIED | E[e^{−lambda·reward} given start] <= 1/2 + (1/2)e^{−c_3 lambda L^2} <= 1/2 + (1/2)e^{−c_3 A^2}. About r/(8L) levels below x_1 + r/2, all finished before the first sampled crossing T of x_1 + 3r/4 when r >= 16L. Strong Markov. |
| G26 | "must reach the crossing by time l"; remainder C(1+r)^-2 | VERIFIED | S_{b0 l + i} = y, i < b0, forces the sampled coordinate at time l above x_1 + r − b0 > x_1 + 3r/4. After T: sum over all later n of P_0^n(Z_T, y) = 8 G_0(Z_T, y) <= C r^-2 because Z_T is at distance >= r/4 − b0 from y. The exponential and the r^-2 come from disjoint parts of the trajectory. No interpolation, no Cauchy–Schwarz, no halving of the rate. |
| G27 | r < 16L | VERIFIED | r sqrt(lambda) <= 16(A+1): the exponential is a constant. |
| G28 | §4 projection | VERIFIED | D(L+t)^-1 D* = DD*(DD*+t)^-1 → 1_{(0,∞)}(DD*) strongly; (L+t)^-1(x,y) → G_U(x,y) by dominated convergence of the walk series; each entry of D G D* is four Green entries with unitary factors at points within one step, and sqrt(lambda) <= 1 absorbs the shift. |
| G29 | l.108, "second audit verifies a uniform upper length C(sqrt X + (p/log(2+p/X^2))^(1/4))" | NOT EXAMINED | Lives only in review files, which I did not read. A tube heuristic (item (b)) says this is the expected true order. |
| G30 | retained-law half of §1 (mixture kernel, schedule bound) | NOT EXAMINED | class C. |

## Step ledger — `ym/proofs/covariant-tail.md`

| # | Line / claim | Status | Derivation or reason |
| --- | --- | --- | --- |
| T1 | f = abs(u) has no more energy | VERIFIED | abs(abs(rho(U)u(y)) − abs(u(x))) <= abs(rho(U)u(y) − u(x)), rho unitary. |
| T2 | sum_Q (f − mean)^2 <= C n^2 s | VERIFIED | Neumann gap of the n-point path is 4 sin^2(pi/2n) >= 4/n^2; product structure; energy <= 2s. |
| T3 | three quarters of vertices have abs(u) >= 1/(2 sqrt V) | VERIFIED | V·mean^2 >= 1 − Cb^2. A site below 1/(2 sqrt V) contributes >= (sqrt(1−Cb^2) − 1/2)^2/V to the variance, so at most Cb^2 V/0.16 such sites. |
| T4 | sum_z B_z abs(u(z))^2 <= C s | VERIFIED, constant made explicit | (rho(H_i) − I)u(z) telescopes into the edge differences along the loop (stem edges twice); square <= length × sum. Summing over z, i: each direction-1 edge is charged sum_{i<=J} 2i(2i+4) times. C_J = 340 for J = 5, 1500 for J = 9. Numerically the ratio is 3–6 (scripts). |
| T5 | a fixed fraction of sites have B_z <= C_1 s | VERIFIED | >= 3V/4 − O(V/n) interior sites with abs(u)^2 >= 1/(4V); among them at most 4C·V/C_1 have B_z > C_1 s. |
| T6 | (3), 2^V against [C(Xs)^alpha]^(cV) | VERIFIED | Union over deterministic packed subsets (at most 2^V), then G14 with b^2 = C_1 X s <= 1. Exponent V[log 2 + c log C − c·alpha·log(1/(C_1 X s))] <= −(c·alpha/2) V log(1/(Xs)) as soon as Xs <= c_0, for every such Xs. alpha = (J−2d)/2 does not depend on X. V >= b^4/(16 s^2). |
| T7 | "one can condition on all edges outside Q" | VERIFIED | all private edges used are inside Q; (3) of CG is conditional on everything else. |
| T8 | pointwise bound via P = 1 − L/16 | VERIFIED | 0 <= P <= 1. 1_[0,s](L) <= (1 − s/16)^-h P^h by spectral calculus (P^h >= 0 everywhere). Diagonal of P^h is unchanged by Dirichlet restriction to a cube containing the ball of radius h. Form inequality L_K^Dir >= direct sum of tile Neumann forms (drop nonnegative edge terms; valid for matrix-valued sections because each edge term is a nonnegative form). So d^-1 tr P_K^h(0,0) <= (1 − s/8)^h unless a tile fails. |
| T9 | arithmetic with h = ceil(eta A/s) | VERIFIED | (1−s/16)^-h <= e^{hs/15}; first term <= e^{−eta A/16}; second <= C(h+2n)^4 e^{−cA + eta A/15 + 1}; log(h+2n) <= C(1 + log(1/s)) and A >= s^-2 log(1/c_0), so the polynomial is absorbed uniformly, also along Xs = c_0, X → ∞. |
| T10 | Rayleigh quotient <= s/2 on the favourable event | VERIFIED | u = phi·psi, psi parallel for the pure gauge, phi first Dirichlet mode. abs(rho(U_e)u(y) − u(x))^2 <= 2 abs(phi(y)−phi(x))^2 + 2 phi(x)^2 (C delta)^2 s; boundary edges only see phi. Total <= 2·8(1 − cos(pi/(2m+2))) + 8 C^2 delta^2 s. |
| T11 | (4) | VERIFIED | ⟨u, L u⟩ <= s/2 gives ⟨u, 1_(s,∞)(L) u⟩ <= 1/2; ⟨u, E_s u⟩ <= tr(1_Q E_s 1_Q). |
| T12 | "costs only 2d·abs(Q_m)" | VERIFIED | stationarity: E tr E_s(x,x) = d N_X(s) for every x. This is the only place stationarity is used for the coarse bound. |
| T13 | conditional density >= e^{−CXa}; coarse cost C m^4 (X + log(1/s)) | VERIFIED | oscillation of beta·(action touching a links) <= CXa; Haar ball of radius delta sqrt(s) has volume >= c (delta^2 s)^(g/2). Uniform in the exterior. |
| T14 | extension estimate (5) | VERIFIED (proof) and tested numerically | F_z maps Q_2m into itself (convexity), is 3.5-Lipschitz in max norm; W = 1 on the core, W = U on tangential boundary links (theta = 1 there). New face holonomy = U-holonomy of a closed lattice loop of bounded length inside its coordinate hull = product of boundedly many conjugated old plaquettes; chord subadditive and conjugation invariant. Multiplicity: theta <= 1/2: the coefficient of z is >= 1/2, so P_z(F_z(x) within K of a point) <= C m^-4, and there are O(m^4) such x; theta, theta' >= 1/2: I re-derived abs(theta − theta') <= abs(Delta F)/m and abs(x − x') <= 12 abs(Delta F). Averaging over z gives a good centre. No hypothesis on pi_1(G). Numerics: mean over centres of E(W)/E(U) between 0.6 and 13 for m = 3..8, not growing with m, while a single bad centre costs up to 425. |
| T15 | mean energy per site <= C/X in a stationary state | VERIFIED, including the import | wilson-moments §1: free links 4m(m−1)^3, forest (m−1)^4, h remaining; upper bound Z_Q(b) <= (C b^-g/2)^h by integrating each remaining link against one retained plaquette in an order that is triangular (checked by hand and by `r2_forest.py`, m = 2..6, with a negative control); lower bound e^{−b a(Q)}(c b^-g/2)^h from a ball of radius b^-1/2 around a minimiser. Markov on Z(beta/2)/Z(beta): P(beta(E − 2a) > Cm^4 + v) <= e^{−v/2} (uses beta/2 >= 1). Hence E[E(Q) given boundary] <= 2a(Q) + C l^4/X, a(Q) <= C l^3 (all free links = 1). Divide by l^4, l → ∞. |
| T16 | good boundary with probability >= 1/2 | VERIFIED | Markov on the actual filling; event is a closed condition on the boundary. |
| T17 | gauge fixing, h = 4l(l−1)^3 − (l−1)^4 | VERIFIED | favourable event and e^{−XS} are invariant under interior gauge transformations; forest integrates to one. |
| T18 | (6) | VERIFIED | Numerator: on the product of balls, X·S <= 2X·S(W) + C X h delta^2 s <= C m^4, volume (c s^{g/2})^h. Denominator <= (C X^-g/2)^h for every boundary (T15). Ratio e^{−Cm^4}(c' (Xs)^{g/2})^h >= exp[−C m^4 log(1/(Xs))] since log(1/(Xs)) >= log(1/c_0) > 0 and h ≈ 768 m^4. The powers of X cancel because numerator and denominator count the same h gauge-fixed links. |
| T19 | simply connected, arbitrary exterior | reduction VERIFIED, input UNVERIFIED | needs E[face energy given exterior] <= C(m^-4 + 1/X), the p = 2 case of wilson-moments (1), whose proof (§§2–4, with imports from wilson-filling.md and wilson-curvature.md) I did not audit. m^-4 <= s^2/B^4 <= C/X is correct. |
| T20 | (7) | VERIFIED | first: union over at most C R^4 tiles. Second: successive conditional trials with the coarse bound, (1 − q)^M <= e^{−qM}. No independence used. |
| T21 | almost-sure law (2) | VERIFIED | s = D sqrt(loglog R/log R): A and A_* are both (log R/(2D^2))(1 + o(1)) at fixed X. First bound summable on dyadic R if c/(2D^2) > 4; second is exp(−R^eps) if C/(2D^2) < 4. Both directions use the first Borel–Cantelli lemma only; monotonicity of the Dirichlet eigenvalue in R interpolates. |
| T22 | no zero eigenvector | VERIFIED | L u = 0 implies D u = 0, so abs(u) is constant on the connected grid. |
| T23 | §5 retained transfer | NOT EXAMINED | class C; its primary source is a review file. |

## Answers to the assigned focus items

**(a) Density input and small ball.** (2) is elementary for Wilson (G2). A lower Hessian bound
gives anti-concentration together with exactly three further ingredients, all present:
(i) *Haar invariance of the reference measure*, which turns the pointwise inequality
w(U) <= C·mean of w at the two shifted points (G11) into "the conditional law is dominated by C
times its own smoothing at scale h = h_0 X^-1/2" (G12); (ii) *a uniform infinitesimal
non-invariance* inf_w max_A abs(d rho(A)w) > 0 (G5), which is where "connected" and "no invariant
vector" enter and nowhere else; (iii) *one private edge per loop with independent shift
directions and J > 2d*, so the union over directions, taken with a net in the X-scaled norm
(G8), is beaten: exponent alpha = (J − 2 dim_C rho)/2 in the variable X·t, independent of X.
The functional is B_z = min over unit v of sum_{i<=J} abs((rho(H_i) − I)v)^2. Uniformity in the
conditioning holds because the geometric estimate is for a frozen configuration and the density
comparison needs only (2). Adversarial exteriors: if all neighbours are the identity at huge X
the conditional law concentrates at scale X^-1/2 around a point with B_z = 0, and the claim
P(B_z <= b^2/X) <= C b^(J−2d) is a statement at exactly that scale. Tested (script S5) with a flat
exterior and with a frustrated exterior whose conditional mode has all H_i equal to one common
non-trivial rotation: P(B_z <= b^2/beta given exterior) is constant in beta from 4 to 4096.
Cases: U(1) charge q (d rho = iq ≠ 0; zeros of B_z at q-th roots of unity are harmless because
the argument is local at scale h); SU(2) adjoint (one rotation always has an axis, B_z ≡ 0 for
J = 1, confirmed numerically to 1e-16, which is why the minimum over v sits outside the
probability and J must exceed 2d); representations trivial on the centre or on a normal
subgroup (covered: the maximising Lie direction lies outside the kernel). Disconnected groups
with rho trivial on the identity component, and finite groups, are correctly excluded.

**(b) From sites to the kernel.** The contraction is extracted inside a block of b0 = 2J+8
steps *before* any norm is taken: the diagonal block (P_U)^b0(z,z) is a positive semidefinite
average of unitaries, whose operator norm is 1 − (mean squared displacement)/2 (G16). Only then
norms, a scalar skeleton walk sampled every b0 steps, one factor per distinct self-return site
in a packed set chosen from the skeleton. Blocks are not independent and are not claimed to be;
the product bound is by successive conditioning (G14), legitimate because each kept B_z' is
measurable off the private edges of the site being integrated, and the exterior is arbitrary in
(3). p enters only through E[(1 − cB_z)^p given rest] <= (1+p/X)^(−c') and Minkowski; the p-th
root of a product over N sites is exp(−c' N log(1+p/X)/p); a walk in four dimensions killed at
rate lambda per new site has mass sqrt(lambda). Regimes: p << X gives rate c X^-1/2, independent
of p; p ~ X the same up to constants; p >> X gives sqrt(log(p/X)/p) → 0. Consistency with the
tail theorem (heuristic, not a proof): a tube of width w around the segment costs probability
exp(−C r w^3 log(w^2/X)) and gives decay e^{−r/w} per replica, so
(E‖G‖^p)^(1/p) >~ r^-2 exp[−r(C w^3 log(w^2/X)/p + 1/w)]. Optimising: rate ~ X^-1/2 for
p <~ X^2 and (log p/p)^(1/4) for larger p. The claimed rate sqrt(log(1+p/X)/p) is below both
(log(1+u) <= u; sqrt(a) <= a^(1/4) for a <= 1), so (1) is consistent with the rare flat regions
and is simply not sharp for p >> X (Minkowski forbids replicas from sharing the cost). At
p = ∞ the bound is the diamagnetic one, as it must be since flat boxes have positive probability.

**(c) Prefactor.** Not interpolation. Strong Markov at the first sampled crossing of 3r/4: the
exponential comes from the first three quarters, the factor (1+r)^-2 from the free Green
function of the remaining quarter (G26). The rate is not halved.

**(d) D G D*.** G28. Trivial corollary; prefactor stays r^-2.

**(e) Tail upper bound.** T1–T9. The entropy 2^V is beaten for all Xs <= c_0 because the
per-site probability is C(C_1 Xs)^alpha with alpha fixed; c_0 is chosen once. Neumann
bracketing is a form inequality and is valid for the covariant operator. The non-stationary
pointwise bound avoids any monotonicity of spectral projections by using P^h.

**(f) Lower bound on N.** Each of the h ≈ 768 m^4 gauge-fixed links must lie within
delta·sqrt(s) of its reference value (plaquettes may deviate by sqrt(s), not s: the field is
required to have small vector potential in sup norm, not small curvature). Conditional
probability: given an *arbitrary* exterior, only the coarse bound [c s^{g/2} e^{−CX}]^a is
proved for general G; the sharp bound e^{−Cm^4}(c (Xs)^{g/2})^h is proved given a boundary of
Q_2m that admits a filling of action <= C m^4/X, an event of probability >= 1/2 under
stationarity. The matching of exponents is real: both sides are s^-2 log(1/(Xs)) with the same
argument of the logarithm (T6, T18), for stationary bare Wilson states of any connected G with
faithful action. Hypotheses by version: upper bound on N — none beyond DLR; coarse lower
bound — stationarity; sharp lower bound — stationarity, faithful action, wilson-moments §1,
estimate (5); sharp bound given any exterior — simple connectivity and the main theorem of
wilson-moments.md (not audited). The "both laws" line of (1) does not match: X + log(1/s)
against log(1/(Xs)).

**(g) Almost-sure law.** No mixing is used or needed (T20–T21). "No low tile" is a union
bound. "Some flat box" uses a lower bound on the conditional probability of each trial given
everything outside it, so failures of earlier trials cannot help the adversary.

**(h) Numerics.** See "Scripts run". All explicit inequalities tested hold with large margins;
the order X^-1/2 of the rate at fixed p is the true order for typical fields.

## Attacks that failed

1. *Positive-dimensional zero set of B_z loses a power of X.* True for a sup-density argument;
   the proof uses the X-scaled norm net instead (G8).
2. *Fixed shift directions keep two SU(2) holonomies commuting.* True; the proof uses
   independent random directions in the whole algebra ball (G4, G6).
3. *Adversarial exterior aligning all holonomies at the mode.* Bound is at scale X^-1/2 and is
   uniform (G10–G12); numerics to beta = 4096.
4. *p → ∞ against the tail theorem.* Consistent (item (b)).
5. *Simultaneous r^-2 and exponential by interpolation.* Not how it is done (G26).
6. *Topological obstruction to a flat core for U(1) or SO(3) boundaries.* (5) charges the whole
   original filling and collapses the core to a point; nothing has to be unwound (T14).
7. *Boundary layer cost X·m^3 >> m^4 log(1/(Xs)).* Real for arbitrary exteriors; the file does
   not claim the sharp conditional bound for general G, only under stationarity or with the
   simply connected import (T16, T19).
8. *Borel–Cantelli without mixing.* Not needed (T21).

## Hidden assumptions and scope limits (none invalidates a stated result)

* DLR property: the conditional law of finitely many links given the rest is the Wilson
  specification. Automatic for Gibbs states and finite boxes.
* Dimension four enters through transience (G23) and the r^-2 Green bound.
* X >= 2 is used only to make h small, lambda <= 1 and beta/2 >= 1 (T15).
* Faithfulness of the action is used only for the sharp lower bound (chord energy vanishes
  only at the identity). The probe representation need not be faithful.
* Constants depend on rho through J > 2 dim_C rho. The gain constant in (4) is at most
  1/M(b0): 2.3e-14 for U(1) (b0 = 18), 8.5e-18 for SU(2) fundamental, 2.9e-21 for SU(2) adjoint
  (my count of closed walks; M(26) = 349019710593278412800). The certified rate is this times
  further small constants, against a measured mass of 0.67·beta^-1/2. (1) is an asymptotic
  statement about the form of the rate, numerically empty at any computable separation.
* "J > 2 dim_C rho + 2": only J > 2 dim_C rho is used in these two files.
* The letter h has three meanings (shift size, lazy-walk power, number of gauge-fixed links).
* Retained-law variants import, and I did not examine: the last blocking kernel as a positive
  mixture of products of translated single-link densities, the schedule bound
  beta_{Np,k+1} <= 4X, the order of the parent and period limits, and for the sharp tail a
  quadratic matching identity that is proved only in a review file.

## Things the project claims that the proofs do not support

1. Nothing false found in the bare Wilson claims of either file.
2. The header "independently reviewed" refers to reviews by the same model family.
3. `covariant-green.md` line 108 advertises a stronger moment length verified by a "second
   audit". It is not proved in the proof file and I did not examine it.
4. The sharp conditional bound for simply connected groups is as good as the main theorem of
   wilson-moments.md, which this track did not audit.
5. Neither result says anything about the Yang–Mills Hamiltonian; both files state this.

## Scripts run (commands and observed output)

All in `ym/external-review/fable/scripts/R2/`, system `python3` (numpy 1.26.4), each run as
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 <script> <arg>`. Evidence only.

**`r2_u1.py eig`** — U(1), periodic 8^4, exact von Mises heat bath (300 + 30 per configuration
sweeps, cold start), Lanczos. P3 = small-ball law of the paper's B_z (J = 5); P4 = telescoping
inequality T4.

```
== P1/P3/P4: periodic L=8, charge q=1, J=5 ==
explicit telescoping constant C_J = 340
beta=  2.0 <cos plaq>=0.8636  lam_min: mean=0.2847 min=0.2678 max=0.3005  lam*sqrt(beta)=0.403 lam*beta=0.569
     P4: max_cfg sum_z B_z|u|^2 / lam = 5.126  (must be <= 340)
     P3: P(B_z <= t/beta) for t=0.25,0.5,1,2,4,8,16 : 6.61e-03 2.99e-02 1.25e-01 4.01e-01 8.08e-01 9.90e-01 1.00e+00
beta=  4.0 ... lam*beta=0.621   P4 4.598   P3: 8.02e-03 3.57e-02 1.45e-01 4.38e-01 8.33e-01 9.93e-01 1.00e+00
beta=  8.0 ... lam*beta=1.384 (min 0.0946 max 0.2617)  P4 3.324   P3: 8.75e-03 3.93e-02 1.52e-01 4.44e-01 8.35e-01 9.92e-01 1.00e+00
beta= 16.0 ... lam*beta=0.698   P4 4.502   P3: 7.63e-03 3.87e-02 1.53e-01 4.51e-01 8.45e-01 9.93e-01 1.00e+00
beta= 32.0 ... lam*beta=0.634   P4 5.285   P3: 7.81e-03 3.69e-02 1.51e-01 4.54e-01 8.47e-01 9.93e-01 1.00e+00
beta= 64.0 ... lam*beta=0.781   P4 4.309   P3: 8.93e-03 3.78e-02 1.53e-01 4.54e-01 8.41e-01 9.92e-01 1.00e+00
== charge q=2 ==
beta=  2.0 lam*beta=2.007  P4 4.458  P3: 1.63e-04 8.14e-04 5.00e-03 2.92e-02 1.39e-01 4.80e-01 9.35e-01
beta=  8.0 lam*beta=1.919  P4 5.145  P3: 1.63e-04 1.38e-03 7.57e-03 3.67e-02 1.55e-01 4.62e-01 8.72e-01
beta= 32.0 lam*beta=2.665  P4 4.063  P3: 2.03e-04 1.34e-03 7.08e-03 3.50e-02 1.52e-01 4.66e-01 8.54e-01
```

(Rows abbreviated with "..." keep every number relevant here; Lanczos residuals were <= 2.4e-14.)
Reading: the law of beta·B_z does not depend on beta over a factor 32. The periodic lam_min
scatters at large beta (beta = 8 row) because the constant torus mode of the gauge field is a
flat direction and drifts; that is a torus artefact, so the mass was measured in a Dirichlet box.

**`r2_u1.py green`** then **`r2_fit_mass.py`** — Dirichlet box of side 15 inside a periodic 16^4
lattice, 10 configurations × 4 translated sources per beta, CG; ratio of (E|G_U|^p)^(1/p) to the
free box kernel on the axes; then m^2 by matching the free massive kernel in the same box.

```
free box kernel G0(0, r e_1), r=0..6: 0.15466 0.02966 0.00797 0.00301 0.00144 0.00077 0.00041
beta=  2.0  max over sites of |G_U|-G_0 = -5.13e-07
     p=1: ratio r=0..6: 0.9813 0.9037 0.7405 0.5438 0.3833 0.2762 0.2105
     p=8: ratio r=0..6: 0.9813 0.9042 0.7427 0.5474 0.3875 0.2794 0.2132
beta=  4.0  max |G_U|-G_0 = -4.20e-07   p=1: 0.9893 0.9447 0.8427 0.7088 0.5864 0.4944 0.4308
beta=  8.0  max |G_U|-G_0 = -2.92e-07   p=1: 0.9940 0.9690 0.9096 0.8268 0.7469 0.6828 0.6363
beta= 16.0  max |G_U|-G_0 = -1.76e-07   p=1: 0.9967 0.9831 0.9505 0.9039 0.8575 0.8191 0.7905
beta= 32.0  max |G_U|-G_0 = -9.75e-08   p=1: 0.9983 0.9911 0.9738 0.9488 0.9238 0.9025 0.8863
beta= 64.0  max |G_U|-G_0 = -5.26e-08   p=1: 0.9991 0.9955 0.9865 0.9737 0.9605 0.9492 0.9408

beta   m^2 matched at r=3   r=6    m^2*beta(r=6)   m(r=6)   m*sqrt(beta)   max|model-meas| r=1..6
  2.0   0.22112            0.25711  0.514           0.5071   0.717          0.0664
  4.0   0.10592            0.11757  0.470           0.3429   0.686          0.0334
  8.0   0.05272            0.05721  0.458           0.2392   0.676          0.0171
 16.0   0.02630            0.02810  0.450           0.1676   0.671          0.0083
 32.0   0.01321            0.01399  0.448           0.1183   0.669          0.0041
 64.0   0.00657            0.00696  0.445           0.0834   0.667          0.0021
```

Reading: |G_U| <= G_0 at every site of every sample (the maximum of the difference is negative).
The kernel is screened with m ≈ 0.67·beta^-1/2 over a factor 32 in beta; the lattice tadpole
estimate 3 × 0.155/beta = 0.465/beta agrees. (The script also prints a slope "m_eff" of the
log-ratio; in this box m·r is not large and that slope scales like m^2, so I do not quote it.)
Moments p = 1..8 coincide to three digits: the p-dependence of the rate is a rare-event effect
and is not accessible at these sizes.

**`r2_su2.py chain`** — exact conditional law of the J private edges, all other links frozen,
20000 replicas, heat bath. "flat": exterior identity. "aligned": frustrated exterior whose
conditional mode has every H_i equal to one non-trivial rotation about a common axis.

```
S0 self-test: quaternion product err 2.8e-17, adjoint formula err 1.1e-16, homomorphism err 2.2e-16
scenario=flat     J=3, b^2 = (0.5, 1, 2, 4, 8, 16)
   beta=     4.0  1.414e-01 3.837e-01 7.501e-01 9.727e-01 1.000e+00 1.000e+00   median(B)*beta=1.257
   beta=    64.0  1.353e-01 3.710e-01 7.319e-01 9.661e-01 9.996e-01 1.000e+00   median(B)*beta=1.297
   beta=  4096.0  1.399e-01 3.724e-01 7.322e-01 9.671e-01 9.997e-01 1.000e+00   median(B)*beta=1.285
scenario=aligned  J=3
   beta=     4.0  6.300e-02 1.948e-01 4.811e-01 8.403e-01 9.922e-01 1.000e+00   median(B)*beta=2.072
   beta=    64.0  5.910e-02 1.814e-01 4.587e-01 8.136e-01 9.847e-01 1.000e+00   median(B)*beta=2.166
   beta=  4096.0  5.815e-02 1.779e-01 4.526e-01 8.120e-01 9.839e-01 9.999e-01   median(B)*beta=2.182
scenario=flat     J=9
   beta=     4.0  0.000e+00 0.000e+00 4.500e-04 5.380e-02 5.981e-01 9.970e-01   median(B)*beta=7.371
   beta=  4096.0  0.000e+00 0.000e+00 9.000e-04 4.750e-02 5.485e-01 9.920e-01   median(B)*beta=7.667
scenario=aligned  J=9
   beta=     4.0  0.000e+00 0.000e+00 2.500e-04 1.070e-02 2.369e-01 9.022e-01   median(B)*beta=10.426
   beta=  4096.0  0.000e+00 0.000e+00 2.500e-04 9.000e-03 2.036e-01 8.601e-01   median(B)*beta=11.003
```

(Intermediate beta = 16, 256, 1024 rows omitted; they lie between the rows shown.) Columns are
P(B_z <= b^2/beta given exterior). No dependence on beta over three decades in either scenario.

**`r2_su2.py ret`** — inequality (4) with explicit constant, 8^b0 (P_0^b0(z,z) − ‖P_U^b0(z,z)‖) >= B_z,
SU(2) adjoint, periodic 8^4, beta = 4. The script prints one line per site; the two lines below
summarise the six sites of each run by their ranges.

```
J=1, b0=10:  P0^10(z,z)=7.395864e-03  ||P_U^10(z,z)|| between 3.31e-03 and 4.08e-03  8^b0*deficit ~ 4e+06  B_z ~ 1e-17  ok=True (6 sites)
J=2, b0=12:  P0^12(z,z)=5.211074e-03  ||P_U^12(z,z)|| between 1.88e-03 and 2.17e-03  8^b0*deficit ~ 2.2e+08  B_z between 0.098 and 1.32  ok=True (6 sites)
```

Reading: (4) holds; the true loss on a return block is about one half, nine orders of magnitude
more than the proof keeps. With J = 1 the adjoint B_z vanishes identically.

**`r2_su2.py lat`** — SU(2) heat bath on a periodic 12×6^3 lattice, adjoint probe.

```
beta=  2.5 <a0 plaq>=0.6526 lam_min mean=1.7676 lam*beta=4.419
     J=3: max ratio sum B|u|^2/lam = 0.977 (<= 104);  P(B_z<=t/beta), t=0.5,1,2,4,8,16,32: 1.89e-02 6.74e-02 2.04e-01 5.19e-01 9.13e-01 1.00e+00 1.00e+00
     J=9: max ratio = 4.759 (<= 1500);  0.00e+00 0.00e+00 0.00e+00 0.00e+00 4.34e-03 2.24e-01 9.80e-01
beta=  4.0 lam*beta=4.100   J=3: 1.083; 1.89e-02 6.99e-02 2.16e-01 5.37e-01 8.94e-01 9.99e-01 1.00e+00   J=9: 5.310; ... 4.82e-05 6.08e-03 2.18e-01 9.46e-01
beta=  8.0 lam*beta=3.900   J=3: 1.158; 2.22e-02 7.66e-02 2.17e-01 5.35e-01 8.82e-01 9.96e-01 1.00e+00   J=9: 5.775; ... 0.00e+00 6.66e-03 2.04e-01 9.08e-01
beta= 16.0 lam*beta=3.877   J=3: 1.185; 2.13e-02 7.30e-02 2.26e-01 5.39e-01 8.78e-01 9.94e-01 1.00e+00   J=9: 6.061; ... 4.82e-05 7.62e-03 2.04e-01 8.91e-01
beta= 32.0 lam*beta=4.062   J=3: 1.134; 2.19e-02 7.34e-02 2.26e-01 5.42e-01 8.82e-01 9.95e-01 1.00e+00   J=9: 5.810; ... 9.65e-05 8.58e-03 2.01e-01 8.98e-01
```

**`r2_extension.py`** — estimate (5) for U(1), box [-2m,2m]^4, 24 random centres per field.

```
m  field          E(U)        mean_z E(W)/E(U)   min_z    max_z    core|W|max  bdry|W-U|max
3  iid             23947.909       0.997          0.979     1.013   0.0e+00     5.6e-16
3  core-centre        80.336       8.973          6.148    13.482   0.0e+00     0.0e+00
3  one-link            2.758       7.208          0.000    63.000   [z = defect site: ratio 63.0]
4  core-centre        81.966       8.365          3.729    15.991
4  one-link            2.758       4.861          0.000   117.000   [z = defect site: ratio 117.0]
6  core-centre        80.543      10.122          5.975    16.784
6  one-link            2.758       7.972          0.000   234.000   [z = defect site: ratio 234.0]
8  iid           1101595.695       0.981          0.974     0.992   0.0e+00     9.4e-16
8  core-centre        90.394       9.754          3.165    28.651
8  shell          110900.357       1.451          1.326     1.558
8  boundary       404415.264       0.750          0.747     0.753
8  one-link            2.758       7.042          0.000   425.000   [z = defect site: ratio 425.0]
8  uniform-flux      223.020       3.232          3.148     3.349
exact average over all 625 centres z, m=4, single excited link at p:
   p=(0,0,0,0): mean 12.888, max 124.0     p=(1,0,0,0): mean 12.571, max 133.0    p=(2,2,2,2): mean 3.782, max 90.0
   p=(4,0,0,0): mean 4.000, max 4.0        p=(5,1,0,0): mean 2.776, max 4.0       p=(7,0,0,0): mean 1.960, max 4.0
```

(24 rows in the full output; the eleven rows not shown have mean ratios between 0.6 and 3.3.
For "one-link" the forced worst centre is excluded from the mean.) The core is exactly flat and the
boundary exactly preserved in every case. The mean over centres is bounded in m; a single
centre can cost about 6 m^2. (5) is an existence statement for a good centre, as proved.

**`r2_forest.py`** — combinatorics of the integration order in wilson-moments §1.

```
m=2: free=8 forest=1 h=7 retained faces distinct; violations in stated order = 0; negative control (reversed order) violations = 0
m=3: free=96 forest=16 h=80 ...; violations in stated order = 0; negative control violations = 36
m=4: free=432 forest=81 h=351 ...; violations = 0; negative control = 216
m=5: free=1280 forest=256 h=1024 ...; violations = 0; negative control = 720
m=6: free=3000 forest=625 h=2375 ...; violations = 0; negative control = 1800
ALL OK
```

## Comparison with the first referee (M6) and the internal audits — read last

**Verdicts.** No disagreement. M6 reports CORRECT for the bare kernel bound, the projection, the
three tail bounds and the almost-sure law, and "reduction correct, import not examined" for the
simply connected conditional bound. I reach the same verdicts independently, with the proof
re-derived line by line before reading M6. I was not able to turn any of the eight attacks above
into an error.

**Things M6 has that I confirm.** The constant slip in (4) (my G17). The "at fixed distance"
wording. The size of the constants: my closed-walk counts reproduce M6's M(18) = 4.271e13 and
M(26) = 3.490e20. The true order X^-1/2: M6 measures beta·lambda_1 = 0.46–0.52 for U(1) on
periodic lattices and 3.72–4.2 for the SU(2) adjoint; I get m^2·beta = 0.445–0.514 in a
Dirichlet box and lambda_1·beta = 3.9–4.4. M6's remark that the sharp conditional bound follows
from wilson-moments §1 alone when X <= c s^-1/2 is correct (a(Q_4m) <= C m^3 <= C m^4/X there).

**Small differences.** (i) M6 and the internal audit bound the return deficit by B_z/(2M); with
the reversed loops it is B_z/M. Immaterial. (ii) M6 quotes periodic lambda_1; my periodic U(1)
runs show the torus zero-mode drift at large beta, so I rely on the Dirichlet-box mass. The
numbers agree anyway. (iii) M6 checked `covariant-screening.md` §§3–5 (the stronger moment
length); I did not read it and give no opinion.

**Things I add.** The statement-first analysis of why three natural routes to the small-ball
bound fail and which sentence of the proof avoids each; the conditional-chain test of
beta-uniformity under adversarial exteriors up to beta = 4096; an explicit constant in T4; a
direct numerical test of (4); exact averaging over all centres for several defect positions in
(5); an independent check of the forest integration order with a negative control; the
regime-by-regime consistency of (1) with the tail theorem.

**Internal audits.** `covariant-green-audit.md` and `covariant-tail-audit.md` check the same
chains, reach the same conclusions and had already found G17 and the "fixed distance" wording.
They are from the same model family as the proofs; M6 and this report are not. The tail audit
§5 contains two further reviewer claims (a deterministic two-sided bound on E_s(0,0) on a
favourable box; essential spectrum [0,16]) that I did not check.

## Coverage limits

* Bare Wilson only. Retained-law statements, the external construction and all Lean: not examined.
* wilson-moments.md: §1 audited; the main theorem (1), §§2–4 and its imports: not examined.
  Only T19 depends on it.
* `covariant-screening.md`, `covariant-moment-audit.md`, `reviews/covariant-tail.md`: not read.
* Standard facts taken as known: local limit and Green bounds for simple random walk on Z^4,
  Kolmogorov's maximal inequality, DLR conditioning, Laplace bound for exp(−b·chord^2) on a
  compact group with faithful action, reduction of bounded closed lattice loops to plaquettes.
* Numerics: lattices up to 16^4, 6–12 configurations per coupling, no error bars beyond sample
  scatter. They test typical behaviour and explicit deterministic inequalities. The rare-event
  content (moment dependence of the rate, the Lifshitz tail, the almost-sure law) is not
  numerically accessible and rests on the proofs alone.
* No literature search. Prior-work remarks (Brydges–Fröhlich–Seiler diamagnetic bound;
  Nakamura, Erdős, Ueki on magnetic Lifshitz tails; Kosygina–Mountford–Zerner on weak killing)
  are from memory and unverified.
