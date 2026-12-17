# M1b statement-first notes (written before reading any proof body or internal review)

Written 17 Dec 2026 after reading ONLY: `finite-stress.md` lines 1-5 (the two
statement paragraphs; lines 6-21 were displayed by the same read call and I
note below where that contaminated the attempt), `sphere.md` lines 1-29,
`window.md` lines 1-39, and ledger rows S, M, R, N, B.

## N (finite-stress)

Statement in my words. Given finitely many real numbers extracted from
separated Euclidean correlators of the total stress tensor (any orders,
components, derivatives, connected or full), g>0 and an open interval
I in (g,inf): there exist two finite families of independent free real scalar
fields, same cardinality, with T = sum of canonical normal-ordered stresses,
family 1 = {mass 0} + masses in I, family 2 = {mass g} + masses in I, on which
all the panel numbers agree exactly. Family 1 is gapless, family 2 has gap g.
Second claim: for any fixed cap n on matrix size in the window.md score,
shifts in [0,b], height t_0, step tau, target m<2g, both families can be made
to pass all those energy-density score matrices.

Independent attempt. Connected correlators of a sum of independent stresses
add over species, so each species contributes a vector f(s) in R^d depending
on its mass s; full correlators are polynomials in connected ones (the
one-point function vanishes after normal ordering). Needed:
f(0)+sum f(a_i) = f(g)+sum f(b_i), a_i,b_i in I. f is real-analytic on
(0,inf) (propagator m K_1(m|x|)/(4 pi^2 |x|)) and continuous at s=0 on
separated configurations. If a linear functional kills all f(a)-f(b),
a,b in I, it is constant on I, hence on (0,inf) by analyticity, hence at 0 by
continuity; so f(g)-f(0) lies in V=span of differences = span f'(I). To get
integer multiplicities: pick b_1..b_r with f'(b_i) a basis of V; the map
y -> sum_i [f(b_i+y_i)-f(b_i)] is a local diffeomorphism R^r -> V at 0, so it
hits (f(g)-f(0))/K for K large; multiply by K. (The displayed lines 17-21 use
the same idea; I had the "functional constant on the curve" step before
seeing it but the K-copies trick I read rather than found.) Verdict before
proof: true, elementary. Checks to make: analyticity/continuity of the
stress correlators including the explicit m^2 phi^2 term; that the massless
scalar in d=4 is a legitimate Wightman field; unique vacuum; spectrum of the
product theory; that "same species number" holds (1+Kr each).

Second claim, attempt. Score for a vector with energy measure sigma is
int |sum c_i e^{-h_i E}|^2 (q-e^{-tau E})(1-e^{-tau E}) e^{-2 t_0 E} dsigma(E),
negative only from E in (0,m). The massless species contributes a fixed
negative amount; K r heavy species contribute positive amounts proportional
to K. For matrix size <= n and h in [0,b]^n the span of e^{-h_i E} is the
kernel of prod(d/dE+h_i), an n-plane depending continuously on h including
coincident h, so the projectivised family is compact and the ratio
negative/positive is bounded; K large wins. Plausible. Unrestricted size
detects the massless continuum because sigma_massless has density ~E^7 at 0.

Substance guess: routine exercise (dimension count + inverse function
theorem); more than "finitely many numbers cannot determine a spectrum" only
in that the pair stays inside genuine local theories whose stress generates
translations, with integer multiplicities.

## B (sphere)

Statement in my words. C(r) = sum of 16 reflection-positive stress two-point
functions at time separation r, so C(r)=int e^{-rE} d rho(E), rho>=0 with no
atom at 0. J = contracted three-point function with the middle stress
T_{mu 0} on the sphere of radius t about the first point, third point at 2te.
L(t) = (probability average over S^3 of |u.J|)/(C(t) sqrt(C(2t))),
dimensionless (12-8-4). Hypothesis: L(2^n t_0) <= K 2^{kn} for all n>=0 and
q = 2^{8+2k}(2 pi^2 K/3)^2 t_0^8 C(t_0) < 1. Conclusion: H has no spectrum in
(0, -log q/(2 t_0)).

