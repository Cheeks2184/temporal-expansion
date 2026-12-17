# M9 statement-first notes (written BEFORE reading any proof body or internal review)

Read so far: `BRIEF.md`; `signed-locality.md` lines 1-40 (scope + section 1 "Precise input");
`coarse-shield.md` lines 1-55 (sections 1-2); `phase-area.md` lines 1-23 (header, display (1),
"Deterministic cut" paragraph); `coarse-line.md` lines 1-33 (section 1); ledger rows SL, CS, PA, CL, DF.
Nothing else from the proofs, no internal review, no X1a/X1b yet.

## SL (signed-locality)

Statement as I understand it. A finite-graph polymer expansion
`H(V,z) = exp(sum_nu z^T F_nu(V)) * sum_{admissible B} prod_{alpha in B} (K_alpha(V) + marked variants)`
with nilpotent source markers. "Compulsory coverage": every admissible family must cover
exactly the set of flags of the background V (each forced term records a non-empty flag set,
the disjoint union must equal the actual flags). So when V has flags the sum has NO empty term:
W(V)=H(V,0) is a sum of products of individually small, signed numbers, and log W is not given
by a convergent Mayer series. Hypotheses: (2) genuine vacuum weights are positive and
W_{S\A}/W_S <= exp(u b(A)) for whole-defect removals ("positive ratios on repaired fields");
(3) a Kotecky-Preiss-type weighted smallness sup_x sum_{e ni x} ||w_e|| r^{|T|} e^{3 theta h_e} <= theta/8.
Conclusion (as advertised in the scope paragraph; the precise display is in sections I have not
read): [z1 z2] log H is exponentially small in the separation of the two anchors on "sparse"
backgrounds, and [z1] log H is exponentially insensitive to distant changes of the background.

