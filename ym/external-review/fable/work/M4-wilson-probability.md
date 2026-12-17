# Track M4 — probabilistic estimates for the bare 4D Wilson measure with arbitrary boundary data: independent audit

Reviewer: Claude (Fable 5.2), external track M4. Date: 17 December 2026.
Reviewed commit: `c9669cc763c3d613305dfeec9759d7e3b05e153e` (verified with `git rev-parse HEAD`; nothing outside `ym/external-review/fable/` was modified, no git state was changed).

**Files read.**

| File | How read |
| --- | --- |
| `ym/proofs/wilson-moments.md` (WM) | statement first (lines 1–11), then fully, every step re-derived |
| `ym/proofs/wilson-interior-entropy.md` (WE) | statement first (lines 1–18), then fully, every inequality and exponent re-derived |
| `ym/proofs/wilson-centered.md` (MC) | statement first (lines 1–17), then §§1–4 fully re-derived; §5 only at the level of structure and exponent arithmetic |
| `ym/reviews/wilson-centered-independent.md` | §6 after forming my own view; then §§1–3 fully (they carry the proof of the "only if" half), §§4–5 read but not re-derived line by line |
| `ym/proofs/wilson-filling.md` (WF), `ym/proofs/wilson-curvature.md` (WC) | read fully as inputs; statements taken as hypotheses, not audited (another track) |
| `ym/proofs/wilson-boundary.md` | §4 only (constant-flux necessity), fully checked |
| `ym/reviews/wilson-moments-audit.md`, `wilson-logfree-independent.md`, `wilson-interior-entropy-audit.md`, `wilson-centered-audit.md` | read fully, after my own assessment |
| `ym/reviews/wilson-centered-quantitative-audit.md` | §§1–5 fully, §6 skimmed |
| `ym/reviews/wilson-entropy-interior.md` | §§1–6 read once, not re-derived |
| `ym/reviews/wilson-entropy-range-audit.md`, `wilson-score-audit.md` | disposition paragraphs and section headers only |
| `ym/LEDGER.md` rows WM, WE, MC, WC, WF; root `STATUS.md` lines on these results | read |

Time spent: one continuous session of about an hour and three quarters wall-clock (17 December 2026, roughly 08:38–10:20 CST), of which about 55 minutes overlapped with background Monte Carlo on a shared, at times heavily loaded host.