Independent derivation attempted.
(i) Ward: flux of <Q_ab(0) Q_{mu 0}(x) Q_ab(2te)> through the sphere |x|=t
equals -+ d/ds <Q_ab(se) Q_ab(2te)> at s=0, so
|C'(2t)| = 2 pi^2 t^3 |int u.J d omega| <= 2 pi^2 t^3 L(t) C(t) sqrt(C(2t)).
(ii) Kallen-Lehmann for a conserved symmetric tensor in 4D: per mass mu the
16-component sum has energy weight sqrt(E^2-mu^2) w_s(E,mu),
w_0 = 4E^4-4E^2 mu^2+3 mu^4, w_2 = (8/3)E^4+(4/3)E^2 mu^2+mu^4 (my
computation); both give E^5 v(E/mu) with v nondecreasing (derivative checks:
-12+24s-15s^2<0 and -5s^2<=0 in s=mu^2/E^2). Hence r^6 C(r) is nonincreasing,
i.e. C(r) <= -r C'(r)/6.
(iii) C(2t) <= (t/3)(-C'(2t)) <= (2 pi^2/3) t^4 L C(t) sqrt(C(2t)), so
C(2t) <= (2 pi^2/3)^2 t^8 L(t)^2 C(t)^2. With a_n = t_n^8 C(t_n):
a_{n+1} <= 2^8 (2 pi^2 K/3)^2 2^{2kn} a_n^2; b_n = A 2^{2k(n+1)} a_n obeys
b_{n+1} <= b_n^2, b_0 = q exactly as in (1). So C(2^n t_0) <= q^{2^n}/poly and
rho has no mass below -log q / t_0.
(iv) The claimed gap is HALF of that. So the proof must contain a step
"stress spectral edge >= 2M implies no Hamiltonian spectrum in (0,M)". I do
not know an elementary proof of that in general Wightman theory (it is a
crossing statement: forward matrix element <p|T|p> fixed by the Ward identity
forces pair creation from the vacuum). This is the step I will scrutinise
first. It is sharp for the free field (stress edge 2m, gap m).

Vacuity pre-check (heuristic, to be tested numerically). For a gapped theory
with stress edge mu_T: C(t) sqrt(C(2t)) ~ e^{-2 mu_T t}; free massive scalar:
connected triangle ~ e^{-m(perimeter)} with perimeter t+t|2e-u|+2t >= 4t,
equality at u=e; normalisation ~ e^{-2mt} e^{-2mt}. So L should grow only
polynomially and (1) should be satisfiable for large t_0 in the free massive
theory, giving a bound tending to m. Lower bound from Ward:
L(t) >= -C'(2t)/(2 pi^2 t^3 C(t) sqrt(C(2t))), also polynomial. In a CFT L is
constant and the theorem forces q>=1.

Concern: hypothesis (1a) is, via Ward, close to the doubling inequality
C(2t) <= A_n t^8 C(t)^2 which is the whole content; the criterion trades the
gap for an all-scales three-point bound that nobody knows how to prove.

## window.md (S, M, R)

Statement in my words. C_W(s) = int_X <Psi_W, e^{-sH_chi} Psi_W>_chi d nu(chi)
for every ordered point word W. Score (1) = int d nu int d mu_{chi,W}(E)
|sum c_i e^{-h_i E}|^2 (q - e^{-tau E})(1 - e^{-tau E}). Theorem 1: score >= 0
in the double limit for all words, all finite lists from D, iff no phase has
spectrum in (0, -log q / tau).

Independent proof sketch. (<=) integrand >= 0 off (0,Delta) and vanishes at
E=0. (=>) fixed W: the nu-averaged measure mu_W satisfies
int |p|^2 g d mu_W >= 0 for all p in span{e^{-hE}: h in D}; D has an
accumulation point so by analyticity of Laplace transforms that span is dense
enough (Stone-Weierstrass in x=e^{-E} after the identity theorem), giving
mu_W((0,Delta))=0. Positivity of each mu_{chi,W} then gives
mu_{chi,W}((0,Delta))=0 for nu-a.e. chi; continuity in chi plus full support
of nu plus lower semicontinuity of open-set mass under vague convergence gives
every chi. Then E_chi((0,Delta)) Psi_W = 0 for a total set, so the projection
vanishes. No linear combinations of words are needed.

Expected classification: the Hilbert-space part is the classical localizing
matrix characterisation of the support of a measure (Hausdorff/Stieltjes
moment theory) plus "a spectral projection that kills a total set is zero".
Everything specific (existence of pointwise limits, vectors from point words,
the phase space X with full-support nu and continuity, totality S, nontrivial
theory M) must be imported from the external construction.

M as stated ("excited spectrum nonempty with finite lower edge") is, on its
face, just "the Hilbert space is not C Omega".