Plausibility / own sketch. I expect the true statement to be of the form
`|k(V)| <= C exp(-theta * dist + u * (sizes of the defects a connecting chain can use))`.
Necessity of sparseness: one defect with forced sum W = K1 + K2, K1 = eps, K2 = -eps + delta,
gives W = delta; (2) only forces delta >= exp(-u b). A marked version of K1 then gives a normalized
source coefficient of size eps/delta up to exp(u b): the response NEAR a defect is not small, and a
chain may hop through a defect at a gain exp(u b_i). So "sparse" must mean u*b_i << theta*(distance).
Own proof route: (i) duplicate the system; the mixed coefficient is
[z1 z2] of log(H(z1,z2)H(0,0)/(H(z1,0)H(0,z2))), and with a common background both copies have the
same flags, so any cut not crossed by a polymer of either copy allows exchanging the polymer
families on one side: only pairs of families that connect the two anchors survive.
(ii) Division by W^2 is the hard step because of signs: sum over the rest is a punctured gas, not
bounded by W. Natural repair: resum everything attached to whole defects, so the remainder is the
complete gas of a genuine configuration V^{S\A}, and pay exp(u b(A)) from (2); the mismatch between
K_beta(V) and K_beta(V^{S\A}) and the hard-core against removed polymers generate ordinary
Mayer-type small atoms. This is a cluster expansion with a stability bound supplied by (2).
So: plausible, and I expect it to be standard polymer machinery plus one specific idea (use
finite-energy of the ACTUAL law as the stability bound, instead of positivity of punctured gases).
Smallness (3) is required and is an input (must come from the construction's activity bounds).
Things to check in the proof: that removing a defect really leaves a complete gas (flags of a defect
are covered only by terms that can be re-expanded); the claim "same coefficient functions throughout";
tree-graph / convergence constants; what exactly "sparse" is; how V-dependence of K through
footprints overlapping a removed defect is handled; two-background comparison.

## CS (coarse-shield)

Statement. For the depth-k retained law (density p_k w.r.t. Haar on positive links), for any
partition A,B,C_0 of the links: I(V_A : V_B | V_{C_0}) <= C_k sum_{a in A} exp(-c d(a,B)/X^2),
C_k <= C X^C, uniformly in parent cutoff N >= k and period; k >= k_0.

Plausibility. For a density exp(sum_Y Phi_Y) one has the elementary bound
I(A:B|C) <= 2 sum_{Y meets A and B} ||Phi_Y||_inf (compare with the product-form density obtained by
deleting the cross terms). So for any Gibbs measure with exponentially decaying absolutely summable
potential the statement is immediate and says nothing about correlations (true at criticality).
Hence CS == "log p_k is quasi-local in an averaged sense". What must be supplied is locality of
log p_k = E + log W. E is declared local with exponential weights (hypothesis (3) of CS, from the
construction). log W is the problem: on backgrounds with hot plaquettes it is the log of a forced
signed sum. So I expect: I <= (1/2) E[two-copy swap log-ratio] (identity: the expectation of the swap
log-ratio over two conditionally independent copies equals 2(I + lautum information) >= 2I);
E-part bounded deterministically; W-part by SL on sparse backgrounds; on non-sparse backgrounds fill
the offending defects and pay C X per changed link by the finite-energy bound (2), which is additive
in the log-ratio and so only needs integrability of the filled volume, supplied by the hot-face tail.
The rate c/X^2 should come from (u/theta) * footprint ~ X l^12 * l^8 * X/M^2 <= X^2.

This would be an L^1 ("weakly Gibbsian", Bricmont-Kupiainen-Lefevere style) quasi-Markov property,
not uniform quasi-locality of the specification. Uniformity in N is inherited entirely from the
claimed uniform-in-N norms of the construction; the note cannot add to it.
To check: (a) is the finite-energy bound (2) really uniform (last-noise argument: yes if the last
kernel has bounded log-density per link and p_k is a mixture of its translates); (b) measurability /
a.e. issues with hard flags; (c) whether all four swapped configurations are covered by ONE
defect bookkeeping; (d) whether the swap creates hot faces at A|B contacts; (e) union bound /
entropy of chains vs the tail exp(-(2/3) l^3 b); (f) whether constants hide N or period.
Pathology test: non-Gibbsian examples (decimated low-T Ising) have E[...] conditional information
still decaying? For decimation of 2D Ising the bad configurations have measure zero, so an averaged
statement like CS can hold where Gibbsianness fails. So CS-type statements are strictly weaker than
quasi-locality and compatible with the Griffiths-Pearce-van Enter-Fernandez-Sokal picture.

## PA (phase-area)

Statement. D_A(v,v') = log[p(v)p(v') / (p(S_1)p(S_2))] for the exchange of the link set A between two
independent samples. Claim (1): E_{mu x mu} exp(q_k |D_A|) <= exp(C_k |boundary A|), constants
independent of N, period, A. Advertised consequences: Renyi divergence between two "time components"
of the limit law restricted to the interior is O(boundary), "with no inverse probability loss";
zero specific relative entropy between components; a finite log-Sobolev constant in one component
forces time-ergodicity; sublinear Gaussian concentration constants force a trivial exterior tail.

