# M10 statement-first notes (written before reading any proof body or internal review)

Written 17 Dec 2026 after reading ONLY: `diffusion.md` lines 1-45 (statement §1 and
the start of §2, which defines the inputs), `diffusion-limit.md` lines 1-20,
`entropy-volume.md` lines 1-41 (§1, statement), `sweep-propagation.md` lines 1-28
(§1, statement), `block-scale.md` (26 lines, all: it is a short note and its
statement and argument are not separable), ledger rows LD, LO, ED, SW, FB, and as
context for the standing assumptions `coarse-shield.md` lines 1-58,
`retained-band.md` lines 1-45, `phase-area.md` lines 1-40, and the heads of the
M7/X1a/X1b reports of this external review. Section headings of the four proof
files were listed by grep, so I saw the titles of the proof steps (for example
"Approximating the tail by cylinders of vanishing energy").

## Units (question 1), before reading how the proofs do it

`coarse-shield.md` §1: fine mesh `l0/D_N`, torus side `P_p D_N` fine sites, retained
level `k <= N` has one step of length `l0/D_k`, and `X = beta_hat_k = beta_bar +
b_G log D_k`. So the level-k retained lattice is a lattice of FIXED physical spacing
`l0/D_k`, physical side `P_p l0`, while `N -> infinity` refines the parent underneath.
A decay rate `c` per retained site is the physical rate `c D_k / l0`. That is
positive for fixed `k` whatever `c>0` is. Hence:

* "uniform in N" = uniform along the continuum limit at a fixed physical block
  scale; "uniform in P_p" = uniform in physical volume. Both are needed.
* The hypothesis is a functional inequality for the *renormalized effective
  lattice measure at physical scale `l0/D_k`*, uniform in volume. For that
  measure exponential decay of all bounded local readings at a volume-independent
  rate IS the statement that the block field has a mass gap. A uniform
  log-Sobolev constant is (for finite-range models, classically) at least as
  strong as exponential decay. So I expect each of LD/LO/SW to have a hypothesis
  that implies the mass gap of the block field by itself and is not implied by
  it. The content can only be (a) that the classical implication survives the
  non-Gibbsian features of the retained law, and (b) the transfer from decay of
  retained readings to the physical Hamiltonian (`retained-band.md`, other track).
* Sanity bound to check later: since the true physical mass (if positive) is
  k-independent, `c_1(k) <= m l0 / D_k`; so the log-Sobolev constant must grow at
  least like a power of `D_k = exp((X-beta_bar)/b_G)`.

## LD (diffusion.md)

Statement in my words. Retained law `mu = p dV` at fixed fine `k` on the torus of
side `P_p D_k`. Inputs from the construction (class C): one-link derivatives of
`F = log p` up to order three bounded by `C_k`; a locality estimate (3) for the
one-link log-ratio and for `U_e` between two backgrounds that agree to radius `r`
and are both "sparse" (few hot faces in every connected set of size >= r/8 through
`e`); a price `e^{-Km}` for `m` prescribed warm faces. Hypothesis (open): LSI (1)
with one-link gradients and one constant `C` for all `N`, `P_p` on the ordered
tails; gauge-invariant `f` suffice. Conclusion: covariance decay (2) with constants
independent of `N`, `P_p`; then physical edge `>= l0^{-1} min(c_1 D_k, 3D_k/(8X^2))`
under the band hypotheses.

Plausibility. Plausible. For a finite-range compact-spin Gibbs measure this is the
easy half of Stroock-Zegarlinski: `Cov(f,g) = Cov(P_u f, P_u g) + mu(P_u(fg) -
P_u f P_u g)`; the first term is `<= e^{-2u/C}` by the gap; the second is small for
`u << d(A,B)` by a propagation (commutator / Girsanov) estimate. For finite range
a Poincare inequality alone suffices for bounded local `f,g`. Here the drift is
local only on sparse backgrounds, so a sup-norm propagation estimate is not
available and one must pay for rare configurations met along non-stationary
paths. Hypercontractivity (Gross) is the natural tool to convert a one-time
stationary price into a price along a tilted or pinned start. I expect the proof
to (i) compare a short piece of the true diffusion with independent local
diffusions by Girsanov, (ii) show the comparison is local unless a rare event
occurs along the path, (iii) price that event with (1) through hypercontractivity
or an entropy inequality, (iv) iterate `~ eps d` short steps.

Places I expect trouble: path-space densities on a growing torus are not
uniformly comparable (so the proof must localize before comparing); static prices
are one-time, paths need space-time prices (sup over a time interval of a closed
condition); the union bound over starting links must not cost the volume; the
reduction to gauge-invariant `f` when `f,g` are not invariant; the exact
dependence of the rate on `C`.

