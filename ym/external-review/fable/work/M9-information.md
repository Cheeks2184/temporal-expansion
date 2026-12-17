# Track M9 (information-theoretic and localization results on retained Wilson laws): independent audit

Reviewer: Claude (Fable 5.2), external review track M9. 17 December 2026.

**Reviewed commit.** `c9669cc763c3d613305dfeec9759d7e3b05e153e` (the worktree HEAD `56e1527` adds only
review material; `git diff --stat c9669cc HEAD -- ym/proofs ym/reviews ym/experiments STATUS.md ym/LEDGER.md`
is empty). SHA-256 prefixes of the four proofs as read: `signed-locality.md b456e73989a0`,
`coarse-shield.md 8ce1f31de88d`, `phase-area.md 4a47c6915697`, `coarse-line.md da92482869c6`
(these equal the hashes the internal audits recorded).

**Files read.**
Fully: `BRIEF.md`; `ym/proofs/signed-locality.md`, `coarse-shield.md`, `phase-area.md`, `coarse-line.md`,
`plaquette-healing.md`; `STATUS.md`; ledger rows SL, CS, PA, CL, DF; internal reviews
`signed-replica.md`, `coarse-shield.md`, `coarse-shield-audit.md`, `phase-area-audit.md`,
`coarse-line-audit.md` (all after my own assessment).
Partly: `phase-area-independent.md` (lines 1-60), `odd-line.md` (lines 1-40), `coarse-information.md`
(sections 1, 5, 6, 7, 8), `X1b-lean-correspondence.md` (sections 4.3-6 and the claims list).
External Lean (read only, never executed): `YM/RG/Activities.lean` 30-140, `Masks.lean` 20-169,
`History.lean` 55-242, `PathActions.lean` (all), `Block.lean` 36-78,
`YM/Integration/WilsonThermalReplicaChessboard.lean` (all), `YM/OPE/Therm/Rite.lean` 1-30.
Not read: `X1a-external-status.md` beyond the one-line summary in my assignment; `window.md`,
`log-period.md`, `retained-band.md`, `coarse-flags.md`, `plaquette-audit.md`, `pressure-audit.md`.

**Protocol.** Statement-first notes were written before any proof body or internal review was opened:
`ym/external-review/fable/work/M9-statement-first-notes.md`. They are summarized under each result.
Time spent: roughly three hours of reading, derivation and computation.

**Bottom line.** I found no error in the four derivations. All four are correct or
correct-as-far-as-checked *implications*. Their mathematical core is general probability and
cluster-expansion machinery that I could verify line by line and test on toy models. Everything that
makes them statements about Yang-Mills (uniformity in the parent cutoff, locality of the effective
action, rarity of large plaquettes, bounded readouts, the reconstruction) is imported from the
unassessed November construction, mostly through properties of one witness term. None of the four
carries infrared information: SL/CS/PA are ultraviolet-scale locality statements that hold equally
for critical or multi-phase laws with a local specification, and CL is a reduction whose hypothesis is open and at least as hard
as the gap.

## Summary table

| Ledger ID | Precise statement (1-2 lines) | Verdict | Dep. class | Substance | Confidence | Remaining concerns |
| --- | --- | --- | --- | --- | --- | --- |
| SL | For a signed polymer sum with compulsory flag coverage: hull-size-weighted activity norm `<= theta/8`, positive vacuum weights with removal ratios `<= e^{u b(A)}`, and defect density `<= delta = theta/(8(sigma+2u))` on every connected set through the anchor imply `\|[z1 z2] log H\| <= (theta/2r^2) e^{-theta d/2}` and `\|f(V)-f(V~)\| <= (theta/r) e^{-theta R/2}`; averaged versions under a joint rarity bound | CORRECT for sections 2-4 and (13)-(16); NO ERROR FOUND for (17)-(18) (coupling of fillings relies on DF) | B | Standard Kotecky-Preiss machinery plus one neat exact identity (expand the log of a two-copy generating polynomial at zero defect fugacity; recover the actual field by polynomial multiplication). Moderate exercise for an expert | High | Ledger row omits the norm hypothesis (3). Constants make the sparse regime extremely dilute (`delta ~ 1/(X polylog)`) |
| CS | For the depth-`k` pushed Wilson law, `k >= k_0`: `I(V_A:V_B \| V_C0) <= C X^C sum_{a in A} exp(-c d(a,B)/X^2)` for every partition, uniformly in `N >= k` and period | NO ERROR FOUND (project-side logic sections 3-4 fully checked; inputs of section 2 checked against the Lean *definitions*, not validated) | C | A real but modest estimate: an L^1 ("weakly Gibbsian") quasi-Markov property. Not Gibbsianness, no infrared content | Medium-high for the implication; no independent confidence in the inputs | Uniformity in `N` is entirely inherited. `k_0` corresponds to `beta^_k >~ 10^79000`. STATUS states it without the conditional |
| PA | `E_{mu x mu} exp(q_k \|D_A\|) <= exp(C_k \|bd A\|)` for the exchange of any link set `A`; hence order-`(1+q_k)` Renyi divergence `<= C_k \|bd A\|` between any two time components on finite `A`; hence `C_R = o(R)` Gaussian concentration in one component forces a trivial tail | NO ERROR FOUND (sections 1, 2, 4 fully checked; section 3 checked including the "no inverse probability loss" mechanism; section 5 partly) | C (corollary: conditional on an unproved concentration hypothesis, D) | The weak-Gibbs version of a textbook fact (phases of one local specification differ by boundary-order relative entropy); corollary is "Gaussian concentration implies uniqueness" re-derived | Medium-high | Same inputs as CS. `q_k = X^{-2+o(1)} -> 0`. Limit interchanges in sections 3 and 5 not verified line by line |
| CL | If information per unit length between two bounded-width strips of the depth-`k` field is `<= e^{-2ms+o(s)}` along some `s -> inf`, for an unbounded set of depths with common `m`, then `(0, m/l_0)` carries no physical spectrum in every covered phase | NO ERROR FOUND (section 2 fully checked and tested numerically; (6)-(9) checked; small-box and boost paragraphs read, not verified line by line; readout hypotheses not verified) | Section 2 lemma: B (abstract hypotheses on the probes; A for functions of the fine Wilson field). Theorem: C. Its hypothesis: D (open) | Section 2 (sub-Gaussian bound for reflection-odd cell observables, extensive predictor budget) is a real small estimate. The theorem relocates the difficulty: its hypothesis implies the gap and is plausibly strictly harder | High for section 2 and the direction/factor; medium for section 4 | Readout hypotheses are the project's reading of the witness ("outside the limited formal replay") |

Dependencies: SL -> CS -> PA (PA reuses the SL/CS comparison); CL is independent of SL/CS/PA.
STATUS "Current target" (`retained-band.md`, not in my track) also cites "the signed localization
estimates". No point of failure was found, so no downstream result is invalidated by this track.

---

## Result-by-result

### SL: signed-locality.md

**Statement as I understand it.** Finite graph. `H(V,z) = exp(sum_nu z^{T_nu} F_nu(V)) *
sum_{B admissible} prod_{alpha in B} (K_alpha(V) + sum_xi z^{T} K_{alpha,xi}(V))`, nilpotent markers.
*Compulsory coverage*: an admissible family has pairwise disjoint exclusion supports and the flag
records of its members partition the actual flag set of `V`; a member is non-zero only if its record
equals the actual flags on its exclusion support, and the record is non-empty. So if `V` has flags
there is no empty term, `W(V)=H(V,0)` is a sum of products of individually small signed numbers, and
`log W` has no convergent Mayer series. *Positive ratios on repaired fields*: for a list `D` of
independently removable defects (`V^S` keeps `S`, fills the rest), `W_S > 0`, `W_empty = 1`,
`W_{S\A}/W_S <= exp(u b(A))`. Smallness (3): `sup_x sum_{e: Y_e ni x} ||w_e||_inf r^{|T_e|}
e^{3 theta h_e} <= theta/8`, `theta <= 1/16`, with `h_e` the size of a *connected hull* of the
footprint. Conclusions (11), (12), (16)-(18) as in the table.

