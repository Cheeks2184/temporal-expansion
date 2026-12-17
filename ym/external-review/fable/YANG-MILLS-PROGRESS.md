# Progress toward the Yang–Mills existence and mass gap problem

Reviewed checkpoint: `research/yang-mills` at `c9669cc763c3d613305dfeec9759d7e3b05e153e`.

## 1. Verdict in brief

**The project has made no progress toward proving the mass gap.** It has made
modest progress in mapping the problem: it has written down many correct
conditions that would imply a gap, shown that several tempting shortcuts fail,
and proved correct new estimates about the lattice theory at scales that vanish
in the continuum limit. The one missing ingredient is the same at the end as at
the start: an infrared estimate at fixed physical scale on the asymptotically
free trajectory. The project says this itself. Its ledger row I reads "Open,
decisive", and `README.md` says "No prize solution is claimed."

I separate two kinds of progress, as the brief asks.

| | Progress in understanding | Progress in proving |
| --- | --- | --- |
| Existence | None of its own; it relies on the external 2026 construction | None |
| Mass gap | A map of equivalent or stronger sufficient conditions; several routes closed | None: every sufficient condition is open and is at least as hard as the gap |
| Lattice theory at weak coupling | New local estimates (if they survive full write-up) | These are proved, but they concern microscopic scales |

## 2. The strongest surviving result

The boundary-uniform plaquette moment bound WM, with the filling inequality WF
behind it: in a lattice box of radius n with any boundary links, at inverse
coupling β, the central plaquette deviates from the identity by at most
C(n^{-2} + √(p/β)) in L^p. It is unconditional, it does not use the external
construction, and it passed two independent referees and my own reading.

It is not progress on the gap. Its natural length is β^{1/4} lattice sites.
Along an asymptotically free trajectory the lattice spacing behaves like
exp(−cβ) in physical units, so β^{1/4} sites is a physical length that tends to
zero. The same is true of every unconditional estimate in the branch:

| Result | Length scale in lattice sites | Physical length as β → ∞ |
| --- | --- | --- |
| UV | k = o(β^{1/24}), on tori with sides ≥ β^{1/6} | → 0 |
| WM, WE, MC | β^{1/4} | → 0 |
| CG | β^{1/2} | → 0 |
| HT | time extent between 1 and β^{1/16} | → 0 |
| ST | r up to β | → 0 |

The mass gap is a statement about distances of order one in physical units,
that is, about exp(+cβ) lattice sites.

## 3. The shortest valid dependency chain to a solution

Reading the project's own dependency graph, the shortest chain is:

1. **E**: existence and identification of the theory. Supplied only by the
   external November 2026 construction, which is officially unassessed, replayed
   locally only as far as its public statements, and whose perturbative
   identification is still under
   review ([EXTERNAL-DEPENDENCIES.md](EXTERNAL-DEPENDENCIES.md)).
2. **S and T**: point words are total; the stress tensor implements
   translations. Class C: correct readings of the external Lean text.
3. **D**: a hole (0,m) in the vacuum channel of the energy density implies a
   gap m/2. Verified; class B.
4. **I**: a positive threshold m for that one correlator on the physical
   trajectory. **Open.** This is the mass gap in one channel.
5. **Y**: the remaining Jaffe–Witten identification requirements. Open in part.

So the chain is: unvalidated construction, then two correct lemmas, then the
entire problem. Every alternative chain in the ledger (purity P, log-period LP,
thermal fidelity TF-t, single retained grid SG, diffusion LD and LO, information
per length CL) has the same shape. The step labelled "open" carries all the
difficulty.

## 4. The main unresolved obstacle

**A uniform estimate at fixed physical scale at weak coupling.** Concretely,
any one of the following, each open:

- exponential decay, at a rate bounded below in physical units, of one
  gauge-invariant correlator (row I);
- Tr ρ² ≥ .943 for the Wilson transfer matrix on a (n,2n,2n,2n) box of bounded
  physical size, at arbitrarily fine lattice spacing (row P);
- a contraction rate for time differences in one retained lattice law, uniform
  in physical volume (row SG).

All known rigorous techniques control either short distances at weak coupling
(Bałaban's programme, the external construction, the project's own estimates)
or long distances at strong coupling (cluster expansions, Shen–Zhu–Zhu). The
gap needs long distances at weak bare coupling, where the effective coupling
has become strong. Nothing in the project addresses that transition. The
project's own `block-scale.md` proves that a test using a fixed microscopic
tile geometry cannot succeed on cofinal depths, which is the project
recognising the obstacle inside one of its routes.

A second obstacle is the existence side. Without a validated construction,
every class C result is hypothetical. And the external construction, even if
correct, yields a mixture of phases by compactness; several of the project's
criteria would have to hold in every phase.

## 5. Do the reductions simplify the problem or relocate it?

They relocate it. Details are in
[MATHEMATICAL-AUDIT.md](MATHEMATICAL-AUDIT.md) §6.

