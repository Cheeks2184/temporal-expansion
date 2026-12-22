## R4–R5 formal addition review

**No substantive objection.** `uniform_costs` fixes \(t,s,A\) before quantifying over sufficiently small positive \(z\), then covers every admissible trajectory and every step from zero. `Bare` assumes only the local law and initial bounds. `Safe.orbit` supplies positivity and invariance. The Euler witness with zero activity establishes nonvacuity, including when \(C,D,F\) vanish.

The geometric estimate starts at \(2Dz\). Telescoping \(x_n+A K_n\) bounds the cubic sum by \((2+A)z/(a/2)\), with summability proved separately. The auxiliary bound \(Dz\le1\) suffices here. R5 retains \(Dz\le1/2\) and derives its reciprocal estimate from the same step inequalities.

`safe_exists` strengthens its conclusion with \(0<t\) from \(0\le q<t\). `from_bare` and `uniform_entry` discard only this additional proof. Their hypotheses and conclusions are unchanged. This was a read-only source review without a build or kernel replay.

### Reviewed SHA-256 digests

| File | SHA-256 |
|---|---|
| `formal/FSComment/Article.lean` | `e71bfdd7440124f8251d6555a267d2120b5c33b302d3e35c4f8cb158eecf486f` |
| `formal/FSComment/Entry.lean` | `11d4b25cc2adc9ea3b0e91647c1e01e9fb270a0a6f623ef4a3aad0e7a3be95af` |
| `formal/FSComment/Reciprocal.lean` | `219462769903eb141f717a5d6b0b76e3e05dae765752c0cd2f3739dd2ae2436e` |
| `paper.tex` | `f317935e494637966ddd596b3baa116e17f1d661b7a5128ce3a32b3ac0a5e2df` |