**Statement-first attempt.** Before reading sections 2-6 I predicted (notes file): (i) the conclusion
must carry a factor `exp(u * defect volume)` because of the one-flag example `W = t + (-t + delta)`,
so "sparse" must mean `u b_i << theta * distance`; (ii) a duplicate-copy argument kills everything
not connecting the two anchors; (iii) the hard step is division by `W` with signs, which should be
done by resumming whole defects and paying the ratio (2); (iv) the result is KP machinery with a
stability bound. All four were borne out. I did not anticipate the specific identity (5)-(6).

**Step-by-step check.**

1. *Identity (5)-(6).* `P = sum_S x^S H(V^S,z)H(V^S,-z)`. `[z_i]` of each product is
   `H_i W - W H_i = 0`; `[z1 z2]` is `2(H_12 W - H_1 H_2) = 2 W_S^2 k(V^S)`. Hence
   `P = P_0 + z1 z2 P_12`, `[z1 z2] log P = P_12/P_0` as formal series (`P_0(0)=1`), and extracting
   `x^D` from `P_12 = P_0 * sum_A c_A x^A` gives (6). Exact algebra; no convergence at `x=1` is used.
   Verified. Same for (7) with `P = sum x^S H(V^S,z) H~(V~^S,-z)`.
2. *Polymer representation* (section 3, first two paragraphs of the proof). Atoms = chosen regular
   marked atoms, chosen forced labels (one version each) in each copy, retained defects with
   footprint `B_i`; components = connected components under footprint overlap. I checked that every
   constraint is internal to a component: same-copy exclusion (exclusion support is inside the
   footprint); coverage (a non-zero forced label has a non-empty record, the flag lies in some
   retained `B_i`, so the label overlaps that defect atom; conversely every flag of a retained defect
   is covered by a label touching `B_i`); coefficient values (data differ from the filled background
   only inside retained footprints, so `K(V^S) = K(V^{S cap component})`). Converse reconstruction
   holds. Every component carries at least one formal variable, so `P` is the partition function of a
   hard-core gas of components with constant term 1. Verified.
3. *Convergence.* Per-site sum of primitive weights with `e^{3 theta h}`: `theta/4` (two copies) plus
   `2 e^{3 theta - sigma} = theta/8` (at most two defect footprints through a point, `b_i >= 1`),
   total `<= theta`. Tree recursion `T_e = a_e e^{2 theta h_e} exp(sum_{f ~ e} T_f) <= a_e e^{3 theta h_e}`
   by induction since `|Y_e| <= h_e`: gives (9). KP with activities `a_gamma e^{theta h_gamma}` and
   size function `theta h_gamma`: incompatible sum `<= theta |Y_gamma| <= theta h_gamma`; test polymer
   at one site gives the rooted bound (8). Verified.
4. *(11).* A contributing cluster has connected hull union `C` containing both anchors and every
   `B_i`, `i in A`; `|C| >= d+1`; sparsity (10) gives `b(A) <= delta h`, so
   `e^{2u b(A)} <= e^{-sigma b(A)} e^{theta h/8}`, leaving `e^{-7 theta d/8}`. The stated
   `e^{-theta d/2}` has slack. Verified.
5. *(12).* For clusters confined to the common ball, exchanging the copies is weight-preserving up to
   the single sign of `z`: they cancel for each `A` before (2) is used. The rest have `h >= R`;
   the two lists pay `sigma b(A) + u(b(A cap D_V) + b(A cap D_V~)) <= 2 delta (sigma+2u) h = theta h/4`.
   Verified.
6. *(13)-(15).* Failure of (10) gives a connected set of size `l >= R` with `>= eps l` hot faces based
   in it; a depth-first tour orders them with total displacement `<= 2l`; per step
   `sum_f e^{-eps d} <= 6 coth(eps/2)^4 <= 486 eps^{-4}`; with (14) the sum is (15). Verified
   (including `coth(eps/2) <= 3/eps` for `eps <= 1`).
7. *(16)-(18).* (16) is (11) plus the trivial bound on the exceptional event. (17): conditional
   Jensen reduces to `E|f(V)-f(V~)|` for a conditionally independent copy sharing the ball of radius
   `4R`; a defect component that cannot be identified inside the ball violates (10). I checked the
   logic; I rely on DF for locality of the filling rule. (18) is the tower formula. No error found.

**Errors / gaps.** None. Hypothesis (2) is only ever used with `S` the full list. Presentation: the
ledger row does not mention hypothesis (3) (the
connected-hull-weighted norm), which is essential (see the internal audit's counterexample with a
diameter-weighted norm, which I read afterwards and find convincing).

**Is it Kotecky-Preiss in disguise? Does it need small activities?** Yes to the first: after the
identity, the estimate *is* the KP bound for the gas of components, with a standard tree-graph
majorization. The non-standard element is where the expansion is made: at zero defect fugacity
(a flag-free background, where the forced sum is 1), with the actual field recovered by exact
polynomial multiplication weighted by actual partition-function ratios. Hypothesis (2) plays the
role of a stability bound for large-field regions. As written the theorem needs smallness of the
unmarked forced activities (`<= theta/8 <= 1/128` in the weighted norm); marked ones are absorbed by
`r`. In the application the smallness is imported: the external `KBound` with budget
`forcedAllowance = exp(-M^{1/5})`, `M = exp((log log beta^)^2)` (`History.lean:72-76`,
`Activities.lean:102-104`). The internal reconstruction (`signed-replica.md`) shows that smallness can
be traded for a stricter sparsity because each forced label consumes a flag; I agree. What cannot be
dropped are the ratios (2) and sparsity: in my toy (script 5 below) the normalized mixed coefficient
along a chain of defects is *exactly independent* of a common scale factor on all activities
(norm (3) from `15` down to `1.5e-11`, `k(V) = -4.1176e-4` unchanged).

**Limiting cases / tests.** `signed_gas_toy.py` (my own 1D model, written from the statement):
identity (6) on all 64 retained sets, identity (7), vanishing of single-marker coefficients, all
exact in rationals; `c_A = 0` exactly for every `A` whose available atoms cannot connect the anchors
through `A` (43 of 64 subsets), and the support of `c_A` is exactly the set of stepping-stone chains;
`c_A = 0` exactly for subsets of defects common to two backgrounds. The weighted bound (8) holds
with enormous margin (the toy is far from sharp). Outputs in "Scripts run".

**Comparison with the internal review (read afterwards).** `signed-replica.md` is an independent
reconstruction with a different bookkeeping (independent switch variables for the two backgrounds,
explicit cumulant bound via spanning trees). It contains the same one-flag cancellation example I
used and a stronger control I did not think of (a ring of dimers showing that sparsity must be
measured on connected sets, not by padding the volume). It caught everything I caught. Nothing I
found is missing there.

### CS: coarse-shield.md

**Statement as I understand it.** Depth-`k` blocked ("retained") field of the periodic Wilson measure
at the tuned coupling, density `p_k` w.r.t. Haar. `X = beta^_k`, `l = log X`. For `k >= k_0`, all
`N >= k`, all admitted periods, every partition `A, B, C_0` of the positive links:
`I(V_A:V_B|V_C0) <= C_k sum_{a in A} exp(-c d(a,B)/X^2)`, `C_k <= C X^C`, distances in level-`k`
sites. Constants depend only on the run and the group (compact connected simply connected simple).

**Statement-first attempt.** For a density `exp(sum_Y Phi_Y)` one has, by comparing with the
product-form density obtained by deleting the potentials that read both `A` and `B`,
`I(A:B|C) <= 2 sum_{Y meets A and B} ||Phi_Y||_inf`. So for any Gibbs measure with an exponentially
decaying absolutely summable potential the claim is immediate and true at criticality. I predicted:
the proof must (a) use a two-copy swap with `I <= (1/2) E[log-ratio]`, (b) treat `E` (regular
exponent) deterministically, (c) treat `log W` by SL on sparse backgrounds, (d) fill dense defect
clusters and pay `C X` per link by finite energy, which is additive in the log-ratio, and (e) get the
rate `~ (theta/u)/footprint ~ 1/X^2`. All correct.

**Step-by-step check.**

