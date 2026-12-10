# Independent release check: material inversion at `18a93dd`

**Disposition:** accept the numerical release and the conditional material criterion for its stated domain. I found no material arithmetic, dimensional, or release regression. The criterion does not by itself establish a gravitational development or a cosmological prediction.

**Assignment:** independent release/numerical reviewer. The worker runtime did not expose its model or effort metadata. I reviewed commit `18a93dde4b53a2e1fe5a9d6a9ec15b23e7289c92` from a clean `git archive`; all source line references below are to that revision.

## Derivation and scope

The inversion in [note 442](../../research/442-density-shape-winding.md#L7) is internally consistent. From `y=bs/N=z/F`, it gives `s=sqrt(A)*z/(b*sqrt(F^2-z^2))` and `sqrt(A)*mu=sqrt(1-z^2/F^2)`. Integrating `s` yields the stated strictly increasing winding map, with endpoint `C(F)=average(1/sqrt(F^2-1))`; hence a regular root `0<z<1` exists exactly for `0<D<C(F)`. The charge normalization is consistent with the earlier compact charge relation in [note 187](../../research/187-plane-dark-compression.md#L5): at fixed positive `Q`,

```text
|lambda| = b^2 Q / (A integral(dV/s) + b^2 W)
```

No unit mismatch was found: `D=bW/(sqrt(A)*V)` and `z=|lambda|/(b*rho_min)` are dimensionless when `W,V` are the same proper-volume convention and `N^2=A+b^2s^2` is used. The theorem is a material-slice criterion only; note 442 explicitly keeps the Einstein constraints, chosen radiation load, and smooth development as additional conditions (lines 15 and 37).

The scalar test is meaningful on the stated compact leaf. The realization by labels uses the degree-one torus sector and the volume-form identification discussed in [note 439](../../research/439-three-dimensional-clock-concentration.md#L7); spelling out that the leaf is diffeomorphic to `T^3` would make this realization hypothesis clearer for readers considering other compact topologies. This is a scope clarification, not a counterexample to the scalar criterion.

**Relevance verdict:** supporting/corollary for P2. It identifies a genuine domain restriction for supplied rest-density shapes, but does not show that a cosmological perturbation reaches or violates that boundary. The note correctly makes no empirical, predictive, or explanatory superiority claim.

**Prior-art check:** [Barvinsky, Kolganov & Vikman, arXiv:2011.06521v1](https://arxiv.org/abs/2011.06521v1), especially §§2, 4.1 and 6, supplies the effective-fluid and conserved-charge background and discusses spatial Stückelberg decoupling. [Nesterov, arXiv:2505.13548v1](https://arxiv.org/abs/2505.13548v1) describes an alternative GUMG action with spatial delocalization. The inspected material supports the cited premises; it does not state this prescribed-density capacity criterion. This is a bounded check of the cited primary sources, not an exhaustive novelty search.

## Numerical checks

I built `/tmp/shape-release-18a93dd.Vqcjap` from commit `18a93dd` with `git archive 18a93dd | tar -x -C /tmp/shape-release-18a93dd.Vqcjap`, then ran the documented Python checks serially with Python 3.12.3 and `OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=MKL_NUM_THREADS=NUMEXPR_NUM_THREADS=1`:

- `python3 -m unittest discover -s tests -v` in the clean archive: **PASS**, 77 tests, 1.681 s.
- `python3 -m experiments.clock_density_shape` in the clean archive: **PASS**. Orders 16, 32 and 64 each printed `D^2*dcrit -> 0.207338205368`, `dcrit(1)=0.170527492414`, `dcrit(10)=0.00206777995117`, and `dcrit(100)=2.07332570352e-5`. The checks also bracket each root at ±1%.

As an independent critical-amplitude check, I used a different half-angle integral: `u_i=sin(x_i/2)`, split the positive cube by its largest `u_i`, and transformed both radial and ratio endpoints before tensor Gauss–Legendre integration. For `D=1`, orders 128 and 160 gave `dcrit=0.170527494469594` and `0.170527493258399`; the latter is `8.44e-10` above the archived replay value and rounds to the reported table value `0.17052749`. The constant-integrand normalization at order 160 was `1.00000000448`. This is an independent convergent quadrature, not a rigorous error enclosure.

I also solved the winding equation on a periodic midpoint grid for a nonuniform example `F=1+0.1*sum_i(1-cos(2*pi*x_i))`, with `A=4,b=3,V=1,D=1,Q=5`. At `64^3` points, `z=0.89691983776052`, `W=2/3`, and the reconstructed mean `s` was `2/3` to `2.2e-16` relative. The sampled `s` ranged from 0.451440703 to 1.34973671. Charge inversion returned `Q=5`, `|lambda|=5.1923076923077`, and `rho_min=1.9296810683669`; the maximum pointwise difference between `rho/rho_min` and `F` was `6.7e-16`. The reported `s` range is grid-sampled, not an extremum proof.

The released endpoint quadrature in [the replay script](../../experiments/clock_density_shape.py#L9) and its assertions (lines 46–62) are regression checks, not formal error bounds. The independent convergence check supports the printed table; no formal enclosure was attempted.

## Resources

For `/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/app-t3code.slice`, before and after: `pids.events max=30487153` unchanged; `pids.max=2769`; current PID count 618 then 627; `memory.events` unchanged (`low=0 high=65693685 max=0 oom=0 oom_kill=0 oom_group_kill=0`). No new PID-limit event or OOM was observed. Disk availability was 6.5 GB before and 6.4 GB after the small archive.
