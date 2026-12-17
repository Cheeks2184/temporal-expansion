# M6 statement-first notes (written before reading any proof body or internal review)

Recorded after reading only `ym/proofs/covariant-green.md` lines 1-23 and
`ym/proofs/covariant-tail.md` lines 1-22 (theorem statements), and the two
ledger rows CG and CT.

## CG, statement in my words

For every compact connected Lie group G, every fixed matrix Wilson action and
every finite-dimensional unitary representation rho without invariant vector
there are C, c > 0 such that for every beta = X >= 2, every DLR state of the
Wilson specification on Z^4 (or the finite-volume measure in a box with any
prescribed tangential boundary links), every region Lambda, all x, y in Lambda
and all 1 <= p < infinity,
(E ||G^Lambda_U(x,y)||^p)^(1/p) <= C (1+r)^-2 exp(-c r sqrt(log(1+p/X)/p)).

Plausibility checks done before reading the proof:

* Free bound: each transported path is unitary, so ||G_U(x,y)|| <= G_0(x,y)
  ~ r^-2 deterministically. The theorem adds only the exponential factor.
* The rate f(p) = sqrt(log(1+p/X)/p) is non-increasing in p (necessary because
  L^p norms increase in p), tends to X^-1/2 for p << X, and to 0 for p -> infinity
  (necessary: flat regions have positive probability, so the sup norm cannot
  decay exponentially). It tends to 0 for X -> infinity (necessary: flat limit).
* Rare-region lower bound on the true L^p rate: clearing a tube of width w
  costs exp(-K r w^3) and gains exp(-p r/w), so the true L^p rate is at most
  about (K/p)^(1/4), which is larger than sqrt(log p / p): no contradiction.
* Expected origin of the odd-looking rate: a per-step loss delta^2 costs a
  small-ball probability (delta sqrt X)^alpha; balancing exp(-p delta^2)
  against (delta sqrt X)^alpha gives delta^2 ~ log(1+p/X)/p.
* Heuristic size of the true screening length: second-order perturbation
  theory gives the covariant Laplacian at the free critical hopping a mass
  squared ~ c/beta (lattice tadpole), i.e. length ~ sqrt(beta). A variational
  bound with the constant section in Landau gauge gives lambda_1 <~ <A^2> ~ 1/beta,
  so a length beta^(1/4) (lambda ~ beta^(-1/2), constant-field picture) is not
  possible for typical fields. So I expect X^-1/2 to be the sharp order at p=1.
* Where it must fail: finite groups, and disconnected groups with rho trivial
  on the identity component (rate would be exp(-c beta)); the hypothesis
  "connected" must be used through the Lie algebra.

Own proof sketch (before reading): (i) conditional density of local links has
log-Hessian >= -C X, hence spread at scale X^-1/2 uniformly in the conditioning;
(ii) operator norm of a closed-loop return kernel P_U^k(z,z) is < P_0^k(z,z)
unless the local holonomies have a common nearly fixed vector (this handles
the non-positivity: individual paths are unitary, loss only from interference);
(iii) domination by a positive scalar walk with killing at good sites,
Minkowski over paths, successive conditioning over sites with disjoint
neighbourhoods, counting DISTINCT sites; (iv) renewal across slabs of width
~ lambda^-1/2. Worries to check in the proof: uniformity of the small-ball
bound for adversarial exterior links and the union over directions v; whether
repeated visits to one site are over-counted; boundary sites.

## CT, statement in my words

N_X(s) = expected normalised local spectral measure of L_U on [0,s]. Claim
c s^-2 log(1/(Xs)) <= -log N_X(s) <= C s^-2 log(1/(Xs)) for Xs <= c_0 (bare,
stationary), and lambda_1^Dir([-R,R]^4) ~ sqrt(loglog R / log R) a.s. at fixed X.

Plausibility: a mode below s needs a box of side ~ s^-1/2 (volume s^-2) in
which the gauge fluctuation is suppressed from variance 1/X to variance s per
degree of freedom, costing (1/2) log(1/(Xs)) per degree of freedom. So
s^-2 log(1/(Xs)) is exactly the natural Lifshitz exponent d/2 = 2 with the
logarithm known for single-site laws with a power-law lower edge. Inverting
R^4 N(s) ~ 1 gives s ~ sqrt(loglog R / log R). Consistent.

Own sketch: upper bound on N by Neumann bracketing on cubes of side
b s^-1/2, |u| nearly constant by scalar Poincare, sum_z B_z |u(z)|^2 <= C s by
telescoping around loops, a positive fraction of sites must have small B_z,
union bound 2^V against small-ball^(cV). Lower bound by a nearly pure-gauge
box and a Dirichlet test section. Worries: (a) a non-stationary pointwise
statement needs more than bracketing (projection kernels are not monotone);
(b) the sharp constant log(1/(Xs)) uniformly as X -> infinity needs a lower
bound on a ratio of partition functions with matching powers of X; with an
adversarial exterior a boundary-layer cost beta * surface could exceed
s^-2 log(1/(Xs)) when X >> s^-1/2, and for U(1) an exterior magnetic flux
makes a flat interior cost beta * volume. I expect the "arbitrary exterior"
sharp version to be the delicate point.