1. *(4).* With `(a,b),(a',b')` conditionally i.i.d. given `c`: `E[D|c] = 2{KL(q||q_A q_B) +
   KL(q_A q_B||q)}`. I derived this independently (the second term is the lautum information) and
   checked it numerically to `2e-15` (script 1). Hence `I <= (1/2) E|D|`. Verified.
2. *Finite energy (2).* The external kernel is `density beta U V = sum_t likelihood(U,t) *
   prod_b Z^{-1} exp(-beta * penalty * price(V_b Q_b^{-1}))` (`Block.lean:48-67`, read by me) with
   `price in [0,2]`. So `noise(Q,V')/noise(Q,V) <= e^{2 beta kappa h}` for every `Q`, and the bound
   survives the positive mixture and the integral over `U`. This is a property of *any* law pushed
   through a product kernel with bounded log-density, for an arbitrary parent law (script 1 item 4,
   script 2 item (c): the bound is attained, uniformly in the parent correlation length).
   `beta_{N,p,k+1} <= 2 beta^_{k+1}` is `Conv.band` (`History.lean:209`); `beta^_{k+1} <= 2 beta^_k`
   "eventually by the schedule" I did not verify. Verified otherwise.
3. *Vacuum decomposition.* `Rep.eval = exp(exponent) * gas`, `exponent = v|sites| - inChannels -
   additive` (`History.lean:167-170`); `gas = sum_b [admissible] prod K_i`, `admissible` = pairwise
   disjoint supports and union of inventories equal to `flags threshold U`; `K_i != 0` implies
   `support cap flags = inventory` (`Activities.lean:54-55, 84, 114-129`); `KBound`: `forall U,
   ||K_i U|| <= b_i` and `sum_{i: x in support_i} exp(supportExponent * coverNumber) b_i <= budget`
   (`Activities.lean:102-104`); `UsesFinal` locality with one plaquette layer (`Masks.lean:85-104`).
   These match hypothesis (1) and the sup-norm form of (3) of SL. The representation is asserted for
   every `m <= N` with level-`m` budgets (`Selected.represents`, `Conv`), i.e. uniformly in `N` and
   `p`. I confirm the *correspondence of definitions*; whether `Selected` is actually proved for the
   witness is outside this track (X1b: not compiled locally).
4. *Hull conversion.* Cover number in balls of max-radius `ceil(l^2)` gives hull size
   `<= C (1+l^2)^4 n`, so `theta = c_0 (1+l)^{-8}` is admissible, and the hit sum is
   `<= C e^{-M^{1/5}} <= theta/8` eventually. Verified as arithmetic.
5. *Regular exponent (3).* I read `PathActions.lean` in full. `baseTerm` contains the selector
   `kept`, which tests *all* faces with allowance `t e^{sep/relaxation}`; since chords are `<= 2` it
   is automatic beyond `relaxation * log(2/t)`, so the term is local with radius `O(l^2)` as the note
   says. Row sums carry `e^{sigma * length}` weights, atoms are masked. The decomposition into bounded
   local terms with exponential diameter weight is plausible and the power of `l` is immaterial. I did
   not re-derive the constant `U_k <= C X (1+l)^{12}`. No error found.
6. *Hot faces.* `ReplicaChessboard.purchased` is a statement about `scene H N p k` (the level-`k`
   law), for all `N >= k` and `p`, one function per cell, cells of side `<= l^2`, price `e^{-4 l^11}`
   per cell holding the indicator of a face with chord above `cool = g l^12` (`Rite.lean:15`). The
   passage to arbitrary lists (`e^{-(2/3) l^3 b}` by keeping the largest of `<= 6 l^8` classes) is the
   project's; it is elementary and correct given translation invariance.
7. *Section 3, common mask and cancellation.* For separated `A, B` no plaquette contains both kinds
   of link, so the union of hot faces is the same for the crossed pair; one mask serves all four
   fields; DF fills each component from its own interface with a rule of radius `w = O(R)`. Clusters
   of `log Q - log P` avoiding `A^+` cancel by identity, those avoiding `B^+` by exchanging copies; I
   checked that filled data, flags and defect atoms agree as required. (6) follows from the rooted
   bound and (5). (7): `[x^{D_0}]Q/[x^{D_0}]P <= sum_S |[x^S] e^{L_*}| e^{2u b(S)} <= e^{calL}` by
   submultiplicativity; the reverse likewise. Two-sided and with no smallness of `calL`. Verified
   (also numerically, script 1 item 5).
8. *Section 4, removal and expectation.* Removing every component contained in any violating witness
   leaves a list satisfying (5) (a new violation would have been an old one and would have lost all
   its components). `H <= sum_x sum_{j >= r_x} (2j+1)^4 1[violation (x,j)]`; the probability is (15)
   with `K = l^3/3 - log 2` (each face of the union assigned to one of the two copies, each copy has
   the unconditional law). `|D - D'| <= 16 C X H` by finite energy. `eps = X^{-2} <= delta/B_*` and
   `K >= 5 + log(486 eps^{-4})` hold eventually. Verified.
9. *Near links.* Chain rule; `I(A_near:B|C_0) <= E KL(law(A_near|rest) || law(A_near|C_0)) <=
   2 C X |A_near|`; the second term again conditions on the entire complement. Verified.
10. *Section 5* (infinite-volume passage): read, plausible, not verified.

**Errors / gaps.** None in the project's argument. Three things a reader must not miss:

* **Regime.** The standing requirement `g l^12 < c_* t = c_* g M` with `c_* <= 1/4` (DF) and
  `M = exp((log l)^2)` means `(log l)^2 > 12 log l + log 4`, i.e. `log l > 12.1`, `l = log beta^_k >
  1.8e5`, `beta^_k > exp(1.8e5) ~ 10^79000` (my arithmetic; the external lemma `narrow`,
  `Rite.lean:28`, has the same requirement `4 g l^12 <= g M`). "Sufficiently fine fixed depth" is not
  vacuous in an asymptotically free hierarchy, but it starts at inverse couplings of this size. No
  numerical statement about any accessible lattice follows, and the constants `X^C`, `X^2` are
  correspondingly astronomical in lattice units.
* **Rate.** The decay length is `X^2/c` level-`k` sites, i.e. `l_0 X_k^2/(c D_k)` physically, which
  tends to zero. The note says so and warns against reading it as a mass. Correct.
* **Uniformity in `N`** is not established by this note; it is the content of the external
  `Selected`/`Conv` (a Balaban-type effective-action representation with level-`k` norms for every
  `N >= k`) and of the witness-specific `Poetry` rates. If those fail, CS collapses to the trivial
  finite-energy bound `I <= 2 C X min(|A|,|B|)`.

**Answer to "is CS more than quasi-locality of a Gibbs specification, and where does it come from?"**

* For an honest Gibbs measure with a uniformly absolutely summable, exponentially decaying potential
  CS is the two-line bound above and holds at criticality and at phase coexistence. Tests:
  `hmm_chain.py` (a) and `gaussian_chain.py` (a): for a noisily retained 1D Ising chain and a
  block-averaged Gaussian chain the decay rate of the shielded information converges to a positive
  constant as the hidden correlation length diverges (Ising, `eps=0.2`: rate `0.27` at `xi=10^4` and
  `0.264` at `xi=inf`, against `2/xi = 2e-4` and `0`; Gaussian: rate `3.97` per retained site for
  `m <= 0.03`, against `2mb = 0.18 ... 0.018`). For the mixture of two product measures (`xi = inf`)
  it still decays. So a CS-type bound cannot distinguish a gapped law from a critical or multi-phase
  one.
* The retained law is **not** shown to be Gibbsian, and CS does not need it to be. `log p_k = E +
  log W`; `E` is uniformly quasi-local (given the inputs), but `log W` is the logarithm of a
  mandatory signed sum and is controlled only on backgrounds whose hot-plaquette components are
  sparse. On backgrounds with dense hot regions the note makes no locality claim at all: it fills the
  offending components and pays `C X` per filled site. That suffices for an *averaged* quantity
  because the cost is additive in the log-ratio and such regions are improbable. So what is proved
  is an L^1 quasi-Markov property ("weakly Gibbsian" in the sense of Bricmont-Kupiainen-Lefevere
  and of the Bertini-Cirillo-Olivieri papers the note cites; from memory, unverified). This is
  exactly the room the Griffiths-Pearce / van Enter-Fernandez-Sokal pathologies need: if the fine
  system constrained by an atypical block configuration is non-local, that happens on configurations
  the note treats as exceptional. The note does not exclude such configurations and does not have
  to. Large-plaquette events *can* create non-local conditional dependence as far as this proof
  knows; their contribution is bounded by `C X * E[filled volume]`.