Limiting cases. Product Haar: (1) holds with the group constant and (2) is
trivial. Massless Gaussian/abelian weak coupling: the Poincare constant on a
torus of side L is of order L^2, (1) fails uniformly, and (2) fails: consistent.
Low-temperature two-phase model on a torus: gap exponentially small in the
surface, (1) fails. I see no counterexample to the implication; the question is
attainability. Note the conclusion (2) does not imply (1): truncated correlations
in a pure phase can decay exponentially without any uniform log-Sobolev constant.

"Static entropy factorization over individual links suffices": if
`Ent_mu(h) <= A sum_e mu(Ent_e(h))` (conditional entropy of one link given all
others) and every one-link conditional law has LSI constant `c_0` (true: its
log-density has oscillation `<= C_k diam(G)`, Holley-Stroock), then (1) holds with
`C = A c_0`. This is the standard Cesi / Caputo-Menz-Tetali reduction; I expect
§7 to be exactly this.

## LO (diffusion-limit.md)

Statement. `nu` = ordered-limit law on the infinite retained grid. Hypothesis:
LSI for `nu` on smooth gauge-invariant cylinders with `E_nu(f) = nu sum_e
|grad_e f|^2`, one constant; or a Poincare inequality plus a second test (4)-(5)
not yet read. Conclusion: exponential clustering in `nu`, then the physical gap.

Observation made before reading: for a cylinder `f` on a window `W`,
`E_nu(f) = nu_W(sum_{e in W} |grad_e f|^2)`. So hypothesis (1) is exactly a
window-uniform LSI for the diffusions reversible for the *marginal* densities
`p_W`, whose drift is `E_nu[grad_e F | V_W]`. That reformulation removes any need
to construct an infinite-volume dynamics or to prove Markov uniqueness. Deep
inside `W` the marginal drift should agree with the torus drift up to rare
events, so the LD argument should run for the marginal diffusion. This is
presumably the "strong local approximation by diffusions of the marginal
densities". Regularity needed: the window densities converge with derivatives
(uniform bounds on one-link derivatives give compactness). Plausible.

Consequence worth recording: LSI or even Poincare for `nu` on cylinders forces
`nu` to be extremal in a strong sense. For `nu = (nu_1+nu_2)/2` with
distinguishable components there are cylinders with variance of order one and
vanishing energy (shown below for a product mixture). So the hypothesis already
contains "unique phase".

## ED (entropy-volume.md)

Statement. `D_{eta,C}(u) = (Ent_eta u^2 - 2C E_eta(u)) / eta(u^2)`. If along cubes
of `nu` or along the retained tori `sup_u D = o(n^4)` for a fixed `C`, then the
tight inequality holds for `nu` on invariant cylinders with the same `C`. On cubes
of `nu` this is an equivalence. A smaller sufficient class: products `u_y` of
translates of a fixed cylinder `p` on a grid of spacing `s`, averaged over `y`.

My reformulation. `sum_y u_y^2 = 1`, so `y` is a vector of conditionally
independent binary readings `Y_x ~ Bernoulli(p_x(U))` of the field `U`, and

    sum_y Ent_eta(u_y^2) = I(Y_J ; U),
    sum_y E_eta(u_y)    = sum_x eta( |grad p_x|^2 / (4 p_x (1-p_x)) )   (exactly additive).

So (3) says: mutual information per reading `<= 2C` times Fisher energy per
reading, asymptotically. Because the readings are conditionally independent given
`U`, `I(Y_J;U) = sum_x I(Y_x;U) - TC(Y_J)` where `TC >= 0` is the total correlation
of the readings. Information is SUBadditive, so correlations between far readings
make (3) EASIER to satisfy, and the implication (3) => tight needs `TC(Y_J)/m -> 0`
for the relevant `p`.

* Tight => (3): trivially from the single-reading inequality and subadditivity
  (first experiment). Tight for nu does not obviously give (2) on tori (they say
  it is not asserted).
* Tight fails => there is `p` violating the single-reading inequality:
  take `p = eps u^2 / sup u^2`; the first-order terms in `eps` are
  `eps (Ent u^2 - 2C E(u))`, the terms from `1-p` are `O(eps^2)`. Fine.
* Then one needs asymptotic independence of readings at large spacing. For a
  mixing (tail-trivial) `nu` I expect `TC/m -> 0` as `s -> infinity` (K-property:
  `h(T^s,P) -> H(P)`). For a non-ergodic `nu` it is false.

