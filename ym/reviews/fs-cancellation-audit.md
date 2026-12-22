# Signed residuals and uniform tails in Faizal–Shabir §10

**22 December 2026 · Independent GPT-6.3 Astra review.** Both scalar claims pass mathematical and Lean source inspection. I tried counterexamples before reading the proofs. I found no hidden regularity premise, placeholder or new axiom in the reviewed arguments. No build, axiom audit or kernel replay was run for this review.

## Ordered cancellation

In [Cancellation.lean](../critique/faizal-shabir/formal/FSComment/Cancellation.lean), `signed_limit` and `signed_iff` together give the claimed result for **every fixed pair** of real sequences on \(\mathbb N\) with \(a>0\) and \(x_n\sqrt{2an},y_n\sqrt{2an}\to1\). No monotonicity, common update or residual bound is required. Put \(D=x-y\), \(c_n=a(x_n^2+x_ny_n+y_n^2)\) and \(e_n=r_n^x-r_n^y=D_{n+1}-D_n+c_nD_n\).

* For each \(k\), summing \(e\) over \([k,k+m)\) and taking \(m\to\infty\) gives \(E_k=-D_k+\sum_{n\ge k}c_nD_n\). The product is absolutely summable by cubic decay. This is precisely `signedTail`. Lean takes ordered finite sums of \(e\), avoiding an unordered infinite sum for a possibly conditional series.
* If \(D\in\ell^1\), counting multiplicities bounds the sum of the absolute cubic tails by \(\sum_n(n+1)|c_nD_n|<\infty\), since \((n+1)c_n\to3/2\). The proof of `weighted_tails` implements this by telescoping. Conversely \(Z=D+E\) obeys \(Z_{n+1}=(1-c_n)Z_n+c_nE_n\). Eventually \(c_n<1\) and \(5/4<(n+1)c_n<2\), so
  \[
  |Z_n|\le 4n|Z_n|-4(n+1)|Z_{n+1}|+8|E_n|.
  \]
  Summing and dropping the nonpositive endpoint proves \(Z\in\ell^1\) if \(E\in\ell^1\). Subtract \(E\). No limit for \(n|Z_n|\) was assumed.

**Stress tests.** Take \(y_n=(2a(n+1))^{-1/2}\) and \(x=y+D\). For \(D_n=(-1)^n/(n+1)^p\), \(p=1,2\), both leading laws hold and \(|e_n|\sim2n^{-p}\). At \(p=1\) only ordered convergence survives for \(e\). At \(p=2\) the absolute first moment of \(e\) diverges despite \(D\in\ell^1\). These are pen-and-paper checks.

## One update and varying starts

[Uniform.lean](../critique/faizal-shabir/formal/FSComment/Uniform.lean) specializes to \(a=1/2\). For \(s_n=(D_0+n)^{-1/2}\), \(D_0\ge2\), `common_exact` gives positivity at every index, \(s_{n+1}^2(1+s_n^2)=s_n^2\), decrement at least \(s_n^3/4\) and \(|r_n^s|\le s_n^5/2\). Positivity selects the same update \(s/\sqrt{1+s^2}\). Both starts \(D_0=m^2,m^2+m\) qualify for every integer \(m\ge2\). Each has the leading law by `sample_leading`.

For \(x_n=(m^2+n)^{-1/2}\) and \(y_n=(m^2+m+n)^{-1/2}\), the difference of squares gives \(my_n^3/2\le x_n-y_n\le x_n^2\) (`family_steps`). For \(n\le2m^2\), \(y_n\ge1/(2m)\). Thus every term on \([m,m+m^2)\) is at least \(1/(16m^2)\). In `no_uniform_tail`, given any cutoff \(k\), choose \(m=k+2\) and start the tail at \(m\). The block contributes at least \(1/16\). The comparison to the infinite sum uses `family_sum`, proved via `sample_fifth` and `fifth_repair`.

**Independent check and limit of the equivalence.** Since \(y_n=x_{n+m}\), the tail at \(r\) equals \(\sum_{j=0}^{m-1}x_{r+j}\le1\). It vanishes for each fixed \(m\) as \(r\to\infty\), yet tends to one for \(r=m\to\infty\). Even \(\sum_{k\ge r}|E_k|\le\sum_{n\ge r}(n+1)|e_n|\le\sum_{n\ge r}(m^2+n)^{-3/2}\) vanishes uniformly in \(m\) as \(r\to\infty\). The reverse proof loses uniformity because \((m+1)c_m\to0\) along this family. These additional bounds are analytic checks only.

## Scope and attribution

* [June v1, (10.58)–(10.59)](https://arxiv.org/pdf/2606.19362v1#page=123) compares a pair with \(L\) uniform in the scale. The criterion concerns only the scalar term. The square majorant diverges under [the leading law (10.63)](https://arxiv.org/pdf/2606.19362v1#page=125) even for the summable pairs above. Activity differences still need control. Varying comparison data require a bound along the chosen family. Uniform control over all starts would be stronger. The example respects fixed-pair convergence and says nothing about Yang–Mills admissibility, equality of continuum limits or the scale sign.
* [Liu, §§5–6, p. 4](https://doi.org/10.5281/zenodo.23850671) already objects to the harmonic majorant and finite telescope. A one-sided upper recursion alone allows zero discrepancy even under positive forcing. [December v1, Appendix I, (I.55)–(I.68)](https://arxiv.org/pdf/2612.30552v1#page=233) gives logarithmic square growth and an expansion implying fixed-pair scalar summability at common cubic coefficient under stronger hypotheses. [Lemma I.29](https://arxiv.org/pdf/2612.30552v1#page=244) compares finite horizons with **matched terminal coupling**. The moving starts do not challenge it.
* The [earlier sums audit](fs-sums-formal-audit.md#optional-stronger-lean-statement) proposed the equivalence and, just above it, the shifted family. The [mixed audit](fs-mixed-audit.md#exactly-what-the-comparison-buys) also gives this family with \(H=m^2\). [Jiang et al., Lemma 2.4(b)](https://arxiv.org/pdf/2406.05637v2#page=8) gives related sufficient power bounds. Present the two results as explicit formal refinements. I recommend no priority claim.

Reviewed SHA-256 values follow. Primary PDF and TeX hashes match the [earlier snapshot](fs-sums-formal-audit.md#snapshot).

```text
a3ed440b54c5835bf6e3a9328583ef83973ee1d39dca1aa19e7a6c60f0145ca9  Cancellation.lean
48f4732fdfb45cf1cdc3d65b8ad980dea24633917d11669133559d699acf5e12  Uniform.lean
```