* The quasi-locality itself has four sources: (i) external, class C: the representation
  `p_k = const e^E W` with level-`k` norms uniform in `N`; (ii) external plus an elementary project
  step: joint rarity of arbitrary lists of hot faces (the internal audit shows that one-point rarity
  would not suffice); (iii) class A: finite energy from the last product noise, which supplies the
  stability ratios (2) of SL once `E` is local; (iv) class A/B: DF repair and SL.
* So CS is "more" than the Markov property only in the sense that the object is not known to be
  Gibbs and the forced sum has to be handled; it is "less" in that it gives no uniform (sup-norm)
  quasi-locality. Its information content about the infrared is nil, as the note itself states.

**Comparison with internal reviews (after the fact).** `reviews/coarse-shield.md` raised the two
points that matter for correctness (a cluster may read a filled region whose retention variable is
absent, hence the enlarged contact sets; a one-sided ratio bound has the wrong sign, hence the
two-sided extraction). Both are handled in the proof as I read it, and I had checked both. The audit
adds two counterexamples to weakened inputs (diameter instead of connected size; marginal instead of
specified-set rarity) that I had not constructed and that I find correct on reading. Neither review
comments on the size of `k_0`. Both treat the Lean inputs by source inspection, as I did.

### PA: phase-area.md

**Statement as I understand it.** `D_A(v,v') = log[p(v)p(v')/(p(S_1)p(S_2))]` for the exchange of
the link set `A` between two independent samples of the depth-`k` law. (1): `E exp(q_k|D_A|) <=
exp(C_k |bd A|)`, constants independent of `N`, period, `A`. (6): `D(mu||mu_A x mu_{A^c}) +
D(mu_A x mu_{A^c}||mu) <= C_k|bd A|`. (7): for the limit law `nu`, disintegrated over the invariant
sigma-field of time translation by one reference unit, `D_{1+q_k}(nu_{xi,A}||nu_{zeta,A}) <= C_k|bd A|`
for all pairs in a conull set and finite `A`. Section 4: if one component satisfies Gaussian
concentration (8) with `C_R = o(R)` on cubes of radius `R` (l^2-gradient normalization), `nu` is
time-ergodic; section 5: the full exterior tail is trivial.

**Statement-first attempt.** For a Gibbs measure with summable potential one has, pointwise,
`|D_A| <= 4 sum_{Y crossing} ||Phi_Y|| <= C|bd A|`, and restrictions of two Gibbs states for the
same specification have density ratio in `[e^{-C|bd|}, e^{C|bd|}]`: textbook. I expected the note to be the weak-Gibbs
version. I recorded two worries: (1) a moment bound under `mu x mu` gives a bound for a pair of
components only with a factor `1/(w_i w_j)`, so "no inverse probability loss" needs a real argument;
(2) with an l^2 normalization, entropy and concentration are both linear in the time extent, so a
finite log-Sobolev constant could only force ergodicity if a volume-versus-surface gain is available,
which is unclear for spatially inhomogeneous components.

**Step-by-step check.**

1. *Deterministic bound (3).* Marks: hot faces of either original plus every plaquette with links of
   both colours (`<= C|bd A|`), which cover the hot faces of all four fields. The cluster
   cancellation needs no separation. After the greedy deletion, a surviving cluster rooted at
   `x in A^+` has hull size `>= r_x = max(1, d(x,B^+))` and pays its defects by the complement of
   (2). Counting: a path from an `A`-endpoint through `x` to an `A^c`-endpoint contains a vertex
   incident to both colours (walk along it: the first vertex has an `A` link; if a vertex has only
   `A` links so does the next), so `x` lies within `r_x + 2w` of `bd A` and
   `sum_x e^{-c r_x} <= C_k|bd A|`. Verified.
2. *Greedy tail (4)-(5).* Strict violation at deletion gives `sum_j |T_j| <= H/delta`;
   `H <= B_*(Q + Cs)`. Each witness lies within `|T_j|` of a root near the boundary; concatenated
   tours have total length `<= C''(m + Cs)/eps`; allocations `<= 2^{m + C_k s}`; per entry
   `486 eps^{-4}`; price `e^{-Km}`. Hence `Pr(Q = m) <= exp(C_k s - Km/2)` and (1) with
   `q_k < K/(2 C'_k B_*)`, i.e. `q_k` of order `l^3 M^2/X^2 = X^{-2+o(1)}`. Verified.
3. *(6) and the Renyi form.* `d(mu x mu)/d(S_A)_*(mu x mu) = e^{D_A}` because the swap is a
   Haar-preserving involution; `E[D_A] = 2(I + lautum)`; data processing to the first copy.
   Verified.
4. *Section 3, no inverse probability loss.* My worry (1) is resolved correctly. The mechanism:
   the hot-face price holds for *arbitrary lists*, in particular for unions of far time-translates
   of one list, so `E[(time average of 1_B)^j] <= e^{-(2/3) l^3 m j} + o(1)`; by the mean ergodic
   theorem `||nu_xi(B)||_{L^j(rho)} <= e^{-(2/3) l^3 m}` for every `j`, hence the price holds in
   almost every component and under conditioning on any invariant event of positive measure, with
   the same exponent. The deterministic bound (3) is pointwise, and (5) uses only list prices of the
   two input laws separately, so it holds for pairs of conditioned laws with the same constants.
   The weights approximating invariant events can be taken to depend on links outside `A`, so they
   are unchanged by the swap and the likelihood ratio is still `e^{D_A}`. The crude factor
   `1/(nu(E)nu(E'))` is used only on the tail `Q > m_0`, which is removed last. Lower semicontinuity
   and martingale convergence along a generating sequence of finite partitions give (7). I checked
   the logic of each step; the interchange of the cutoff limits with fixed weights I accept on the
   strength of the equicontinuous window densities (last noise) without a line-by-line check.
5. *Section 4.* (9): for `f = sum_x w_x a_x`, the variational formula with (7) and (8) gives
   `(sum_x w_x d_x)^2 <= 2 C_k|bd A| C_a C_R sum_x w_x^2`; `w = d` gives
   `sum_x d_x^2 <= C' C_R R^3`. Integrating over `zeta`: `int d_x^2 >= Var_rho(nu_zeta(a_x))`, and
   this variance is the same for every `x` because `nu` is stationary under all grid translations and
   spatial translations commute with the time shift. So `R^4 Var <= C' C_R R^3`. My worry (2) is
   resolved: the gain is the full four-dimensional cube against its three-dimensional boundary, and
   spatial inhomogeneity of single components is harmless because only the variance over components
   is needed, which is homogeneous. Verified.
6. *Section 5.* (10) by joint convexity of the order-`r` power divergence (the pair
   `(alpha x beta, S_*(alpha x beta))` is affine in the mixing weights `s_i t_j`), (11) by projection
   and the chain rule; the tail argument repeats step 5 with conditional means. Checked in outline.
   The "singleton observable character" sentence uses another file I did not read.

**Errors / gaps.** None found. Presentation: the symbols `Q` and `H` are each used for two things.

**Is PA more than the standard fact?** Conceptually no. For a measure with a local absolutely
summable specification, (1) holds pointwise with `q = infinity`; (7) is the statement that the
ergodic components of a stationary Gibbs measure are Gibbs for the same specification and hence
have boundary-order relative entropy on boxes; section 4 is "Gaussian concentration implies
uniqueness" (Chazottes-Redig, cited by the note; Chazottes-Moles-Redig-Ugalde, from memory,
unverified). What the note adds is technical: it gets a positive-order exponential moment without a
uniform potential, and a per-component statement without weights, using only the list price.
What (1) genuinely excludes is mean-field-type coexistence: for the mixture of two product measures
the exchange cost is volume-order (`hmm_chain.py` (d): `E|D_A| = 0.94, 2.08, 3.38, 4.07` for
`|A| = 2, 4, 6, 7`, against saturation at `0.36` for `xi = 2`), while its shielded information still
decays. So PA is a statement about locality of the specification, with no dynamical content. The
note says as much ("The comparison by itself gives no concentration or physical gap").

