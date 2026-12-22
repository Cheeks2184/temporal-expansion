# Scale direction and summability in Faizal–Shabir §10

This is a focused mathematical comment on the main paper in [arXiv:2606.19362v1](https://arxiv.org/abs/2606.19362v1). It tests implications of specific estimates. It reaches no conclusion about existence or the physical mass gap.

**Attribution.** [Dylan Z. Liu, §5](https://doi.org/10.5281/zenodo.23850671) identified the harmonic divergence and its use following (10.59). See also §6 on the finite telescope. The [December paper by Shabir, Gunara and Faizal](https://arxiv.org/abs/2612.30552v1) distinguishes the two scale directions explicitly in Appendix I and states a logarithmic square sum under a stronger recursion. We claim no priority for those observations.

## Formal core

The [Lean project](formal/lakefile.toml) pins Lean 4.32.0 and Mathlib `81a5d257c8e410db227a6665ed08f64fea08e997`. With Git and Elan installed, from this directory run

```sh
cd formal
export LEAN_NUM_THREADS=1
lake exe cache get
lake build
lake env lean -j1 Audit.lean
lake env leanchecker --verbose FSComment
```

The project is independent of the wider research repository. The first command after setting the thread count fetches pinned packages and optional compiled dependencies. It can be omitted when these are cached. The audit checks every local declaration against the standard axiom whitelist. The last command replays the project modules with their imports in Lean's kernel.

The initial core covers the sign obstruction for a single positive running coupling, the exact numerator formulation of (10.63), divergence on all tails, and an explicit increasing-scale example. See [the scale challenge](../../reviews/fs-scale-defense.md) and [the trajectory challenge](../../reviews/fs-sums-defense.md) for preliminary adversarial work. Those exploratory reports contain additional proposals outside the verified core.

[Step](formal/FSComment/Step.lean) gives both cubic signs with explicit remainder bounds. [Intervals](formal/FSComment/Intervals.lean) bounds the length of a finite descending run with uniform endpoint matching. [Windows](formal/FSComment/Windows.lean) shows why a moving family with only a ratio test is a different question.

[Comparison](formal/FSComment/Comparison.lean) tests the majorants after (10.59) separately. [Dynamics](formal/FSComment/Dynamics.lean) and [Correction](formal/FSComment/Correction.lean) address the inverse-square coefficient and accumulated errors. [Repair](formal/FSComment/Repair.lean) and [Threshold](formal/FSComment/Threshold.lean) prove a sufficient weighted comparison and a sharp exponent for independent scalar errors. The [sign correspondence audit](../../reviews/fs-sign-formal-audit.md) records the scope of the finite-window result at the reviewed revision.

[Cells](formal/FSComment/Cells.lean) includes the full half-open cells in the moving example. [Mixed](formal/FSComment/Mixed.lean) gives a dichotomy with a multiplicatively contracting auxiliary term and a sufficient comparison for two fixed trajectories. [Branches](formal/FSComment/Branches.lean) tests the split on two solutions of one polynomial map. The [comparison audit](../../reviews/fs-sums-formal-audit.md) and [mixed recursion audit](../../reviews/fs-mixed-audit.md) explain why vanishing tails for each fixed pair would still leave uniformity in a cutoff unresolved.

[Conventions](formal/FSComment/Conventions.lean) checks the logarithmic step error and nonzero witnesses. [Uniform](formal/FSComment/Uniform.lean) separates fixed-pair estimates from uniform estimates over initial data. [Transfer](formal/FSComment/Transfer.lean) gives an explicit two-state comparison in the Euclidean operator norm and a sufficient power estimate for a common physical time. The two-state system tests numerical implications only.

[Entry](formal/FSComment/Entry.lean) proves convergence under local estimates, cubic bare matching and an initial quadratic activity bound, without assuming the orbit stays in range. [Cancellation](formal/FSComment/Cancellation.lean) characterizes scalar comparison by ordered signed error tails. [Checks](formal/FSComment/Checks.lean) supplies nonvacuity tests. [Mesh](formal/FSComment/Mesh.lean) permits zero activities for any contraction factor in the numerical test of (10.58). See the [transfer audit](../../reviews/fs-transfer-audit.md) for a comparison with §9.
