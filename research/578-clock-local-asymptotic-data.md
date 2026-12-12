# 578 · The late comoving density is one coordinate of a regular map

**LV2/P3.** [Registration 0284078](../predictions/clock-local-asymptotic-data.md). In [577](577-clock-local-global.md) the dust limit does not uniquely fix comoving density across the whole increasing branch. Can the calibrated orbit at least attract an open set of nearby initial data at some fixed finite scale? Use the Hamiltonian dust limit of a rolling square-root scalar, cf. [Sen](https://arxiv.org/abs/hep-th/0209122), here retaining finite Planck mass and radiation.

## Canonical comparison at equal scale

Use unit comoving volume, n=ln a as time, scalar position Y and momentum P=Cv>0. Then C=√(P²+a⁶V(Y)²). At fixed m,R the reduced Hamiltonian is

    L_n(Y,P) = 2√3 M a^(3/2) √(m+R/a+C).

Indeed the expanding gravitational momentum conjugate to n is −6M²a³H. Alternatively Hamilton's equations give Y′=P/(CH) and P′=−a⁶VV_Y/(CH), the proper scalar equations divided by H. This argument holds on the two-dimensional scalar data space at fixed ordinary charges and fixed scale.

Write L₀ for the same expression with C replaced by P. Define S(n,P)=∫_{n_ref}^n ∂_P L₀(s,P) ds with a fixed finite reference. The shear q=Y−S(n,P) preserves area on every slice. Its evolution with P is Hamiltonian with

    J(n,q,P)=(L_n−L₀)(q+S(n,P),P).

The subtraction includes radiation. Omitting R/a in S for R>0 leaves a term of order a^(1/2) in the integrated position. Substituting P at the initial epoch would also generally leave a divergent displacement.

## Controlling derivatives before taking the limit

From 577, along each solution P→C_∞>0 and Y/a^(3/2) tends to a strictly positive constant. S/a^(3/2) tends locally smoothly in P to 2√3 M/(3√(m+P)), directly by integration. On any compact positive P interval and strip where Y/a^(3/2) stays between positive constants, all fixed-order P derivatives of S are O(a^(3/2)). Also V^(j)(Y)=O(Y^(−4−j)). This follows inductively from d/dY=(H_b/√h)d/dψ, whose coefficient and all ψ derivatives are O(exp(−3ψ/2)), acting on V with ψ derivatives O(exp(−6ψ)).

Consequently a⁶V(q+S)² and every fixed-order q,P derivative are O(a⁻⁶). Each differentiation through S costs at most the power saved by differentiating V. Rationalizing both square roots with P bounded below gives J and its derivatives O(a^(−9/2)). In particular q′ and P′ are integrable along the solution *before* assuming q bounded. Thus q→q_∞ and P→C_∞ with errors O(a^(−9/2)).

Choose a bounded open rectangle around (q_∞,C_∞) with closure in P>0. At sufficiently late times the strip estimates hold throughout it by the S asymptote, and the total remaining motion is smaller than the distance from a smaller inner rectangle to its boundary. Start the given trajectory inside that inner rectangle. Continuous dependence to this finite slice gives a neighborhood of the original data whose full tails stay in the larger rectangle. The variational matrix then has an integrable coefficient, hence is bounded and converges uniformly there by Gronwall and integration. Induction gives the same for all fixed-order derivatives since higher forcing is a sum of integrable derivatives of the vector field times already bounded variations. This proves smooth convergence locally in initial data.

## A codimension-one condition

The determinant of the finite-time derivative from (Y_initial,P_initial) to (q,P) is one by Hamiltonian flow and the shear. Passing to the derivative limit shows

    det ∂(q_∞, C_∞)/∂(Y_initial, P_initial) = 1.

Thus the late density is a submersion at every finite regular increasing launch. Each neighborhood of matched data gives both larger and smaller C_∞. Matching the late abundance costs exactly one scalar condition locally, leaving a free asymptotic position. Matching the entire expansion history is stronger. Given that history, Friedmann and conservation fix ρ and v², the increasing branch fixes v, and strict monotonicity of V fixes Y. The single history selects the entire orbit.

**Judgments.** Conditional proved-math supporting corollary. The [independent shear review](../reviews/2026-12-12-transfer/clock-local-asymptotic-data.md) confirms differentiability and rank. This is a formal classical statement about homogeneous data in the supplied local model. Area preservation by itself would not justify exchanging the derivative and infinite-time limit. There is no new empirical comparison, predictive gain or explanation of the chosen normalization. No inference about a probability measure on initial conditions, quantum corrections or evolution beyond a physical cutoff is warranted.