**Comparison with internal reviews.** `phase-area-audit.md` identifies the same critical point (an
unweighted moment does not transfer to rare exterior restrictions; it gives an explicit two-state
control) and the same resolution (the `j`-th power of time averages). It also notes the equal-weight
test can fail and signed weights are needed, which matches step 5. I found nothing they missed, and
they found nothing in the reviewed text that I missed.

### CL: coarse-line.md

**Statement as I understand it.** `X, Y` = depth-`k` field on `B_J x [-1,0]` and `B_J x [s,s+1]`,
`B_J = [-1/2, J-1/2] x [-1,1]^2`, units of `l_0`. `I(J,s)` = unconditional mutual information.
Hypothesis (1): `liminf_s (1/s) log i_k(s) <= -2m` with `i_k(s) = liminf_J liminf_i liminf_N I/J`,
for an unbounded set of depths `k` with common `m`. Conclusion: no spectrum in `(0, m/l_0)` in every
covered phase. Variant (2): `I(L, c log L) <= L^{alpha + o(1)}` gives `m = (1-alpha)/(2c)`.

**Statement-first attempt.** Direction and factor: information dominates squared bounded correlations
(Pinsker), a reflected time correlation of a vector with spectral support at `E` decays like
`e^{-sE}`, so `I >= c e^{-2sE}` and information decay at rate `2m` excludes energies below `m`.
A liminf in `s` suffices by log-convexity. I flagged three issues: extensivity (a single-pair Pinsker
bound loses `J`, and variance-normalized bounds are false; a law frozen along `x_1` has `I/J -> 0`
with no temporal decay, so some structure killing spatially static information is needed);
completeness of readouts from thin strips of a blocked field; and that the hypothesis is the
information-theoretic form of the gap. All three are exactly the points the note addresses, and the
first is solved in a way I had not foreseen (reflection-odd probes).

**Step-by-step check.**

1. *(3).* By convexity on `[-1,1]` and conditional independence given the fine field,
   `E exp(sum u_j F_j) <= Tr prod_j (cosh u_j S + sinh u_j A_j)/Tr S^L` with `S = T^d` the one-cell
   spatial transfer and `A_j` the cell operator with the conditional mean inserted. Oddness under the
   reflection about the cell centre makes the kernel antisymmetric, hence `A_j^* = -A_j`;
   `|A_j^0(x,y)| <= T^w(x,y)` and the half-integer pads combine into integer powers in the cyclic
   product, so `||A_j||_L <= ||S||_L` for even `L`. Schatten-Holder plus
   `||S + tA||_p^2 <= ||S||_p^2 + 4t^2||A||_p^2` gives
   `log E exp <= sum_j [log cosh u_j + (1/2) log(1 + 4 tanh^2 u_j)] <= (5/2) sum u_j^2`. Verified.
   The coefficient 1 in front of `||S||_p^2` is what makes the product over `L` cells harmless; at
   `p=2` it is the orthogonality `Re Tr(SA) = 0`. Numerically (script 4) the worst ratio
   `(||S+tA||_p^2 - ||S||_p^2)/(t^2||A||_p^2)` found in 4000 random trials reproduces
   `2^{1-2/p}` to five digits for each `p` tested, consistent with the cited Bhatia-Zhan constant
   and with `C = 3/2`.
2. *(4).* Donsker-Varadhan for `P_{X|Y=y}` against `P_X` with test function `sum u_j F_j`, optimized
   at `u_j = E[F_j|y]/(2C)`, integrated over `y`: `sum_j E|E[F_j|Y]|^2 <= 4C I(X:Y)`. Verified.
   Tested on a 2D Ising torus with finite-volume long-range order along the strip direction
   (far spin-spin correlation `0.99`): odd probes satisfy (3) with observed constant `<= 0.43`
   and (4) with ratio `<= 0.045` of the allowed value; the even control `G_j = x_{2j}` reaches
   `2.79` at six cells and grows linearly with the number of cells (it is the variance of the total
   magnetization per cell), so oddness is doing the work.
3. *(6).* `Theta DF` and `tau_s DF` lie in the two strips (heights in `(1/4,1/2)`, spatial
   coordinates within `1/20 + 2 eps + 1/40 < 1/2` of the cell centre). `D = (1-R_0) + (1-R_eps)R_0`
   splits into two terms, each odd about its own centre. Four real first-strip terms, caps `2M` on
   both sides, `2 sqrt(C I/J)` each: `32 M^2 sqrt(C I/J)`. Non-negativity from positivity of the fine
   time transfer applied to the conditional means. Verified.
4. *(7)-(9).* `C(t) = sum |B_ab|^2 lambda_a^{tD} lambda_b^{n-(2+t)D}/Z` is log-convex in `t`, hence the
   chord. With the readout error used only at times `0` and `t`:
   `C_DW(t) <= eta + (C_DW(0)+eta)^{1-t/s} (32 M^2 sqrt(C i_k(s)))^{t/s}`; along the good `s`,
   `(sqrt(i_k(s)))^{t/s} -> e^{-mt}` and `M^{2t/s} -> 1` before `k` is changed. So
   `C_DW(t) <= C_DW(0) e^{-mt}`. The factor 2 is the square root; the direction is right; a sparse
   sequence of `s` suffices. For (2): `(L^{(alpha-1)/2})^{t/(c log L)} = e^{-(1-alpha)t/(2c)}`.
   Verified.
5. *Physical passage.* (9) bounds the phase average of the Laplace transforms of the spectral
   measures of `(1 - U(2 eps e_1)) v_chi(W)`; an averaged measure with `int e^{-tE} <= e^{-mt} * mass`
   for all integer `t` has no weight below `m`. Totality of the restricted words is a
   Reeh-Schlieder-type argument; then `1_{(0,m)}(H)(1 - U(2 eps e_1)) = 0`, so any spectrum in the
   band sits on `p_1 in (pi/eps)Z`, which a small boost contradicts. I read these paragraphs and the
   corresponding section of `coarse-information.md`; the strategy is standard and I saw no flaw, but
   I did not verify the domain and distribution-theoretic details. They rest on the external
   reconstruction satisfying the spectrum condition, Lorentz covariance, cyclicity, full phase
   support and convergence of the literal pairings.

**Errors / gaps.** None found.

**Where the external reconstruction is used.** (a) the three readout hypotheses of section 3
(bounded coarse functions approximating each fixed word to accuracy `eta` at all large levels,
disjoint random inputs for disjoint footprints, commutation with reflections/translations): these
are the project's reading of the witness (`Block.lean` locality, `Dine`, `FinalG.inTime`,
`Telescope`), described by the note as "outside the limited formal replay"; X1b grades the key
citation A- (the Lean lemma gives bounded error, arbitrarily small error comes from another
lemma, shrinking supports are a project deduction). (b) everything in step 5. (c) the fact `4 | L`.
Section 2 itself uses only reflection positivity of the Wilson action in a spatial direction with a
non-negative kernel, plus the stated properties of the probes, and is class B (class A when the
probes are functions of the fine field).