- **Equivalent to the gap up to a constant, or close to it:** D, U, B; MI and K
  (equivalent for free fields).
- **Restatements for another object:** SG, RF (the gap of the retained law).
  SG's hypothesis is stronger still, since it also excludes unphysical slow
  modes of the retained law.
- **Hypothesis contains a transfer gap when the vacuum dominates the thermal
  state:** TF-t.
- **Hypothesis stronger than the gap:** LD, LO, SW (they imply clustering and a
  unique phase as well). ED is an equivalent form of the inequality they need.
- **Hypothesis implies the gap and is plausibly harder:** CL.
- **Single-scale; implies the gap and a single phase:** P.

Some reformulations have practical value. D and U say that a single
gauge-invariant correlator suffices, which tells a lattice simulation what to
measure. P is a finite, single-scale inequality that can be estimated by Monte
Carlo at accessible couplings; a measurement would be evidence, never a proof.
RB is a real structural statement: if it holds, the entire low-energy spectrum
is visible on one blocked lattice. None of this makes the estimate easier to
prove.

## 6. Directions that are meaningfully exhausted

| Direction | What closes it | Status |
| --- | --- | --- |
| Certifying the vacuum with a short-range positive trial density | EX, LR: affinity ≤ exp(−cV/R³) | Closed for finite-range Gibbs-type trials only; non-local kernels and tensor-network states are untouched |
| A log-Sobolev constant for the bare Langevin dynamics uniform in β, for SU(n ≥ 5) | BS (also Eriksson; Bachas–Dashen) | Closed |
| Inferring a gap from finitely many stress correlations or bounded matrix tests | N; `bounded-window.md` | Closed (it was never a serious route) |
| Thermal pressure decay alone | FS | Closed |
| Static colour-entropy factorisation implying fast scans | `scan-entropy.md` | Closed |
| Stochastic gap plus conditional shielding implying clustering | `shield-poincare.md` | Closed |
| A fixed microscopic tile test | `block-scale.md` | Closed |
| Further microscopic weak-coupling estimates as a path to the gap | Section 2 above | Exhausted as a path to the gap; alive as mathematics in its own right |

## 7. Approaches that warrant further work

In order of my estimate of scientific return:

1. **Write up the weak-coupling lattice results** (Papers 1–3 of
   [PUBLICATION-CANDIDATES.md](PUBLICATION-CANDIDATES.md)). This is the real
   output of the project and does not depend on the Millennium problem.
2. **Numerical measurement of the single-scale criteria.** Estimate the purity
   ratio of row P and the stress-channel threshold of row I for SU(2) and SU(3)
   by standard lattice Monte Carlo at several couplings. This cannot prove
   anything, but it would show how far the thresholds are from reality (in a
   free massive scalar, P needs the short side to exceed 5.8 correlation
   lengths).
3. **Test the criteria where the answer is known.** Two-dimensional Yang–Mills
   theory, three-dimensional U(1) (where a gap is a classical rigorous result;
   I recall Göpfert and Mack but did not open the source), strong coupling,
   and the two-dimensional O(N) and Ising models. If a criterion cannot be
   verified from first principles in any of these, it will not be verified in
   four dimensions.
4. **Axiomatise RB.** State the properties of a blocked law that the band
   theorem uses and prove it from them. That removes the dependence on an
   unassessed construction and gives a statement others can use.
5. **Independent validation of the external construction** is outside this
   project's power but governs the value of half of it.

I do not recommend continuing to generate conditional reductions. The ledger
has more than twenty; the marginal one adds nothing.

## 8. New machinery relevant to the mass gap?

- **Relevant to weak-coupling lattice gauge theory:** yes, modestly. The
  multiscale filling construction in an auxiliary scale coordinate, the
  Schwinger–Dyson bootstrap over all boundary conditions, and the smoothing
  argument for conditional anti-concentration are reusable tools.
- **Relevant to the infrared problem:** no. Nothing new controls the theory at
  a fixed physical scale. The retained-band statement RB is a reorganisation of
  the problem, not a tool for solving it.

## 9. Would more autonomous research be worthwhile?

Toward the mass gap, with the present framework: no. The record shows why. The
decisive row I was last edited at 18:20 on the day of the run; the following
five and a half hours produced 37 commits and 44 ledger rows, and the last
eight proofs are all microscopic estimates
([METHODOLOGY-REVIEW.md](METHODOLOGY-REVIEW.md) §4). The system is very good at
proving what is provable near where it stands and has no mechanism that pulls
it back to the hard estimate. More hours would produce more correct lemmas of
the same kind.

Toward publishable mathematics: yes, if redirected. The same capability,
pointed at consolidating Papers 1–3, computing explicit constants, writing
complete proofs and running numerical tests, would likely produce real papers.
That work needs a human specialist in the loop for verification and for
judgments of novelty and significance.