Plausibility. For a Gibbs measure with absolutely summable potential |D_A| <= 4 sum_{Y crossing}
||Phi_Y|| <= C |boundary A| deterministically, and the density ratio of two Gibbs states for the same
specification restricted to a box is in [exp(-C|bd|), exp(C|bd|)]: textbook (zero relative entropy
density of Gibbs states for the same interaction). So PA is again "weak Gibbsianness with
exponential moments". Identity I expect them to use: with f(a|e) the conditional density of the
interior given the exterior, f(a|e)/f(a|e') = E_{a' ~ f(.|e)}[exp(D(a,e;a',e'))], which turns
exchange moments into Renyi-type bounds between conditional laws with different exteriors.
Concerns before reading:
 1. Bound (1) is under mu x mu. For components mu_i of weights w_i it gives the bound for
    mu_i x mu_j only with a factor 1/(w_i w_j), and nothing uniform for a continuum of components.
    "No inverse probability loss" needs an extra argument (tensorization over far-apart translates?
    tail measurability?). Scrutinize.
 2. The concentration corollary. With an l^2-Lipschitz (log-Sobolev/Herbst) normalization and
    A = S x [0,T]: D(mu_2|_A || mu_1|_A) >= (difference of means)^2/(2 C Lip^2) ~ c^2 T/(2 C_LS) for a
    time-averaged local observable, while the exchange bound gives <= C_k (|bd S| T + 2|S|).
    Both linear in T, so a contradiction needs either a comparison of constants or a region whose
    boundary is o(volume) while the mean difference stays extensive. For components that are only
    time-ergodic and spatially inhomogeneous the difference could be spatially localized. So I do
    not see how a finite LSI constant alone forces ergodicity; "sublinear growth" of a concentration
    constant in the l^1 normalization is impossible even for product measures (variance of a sum is
    linear). Check which normalization, which regions, and whether the hypothesis is satisfiable.
 3. In finite volume everything is one law; the statement about "components" lives in an N -> inf,
    period -> inf limit: check that (1) passes to the limit (D_A involves p on the whole torus; in the
    limit it must become a ratio of conditional densities; lower semicontinuity?).

## CL (coarse-line)

Statement. X, Y = depth-k retained field on two strips B_J x [-1,0], B_J x [s,s+1] (bounded width in
x_2,x_3, length J in x_1). I = unconditional mutual information. If
i_k(s) = liminf_J liminf_i liminf_N I/J satisfies liminf_s log i_k(s)/s <= -2m for an unbounded set
of depths k, then (0, m/l_0) carries no physical spectrum, in every covered phase.

Plausibility. Direction: information >= (connected correlation)^2 / (2 sup-norms^2) (Pinsker), and a
connected time correlation of F with itself at separation s is >= e^{-sE}|<Omega|F|E>|^2-type, so
I >= c e^{-2sE}: small information excludes low spectrum provided the strip observables have a
non-zero matrix element between the vacuum and every low state. Factor 2m is the square: correct.
A liminf over s suffices because <F, e^{-sH} F> is monotone/log-convex in s. Three real issues:
 (i) extensivity. The hypothesis is per length, so one must show I(J,s) >= J * c * e^{-2sE}. Pinsker
     for one pair loses J; a variance-normalized bound is false in general (X=Y=Bernoulli(eps)).
     Counterexample to any proof not using extra structure: a law frozen along x_1 has I/J -> 0 for
     every s with no temporal decay at all. So spatial RP + something excluding spatial long-range
     order must enter (they announce "spatial reflection"). Check exactly what is used and whether
     the blocked law has the needed reflection symmetry in x_1 (block boundaries, strip placement
     [-1/2, J-1/2]).
 (ii) completeness: the readouts from a bounded-width strip of a depth-k field must reach every
     spectral component below m, in every phase. This is where the external reconstruction enters
     and where "unbounded set of depths with common m" is needed. Hypothesis-heavy.
 (iii) is the hypothesis as hard as the gap? Heuristically for a massive theory information per
     length ~ sum over one-particle states e^{-2sE(p)}, so the hypothesis is the natural
     information-theoretic form of the gap and at least as hard: mutual information dominates all
     bounded connected correlations of strip observables. It is a relocation unless some independent
     handle on information exists. The header already says the estimate is open.
Also check target (2): s_L = c log L, I(L,s_L) <= L^{alpha+o(1)} gives m = (1-alpha)/(2c):
arithmetic: I/L <= L^{alpha-1} = exp(-(1-alpha) s/c) = exp(-2 m s) with m = (1-alpha)/(2c). Consistent,
but in (2) J = L and s grows with L, so the J-limit and the s-limit are coupled: check that the
extensive lower bound is uniform enough for that.