**Is the hypothesis as hard as the gap?** At least as hard: it implies the gap by this theorem, and
it bounds, per unit length and uniformly, *every* bounded correlation between the strips of a
classical blocked field, which is more than decay of any fixed family of correlators. A gap does not
obviously imply it (passing from L^2 decay to entropy decay needs a hypercontractivity- or
nuclearity-type input). Heuristically it is the natural form of the gap (`hmm_chain.py` (b):
unshielded information decays at exactly twice the correlation rate, `2.000, 1.000, 0.4007` against
`2/xi = 2, 1, 0.4`), and the per-length normalization usefully removes the O(1) information carried
by a phase label. The only bound available is the trivial ceiling of section 5 with no decay in `s`.
The requirement "unbounded set of depths with common `m`" is essential: the internal review's
gapless scalar control with one forgetting level shows a single depth can have zero information.
So CL is a correct relocation of the difficulty, honestly labelled ("The required exponential
estimate on the interacting law is open").

**Comparison with internal reviews.** `odd-line.md` gives the same singular-vector proof I checked and
the sharpness example I had computed by hand (`S = diag(1,0)`, `A` the 2x2 rotation generator:
`1 + 2t^2`). `coarse-line-audit.md` section 1 passes the same steps and adds a point about private
randomness in the entropy step that I agree with. Its sections 2-5 are new material that the ledger
itself marks as awaiting review; I did not audit them. `coarse-information.md` section 6 contains
two controls (information loss at one blocking step; a gapless model passing a single-level test)
that sharpen the scope beyond what I had written.

---

## Explicit answers to the assigned questions

**Q1. Hypotheses, by origin.**

| Result | External construction (class C, where claimed) | Project's own lemmas | Open inputs |
| --- | --- | --- | --- |
| SL | None (abstract theorem). Its use for source coefficients would need the marked expansions (7.4), (22.7) of the November informal paper | Everything; DF only for (17) | None |
| CS | `p_k = const e^E W` for all `k <= N` with level-`k` norms (`History.lean`: `Rep.eval`, `Conv`, `Selected.represents/steps`); forced labels, exact coverage, eligibility, sup-norm hit budget `e^{-M^{1/5}}` with cover-number weight (`Activities.lean`, `Masks.lean`, `Support.lean`); path actions and stage constants (`PathActions.lean`, `Request.lean`); product last noise and coupling band (`Block.lean`, `Conv.band`); separated-array chessboard (`ReplicaChessboard.purchased`, needs `Poetry`, `G.Simple`, `Selected`); translation invariance (`Law.lean` `retune`). `Poetry` holds only for the witness term | DF repair; SL; conversion of cover-number to hull norms; bound (3) on `E`; pigeonhole to arbitrary face lists; two-copy identity; removal scheme; traversal count | None named. All external inputs are unvalidated |
| PA | Same as CS, plus existence and stationarity of the ordered limit law | Greedy deletion and its tail; inheritance of list prices by components; Renyi limits; concentration argument | Hypothesis (8) (concentration in one component) is assumed, not proved; "character factor" for the last sentence |
| CL | Readout hypotheses (project's reading of the witness, partly beyond the Lean statements); reconstruction: point-word vectors, cyclicity, spectrum, covariance, phases, convergence of literal pairings; `4 \| L` | Section 2 lemma; chord; small-box totality argument; ceiling | The information bound (1) or (2) |

General probability/analysis valid for any law of the stated abstract type (class A/B): the
two-copy identity and `I <= (1/2)E|D|`; finite energy from a product last-noise kernel for an
arbitrary parent law; the pointwise area bound for summable potentials; the likelihood/involution
identities behind the Renyi statements; inheritance of a tensorizing list price by ergodic
components; the surface-versus-concentration argument given (7); SL in full; the coefficient
extraction (7) of CS; the traversal bound (15); CL section 2 and the chord (7) for any
reflection-positive lattice model with non-negative transfer kernel; the trivial ceiling. Class C:
every sentence of the form "the retained Wilson law at depth `k` satisfies ..., uniformly in `N`
and period".

**Q2.** Answered under CS above. In one sentence: CS is an averaged quasi-Markov property of a law
that is not shown to be Gibbsian; the quasi-locality is imported from the external effective-action
representation, the project supplies the treatment of the forced sum, and the proof neither
establishes nor needs uniform quasi-locality, so it is compatible with (and silent about)
non-Gibbsian pathologies on exceptional configurations.

**Q3.** Answered under SL above.

**Q4.** Answered under PA above. The exchange argument and the Renyi bound are correct; the
concentration corollary is correct, with hypothesis (8) in the l^2-gradient normalization where
`C_R = const` is the natural (log-Sobolev) case, so the hypothesis is satisfiable in principle and
the corollary is not vacuous.

**Q5.** Answered under CL above. Direction correct, factor `2m` correct, liminf in `s` legitimate.

**Q6. Real estimate, standard machinery, or relocation; and overstatements.**

* SL: standard machinery re-derived with one neat device. Correctly described in the ledger except
  for the missing hypothesis (3).
* CS: a real but modest estimate conditional on the construction; ultraviolet-scale locality only.
* PA: standard fact in a weak-Gibbs setting; the corollary is a necessary condition for the
  project's log-Sobolev route, with no content about the gap.
* CL: section 2 is a real small estimate; the theorem is a relocation of the difficulty.

**Q7.** Toy tests are listed under "Scripts run".

---

## Things the project claims that the proofs do not support

No mathematical overclaim was found in the four proof files; each states its conditional status in
its header and its limits in a closing section. The following are differences of emphasis between
the proofs and the summaries.

1. `STATUS.md` line 21 ("**What is controlled.** For simply connected groups, the conditional
   information between interiors given the whole complement decays exponentially in separation,
   uniformly in parent cutoff and period.") omits three qualifiers present in the proof and the
   ledger: *conditional on the November construction* (the proof is a "conditional derivation"),
   *simple* (the chessboard input takes `G.Simple`), and *at sufficiently fine fixed depth*. Under a
   heading "What is controlled" this reads as an established property of Wilson measures. It is an
   implication from an unassessed construction.
2. `STATUS.md` line 19 states the exchange bound without the conditional ("Mathematical result
   conditional on the history estimates" in the proof; "Conditional on the history" in the ledger).
3. Nowhere do STATUS, the ledger or the proofs say how fine "sufficiently fine" is. By the stated
   parameter relations it is `beta^_k >~ 10^79000` (see CS). This does not make anything false, but
   a reader of "at fixed depth" should know that no computation at any accessible depth is covered.
4. Ledger SL: "actual positive ratios on locally repaired fields and sparse defects imply exponential
   localization" omits the connected-hull-weighted activity norm (3), without which the statement is
   false (internal audit counterexample).
5. Ledger CL: "information per length <= exp(-2ms+o(s)) ... implies a gap" does not mention that the
   readout hypotheses are the project's own reading of one witness term and partly go beyond what
   the Lean text states (X1b items 34, 36).
6. Minor: `coarse-shield.md` cites `PathActions.lean#L25-L235` for a 231-line file (already noted
   by X1b).

---

## Scripts run (commands and outputs)

All from the repository root with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`, system `python3`
(3.12.3, numpy 1.26.4), `-B` flag. All exit 0. Peak memory below 0.5 GB.

**0. The project's own experiments** (`python3 -B ym/experiments/{defect_replica,conditional_swap,
area_exchange,odd_line}.py`): all four exit 0. Last lines: "vacuum-ratio control at S={1}: ...
unweighted sum=6/5 (fails)" (intended control); "all exact rational conditional-swap regressions
passed"; "all exact-rational assertions passed"; "two-line MI: n=4, ||corr||^2=0.000207935267 <=
4*C*I=0.0393851977 ... PASS".

**1. `python3 -B ym/external-review/fable/scripts/M9/swap_identities.py`** (0.4 s)

```
1. two-copy identity  max |E[D] - 2(I+L)|            = 1.776e-15
2. Gibbs bound        max I(A:B|C) / (2 eps)          = 0.0580 (must be <= 1)
3. likelihood identity max relative error             = 3.217e-15
4. finite energy      max |dlog p| / (w * #changed)   = 1.0000 (must be <= 1)
5. coefficient extraction max (log ratio - cal L)     = -1.768e-04 (must be <= 0)
```

**2. `python3 -B ym/external-review/fable/scripts/M9/hmm_chain.py`** (9 s). 1D Ising chain,
correlation length `xi`, observed through site noise `eps`; exact enumeration.

```
(a) I(V_A:V_B|V_C), |A|=|B|=3, C = h middle sites; rate = -d log I / dh on the last two h with I > 1e-11
    eps    xi        h=1         h=2         h=4         h=6         h=8         h=10       rate    2/xi
    0.05  1.0       2.647e-04   2.109e-06   1.234e-10   7.105e-15   0.000e+00   8.882e-16  4.8732  2.0000
    0.05  3.0       7.909e-03   6.508e-04   2.648e-06   1.125e-08   4.837e-11   2.078e-13  2.7248  0.6667
    0.05  10.0      4.745e-02   1.020e-02   2.761e-04   7.536e-06   2.069e-07   5.704e-09  1.7955  0.2000
    0.05  100.0     1.395e-01   5.057e-02   4.646e-03   4.286e-04   3.959e-05   3.659e-06  1.1907  0.0200
    0.05  10000.0   1.733e-01   7.331e-02   1.079e-02   1.644e-03   2.518e-04   3.862e-05  0.9375  0.0002
    0.05  inf       1.738e-01   7.388e-02   1.119e-02   1.825e-03   3.088e-04   5.343e-05  0.8772  0.0000
    0.2   1.0       5.708e-04   3.488e-05   1.279e-07   4.696e-10   1.725e-12   4.441e-15  2.8036  2.0000
    0.2   3.0       1.485e-02   4.174e-03   3.111e-04   2.330e-05   1.747e-06   1.310e-07  1.2951  0.6667
    0.2   10.0      7.024e-02   3.601e-02   9.160e-03   2.334e-03   5.952e-04   1.518e-04  0.6831  0.2000
    0.2   100.0     1.525e-01   1.051e-01   5.052e-02   2.467e-02   1.208e-02   5.922e-03  0.3566  0.0200
    0.2   10000.0   1.686e-01   1.213e-01   6.538e-02   3.686e-02   2.129e-02   1.248e-02  0.2670  0.0002
    0.2   inf       1.687e-01   1.215e-01   6.557e-02   3.705e-02   2.148e-02   1.267e-02  0.2642  0.0000
    eps=0 (no noise, exact Markov):  8.88e-16

(b) unconditional I(V_A:V_B), |A|=|B|=2, separation s (middle unobserved), eps=0.1
    xi     rate fitted over s=8..12   2/xi (correlation rate is 1/xi)
    1.0    2.00005                    2.00000
    2.0    1.00000                    1.00000
    5.0    0.40072                    0.40000

(c) finite energy: max over V and single-site flips of |log p(V') - log p(V)|, n=12
    eps=0.05: bound log((1-eps)/eps)=2.9444;  xi=1.0: 1.2681;  xi=10.0: 2.8931;  xi=10000.0: 2.9444;  xi=inf: 2.9444
    eps=0.2: bound log((1-eps)/eps)=1.3863;  xi=1.0: 0.6373;  xi=10.0: 1.3696;  xi=10000.0: 1.3863;  xi=inf: 1.3863

(d) exchange of the left half A (|A| = n/2) between two independent samples, eps=0.2, q=0.25
    xi       n :  E|D_A|     log E exp(q|D_A|)    [1D boundary = one point]
    2.0      4 :    0.3349     0.0898
    2.0      8 :    0.3613     0.0965
    2.0      12:    0.3623     0.0968
    2.0      14:    0.3623     0.0968
    20.0     4 :    0.8065     0.2437
    20.0     8 :    1.3241     0.4280
    20.0     12:    1.5353     0.5081
    20.0     14:    1.5839     0.5268
    inf      4 :    0.9399     0.2940
    inf      8 :    2.0820     0.7784
    inf      12:    3.3837     1.4296
    inf      14:    4.0735     1.7959
```

Reading: (a) the shielded-information rate does not track `2/xi` and stays positive at `xi = inf`
(entries below about `1e-13` are rounding noise); (b) unshielded information decays at twice the
correlation rate; (c) the last-noise finite-energy bound is attained and independent of `xi`;
(d) boundary law for finite `xi`, volume law for the mixture of two product measures.

**3. `python3 -B ym/external-review/fable/scripts/M9/gaussian_chain.py`** (0.2 s). Massive Gaussian
chain, block average of 3 sites plus unit noise.

```
block size b=3, noise sigma=1.0, |A|=|B|=4 retained sites, ring n=2w+2h
(a) shielded I(V_A:V_B|V_C) and (b) unshielded I(V_A:V_B); rates fitted between h=8 and h=14
     m       2mb       I_cond(h=4)  I_cond(h=8)  I_cond(h=14)  rate_cond   I_unc(h=8)   I_unc(h=14)  rate_unc
     1.0     6.0000    3.284e-17    8.434e-31    3.471e-51      7.8232     1.107e-23    9.928e-39     5.7745
     0.3     1.8000    1.770e-09    3.160e-17    7.534e-29      4.4604     5.850e-08    1.242e-12     1.7933
     0.1     0.6000    4.483e-08    4.592e-15    1.505e-25      4.0236     4.498e-03    1.230e-04     0.5999
     0.03    0.1800    7.648e-08    9.678e-15    4.352e-25      3.9708     3.076e-01    1.030e-01     0.1823
     0.01    0.0600    8.049e-08    1.038e-14    4.740e-25      3.9683     1.189e+00    7.783e-01     0.0706
     0.003   0.0180    8.096e-08    1.046e-14    7.061e-25      3.9032     2.363e+00    1.911e+00     0.0353
(c) effective interaction of the retained field: |precision(V)[0, r]| / precision(V)[0,0], n=40
     m=1.0  : r=1: 3.56e-02  r=2: 7.13e-04  r=4: 2.86e-07  r=6: 1.14e-10  r=8: 4.58e-14
     m=0.1  : r=1: 4.05e-01  r=2: 5.42e-02  r=4: 9.69e-04  r=6: 1.73e-05  r=8: 3.10e-07
     m=0.01 : r=1: 4.31e-01  r=2: 5.93e-02  r=4: 1.12e-03  r=6: 2.13e-05  r=8: 4.04e-07
```

Reading: the retained field is not Markov, its effective interaction is short-ranged with a range
set by the blocking and independent of the mass, and the shielded information measures exactly that.
The smallest entries (below about `1e-24`) are limited by binary64 cancellation; the `m=1.0` row and
the last digit of the `m=0.003` rate should not be relied on.

**4. `python3 -B ym/external-review/fable/scripts/M9/odd_schatten.py`** (about 4 minutes, dominated by
one 4096-dimensional norm).

```
1. Schatten: max over random trials of (||S+tA||_p^2 - ||S||_p^2)/(t^2 ||A||_p^2)
   p=2.0  : max ratio 1.00000   (note needs <= 4; 2^(1-2/p) = 1.00000)
   p=2.5  : max ratio 1.14869   (note needs <= 4; 2^(1-2/p) = 1.14870)
   p=3.0  : max ratio 1.25991   (note needs <= 4; 2^(1-2/p) = 1.25992)
   p=4.0  : max ratio 1.41420   (note needs <= 4; 2^(1-2/p) = 1.41421)
   p=6.0  : max ratio 1.58739   (note needs <= 4; 2^(1-2/p) = 1.58740)
   p=10.0 : max ratio 1.74109   (note needs <= 4; 2^(1-2/p) = 1.74110)
   p=inf  : max ratio 1.99998   (note needs <= 4; 2^(1-2/p) = 2.00000)
2. cyclic trace: max log(lhs)/sum u^2 = 0.6390 (must be <= 2.5); trials with lhs <= 0 (bound trivial): 0
3. 2D Ising torus, odd one-cell probes on row 0 (X = row 0, Y = row s)
   Lx Lt s  beta  h     far-corr   sup log E e^{uF}/|u|^2 (odd)  even control (random u / const u)   sum_j E|E[F_j|Y]|^2   I(X:Y)      ratio/(4C), C=5/2
   8  4  1  0.2  0.0     0.00677     0.42332                       0.5451 /    0.5541          8.3345e-02          1.8720e-01  0.0445
   8  4  1  0.44 0.0     0.57878     0.18838                       1.3262 /    1.4197          1.1544e-01          9.5379e-01  0.0121
   8  4  1  0.8  0.0     0.99186     0.07524                       1.3851 /    1.9749          1.5423e-04          6.9601e-01  0.0000
   8  4  2  0.8  0.0     0.99186     0.06256                       1.5499 /    1.9749          9.1262e-05          6.9419e-01  0.0000
   8  6  2  1.5  0.0     0.99998     0.03116                       1.6665 /    1.9868          1.9920e-15          6.9315e-01  0.0000
   8  4  1  0.8  0.05    0.15109     0.07500                       1.1150 /    0.2717          7.2521e-05          1.6878e-01  0.0000
   8  8  3  0.6  0.0     0.94796     0.10291                       1.8290 /    1.9109          1.9839e-06          6.9193e-01  0.0000
   12 4  2  0.6  0.0     0.92590     0.08560                       1.7359 /    2.7907          1.6110e-02          7.8891e-01  0.0020
   (3) requires column 'odd' <= 2.5; (4) requires the last column <= 1.
```

Reading: the inequality of the note holds; the random maxima coincide with `2^{1-2/p}`, so the sharp
constant is the cited one and `C = 3/2` is available. On an ordered Ising torus (far correlation
`0.99`) the odd probes satisfy (3) and (4) comfortably, while the even control exceeds `2.5` at
`Lx = 12` and grows with the number of cells. The rows with `I = log 2` show information that is
purely the phase label, which the odd probes do not see: this is the mechanism by which the
per-length test is insensitive to static information.

**5. `python3 -B ym/external-review/fable/scripts/M9/signed_gas_toy.py`** (2 s) and, from the script
directory, **`python3 -B signed_gas_scaling.py`**.

```
Run 1: order-one signed activities (no smallness; identities and exact zeros only)
   defects at [3, 5, 7, 9, 11, 12], anchors 1,14, LMAX=3, amp=1, q=0.333
   all W_S > 0: True;  smallest u in (2): 1.837
   A. single-marker coefficients vanish: True;  [x^S z1z2]P = 2 W_S^2 k(V^S): True
   B. identity (6) on all 64 retained sets: True
   C. predicted-zero subsets: 43, all exactly zero: True; predicted-possibly-nonzero: 21, actually nonzero: 8
      support of c_A equals the stepping-stone chains (gaps <= 4): True
   D. condition (3): left side 8.0743e+00 vs theta/8 = 7.8125e-03 -> NOT satisfied;  (8) lower-bound form: 1.033e-21 <= theta = 0.0625: True
      k(V) at full retention = 2.1975e-06;  sum_A |c_A| W_(D\A)^2/W_D^2 /2 = 2.3604e-06
   E. identity (7): True  (f(V)-f(V~) = 4.2763e-05)
      c_A = 0 exactly for the 4 subsets of common defects: True
      c_A = 0 exactly for the 8 subsets not chainable to the anchor: True
      subsets with c_A != 0: [[3, 5, 9]]
Run 2: activities scaled so that the smallness condition (3) holds with theta = 1/16, r = 1
   defects at [3, 5, 7, 9, 11, 12], anchors 1,14, LMAX=3, amp=0.00025, q=0.5
   all W_S > 0: True;  smallest u in (2): 10.147
   A. single-marker coefficients vanish: True;  [x^S z1z2]P = 2 W_S^2 k(V^S): True
   B. identity (6) on all 64 retained sets: True
   C. predicted-zero subsets: 43, all exactly zero: True; predicted-possibly-nonzero: 21, actually nonzero: 8
      support of c_A equals the stepping-stone chains (gaps <= 4): True
   D. condition (3): left side 3.8060e-03 vs theta/8 = 7.8125e-03 -> holds;  (8) lower-bound form: 2.385e-43 <= theta = 0.0625: True
      k(V) at full retention = -4.2102e-05;  sum_A |c_A| W_(D\A)^2/W_D^2 /2 = 4.2102e-05
   E. identity (7): True  (f(V)-f(V~) = 1.3780e-06)
      c_A = 0 exactly for the 4 subsets of common defects: True
      c_A = 0 exactly for the 8 subsets not chainable to the anchor: True
      subsets with c_A != 0: [[3, 5, 9]]
Run 3: a second geometry (clustered defects) with signed order-one activities
   defects at [2, 4, 6, 8, 10, 13], anchors 1,14, LMAX=3, amp=0.5, q=0.4
   all W_S > 0: False;  smallest u in (2): nan
   A. single-marker coefficients vanish: True;  [x^S z1z2]P = 2 W_S^2 k(V^S): True
   B. identity (6) on all 64 retained sets: True
   C. predicted-zero subsets: 48, all exactly zero: True; predicted-possibly-nonzero: 16, actually nonzero: 5
      support of c_A equals the stepping-stone chains (gaps <= 4): True
   ...
ALL EXACT CHECKS PASSED
```

```
amp        norm (3)      W_D          k(V), chain 3-6-9-12 retained   k(V), only {3,12} retained
1e+00      1.522e+01     7.662e-04    -4.117568427e-04                 0.000e+00
1e-03      1.522e-02     7.662e-16    -4.117568427e-04                 0.000e+00
1e-06      1.522e-05     7.662e-28    -4.117568427e-04                 0.000e+00
1e-12      1.522e-11     7.662e-52    -4.117568427e-04                 0.000e+00
chain value exactly independent of amp: True
```

Reading: the algebraic identities and the locality of the new logarithm hold exactly in an
independently written model. In Run 3 hypothesis (2) fails (`W_S` not all positive); the identities
are algebraic and still hold, the theorem's conclusion is not claimed there. The scaling table shows
that the response along a chain of defects is governed by ratios, not by the size of the activities.
Limits of these tests: the toy is one-dimensional with intervals of length at most 3, it does not
probe the tree-graph constants, and the weighted bound (8) is satisfied with a margin of many
orders of magnitude, so it is a consistency check and not a sharpness test.

---

## Prior work that looks close (from memory, unverified unless stated)

* Kotecky-Preiss (1986) cluster expansion; Fernandez-Procacci (2007). Both cited by the project.
* Weak Gibbsianness of renormalized measures: Griffiths-Pearce (1978-79), Israel (1981),
  van Enter-Fernandez-Sokal (J. Stat. Phys. 1993), Bricmont-Kupiainen-Lefevere (CMP 1998),
  Maes-Redig-Van Moffaert; Bertini-Cirillo-Olivieri graded expansions (cited by the project).
  CS is in this tradition; I did not open these sources.
* Large-field/small-field expansions with stability ratios (Balaban; Frohlich-Imbrie and
  von Dreifus-Klein-Perez for Griffiths-type regions). SL's use of (2) is the same idea.
* Area laws for classical mutual information: Wolf-Verstraete-Hastings-Cirac (2008), cited.
  Decay of conditional mutual information for Gibbs states: Kato-Brandao; Kuwahara-Kato-Brandao
  (2020).
* Lautum information: Palomar-Verdu (2008), cited by an internal review.
* Gaussian concentration and uniqueness: Kulske (2003); Chazottes-Moles-Redig-Ugalde (2020);
  Chazottes-Redig (2022), cited.
* Bhatia-Zhan (J. Operator Theory 50, 2003): my numerics reproduce the constant `2^{1-2/p}`
  attributed to their Theorem 1.1; I did not open the paper.
* Duplicate-variable arguments for truncated correlations (Ginibre, Lebowitz, Percus).

---

## Coverage limits

* The external construction is not validated here, and nothing in the external Lean tree was
  compiled or executed. I compared the project's section 2 inputs with the Lean *definitions and
  theorem statements* in six files. Whether `Selected`, `Poetry` and the chessboard are actually
  proved for the witness is outside this track.
* Not verified in detail: the constant in CS (3) for the regular exponent; `beta^_{k+1} <= 2 beta^_k`
  from the schedule; CS section 5 and PA sections 3 and 5 limit interchanges; the Reeh-Schlieder and
  boost paragraphs of CL section 4; the three readout hypotheses of CL section 3; the "singleton
  observable character" sentence of PA.
* DF (`plaquette-healing.md`) was read and used as stated; its proof was audited by another track.
* Not audited: sections 2-5 of `coarse-line-audit.md` (displacement tests), which the ledger marks as
  awaiting review; the remaining sections of `phase-area-independent.md` and `odd-line.md`.
* The toy tests are exact or binary64 computations on 1D chains, a small 2D Ising torus, random
  matrices and a 1D forced gas. They test the general-probability and algebraic steps only. No test
  of any Wilson-specific estimate is possible at the depths where the results are claimed.
* My estimate `beta^_k >~ 10^79000` for the onset of the regime uses only the two stated relations
  `M = exp((log l)^2)` and `4 l^12 <= M`; other "eventually" conditions may push it further.
