# M5c statement-first notes

Timing, stated exactly. The reasoning below was done when I had read only:
`wilson-strip-moments.md` lines 1-64 (verdict + the definitions of section 1),
`purity-uv-audit.md` lines 1-92 (verdict, sections 1-2 context, statement (5) of
section 3), `thermal-dynamics.md` lines 1-56 (finding, section 1, statement (4)).
I did NOT write it to disk at that moment: this file was typed after I had gone
on to read the three proof bodies, and before any internal audit was opened.
It is therefore a reconstruction of pre-proof reasoning, not a timestamped
pre-registration. Where a line was sharpened by what the proof later showed, it
is marked (post-proof).
Disclosure: the verdict paragraph of the strip file names its proof idea
("transport a test direction ... exact Gaussian kernel ... Fourier ... finite
polynomial space"), so my upper-bound sketch for ST is hint-guided, not blind.

## ST

Statement. G in U(d) compact, faithful, dim G > 0; Wilson measure with action
beta * sum_f ||1-U_f||^2/2, ||A||^2 = tr(A*A)/d, on any untwisted periodic 4-torus with
all sides >= 2; 1 x r rectangle with the long side along a period N, 1 <= r <= N.
Claim: c_G min(1,(r/beta)^2) <= E||1-U_{1xr}||^4 <= C_d min(1,(r/beta)^2), beta >= 1;
constants independent of the torus. Upper bound for all beta and finite groups.

Expected order. U_{1xr} = ordered product of r transported plaquettes; each
plaquette has ||1-U_p||^2 ~ h/(2 beta)-ish (equipartition: 3h/2 per site over 6
plaquettes). If the transported increments add like a random walk,
||1-U_{1xr}||^2 ~ r/beta and the 4th moment ~ (r/beta)^2, saturating at O(1) when
r >~ beta. U(1) Gaussian check: Var(flux) = (1/beta) <1_R, P_exact 1_R>, which is
~ c r / beta because F-F correlations decay like |x|^-4 (summable along the strip),
and E|1-e^{i Phi}|^4 = 6 - 8 e^{-s2/2} + 2 e^{-2 s2} ~ 3 s2^2 for small s2. So
min(1,(r/beta)^2) is the right order. The triangle inequality alone gives only
(r^2/beta)^2; r/beta for the SECOND moment follows from transfer-matrix
log-convexity (Seiler-type); the 4th moment needs real cancellation.

Own sketch, upper bound (hint-guided). Temporal plaquette weight is
exp(-beta ||x_e - u.y_e||^2/2), an exact Gaussian in the ambient matrix space. A
source exp(a sqrt(beta) (theta, x_e - u.y_e)) completes the square at cost e^{a^2/2}
and leaves a shifted Gaussian = superposition of positive-definite characters
with unimodular weights (Gaussian domination, Froehlich-Simon-Spencer style).
With T >= 0 one has Z = ||T||_{S_N}^N and Schatten-Hoelder gives
E exp(a (theta,Y)) <= e^{a^2 r/2} (up to a dimension factor), hence sub-Gaussian
moments. Obstacle I foresaw: in a periodic box one cannot fix temporal gauge
without destroying Z = Tr T^N (Tr of the unprojected kernel is much bigger), so
the shift direction must rotate with the temporal links -> auxiliary sphere
variable; its L^2 is infinite-dimensional so one must compress to polynomials,
costing a factor <= dim^(r/N).

Own sketch, lower bound (blind). The r links on one long side are pairwise in
no common plaquette, so conditionally independent given all other links.
Conditional mean M_k = E[g_k | rest] is a contraction commuting with the
isotypic decomposition; on V' = (G^0-fixed vectors)^perp claim ||M_k|| <= 1 - c/beta.
Proof idea: conditional log-density has second derivatives O(beta), so
translating by exp(sX), s = eps/sqrt(beta), changes the law by O(eps) in total
variation (symmetrised KL <= C beta s^2), while it moves g v by >= c s for a
suitable X (Casimir > 0 on V'). Hence E Re tr U_{1xr}/d <= 1 - (dim V'/d)(1-(1-c/beta)^r)
and Jensen gives the 4th-moment lower bound. Needs dim G > 0 (false for finite
groups: plaquettes freeze).

Limiting cases: finite group -> lower bound false, upper fine; d -> infinity
constants cannot be uniform (normalised trace); r = N full period fine (two
adjacent Polyakov loops, torons cancel); beta -> 0: both sides O(1).

Plausibility: TRUE, I expect.

## HT

Statement. s^3 x q periodic lattice, beta large, M = floor(beta^{1/4}), s >= M,
2 <= q <= M. f = log Z, X = f - q log lambda_0 = log Tr (T/lambda_0)^q.
Claim (5): |f - qA - Phi(q)| <= C q s^3/M and |X - Phi(q)| <= C q s^3/M with
A = 3 s^3 log c_beta - (h/2) sum omega_j, Phi(q) = -h sum log(1-e^{-q omega_j}),
omega_j = arcosh(1+lambda_j/2), lambda_j transverse curl-curl eigenvalues of
open boxes of side ~M tiling the spatial torus. Then X ~ h pi^2 s^3/(45 q^3)
for 1 << q << beta^{1/16} and X <= C s^3 beta^{-3/16} for longer times.

Checks done before reading the proof:
* prod_{n<q}(2 cosh w - 2 cos(2 pi n/q)) = 2 cosh(q w) - 2 = e^{qw}(1-e^{-qw})^2, so
  the exact Gaussian determinant on a period-q circle is exactly
  zero-point + Bose factor; qA + Phi(q) is the free (h-photon) answer.
* 2 V int d^3k/(2pi)^3 (-log(1-e^{-q|k|})) = V pi^2/(45 q^3): coefficient right.
* dof count: (3V+...)h constrained directions each giving (2pi/beta)^{1/2};
  3 s^3 q log c_beta is right only if cut links are integrated against one
  retained plaquette each (cost O(1) per boundary link, not log beta).
* Error q s^3/M is per-site O(beta^{-1/4}); thermal term per site is ~ q^{-4};
  ratio q^4/M -> 0 iff q << beta^{1/16}. So the relative o(1) on an extensive
  quantity is exactly a per-site precision statement, consistent.
* lambda_0: f(q)/q decreasing in q -> log lambda_0 <= f(M)/M; and
  Tr T^{2l} <= lambda_0^l Tr T^l -> log lambda_0 >= (f(2l)-f(l))/l. Both within
  C s^3/M of A given the first half of (5). So lambda_0 IS controlled to
  relative-per-site precision beta^{-1/4}, enough for the claim.
* -3/16 = 1/16 - 4/16: X decreasing in time, evaluate at q = beta^{1/16}.
* Holonomy/zero modes: on box x S^1 the root Polyakov loop g is a non-Gaussian
  modulus; one-loop weight depends on Ad_g (twisted b.c.), maximal at g central.
  Integrating g costs only O(log) per box (non-extensive). Spatial torons are
  cut away by cutting every wrap. Expect for SMALL fixed boxes that X does not
  tend to Phi(q) (colour-singlet projection), only extensively.
* Expected true error is O(1/beta) per site (two-loop), so the theorem is far
  from sharp but plausible. Method I would expect: Chatterjee-type box
  decoupling + small-field Gaussian comparison with nonlinear error
  ~ M/sqrt(beta) per face balanced against boundary 1/M -> M = beta^{1/4}.

Plausibility: TRUE at this precision, I expect; the hard part is the upper
bound (large fields) and uniformity in s.

## WD

Statement. K_t(u) = Cov_u(A_0, A_m), m = floor(t/2), A_j = one-step action
(time faces j->j+1 plus half the spatial faces of both slices), unscaled.
Claim (4): |E[uS]/V - 3h/2| <= C u^{-1/6} and
u^2 t^2 K_t <= Var(uS) - (3h/2) V + C V u^{-1/6} whenever all periods >= 4 u^{1/3}.
Then (1): int_b^{2b} t^2 K_t du <= C V b^{-7/6}.

Checks before reading the proof:
* (4) => (1): int_b^{2b} Var(H)/u^2 du = [-E S]_b^{2b} = alpha V/(2b) + O(V b^{-7/6})
  by the first half of (4); int alpha V/u^2 = alpha V/(2b). They cancel; the
  remainder is O(V b^{-7/6}). Exponent -7/6 = -1 - 1/6 is consistent.
* Gaussian size: u^2 K_t ~ (#modes with omega < 1/t) ~ s^3/t^3, so
  t^2 u^2 K_t ~ V/t^2 << V u^{-1/6} (as t >= 4u^{1/3}). The claim is consistent
  with free-field values and is far from sharp.
* V >= (4 (2b)^{1/3})^4 so V b^{-7/6} >= c b^{1/6}: the right side of (1) is never
  small; trivial bound is O(V/b). Gain is exactly b^{-1/6}.
* Mechanism I guessed (pre-proof): integration by parts with an approximate
  dilation field supported in slabs: E[D H] = E[div D] gives equipartition
  (virial), and D H ~ 2H gives Cov(H, D H - div D) ~ 2 E H. I guessed the
  separated term would be recovered by comparing a slab at time 0 with its
  translate at the midpoint, using C_t(k) >= K_t for every k.
  (post-proof) The proof instead uses Var(H - sigma/2) = Var H - alpha V + errors
  and splits the corrected action into two halves whose cross-covariance is
  untouched by scores that move only strictly interior links. That is cleaner
  than my guess; I had not found it myself.

Plausibility: TRUE and weak, I expect.