Counterexample to the unqualified general statement (no Yang-Mills input):
`nu = (rho_1^{⊗Z^4} + rho_2^{⊗Z^4})/2` with two different smooth positive
one-site densities, each with LSI constant `C`. On the n-cube marginal,
`Ent_eta(u^2) = (Ent_1+Ent_2)/2 + Ent_Bernoulli <= 2C E_eta(u) + log 2 eta(u^2)`,
so (2) holds with defect `log 2 = o(n^4)`. But the tight inequality fails for
`nu` on cylinders at every constant: `u = 1 + tanh(K(S_m - s*))`, `S_m` an
empirical mean over `m` sites, has variance of order one and energy `O(K^2/m)`.
Hence the theorem cannot be a general fact about translation-invariant laws with
bounded one-link scores. It must use the surface-cost input (1) of
`phase-area.md` in an essential way (the swap of an interior between the two
product phases costs volume, not surface, so the toy violates it). I expect §§3-4
to use the surface cost to turn tail information into local information that
repeats across the volume. Check: is a Poincare/spectral-gap input hidden in that
step (classical tightening of a defective LSI is Rothaus + Poincare)? In the toy
above the missing ingredient is exactly Poincare.

Second check with surface-order coexistence (Ising-like): in a pure phase,
droplets of the other phase of linear size `L` have entropy cost `~ tau L^{d-1}`
and, for a profile `u^2 = exp(tau S^{(d-1)/d})` in the droplet volume `S`, energy
`~ tau^2 L^{d-3}`; ratio `~ L^2/tau` (Lifshitz law). Repeating disjoint droplets
gives an extensive deficit `~ n^d tau / L` for `L^2 >> C tau`. So surface-order
coexistence is itself incompatible with (2): consistent with the claim, and it
suggests the mechanism.

Trivial threshold: a defect `O(n^4)` always holds (compare with product Haar using
the bounded one-link scores), so `o(n^4)` is the first nontrivial order. Good.

"Necessary": only claimed for cubes of `nu` (tight on cylinders restricts to
marginals). For tori the converse is explicitly not asserted. To check: the
converse with the smaller class (3) and "every sufficiently large spacing".

## SW (sweep-propagation.md)

Statement. `K_i = E_mu[ . | V_{S_i^c}]`, colors `S_1..S_l` of tiles. Hypothesis:
`|| K_1 ... K_{s_0 l} f ||_4 <= ||f||_2` for all `f`, same `s_0` for all `N`, `P_p`.
Conclusion: covariance decay (2).

Remarks before the proof. (a) The hypothesis implies an `L^2` contraction by
`3^{-1/2}` per `s_0` sweeps on mean-zero functions (expand `f = 1 + eps g`:
`3 ||Tg||_2^2 <= ||g||_2^2`), i.e. a volume-uniform gap for the sweep. (b) For a
product law one sweep is the expectation and (1) holds with `s_0=1`. (c) For a
finite-range law, `K_i` moves supports by at most the range and a uniform gap
alone gives exponential decay for bounded local functions; hypercontractivity is
needed only to price the rare long factors along a non-stationary chain. (d) The
norm in (1) is over all of `L^2(mu)` on a torus of growing size with constant
exactly one. Each `K_i` is a contraction, so (1) is monotone in `s_0`. For a
finite torus at fixed `N,p` it holds for some `s_0` iff the chain is
hypercontractive at all; uniformity is the whole issue. Plausible and standard in
spirit (block dynamics, Martinelli-Olivieri).

## FB (block-scale.md)

`B(n) = int x^n (1-x)^2 d rho`, `x = exp(-l0 E)`, so `0 < B(1) < B(0)` as soon as
rho has mass at some `0 < E < infinity`: correct. If a tile test gave clustering
at rate `1/(12 H b)` per retained site, the physical rate is `D_k/(12 H b)` per
`l0`, and the fixed physical word then forces `exp(-m_k) >= B(1)/B(0)`. This is
the remark that a k-independent physical state bounds every physical rate from
above; the tile must have fixed PHYSICAL size. Correct as an implication provided
the whole-word bound `B(1) <= e^{-m_k} B(0)` holds for `m_k` below the cap. The
coupling correction (do not condition on `W_x <= q`) is the standard point that
`P(disagree | history) <= d_TV` gives `{disagree} ⊂ {U <= q} ∪ {W > q}` only as an
inclusion. Agreed.

## Planned toy checks

1. Massless/massive Gaussian with block averaging plus noise: precision matrix
   exponentially local in block units in both cases; LSI constant = top
   covariance eigenvalue, bounded iff massive, `~ L^2` if massless; capped-tilt
   defect extensive if massless.
2. Mixture of two product laws: defect `<= log 2`, Poincare constant growing
   linearly in the window: the general form of ED fails without the surface cost.
3. Ising heat-bath sweeps on small rings/tori: least `s_0` with 2->4 norm one,
   and the implied gap.