Conventions used throughout (the project's): unit lattice Z^4, box B_n = [-n,n]^4, tangential boundary links fixed, weight exp(-beta E), E = sum over plaquettes of s(U_p), s(U) = 1 - Re tr U / d = r(U)^2/2, chord r(U) = ||1-U||_HS / sqrt(d), g = dim G, a = beta^{1/4} ("thermal scale": the n at which the classical scale n^-2 equals the thermal scale beta^-1/2).

## Summary table

| Ledger ID / result | Precise statement (1–2 lines) | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| WM (1), `wilson-moments.md` | G compact connected simply connected, faithful unitary rep. For every n >= 1, beta >= 2, p >= 2 and every tangential boundary datum on B_n: ‖M(0)‖_{L^p} <= C_G (n^-2 + sqrt(p/beta)); C_G depends only on the represented group. | **CORRECT given its inputs** (every step of the file checked; inputs WF (1), WC (4),(6),(7) taken as hypotheses) | A (no external construction); internally conditional on WF | Real estimate. The conclusion is the scaling an expert expects; the proof at arbitrary rough boundary with no log loss is not routine. | High for the argument; overall medium-high because it stands or falls with WF (1) | C_G is non-explicit and at least 2K^2 with K = K(eta) large, so the bound is informative only for n >= n_0(G); it is trivial for p >~ beta and for beta < b_0. |
| WM sharpness (thermal term), `wilson-moments.md` (8) | For any face with a free link and 0 < t <= t_*: P(r(U_P) > t) >= c exp(-C beta t^2); hence ‖r‖_p >= c min(1, sqrt(p/beta)). Any positive-dimensional group. | **CORRECT** (complete elementary proof checked) | A | Routine exercise (two-sided translation trick) | High | "sqrt(p/beta) is necessary" holds only up to min(1, ·), as it must since r <= 2. |
| WM sharpness (n^-2 term), `wilson-boundary.md` §4 | Defining SU(2), boundary = constant abelian flux with total angle eta per 12-plane: every minimiser has all 12-plaquette angles eta/(2n)^2, so no o(n^-2) offset can be uniform in beta. | **CORRECT**, with a **MINOR PRESENTATION ISSUE** | A | Elementary but neat (triangle inequality on S^3 plus convexity) | High | Written only for defining SU(2) and for 0 < eta < 1/2 (the argument works for eta <= pi); necessity is in the "beta -> infinity first at fixed n" sense. General G is covered only indirectly, by the tile-average argument of `wilson-centered-independent.md` §6. |
| WE (1), `wilson-interior-entropy.md` | m = floor(beta^{1/1000}), d(x) = m^-4 D(mu_{C_x} ‖ omega_m), D_*(r) = beta^-1 sum_{x in B_r} d(x), T = floor(min(n/16, a m^{1/16})). If n >= 32a and beta large: D_*(r) <= C (r/T)^sigma for beta^{1/5} <= r <= T, uniformly in the boundary. | **CORRECT given its inputs** (WM (1) at p = 2, WF §2 (4)); every step checked | A; internally conditional on WF, WM | Real estimate; an entropy version of Morrey/hole-filling decay. Controls exactly what it says: an average of block entropy densities, not the block laws themselves. | Medium-high | Purely asymptotic: m >= 2 already needs beta >= 10^301; sigma is a non-explicit hole-filling exponent. |
| MC (1) "if" half, `wilson-centered.md` | Simple simply connected G, n >= 32a, beta large, any spanning tree of B_j rooted at 0: d_TV(L, Gamma) <= C j^24 u^{1/3}, u = (a/T)^{sigma/4}; Gamma = linear-Stokes reading of centred Gaussian curvature with covariance P (projection onto exact 2-forms), independent orthonormal colours. | **CORRECT given its inputs** (WE (1),(4), WM (1)); §§1–4 fully checked | A; internally conditional on WF, WM, WE | Real estimate (covariant Green test + Stein interpolation + BV smoothing). Limit object correctly identified. | Medium-high | Rate is quantitatively empty: u >= beta^{-sigma/64000}; the bound never improves below that even as n -> infinity at fixed beta. "Simple" is not needed. |
| MC §5 (TV <= C j^2 w; I(A;E) + D(L(A)‖Q_j) <= C j^4 w^2) | Strengthening via corrected vector fields, Fisher information and Gaussian log-Sobolev. | **NO ERROR FOUND** (partially examined: chain-rule identity, score identity, Gaussian LSI step and exponent balance re-derived; the corrected fields Y_l, their divergence bounds and the treatment of the removed mass not checked line by line) | A (internally conditional as above) | Real estimate if correct | Medium-low | Lives in internal reviews (`wilson-centered-quantitative-audit.md` §6, `wilson-interior-entropy-audit.md` §5, `wilson-score-audit.md`); not in a proof file. |
| MC "only if" half, `wilson-centered-independent.md` §§2,3,6 | If n/a -> c in (0, infinity): liminf_beta sup over deterministic boundary data on B_n of d_TV(central square reading, Gamma) > 0; by monotonicity in n the same for bounded ratios. Rests on E_beta[E(Q) - a(Q)] = (3g/(2 beta)) m^4 + o(1) for boxes of side m ~ a. | **CORRECT given its inputs** (WM (1),(3), WF (3)); §§2, 3, 6 fully checked | A; internally conditional on WF, WM | Real estimate: a sharp free-energy asymptotic (error o(beta)) with the exact minimum subtracted, plus a clean conditioning trick | Medium-high | Existence statement: adverse data at radius n are obtained by conditioning inside a 3n-box, not exhibited. This primary claim lives in a "review" file. |

Dependency classes: nothing in this track uses the 2026 external construction; every result is class A in the brief's sense. All are, however, conditional on the project's own WF (1)/(3)/(4) (deterministic filling), which another track audits. If WF (1) fails, WM (4) fails and with it everything above except the two sharpness statements and the exact-thermal-term lemma (2) of the independent review.

Cross-reference (looked at only after my own assessment was complete, and only its summary table): the sibling external track M3 (`ym/external-review/fable/work/M3-wilson-geometry.md`) reports NO ERROR FOUND for WF (1), CORRECT given (1) for WF (2)–(3), and CORRECT for WC (1) with its ingredients (4), (6), (7). If that stands, the conditions attached to my verdicts are met to the extent a second independent reading can establish.

## Result-by-result

### WM — central plaquette moments (`ym/proofs/wilson-moments.md`)

**Statement as I understand it.** Fix G compact, connected, simply connected, with a faithful unitary representation of degree d. For each integer n >= 1, each real beta >= 2, each real p >= 2 and each assignment of the tangential boundary links of B_n (quantified last, so the bound is uniform in it), the Gibbs measure on the free links satisfies ‖M(0)‖_p <= C_G (n^-2 + sqrt(p/beta)), where M(0) is the largest chord of the six positive plaquettes based at the centre. C_G may depend on G and the representation only. No gauge fixing at the boundary, no restriction on topological sector.

**Statement-first attempt.** (Reasoned out after reading only lines 1–11 of the file and the statements and bodies of the two input files WF and WC, before opening the proof body or any internal review; transcribed into this report later in the session, without retouching what I got wrong.)

*Plausibility.* The two terms have clear meanings. sqrt(p/beta) is a sub-Gaussian fluctuation of one plaquette at inverse temperature beta. n^-2 is the scale-invariant classical bound: the 4D action is dimensionless, so "action O(1) on B_{n/2}" corresponds to curvature n^-2. For p >= beta the claim is empty (M <= 2), so the content is for p << beta.

*Where it could fail — and why I concluded it should not.*
1. Non-simply-connected groups. For U(1) with boundary data U_2 = exp(i a x_1), a = kappa/n, the real-valued flux Phi = 4 kappa n through a 12-plane can only change by 2 pi across a monopole world-line. Lowering the flux by one quantum on a set Omega of interior planes gains at most about 2 pi Phi/(4n^2) = 2 pi kappa/n per plane, while the monopole current must run along the boundary of Omega in the 34-plane and costs a fixed amount c_0 per unit length; since |boundary of Omega| >= 2|Omega|/(2n+1), unwinding does not pay when kappa < c_0/(2 pi) or so. So for small kappa the uniform flux, with central chord about kappa/n >> n^-2, should be the minimiser, and the theorem must fail for U(1). In a simply connected group the loop t -> exp(t X) closes contractibly, the 3-cells can be filled (pi_1 = 0) and 4-cells never obstruct (pi_2 = 0), so total plane flux is only defined modulo the closed geodesic and the surviving coherent curvature is O(n^-2). This matches the hypothesis exactly. (Numerical illustration below, experiment D.)
2. Instantons. In the continuum a self-dual instanton of size rho << n is the absolute minimiser for its own boundary values and has central curvature rho^-2 >> n^-2. I spent some time on this as a candidate counterexample. It is not one on the lattice: the instanton's boundary data are a pure gauge g^-1 dg of degree one up to O(rho^2/n^3), and on the lattice a pure gauge extends from the boundary sites to all interior sites with no continuity requirement, giving an exactly flat filling. The lattice minimiser is therefore a discontinuous "unwound" field with central curvature O(rho^2/n^4). The filling theorem WF is the general form of this remark.
3. Lattice dislocations / central elements (e.g. a single -1 link in SU(2)). These cost a fixed action S_0 and contribute at most exp(-c beta) to any moment. One checks (C^2 p/beta)^{p/2} >= exp(-beta S_0) for all 2 <= p <= beta once C is large, so they are compatible with the claimed sub-Gaussian bound.

*Proof sketch I arrived at.* (i) Domain Markov property reduces everything to conditional statements on sub-cubes. (ii) A partition-function ratio at two temperatures: if (c b^{-g/2})^h e^{-b a(Q)} <= Z_Q(b) <= (C b^{-g/2})^h with the *same* power h on both sides, then E exp(beta (E - 2a)/2) = e^{-beta a} Z(beta/2)/Z(beta) <= C^h, i.e. E(Q) <= 2 a(Q) + C m^4/beta with exponential tails and no log beta. (iii) Deterministic filling converts "E <= 2 a + delta on every cube" into bounded and then small action in the interior. (iv) Small action alone gives only the *average* curvature; to reach one prescribed plaquette one needs an epsilon-regularity step, and for a random field the natural form is a Schwinger–Dyson identity E[f · X E] = beta^-1 E[X f + f div X] with X built from a covariant Green function, giving E|F|^p <= (C p/beta) E|F|^{p-2} + cutoff + nonlinear terms. (v) The nonlinear term is quadratic in the curvature near the centre and needs the 2p-th moment at neighbouring sites — I expected a bootstrap in p and worried that it would not close because the main term carries K m^-2 and the quadratic term K^2 m^-2. I did not resolve this before reading; the resolution in the file is the event {E(B_{8R}) <= eta} which supplies a small factor sqrt(eta) in front of the self-referential term.

So before reading I believed the statement, had steps (i)–(iv) essentially as in the file, and had an unresolved closure problem at (v).

**Step-by-step check.**

*§1, count h and bounds (2).* Cube [0,m]^4, m >= 2. Free links of direction i: x_i in 0..m-1, transverse coordinates in 1..m-1, so 4m(m-1)^3. Forest: direction-1 links from x_1 = 0..m-2 on the (m-1)^3 interior transverse lines; these are (m-1)^4 links, one "incoming" link for each strictly interior vertex, each tree rooted at one boundary vertex, so interior gauge transformations fix them to 1 without touching the boundary. Remaining h = 4m(m-1)^3 - (m-1)^4. Correct.
Lower bound: a gauge-fixed global minimiser is a critical point of E in the remaining h links (compact manifold, no boundary), the second derivative along simultaneous geodesics is <= C sum |X_e|^2 by bounded incidence, so balls of radius b^-1/2 give e^{-b a}(c b^{-g/2})^h for b >= 1. Correct, and it needs no non-degeneracy of the Hessian.
Upper bound: I re-derived the triangular structure by hand and with an independent script (`scripts/M4/check_forest_order.py`, m = 2..6: all h retained plaquettes distinct; each integrated link occurs once in its own plaquette and in no retained plaquette still alive). Family (ii) (residual direction-1 links at x_1 = m-1, 12-plaquettes below in direction 2) is integrated first in decreasing x_2; family (i) (links of direction j != 1, 1j-plaquettes below in direction 1) then in decreasing x_1; the direction-1 sides of family (i) plaquettes start at x_1 <= m-2 and are forest or boundary links. Each integral is int exp(-b s(Y)) dY <= C b^{-g/2} by Haar invariance and faithfulness. Correct, including m = 2 (h = 7).
*(3).* P(E > s) <= e^{-beta s/2} Z(beta/2)/Z(beta) <= exp(-beta s/2 + beta a + h log(2^{g/2} C/c)); with s = 2a + (C' m^4 + v)/beta this is e^{-v/2}. Needs beta/2 >= 1: this is exactly where beta >= 2 enters. Conditional on the complement of the free links of Q the law is the Wilson law of Q, so (3) holds conditionally. Correct. The factor two is essential: with a in place of 2a one is left with e^{beta a/2}, and a can be of order m^3.

*§2, (4).* Union bound over at most C(KR+1)^5 cubes with C m^4 <= beta delta/2 (rho small after K, delta), failure probability <= C (KR)^5 e^{-beta delta/4} <= e^{-c beta} for beta >= b_0. Deterministic part: WF (1) is applied with (inner radius, width) = (S_j, S_{j+1} - S_j) and (u+1, u+1); both satisfy 1 <= w <= R as WF (1) requires (I checked w_j = ceil(floor(S/2^j)/2) >= S/2^{j+2} and the last step w = 1). The 3/4-power recursion z_j <= C(1+j) + (3/4) z_{j+1} with terminal z_J = O(log S) gives E(B_S) <= C; the linear side gives E(B_u) <= delta/(1+C) + q E(B_{4u}), whence E(B_{8R}) <= delta + C' K^-sigma. Correct. This is the **only** place simple connectivity enters (through WF (1)). Note that the cube selected by WF depends on the field; the union bound over all cubes taken beforehand is what makes this legitimate.

*§3, (5).* The vector field is U_e' = a_e U_e with a = delta_U(phi_R G), G the Dirichlet inverse of the covariant Laplacian L on B_{4R} applied to a unit source at 0. I checked:
- |a_e| <= C w(x_e), w(x) = (1+|x|)^-2, from WC (6) (diamagnetic domination by the scalar Green function);
- div A = sum of same-link derivatives because right-invariant frame fields are divergence free; the explicit transports in (delta_U v)_j(x) involve U_i(x - e_i), i != j, never U_j(x) itself, so only the implicit dependence through G contributes; d_e G = -L^-1 (d_e L) G has a source supported on the two endpoints of e of size C w(x_e), and the kernel of L^-1 is bounded, so |d_e a_e| <= C w(x_e) and |div A| <= C sum_{B_{R+1}} w <= C R^2;
- A E = <F, d_U a> exactly (first variation; sign and absence of a factor 2 checked);
- d_U delta_U v = L v + B v - delta_U d_U v, so Y - A E = <F, zeta 1_0 - L v> + <d_U F, d_U v> - <F, B v>; first term <= C R^-2 sqrt(E(B_{8R})) by WC (7), which needs no small energy; the other two are bounded by C sum_{x in B_{R+2}} w(x) M(x)^2 from WC (4) (valid globally since chords are bounded).
All three lines of (5) hold for every configuration.

*§4, closure.* A_beta = sup over p >= 2, n >= 1 and boundary of ‖M(0)‖_p/(n^-2 + sqrt(p/beta)) is finite a priori (<= sqrt(2 beta)). For a given test either the quotient is trivially bounded (beta < b_0, n < K, or p > rho beta) or R = largest dyadic integer <= min(n/K, (rho beta/p)^{1/4}) >= 1. Then:
- on D = {E(B_{8R}) <= eta}: cutoff term <= C_eta b;
- off D: |Y - A E| <= C R^2 always, contributing C R^2 e^{-c beta/p} <= C_eta sqrt(p/beta) (x^{1/2} e^{-c x} <= C x^{-1/2});
- quadratic term: for x in B_{R+2} condition on the exterior of the cube of radius floor(n/2) about x (inside B_n since K >= 32); by definition of A_beta at order 2p, ‖M(x)‖_{2p} <= 9 A_beta b. Per dyadic shell the p-norm is <= C s^-2 min(eta, s^4 A_beta^2 b^2); summing the two geometric series gives C sqrt(eta) A_beta b with C independent of eta, K, rho;
- Haar integration by parts with h(Y) = Y|Y|^{p-2} (C^1 for p >= 2): beta E[h(Y) A E] = E[h(Y) div A] + (p-1) E[|Y|^{p-2} A Y]; with Hölder, x = ‖Y‖_p satisfies x^2 <= x (C_eta b + C sqrt(eta) A_beta b + C R^2/beta) + C p/beta and R^2/beta <= b;
- on D the 6g components Y control M(0) (identity chart), off D the chord costs 2 e^{-c beta/p} <= C_eta b.
Hence A_beta <= C_eta + C_* sqrt(eta) A_beta with C_* independent of eta; choose eta first, then K, rho, b_0. Correct.

*Answers to the assigned questions on WM.*
- *"Multiplicative comparison"*: E(Q) <= 2 a(Q) + C m^4/beta + tail, from Z(beta/2)/Z(beta). Verified.
- *"Field-dependent variation integrated against the Gibbs density"*: yes, a Schwinger–Dyson / Haar integration-by-parts step with a field-dependent vector field; its divergence is non-zero and is correctly accounted for (C R^2).
- *"Moments at twice the current order"; circularity?* No circularity. The quantity bounded is a supremum over all p simultaneously, which is finite a priori for each beta, and the self-referential term carries the small factor sqrt(eta) with a coefficient that does not depend on the constants chosen after eta. The order of choices (eta, then K, then rho, b_0) is consistent.
- *Uniformity in n, beta, p, boundary*: yes. All four are inside the supremum defining A_beta, and the final bound on A_beta does not depend on beta.
- *Simple connectivity*: used only through WF (1) in §2. Without it (4) fails: see experiment D (U(1) keeps a central chord ~ kappa/n >> n^-2 after annealing from a monopole plasma) and the project's own quotient obstruction (not examined by me).

**Errors / gaps found.** None in the argument. Observations that are not errors:
- The theorem is stated for all n >= 1 but is content-free for n < K(eta) (and K >= 32, in practice much larger), for beta < b_0(eta) and for p > rho beta.
- Steps whose validity hinges on the other track: WF (1) (both the linear and the 3/4-power bound, for a field-dependent translate); WC (4) (curvature identities, used globally), WC (6) (Green bound), WC (7) (cutoff estimate, used without small energy).

**Limiting cases and counterexample attempts.**
- n = 1, 2: trivial branch (bound >= 2). For n = 1 there are 8 free links and h = 7; each central plaquette contains two fixed boundary links. Nothing breaks. My sampler reproduces beta<E> = 3h/2 = 10.5 for n = 1 and 526.5 for n = 2 with identity boundary (equipartition check, see scripts).
- beta barely above 2: trivial branch (beta < b_0).
- p ~ beta: R < 1, trivial branch; the bound is >= c > 0.
- Haar-random boundary: nothing in the proof uses smallness of the boundary action; a(Q) may be ~ m^3 and is cancelled by the factor two. Numerics below.
- Coherent abelian flux: saturates the n^-2 term (next subsection). Numerics below.
- Larger rank: constants are not uniform in rank or representation; no claim is made that they are.
- U(1) / non-simply-connected: the n^-2 law fails in the simulation, as expected (experiment D); this is numerical evidence plus a heuristic, not a proof.

**Comparison with internal reviews (read afterwards).** `wilson-moments-audit.md` verifies the same chain ((2), (3), the union bound, (5), the closure with the numeric factor 9, the order of constants) and agrees with my reading at every point; I found nothing it missed. It caught one thing I had not articulated: a single -1 link in defining SU(2) has six non-zero plaquette costs and zero projected curvature, which is why the last step must go through the chart on D rather than a global comparison of |F| with r. `wilson-logfree-independent.md` reaches the same statement by the same route (forest count, fractional action bound, one signed integration by parts) but closes the quadratic errors scale by scale (its (8)–(12)) instead of by the 2p bootstrap; I read it but did not re-derive its §4. The two internal documents and the proof share one strategy (it was suggested to the "independent" author), so they are correlated evidence; my check is independent of them.

### WM sharpness — are both scales necessary?

**Thermal term.** (8) of `wilson-moments.md`: on {r(U_P) <= t} multiply one free link of P by e^{+A} or e^{-A} with r(e^A) = 3t; the chord becomes >= 2t; one of the two signs raises the action by at most C t^2 because the linear terms cancel between the signs; both maps preserve Haar. Hence 2 P(r > t) >= e^{-C beta t^2}(1 - P(r > t)), so P(r > t) >= (1/3) e^{-C beta t^2}. Taking t = eps min(1, sqrt(p/beta)) gives ‖r‖_p >= c min(1, sqrt(p/beta)). Correct, for any positive-dimensional group, any boundary, even conditionally on all other links.

**n^-2 term.** `wilson-boundary.md` §4, defining SU(2), U_2(x) = exp(a x_1 X), a = eta/(2n)^2. In each 12-plane the perimeter is fixed and has geodesic angle eta; it is an ordered product of conjugated plaquettes, so sum theta_i >= eta by the triangle inequality for the bi-invariant metric; s = 1 - cos theta is convex and increasing on [0, pi/2]; an angle >= pi/2 already costs more than the whole candidate. Hence every plane has 12-action >= (2n)^2 (1 - cos a) with equality iff all angles equal a; the displayed field attains all plane minima with zero transverse action, so it is an absolute minimiser and every minimiser has central 12 chord 2 sin(a/2). Correct. As beta -> infinity at fixed n the measure concentrates on minimisers, so no bound with o(n^-2) in place of n^-2 can be uniform in beta.

Remarks (minor presentation):
- The restriction 0 < eta < 1/2 is unnecessary; the argument works for 0 < eta <= pi (angle of exp(eta X) is eta there).
- Only defining SU(2) is treated. For a general simply connected G the same triangle-inequality argument gives a *near*-minimiser statement (the cost as a function of geodesic distance is direction-dependent at fourth order); the deterministic inequality (11) of `wilson-centered-independent.md` is precisely this general version and yields necessity for general G in the averaged, existence-by-conditioning sense.
- Necessity is shown with beta -> infinity first. In the window n ~ beta^{1/4} the two terms are comparable and the statement "n^-2 is needed" is the content of the "only if" half of MC.

Numerical confirmation: experiment B below (the central excess of beta r_12^2 over the identity-boundary control equals beta (2 sin(a/2))^2 within errors when beta >> n^4).

### WE — averaged local entropies (`ym/proofs/wilson-interior-entropy.md`)

**Statement as I understand it.** Same measure. m = floor(beta^{1/1000}) vertices per block side; omega_m = Wilson probability on the internal links of an m-block with free boundary at the same beta; d(x) = m^-4 D(mu_{C_x} ‖ omega_m) where mu_{C_x} is the marginal of the box measure on the internal links of C_x = x + {0..m-1}^4; D_*(r) = beta^-1 sum_{x in B_r} d(x); T = floor(min(n/16, a m^{1/16})). Claim: if n >= 32 a and beta >= beta_0(G), then D_*(r) <= C (r/T)^sigma for all beta^{1/5} <= r <= T, with C, sigma in (0,1) independent of n, beta and the boundary.

**Statement-first attempt** (formed from lines 1–18 only, before the proof body; transcribed later). D_* is dimensionless and scale-covariant in the same way as the action: a coherent curvature c on B_r shifts the mean of beta^{1/2} F by beta^{1/2} c, costing relative entropy (beta/2) c^2 per plaquette, so D_*(r) ~ c^2 r^4, "the coherent action on B_r". Comparing with a free-boundary Wilson block at the *same* beta cancels the thermal part and the non-Gaussian corrections, leaving (a) the coherent part and (b) a boundary effect of order m^3 (log beta) per block, i.e. O(log beta / m) per site, i.e. O((r/a)^4 log beta / m) in D_*(r); this explains the cap T <= a m^{1/16}. Expected mechanism: superadditivity of relative entropy with respect to a product reference gives sum_blocks D <= sum log Z_block - log Z_Q, so one needs a lower bound log Z_Q >= sum log Z^open - beta a_Q - o(V) "around a filling"; then D_*(r) <= E a_Q + small; then a_Q is bounded by the filling price of the (thermally rough) boundary, whose large-scale part is in turn bounded by entropy in an annulus; hole-filling gives a power. The statement can only be about an average: per block the entropy is at least of order m^3 and not small. I expected the statement to be true and regarded the per-site o(1) accuracy of the partition-function lower bound as the delicate point.

**Step-by-step check.**
- §1. Tree gauge on a block with a boundary spanning tree; chords q = #links - #sites + 1. A tree cycle has length <= C m^4 and contracts through <= C m^5 unit squares, so tree-gauged chords are bounded by C m^5 times the largest face chord and the tree-gauge quadratic form satisfies Q >= c m^-14 |A|^2. On {all face chords <= beta^-2/5}: |beta E - Q(A)| <= C m^19 beta^-1/5 (cubic remainder m^15 beta^{3/10 - 1/2} per face, m^4 faces) and Haar correction <= C m^9 beta^-2/5; off it the weight e^{-beta E/2} is <= exp(-beta^{1/5}/4), negligible against J_m >= exp(-C m^4 log beta). Hence (2), in fact with o(1). (3): sum over rectangles of fixed shape of r(U_P)^2 <= m^4 E/8 (each face lies in <= uv <= m^2/4 rectangles, each of area <= m^2/4), so the bad event is harmless; on the good event the Gaussian quadratic form has operator norm O(1) and trace O(m^2) after division by m^4, giving log E exp <= C m^2. (4) likewise with a rank-one functional. All re-derived; correct.
- §2, (5). Minimiser tree-gauged block by block (legitimate: blocks are strictly interior). Trial measure: interior chords with the pinned Gaussian truncated at m^10; boundary chords and all cut links uniform in balls of radius beta^-1 in the group. Entropy cost of the boundary chords and cut links: O(log beta) each, O(V/m) of them (needs r >= m^2). Energy: linear term has zero mean by symmetry; the quadratic form at background U-bar differs from the one at identity by C m^20 sum r(U-bar_e), and sum over internal faces of tree-gauged chords <= C m^7 sqrt(V a_Q); cubic remainder m^30/sqrt(beta) per face; faces not internal to a block see only perturbations <= C/beta because a block edge on a leaving face lies in the block's boundary complex. Jensen then gives (5) with coefficient exactly one on beta a_Q. Correct.
- Entropy accounting. Against the reference (product of open block laws) × (Haar on other free links) the relative entropy of the conditional law equals b log Z^open - log Z_Q - beta E[E(Q) - sum E(C_x) | ext], last term <= 0. Superadditivity against a product and convexity in the first argument pass to unconditional block marginals. WM (1) at p = 2 on sub-cubes of radius n/2 (n >= 32a) gives E a_Q <= E E(Q) <= C V/beta, so the errors in (5) are <= C gamma V in expectation (this is where (log beta)/m <= C gamma = C m^-1/2 is used). Averaging over the m^4 residues gives (6): D_*(r) <= E a_Q + C gamma r^4/beta. Correct.
- §3, (7)–(9). The deterministic filling price (WF (4), with the padded dyadic boundary) is averaged over a field-independent random translate. For pitch h >= m, each coarse rectangle is tiled by <= C (h/m)^2 tiles of sides <= m/2 with fixed relative positions; each tile lies in >= c m^4 blocks with origin in the annulus B_{r+3w} \ B_r; (3) plus the entropy inequality E_mu X <= D + log E_omega e^X bounds the expected squared tile chord by C (m/w)^4 [Delta D_* + m^-2 r^4/beta]; the count works out to E S_h <= C min((r/h)^3, (h/r) H). For h < m the single-face moments give a total C (m/r) r^4/beta. Summation yields (7). I re-derived the bookkeeping, including the 2m margin and the w^-4 position probability. Correct. The lower limit r >= beta^{1/5} is only needed for r >= m^2, m^{3/2}.
- §4. First iteration (3/4-power) gives D_*(T) <= C using the crude bound d(x) <= C beta; second (w = r, linear side) gives D_*(r) <= q D_*(4r) + C gamma r^4/beta and hence (1), since gamma T^4/beta <= sqrt(gamma) <= 1. Correct.

*Answers to the assigned questions on WE.* The single-block comparison (2) is correct. The choice m = floor(beta^{1/1000}) is only there to make every polynomial in m (up to m^35.5) small against beta^{1/2} and beta^{1/5}; any small power would do. T is capped at a m^{1/16} so that the surface term gamma T^4/beta stays <= sqrt(gamma). The argument controls exactly an average of block entropy densities; it does **not** make any block law close to omega_m (per block the bound allows entropy ~ m^{4 - sigma/16} -> infinity). Uniformity in the boundary is real: the boundary enters only through WM (1) and through conditioning.

**Errors / gaps found.** None. Presentation: "beta sufficiently large" hides an astronomically large threshold. m = floor(beta^{1/1000}) >= 2 already needs beta >= 2^1000 (about 10^301), and the surface term (log beta)/m drops below gamma = m^-1/2 with constant one only for beta above roughly e^{19800} (about 10^8600); for smaller beta it is absorbed in C, whose size is then at least several hundred. The result is a statement about a limit, not about any accessible beta. sigma is non-explicit.

**Comparison with internal reviews.** `wilson-interior-entropy-audit.md` §§1–4 re-derive the same steps and exponents and record one "minor endpoint correction" (blocks summed in (9) may leave the central half but stay strictly interior); the proof text at the reviewed commit already contains the fix (the sentence about 8T + m - 1 < 3n/4), and I agree it is harmless. Its §§5–6 are new proposals (they became MC §5 and a growing-collar lower bound) which I did not audit. `wilson-entropy-interior.md` is a parallel derivation with cells of side (log beta)^2 instead of beta^{1/1000}; I read it once and did not re-derive it.

### MC, "if" half — centred Maxwell limit at a prescribed site (`ym/proofs/wilson-centered.md`)

**Statement as I understand it.** G simple, simply connected, faithful representation. n >= 32a, beta large, 1 <= j < n, any spanning tree of B_j rooted at 0 (deterministic, may depend on the parameters). L = joint law of sqrt(beta) log (in a fixed chart, with a failure mark) of the holonomies of the fundamental loops of the tree — equivalently the non-tree links in the tree gauge, a non-redundant coordinate system for the gauge-invariant content of the patch up to one global conjugation. Gamma = law of the same loops read by linear Stokes from centred Gaussian curvature on Z^4 with covariance P = projection onto the closure of exact 2-forms, independent in an orthonormal basis of the Lie algebra for Re tr(A^* B)/d. Claim: d_TV(L, Gamma) <= C j^24 u^{1/3}, u = (a/T)^{sigma/4}, C independent of tree, beta, n, j, boundary.

**Statement-first attempt** (formed from lines 1–17 of the file, before its proof body and before §6 of the independent review; transcribed later).
- Limit object. The Wilson weight is exp(-(1/2) |X|^2 + ...) in X = sqrt(beta) F with the normalised trace norm, restricted to curvatures; the Gaussian with density exp(-|dA|^2/2) on A modulo gauge has curvature covariance exactly P. P_pp = 1/2 (symbol (|q_1|^2 + |q_2|^2)/|q|^2 averaged over the torus), consistent with the standard weak-coupling plaquette value <s> = g/(4 beta). (Later in the session I confirmed P_pp = 1/2 and neighbour entries by quadrature, `maxwell_cov.py`, and compared with simulation, experiment F.)
- Why a tree. On any set of faces containing a 3-cube the Gaussian satisfies the linear Bianchi identity dX = 0 while the lattice field satisfies a nonlinear one; the two laws are mutually singular there, so TV convergence can only hold for a non-redundant reading. (The internal quantitative audit §5 makes the same point with an explicit example.)
- Gauge covariance. Both laws are invariant under simultaneous conjugation at the root: the Gibbs measure because 0 is an interior vertex, Gamma because the colours are i.i.d. in an Ad-invariant inner product. In particular E[F(0)] = 0 exactly in every frame, so a coherent boundary flux can only show up in second moments (variance excess, long-range order of transported curvature), not in a mean.
- What must be proved beyond a local CLT. The compactly supported Schwinger–Dyson equations are also satisfied by "Maxwell + an independent random constant curvature". Excluding that constant mode at one prescribed site is the whole difficulty; WE controls it on average, and some harmonic-analysis device (a Green function test whose cutoff error is an average at scale ~ a) must transfer it to a point.
- Can a finite ratio n/a obstruct the limit? My answer before reading §6: yes. With n = c a the constant-flux boundary gives coherent curvature of order n^-2 = c^-2 beta^-1/2, a shift of order c^-2 in the scaled variable, visible as an excess of E[beta r^2] over g/2 of order c^-4. Asymptotic freedom corrections are relative O(log n / beta) and cannot wash it out. What I could **not** see how to prove was the lower bound at the *prescribed* centre: the triangle-inequality argument is swamped by thermal noise (sum of thermal angles over a plane ~ n^2 beta^-1/2 >> eta), and a first-moment identity is useless by Ad-invariance. I noted that sup over boundary data dominates any average over random boundary data and that the sup is monotone in n by conditioning, but did not find the averaging-over-sites trick.

**Step-by-step check of §§1–4.**
- §1. R = floor(a (a/T)^{sigma/8}) is slightly *below* a; this is deliberate: the nonlinear error is (R/a)^2 = u and the coherent average at scale R is penalised by (a/R)^2. Frame g_y = ordered coordinate path; (2): ‖X(y)‖_p <= C_p from WM on a translated sub-box (n/2 >= 16a), ‖r(V_i(y))‖_p <= C_p (1+|y|)/sqrt(beta) by commuting one step through <= 3|y| squares. The vector field V_e' = b_e V_e in the frozen frame has **zero** Haar divergence: the coefficient g_y^-1 b_e g_y depends on U_e only if the path to y ends by traversing e backwards, and then the field is left-invariant in U_e. (4): sqrt(beta) A E = <X, d_V b>; replacing d_V by d costs C R/sqrt(beta) per unit of |b| and ‖b‖_1 = O(R); d delta + delta d = Delta_0 exactly for ordinary differences; the Bianchi defect contributes C R^2/sqrt(beta). Correct.
- §2, (5). Deterministic offset minimising the block entropies over the support of W, total <= beta D_*(2R); seams cost C/m; freezing W per block costs C m/R; changing from the global frame to the block tree frame is a common rotation (norm-invariant, may be random) plus transports along <= m^4 links, cost C m^4 R/sqrt(beta); WE (4) with the entropy inequality gives E|sum sqrt(beta) F~|^2 <= C m^4 (1 + D_block); Cauchy–Schwarz over <= C (R/m)^4 blocks gives m^-2 + sqrt(beta) R^-2 sqrt(D_*(2R)) <= C u. Correct.
- §3. Sigma_{ih} = <f_i, P f_h> >= ‖d_1^*‖^-2 I uniformly in the tree, because d_1^* P f = d_1^* f and the boundary of sum t_i f_i has coefficient t_i on the i-th non-tree edge. Linearisation errors C j^10/sqrt(beta) and C j^9/sqrt(beta); d delta Delta_0^-1 = P on the patch because the cutoff equals one there (2j + 2 < R/2). Stein-type identity (6) with error C j^20 u. Correct.
- §4. Gaussian interpolation with exact cancellation of the covariance terms gives |E f(Y) - E f(Z)| <= C j^24 u (‖grad f‖ + ‖Hess f‖). Smoothing: the cut-off density of Y has ‖d_i rho‖_1 <= C in each coordinate, because varying one non-tree link changes exactly one reading and the Gibbs weight contributes sqrt(beta) sum_{f containing e} E r(U_f) <= C — an averaged bound, not a uniform conditional one; the Gaussian has the same by Sigma >= c I. Mollifying at coordinate radius t costs C j^4 t and gains derivative bounds C/t, C/t^2 uniformly in dimension; t = u^{1/3}. Correct.

*Answers to the assigned questions on MC.* The passage from averaged entropy to a prescribed face is sound: the Green-function test turns Y_{x,zeta} into sqrt(beta) A E minus a cutoff term <X, W> with |W| <= C R^-4 and |grad W| <= C R^-5, i.e. a smooth average at scale R, and only that average is estimated by entropy. Frames: the ordered-path frame is used for estimates, block tree frames inside blocks, and the observation tree only for the reading; all changes of frame are either norm-preserving common rotations or bounded by sums of link chords; the readings are loops based at the root, hence unaffected by the choice of interior frame. The limiting object is correctly identified, including normalisation and covariance under root conjugation. The final bound C j^24 u^{1/3} follows.

**Errors / gaps found.** None in §§1–4. Remarks:
- The bound is quantitatively empty: a/T >= m^-1/16 = beta^-1/16000, so u^{1/3} >= beta^{-sigma/192000} with sigma < 1 unknown, and it does not improve as n -> infinity at fixed beta (T is capped). Even with C = 1, j = 1 and the impossible best case sigma = 1, the right side of (1) is below 1/10 only for beta >= 10^192000. The natural conjecture for n = infinity would be an error of order beta^-1/2 up to logarithms. The theorem is a qualitative convergence statement with a formal rate.
- "Simple" is not used; semisimple or any compact connected simply connected group with the trace form would do.
- §5 (stronger rate and information bound) is only cited from internal reviews. I verified the pieces that can be checked in isolation — the chain rule I(A;E) + D(L(A)‖Q) = E D(L(A|E)‖Q); the score identity (K e_h)·grad log(d nu/d Gamma) = -E[sqrt(beta) D_h E - z_h - div D_h/sqrt(beta) - 2 D_h W/(sqrt(beta) W) | z] for a field with D_h z = sqrt(beta) K e_h; Gaussian log-Sobolev; the balance (a/R)^2 (R/T)^{sigma/2} = (R/a)^2 = lambda^{-2 sigma/(8 - sigma)} — but not the construction of the correcting fields Y_l, their divergence, or the removal-of-mass argument for the full group-valued relative entropy (which needs the exponential tail (7) of WM, not just second moments).

**Comparison with internal reviews.** `wilson-centered-quantitative-audit.md` §§1–4 check the same items (zero divergence, sign of the first variation, the low-mode check sum W = -zeta, the powers) and agree with mine; its §5 gives the singular-extension example and the constant-mode example that I had anticipated in the statement-first stage. Nothing found by me that it missed; nothing in it that contradicts my check.

### MC, "only if" half (`ym/reviews/wilson-centered-independent.md` §6, with its §§2–3)

**Statement.** If n/a -> c in (0, infinity) then liminf_beta sup_{boundary on B_n} d_TV(reading of one central square, Gamma) > 0. With the monotonicity in n of the supremum (conditioning), uniform convergence over boundary data fails along every sequence with bounded n/a.

**Check.**
- §2, exact thermal term: E_beta[E(Q) - a(Q)] = (3g/(2 beta)) m^4 + o(1) for cubes of side m ~ a, uniformly over deterministic boundaries with a(Q) <= log beta. Cells of side k = ceil((log beta)^2); forest-fixed cell with h = 3k^4 + O(k^3) variables and scalar curl Gram matrix c k^-8 <= H_k <= C (I re-derived the two-stage recovery giving ‖u‖_inf <= C k^2 ‖du‖_inf); uniform Laplace estimate (3) for cells with a_cell <= k^-32 (after a boundary gauge change putting the minimiser in ordered-tree gauge with direction 1 last, every low-action forest-fixed configuration is within C k^-14 of the identity, so there is no second well; Hessian within C k^-14 of H_k, relative error k^-6); crude bounds for the at most C k^32 (log beta)^2 bad cells; cell walls integrated trivially for the upper bound and pinned within beta^-2 of a global minimiser for the lower bound at entropy cost O((m^4/k + k m^3) log beta) = o(beta). This yields log Z_Q(t beta) = -t beta a(Q) + N log J_k(t beta) + o(beta) uniformly for t in [1/2, 2] — both bounds with the *exact* minimum. Convexity of log Z in the coupling and two secants give the claim; N log J_k(t beta) - N log J_k(beta) = -(N g h/2) log t exactly, so no determinant constant is needed. Correct. This is the key lemma and it is a genuinely sharper statement than WM (3): a factor-two comparison could not see an O(1) coherent action against an O(1) thermal action.
- §3. For a tiling of a J-fold box by congruent tiles, the field V assembled from tile-wise minimisers satisfies D_V(Q) = D_U(Q) - sum_i D_U(Q_i) >= 0 exactly (no face is changed by two fillings), and the leading thermal terms cancel because (2Jr)^4 = J^4 (2r)^4. Correct.
- §6. Flux data on B_{3n} with plane angle theta below the injectivity radius; deterministic inequality (11): sum_{p ∥ 12} (r_p - q)^2 + sum_{p not ∥ 12} r_p^2 <= 2E(V) - N q^2 + C q E(V) (triangle inequality for the bi-invariant distance, d(1,H) <= r(H) + C r(H)^2, completing the square; valid for any G and any filling). With E D_V(B_{3n}) = o(1) the chord vector of the tile-wise minimiser is L^2-close to q 1_{12}, so E a_U(B_n) -> theta^2/(2·81); adding the exact thermal term for the central tile gives the average over faces of B_n of E[beta r^2] -> g/2 + theta^2/(6·81·16 c^4). Each such face is the central face of a radius-n cube inside B_{3n}; conditioning on its exterior shows that *some* deterministic boundary datum at radius n has central E[beta r^2] >= g/2 + 3 Delta_c/4, where Delta_c = theta^2/(6·81·16 c^4). Truncating at a large level H (truncation loss <= Delta_c/4 by the fourth moments from WM) and using E_Gamma|z|^2 = g/2 gives a TV lower bound Delta_c/(4H). Correct. For a spanning tree not containing three edges of the square the same test applies to the corresponding word in the readings, at the cost of an o(1) linearisation error under Gamma.

This resolves exactly the point I could not settle a priori: the lower bound is not proved at the centre of the explicit flux box but for an unspecified conditional boundary datum, by averaging over sites and conditioning. It is an existence statement and is labelled as such.

**Errors / gaps found.** None. `wilson-centered-audit.md` re-derives the same steps (including the monotonicity qualification for the chart-failure convention) and agrees.

Numerical illustration: experiment B at fixed ratio c (excess of the plane average over the control stays ~ beta a^2 = eta^2/(16 c^4) rather than being washed out).

### Sanity checks and counterexample attempts (question 5), consolidated

See the per-result paragraphs above and the numerical section below. In brief: none of n = 1, 2, beta near 2, Haar-random boundary, coherent flux, p ~ beta, or higher rank produced an inconsistency; in the simulations U(1) violates the n^-2 law, as predicted; the instanton and dislocation scenarios were examined and are not counterexamples on the lattice.

### How deep are these results? (question 6)

Plainly: these are correct, technically careful theorems about the *ultralocal weak-coupling regime of the bare lattice measure*. They say that, at distance >> beta^{1/4} lattice units from an arbitrary boundary, a fixed finite patch of plaquette variables is, after scaling by sqrt(beta), asymptotically free-field (lattice Maxwell with covariance the exact-form projector), and that beta^{1/4} is the exact threshold. An expert in probabilistic lattice gauge theory would expect all of this from the Gaussian approximation at weak coupling plus classical elliptic regularity: thermal fluctuations of size beta^-1/2 per plaquette, classical boundary influence of size n^-2, crossover at n ~ beta^{1/4}. None of it bears on confinement, the continuum limit or a mass gap: the physical correlation length is exponentially large in beta, and the proven TV rate saturates at beta^{-O(10^-5)} no matter how far the boundary is. The project's own scope statements say this, and I agree with them.

What is *not* routine, and what I would credit as real work:
1. The no-log-loss two-temperature bound (3) with the exact rank count h for a box with a fully fixed boundary, and the observation that comparing E with 2a rather than a is what makes arbitrary rough boundaries harmless.
2. The use of a filling theorem for arbitrary rough boundary data (WF; audited elsewhere) to turn "E <= 2a + delta on all cubes" into small interior action.
3. The covariant Schwinger–Dyson step with a field-dependent Green test, including its divergence, which reaches one prescribed plaquette at the fluctuation scale; and its free-Laplacian variant in MC with exactly vanishing divergence.
4. The exact-thermal-term lemma (free energy to o(beta) with the exact minimum under arbitrary bounded-action boundary data) and the site-averaging/conditioning trick for the lower bound.

I am not aware of these precise statements in the literature (from memory, unverified): the closest antecedents I know are Chatterjee's axial-gauge treatment of the weak-coupling free energy (arXiv:1602.01222, cited by the project; I did not open it in this track), the Brydges–Fröhlich–Seiler lattice diamagnetic inequality behind WC (6), Uhlenbeck-type epsilon-regularity and Balaban's regularity estimates for lattice gauge fields (for the deterministic side), and Helffer–Sjöstrand/Naddaf–Spencer-type field-dependent Green-function representations for gradient models (for the flavour of the integration by parts). Novelty is for the literature tracks to settle.

## Things the project claims that the proofs do not support

I found no overclaim in the ledger rows WM, WE, MC or in the corresponding lines of `STATUS.md`. Qualifications I would add to the wording:

1. **WM, "Both scales are necessary."** True in the following precise senses only: sqrt(p/beta) up to min(1, ·); n^-2 as a term that cannot be replaced by o(n^-2) uniformly in beta, proved explicitly for defining SU(2) and, for general G, only in the averaged existence form of the independent review §6.
2. **MC, "converge … precisely when n/beta^{1/4} diverges."** The "if" direction requires n >= 32a and astronomically large beta, with a rate that is formally a power of a/T but numerically vacuous. The "only if" direction is an existence statement for boundary data obtained by conditioning, proved for the reading of a central square (it extends to any spanning tree by a short argument that is not written out).
3. **MC row and STATUS, "stronger rate … exterior-information bounds".** These rest on arguments contained in internal review files and one audit of them; the proof file only cites them. I could not confirm them fully (see coverage limits). They should be read as "claimed, internally audited once".
4. **Primary claims in review files.** The "only if" half, the exact-thermal-term lemma and the stronger rate are primary mathematics housed under `ym/reviews/`. That is a provenance issue, not a correctness issue, but a reader of `ym/proofs/` alone cannot verify the ledger row MC.
5. **Constants.** No statement in this group is effective. WM is trivial below an unspecified n_0(G), beta_0(G). WE and MC have content only for beta far beyond 10^300 (a consequence of the convenience choice m = beta^{1/1000}), and the MC rate is below 1/10 only for beta >= 10^192000 at best. The parallel derivation with cells of side (log beta)^2 in `wilson-entropy-interior.md` presumably lowers the threshold, but I only read it once and did not re-derive it.

## Scripts run (commands + outputs)

All scripts are in `ym/external-review/fable/scripts/M4/`; raw outputs are in `scripts/M4/out/` and the `*.out` files next to the scripts. Everything was run from that directory with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1` and system `python3` (numpy 1.26.4). Each process is single-threaded and uses well under 0.5 GB. **All Monte Carlo below is numerical evidence only**: SU(2) (and U(1) in D), n <= 8, single chains, blocked standard errors from 20 blocks, no systematic study of autocorrelation; annealing does not certify global minima (and demonstrably does not always find them, see C and D).

The sampler (`su2box.py`: transparent `np.roll` implementation; `su2fast.py`: index-table version used for production) is a checkerboard heat bath (Kennedy–Pendleton for alpha > 2, Creutz otherwise) plus one overrelaxation sweep per heat-bath sweep, with all tangential boundary links frozen and the free-link set exactly that of `wilson-moments.md`.

### S0. Sampler validation

`python3 test_sampler.py` (output `test_sampler.out`):
```
T1 quaternion product error 1.11e-16, inverse error 2.29e-16
T2 n=1 m=2: free links 8 (formula 8), h=7
T2 n=2 m=4: free links 432 (formula 432), h=351
T2 n=3 m=6: free links 3000 (formula 3000), h=2375
T3 staple check: global dE 1.705637438558  staple-predicted dE 1.705637438558
T5 alpha=    0.0: sample mean -0.00076 exact +0.00000; sample var 0.250610 exact 0.250000
T5 alpha=    0.3: sample mean +0.07418 exact +0.07472; sample var 0.247492 exact 0.247214
T5 alpha=    1.5: sample mean +0.34580 exact +0.34414; sample var 0.192902 exact 0.193277
T5 alpha=    3.0: sample mean +0.56599 exact +0.56792; sample var 0.110240 exact 0.109539
T5 alpha=   20.0: sample mean +0.92622 exact +0.92599; sample var 0.003614 exact 0.003649
T5 alpha=  400.0: sample mean +0.99625 exact +0.99625; sample var 0.000009 exact 0.000009
T4 n=1 beta=    50.0: beta<E> =   10.4993 +- 0.0230   3h/2 = 10.5
T4 n=1 beta=   400.0: beta<E> =   10.4837 +- 0.0269   3h/2 = 10.5
T4 n=1 beta=  3200.0: beta<E> =   10.4644 +- 0.0217   3h/2 = 10.5
T4 n=2 beta=   200.0: beta<E> =  527.0964 +- 0.2641   3h/2 = 526.5
T4 n=2 beta=  3200.0: beta<E> =  526.0172 +- 0.3705   3h/2 = 526.5
all sampler checks passed (T4 is to be compared by eye: limit 3h/2 as beta grows)
```
`python3 -u test_fast.py` (output `test_fast.out`): staple, action and central-chord mismatch between the two implementations exactly 0.00e+00 for n = 1, 2, 3; equipartition with the fast code: n=2: 526.90 ± 0.24 (beta = 200), 526.22 ± 0.23 (beta = 3200); n=3, beta = 3200: 3563.39 ± 1.31 against 3h/2 = 3562.5.

T4 is an independent check of the rank count h = 4m(m-1)^3 - (m-1)^4 of `wilson-moments.md` §1: with identity boundary, beta E[E] -> g h/2 = 3h/2 as beta -> infinity (at beta = 200 an anharmonic correction of relative order 1/beta is expected and visible). Because the first n = 1, beta = 3200 value was 1.6 sigma low, I repeated that point: `python3 -u test_equipartition_long.py 1 3200 80000 seed` for seeds 11, 12 gave 10.5127 ± 0.0120 and 10.5354 ± 0.0113 (the latter 3.1 sigma high), and `... 1 3200 150000 seed` for seeds 21–26 gave 10.4899 ± 0.0086, 10.4918 ± 0.0082, 10.5063 ± 0.0094, 10.4938 ± 0.0090, 10.5003 ± 0.0084, 10.5008 ± 0.0091 (outputs `out/T4_long_*.txt`). The weighted mean of all nine n = 1 runs is 10.5007 ± 0.0033 against 10.5. `... 2 3200 30000 13` gave 526.366 ± 0.155 against 526.5. I conclude the sampler is unbiased at the 0.05% level and that single blocked error bars should be read with some reserve (one 3.1 sigma outlier in about a dozen comparisons).

### S1. Integration order in WM (2)

`python3 check_forest_order.py 6` (output `check_forest_order.out`), written independently of the project's checker:
```
m=2: h=7 remaining links; retained plaquettes distinct; triangular integration order verified
m=3: h=80 remaining links; retained plaquettes distinct; triangular integration order verified
m=4: h=351 remaining links; retained plaquettes distinct; triangular integration order verified
m=5: h=1024 remaining links; retained plaquettes distinct; triangular integration order verified
m=6: h=2375 remaining links; retained plaquettes distinct; triangular integration order verified
```
The project's own `python3 ym/experiments/wilson_forest.py` also ran (1.5 s): PASS for m = 2..8 with remaining links 7, 80, 351, 1024, 2375, 4752, 8575 and its negative control rejected as expected.

### S2. Experiment A — Haar-random boundary, L^p norms of M(0)

Commands: `python3 -u exp_A_random_boundary.py n bseed ntherm nmeas 4 16 64 256 1024 4096 16384 65536` with (n, bseed, ntherm, nmeas) = (2,1,400,3000), (2,2,400,3000), (3,1,400,3000), (3,2,400,3000), (4,1,300,1000). Outputs `out/A_n*_s*.txt`. ratio_p = ‖M(0)‖_p / (n^-2 + sqrt(p/beta)).

| n (boundary seed) | beta | ‖M‖_2 | ‖M‖_4 | ‖M‖_8 | ratio_2 | ratio_4 | ratio_8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 (1) | 4 | 0.9721 | 1.0114 | 1.0841 | 1.016 | 0.809 | 0.651 |
| 2 (1) | 64 | 0.3101 | 0.3217 | 0.3446 | 0.727 | 0.643 | 0.571 |
| 2 (1) | 1024 | 0.2215 | 0.2231 | 0.2264 | 0.753 | 0.714 | 0.669 |
| 2 (1) | 65536 | 0.2078 | 0.2078 | 0.2078 | 0.813 | 0.806 | 0.796 |
| 3 (1) | 4 | 0.9247 | 0.9617 | 1.0309 | 1.130 | 0.865 | 0.676 |
| 3 (1) | 64 | 0.2312 | 0.2419 | 0.2648 | 0.803 | 0.670 | 0.570 |
| 3 (1) | 1024 | 0.0787 | 0.0811 | 0.0859 | 0.506 | 0.467 | 0.431 |
| 3 (1) | 65536 | 0.0496 | 0.0497 | 0.0499 | 0.425 | 0.418 | 0.409 |
| 4 (1) | 4 | 0.9156 | 0.9504 | 1.0161 | 1.190 | 0.895 | 0.688 |
| 4 (1) | 64 | 0.2252 | 0.2351 | 0.2551 | 0.941 | 0.752 | 0.613 |
| 4 (1) | 1024 | 0.0596 | 0.0623 | 0.0677 | 0.559 | 0.499 | 0.448 |
| 4 (1) | 65536 | 0.0243 | 0.0246 | 0.0251 | 0.357 | 0.350 | 0.341 |

Over all five runs, all eight couplings and p = 2, 4, 8 the ratio stays in [0.34, 1.19]. At large beta the norm saturates at the central chord of the local minimum reached: M(0) n^2 = 0.83, 0.77 (n = 2), 0.44, 0.52 (n = 3), 0.38 (n = 4). Consistent with (1); a Haar-random boundary is evidently not the extremal case (M n^2 decreases with n).

### S3. Experiment B — coherent flux, necessity of n^-2 and the fixed-ratio mechanism

Commands: `python3 -u exp_B_flux.py 2 2.5 400 6000 1 4 16 64 256 1024`, `python3 -u exp_B_flux.py 3 2.5 300 2500 5.0625 20.25 81 324 1296`, `python3 -u exp_B_flux.py 4 2.5 300 1500 16 64 256 1024`. Outputs `out/B_n*.txt`. Boundary: constant flux with plane angle eta = 2.5 (a = eta/(2n)^2) against the identity-boundary control at the same beta and n. "Excess" = flux minus control for beta E[r_12^2]; prediction beta (2 sin(a/2))^2, which equals eta^2/(16 c^4) = 0.3906 c^-4 up to O(a^2) at ratio c = n/beta^{1/4}.

| n | beta | c | excess, average over the central 12-plane | excess, central face only | prediction |
| --- | --- | --- | --- | --- | --- |
| 2 | 1 | 2.00 | +0.0011 ± 0.0038 | -0.009 ± 0.019 | 0.0244 |
| 2 | 4 | 1.41 | +0.0854 ± 0.0061 | +0.074 ± 0.025 | 0.0975 |
| 2 | 16 | 1.00 | +0.3722 ± 0.0060 | +0.346 ± 0.026 | 0.3898 |
| 2 | 64 | 0.71 | +1.5417 ± 0.0047 | +1.573 ± 0.026 | 1.5593 |
| 2 | 256 | 0.50 | +6.2232 ± 0.0052 | +6.120 ± 0.046 | 6.2373 |
| 2 | 1024 | 0.35 | +24.9368 ± 0.0054 | +24.74 ± 0.10 | 24.9492 |
| 3 | 5.0625 | 2.00 | +0.0203 ± 0.0063 | +0.014 ± 0.044 | 0.0244 |
| 3 | 20.25 | 1.41 | +0.1020 ± 0.0051 | +0.178 ± 0.035 | 0.0976 |
| 3 | 81 | 1.00 | +0.3884 ± 0.0044 | +0.315 ± 0.040 | 0.3905 |
| 3 | 324 | 0.71 | +1.5632 ± 0.0051 | +1.582 ± 0.046 | 1.5619 |
| 3 | 1296 | 0.50 | +6.2485 ± 0.0056 | +6.303 ± 0.068 | 6.2475 |
| 4 | 16 | 2.00 | +0.0186 ± 0.0058 | -0.016 ± 0.049 | 0.0244 |
| 4 | 64 | 1.41 | +0.0984 ± 0.0052 | -0.019 ± 0.044 | 0.0976 |
| 4 | 256 | 1.00 | +0.3866 ± 0.0055 | +0.332 ± 0.068 | 0.3906 |
| 4 | 1024 | 0.71 | +1.5632 ± 0.0054 | +1.493 ± 0.081 | 1.5623 |

Reading: (i) for beta >> n^4 the central excess is beta (2 sin(a/2))^2, i.e. the central chord carries the full n^-2 curvature of the minimiser — the n^-2 term is necessary. (ii) At *fixed* ratio c the plane-averaged excess does not wash out: at c = 1 it is 0.37–0.39 for n = 2, 3, 4, at c = 1.41 it is 0.085–0.10, at c = 2 it is 0.019–0.020 (three sigma from zero for n = 3, 4; the n = 2, beta = 1 point is strong coupling and shows no excess, as it should not be expected to). This is the mechanism of the "only if" half: thermal and coherent action add. The single central face is too noisy to resolve the excess for c >= 1.41, which is also why the internal proof argues with a box average and conditioning rather than with the centre of the explicit flux box. Four of the fifteen central-face values deviate from the prediction by 2.0–2.7 nominal sigma in both directions while the plane averages agree closely; I attribute this to underestimated blocked errors for a single face rather than to a real effect, but it is not resolved. A small systematic offset of the plane averages below the prediction at the smallest beta (n = 2: 0.085 against 0.098 at beta = 4, 0.372 against 0.390 at beta = 16) is the expected size of anharmonic corrections of relative order 1/beta.

### S4. Experiment C — low-action fillings of Haar-random boundaries

Commands: `python3 -u exp_C_minimizer_scaling.py n bseed 1500 500` for n = 2, 3 (bseed 1, 2, 3) and n = 4 (bseed 1, 2); `python3 -u exp_C_minimizer_scaling.py 5 1 800 300`. Outputs `out/C_n234.txt`, `out/C_n4.txt`, `out/C_n5.txt`. Two annealing chains per boundary.

| n | boundary | final action, chain 1 / chain 2 | M(0) n^2, chain 1 / chain 2 |
| --- | --- | --- | --- |
| 2 | 1 | 1713.3239 / 1713.3239 | 0.829 / 0.829 |
| 2 | 2 | 1715.9140 / 1715.8336 | 0.432 / 0.771 |
| 2 | 3 | 1696.2423 / 1696.2423 | 0.977 / 0.977 |
| 3 | 1 | 5957.2923 / 5956.8594 | 0.509 / 0.441 |
| 3 | 2 | 6023.4886 / 6022.7237 | 0.463 / 0.584 |
| 3 | 3 | 5972.0346 / 5972.1305 | 0.562 / 0.555 |
| 4 | 1 | 14523.0214 / 14523.0748 | 0.471 / 0.542 |
| 4 | 2 | 14468.4619 / 14468.1298 | 0.354 / 0.349 |
| 5 | 1 | 28600.5282 / 28605.5180 | 0.371 / 0.360 |

M(0) n^2 stays below 1 and does not grow with n, consistent with a central chord O(n^-2). The two chains often end in different local minima (action differences from 0.05 to 5), so these are not certified minimisers.

### S5. Experiment D — where simple connectivity matters (U(1) versus SU(2))

Commands: `python3 -u exp_D_u1_vs_su2.py n kappa 0.8 5000 200 1500 400` for kappa = 0.4, n = 2..5; `python3 -u exp_D_u1_vs_su2.py n kappa 0.8 5000 200 1000 300` for (kappa, n) = (0.4, 6), (0.4, 7), (0.8, 3..7), (1.6, 4), (1.6, 5), (1.6, 6); `python3 -u exp_D2_u1_long.py n kappa nhot nanneal ncool` for U(1) only with (n, kappa) = (4..6, 1.6) at 500/20000/1000 and (6, 0.8), (8, 0.8) at 500/6000/1000. Outputs `out/D_*.txt`, `out/D2_u1_long.txt`. Identical boundary data in both groups: U_2 = exp(i a x_1) (embedded as exp(a x_1 i sigma_3) in SU(2)), a = kappa/n, so each 12-plane carries boundary flux 4 kappa n and the uniform-flux filling has central chord about kappa/n. Protocol: start from the uniform flux, 200 sweeps at beta = 0.8 (U(1): a monopole plasma with thousands of charged cubes; SU(2): fully disordered), geometric anneal to beta = 5000, then cooling.

| kappa | n | U(1): final action (uniform action) | U(1): central chord × n^2 | SU(2): final action | SU(2): M(0) n^2 |
| --- | --- | --- | --- | --- | --- |
| 0.4 | 2 | 7.9734 (7.9734) | 0.80 | 7.9734 | 0.80 (uniform) |
| 0.4 | 3 | 15.6568 (15.6568) | 1.20 | 15.6568 | 1.20 (uniform) |
| 0.4 | 4 | 25.8984 (25.8984) | 1.60 | 25.8984 | 1.60 (uniform) |
| 0.4 | 5 | 38.6994 (38.6994) | 2.00 | 38.6994 | 2.00 (uniform) |
| 0.4 | 6 | 54.0600 (54.0600) | 2.40 | 54.0600 | 2.40 (uniform) |
| 0.4 | 7 | 71.9804 (71.9804) | 2.80 | 81.3314 (worse than uniform) | 2.42 |
| 0.8 | 3 | 62.3492 (62.3492) | 2.39 | 62.3492 | 2.39 (uniform) |
| 0.8 | 4 | 103.3349 (103.3349) | 3.19 | 101.8788 | 1.43 |
| 0.8 | 5 | 154.5499 (154.5499) | 4.00 | 154.4533 | 1.45 |
| 0.8 | 6 | 215.9997 (215.9997) | 4.80 | 205.8461 | 1.02 |
| 0.8 | 7 | 287.6867 (287.6867) | 5.60 | 261.0450 | 1.06 |
| 0.8 | 8 | 369.6118 (369.6118) | 6.40 | not run | — |
| 1.6 | 4 | 424.69 from plasma, 409.2198 from beta = 3 (409.2198) | 6.36 at the lowest action found | 352.2417 | 1.63 |
| 1.6 | 5 | 703.53 from plasma, 614.2514 from beta = 3 (614.2514) | 7.97 at the lowest action found | 503.1359 | 0.92 |
| 1.6 | 6 | 1008.93 from plasma, 860.1646 from beta = 3 (860.1646) | 9.57 at the lowest action found | 657.6032 | 1.02 |

Reading. U(1): for kappa = 0.4 and 0.8 the anneal from a monopole plasma returns to the uniform flux to all printed digits, with zero charged cubes, for every n up to 8; the central chord is 2 sin(kappa/(2n)), so chord × n^2 = kappa n grows linearly — the n^-2 law fails. For kappa = 1.6 the plasma anneal freezes monopole loops and ends *above* the uniform action; the uniform flux is the lowest action found and is stable under the beta = 3 protocol, so no evidence of unwinding, but this case is inconclusive about the true minimum. SU(2), same data: once the plane flux is large enough (kappa = 0.8 from n = 4, kappa = 1.6 throughout) the anneal finds fillings of *lower* action than the uniform flux whose central chord is several times smaller, and M(0) n^2 stays between 0.9 and 1.7 while the uniform-flux value kappa n grows to 9.6. For kappa = 0.4 the uniform flux survives up to n = 6 (M n^2 = 2.4) and the n = 7 anneal ended above the uniform action, so that row says nothing about the minimiser; WM predicts the flux must eventually unwind there too, and these sizes do not reach that regime. The data are consistent with WM and with its failure for U(1); they are not a test of the constant C_G.

### S6. Experiment E — action and chord profile of an annealed filling

Commands: `python3 -u exp_E_profile.py n 1 nanneal ncool` with (n, nanneal, ncool) = (3,1500,500), (4,1500,500), (5,1200,400), (6,1000,400). Output `out/E_profile.txt`. E(B_r) for concentric closed sub-cubes, Haar-random boundary seed 1.

| n | E(B_1) | E(B_2) | E(B_3) | E(B_4) | E(B_5) | E(B_n) | max chord in B_r × (n-r+1)^2, r = 1..n-1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 0.408 | 68.58 | — | — | — | 5956.86 | 1.19, 3.37 |
| 4 | 0.068 | 2.779 | 205.36 | — | — | 14523.47 | 0.93, 1.25, 2.90 |
| 5 | 0.0155 | 0.330 | 7.803 | 460.47 | — | 28603.57 | 0.60, 0.71, 1.31, 2.95 |
| 6 | 0.0063 | 0.119 | 1.186 | 18.53 | 871.69 | 49696.79 | 0.50, 0.61, 0.87, 1.44, 3.08 |

The total action grows like the boundary volume (about 220 n^3), while the action in the half-size box is of order one (2.8 for n = 4, 1.2 for n = 6) and the largest chord at depth d below the boundary is at most about 3/d^2. This is what WF (2)–(3) and WC assert for minimisers and what WM (4) needs; for random data the interior decay is in fact much faster than the worst-case power law.

### S7. Experiment F — the limiting covariance

Commands: `python3 maxwell_cov.py` (output `maxwell_cov.out`): P_pp = 0.500000, stacked neighbour P[(12,0),(12,e_3)] = +0.068875, in-plane neighbour P[(12,0),(12,e_1)] = -0.068875, P[(12,0),(13,0)] = 0.107781 (grids 24–48, identical to six digits). `python3 -u exp_F_covariance.py 3 2000 300 6000` and `python3 -u exp_F_covariance.py 4 2000 300 3000` (outputs `out/F_n3.txt`, `out/F_n4.txt`), identity boundary, beta = 2000, curvatures transported to a common site by one link:

| observable (times beta) | n = 3 | n = 4 | g × infinite-lattice P entry |
| --- | --- | --- | --- |
| E\|F_12(c)\|^2 | 1.5007 ± 0.0181 | 1.4892 ± 0.0239 | 1.5000 |
| E<F_12(c), Ad F_12(c+e_3)> | +0.2155 ± 0.0104 | +0.1855 ± 0.0180 | +0.2066 |
| E<F_12(c), Ad F_12(c+e_1)> | -0.2205 ± 0.0131 | -0.2212 ± 0.0158 | -0.2066 |
| E<F_12(c), F_13(c)> | +0.3312 ± 0.0092 | +0.3283 ± 0.0148 | +0.3233 |

All eight numbers are within 1.2 sigma of the entries of the projection onto exact 2-forms with g = 3 independent colours. (At fixed n the true beta -> infinity limit is the Dirichlet-box Gaussian, not the infinite-lattice one; the difference is below the statistical error here.) This supports the identification of the limit object in MC, including the normalisation.


## Coverage limits

- WF (filling) and WC (curvature) were read but **not audited**; WM (4), WE (7) and the "only if" half use WF (1), (3), (4) essentially, and WM (5) uses WC (4), (6), (7). All verdicts above are conditional on those.
- MC §5 and the documents behind it (`wilson-centered-quantitative-audit.md` §6, `wilson-interior-entropy-audit.md` §§5–6, `wilson-score-audit.md`) were only partially examined, as specified in the table.
- `wilson-entropy-interior.md` §§1–6 were read once without re-deriving the estimates (its structure parallels WE with cells of side (log beta)^2, and its §6 flux obstruction uses the same conditioning device as the "only if" half; I saw no error but this is not an audit). `wilson-entropy-range-audit.md` and `wilson-score-audit.md` were not read beyond dispositions and headers. The ledger's statements about "uniformity over block sides from ceil(log^2 beta) to beta^{1/4}" and "failure of a uniform power of beta alone" are therefore **NOT EXAMINED** in the sense of the brief.
- `wilson-centered-independent.md` §§4–5 (the rate-free proof of the "if" half) were read but not re-derived line by line; the "if" half is covered by my check of `wilson-centered.md`.
- The quotient obstruction (`wilson-quotient-ground-audit.md`) was not opened; my evidence that simple connectivity is necessary is a heuristic monopole-cost argument plus the U(1) simulation.
- I did not open any external paper; all literature remarks are from memory and marked as such.
- The Monte Carlo covers SU(2) only (n <= 7) plus U(1) in experiment D (n <= 8), single chains, on a shared host; it is supporting evidence, not verification. Annealing did not always reach the lowest known action (experiments C and D), so nothing in it certifies a minimiser.
- No Lean files were opened or built (not in scope).
