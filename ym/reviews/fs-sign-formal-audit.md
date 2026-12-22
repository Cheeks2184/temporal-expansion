# Faizal–Shabir §10 sign audit

**Independent statement and source review, 22 December 2026.** I checked the seven modules below against the main paper in [Faizal and Shabir, arXiv:2606.19362v1](https://arxiv.org/abs/2606.19362v1) (FS). I tried to break the implications before reading Fable C2 and the [earlier scale review](fs-scale-defense.md). I did not run Lean or certify the kernel replay. I found no false mathematical implication, placeholder or assumed conclusion in these seven files. The inputs agree byte for byte with commit `e002e8b711e859cb819deadc03f7b7c4b88d839f`.

**Verdict.** Pass for the classical, scalar statements below. A single positive running coupling obeying the weak differential law cannot track a positive tail satisfying (10.55) down the printed momentum grid. The finite length bound independently rules out arbitrarily long weak runs with sufficiently small cubic endpoint errors and uniform constants. The increasing grid in Theorem 10.7 permits the negative cubic step. FS give no change of variables in these sections transferring their blocking estimates to that interpretation.

**Limits on certification.** The files prove the moving example at nodes. They do not yet prove its uniform version on the printed half-open cells. They assume classical derivatives at weak interior points. The earlier review also discusses locally absolutely continuous curves with an almost-everywhere law. That broader statement needs a separate proof in Lean. The distinction matters if either stronger claim appears in the manuscript. No conclusion about a Yang–Mills trajectory, the physical gap or the journal version follows from this audit.

## What is being compared

Use dimensionless positive couplings for pure four-dimensional SU(N), \(N\ge2\), \(B=11N/(48\pi^2)>0\), fixed \(b>1\), \(\ell=\log b\), \(a=B\ell\), and positive momenta in one common unit. The logarithm is natural. In the formulas below \(\mathrm{weakCut}=\min(\delta,\sqrt{B/(2(C+1))})\). FS use \(b\ge2\) in the entry lemma. Here \(a\) denotes a coefficient, distinct from a lattice spacing. The \(c=\beta'_0>0\) in (10.55) need not equal \(B\) or \(a\).

* The TeX lines 3886–3896, 4095–4109, 4118–4123 and 4139–4142 specify a coupling multiplying the kinetic term through \(1/(4g_k^2)\), matching at momentum proportional to \(b^{-k}\), integration of fluctuations and reblocking to spacing \(b a_k\). Resetting the starting scale after entry preserves that direction. Replacing momentum by length reverses the logarithmic derivative too.
* [Printed p. 120, PDF p. 122](https://arxiv.org/pdf/2606.19362v1#page=122), lines 4217–4231, gives (10.55), \(d_k=M b^{-k}\), the value \(x_k=g_k\) on \([d_{k+1},d_k)\), the ratio assertion following (10.57), and a separate same-scale cubic conversion at \(d_k\). The interpolant takes \(x_{k-1}\) at \(d_k\) for \(k\ge1\). It has no specified value at \(M\). Comparing the **sequence** \(x_k\) at \(d_k\) is legitimate for the conversion. It is a different endpoint assignment from evaluating that interpolant.
* [Printed pp. 123–125](https://arxiv.org/pdf/2606.19362v1#page=125), lines 4274–4348, use \(M b^k\), with \(x_k\) at the left endpoint of an increasing cell. The same proof describes coarse-graining near (10.68). Theorem 10.8 also has a refinement index (line 4361). Comparing different cutoffs at fixed blocking depth requires estimates between rows. Reversing a fixed row \(y_r=x_{n-r}\) gives \(y_{r+1}\ge y_r+c y_{r+1}^3\), so it cannot simply preserve the decrement. A tuned two-boundary construction remains possible.

## Checks of the formal claims

### Local step

[Step.lean](../critique/faizal-shabir/formal/FSComment/Step.lean), lines 11–119, retains the entire fifth-order uncertainty. On \(0<u<v\) put \(L=\log(v/u)\), \(q=BL\), \(x=f(u)\), \(y=f(v)\), \(E=CL+9q^2/2\). `WeakInterval` requires positivity and continuity on the closed interval, and on the **open** interval both \(Cf^2\le B/2\) and a derivative satisfying \(|t f'(t)+B f(t)^3|\le C f(t)^5\). For \(B>0,C\ge0\) the derivative is strictly negative. Cauchy's mean value theorem against log gives a value \(y\le z\le x\) with \(|x-y-qz^3|\le CL z^5\). Hence \(x-y\le 3qx^3/2\) and
\[
 |x-y-qw^3|\le E x^5\qquad(y\le w\le x)
\]
by \(x^3-y^3\le3x^2(x-y)\). With \(3qx^2\le1\) this implies \(x\le2y\). Thus `both_signs` gives
\[
 y<x,\qquad |y-(x-qx^3)|\le E x^5,\qquad
 |x-(y+qy^3)|\le32E y^5 .
\]
The last error is in the **starting** coupling of the descending step. For \(v/u=b\), the magnitude of the cubic coefficient is \(B\log b\). Fix the log width for a uniform big-O assertion. Smallness in this theorem is tested at the lower momentum, where the coupling is larger. The order conclusion itself uses no \(3qx^2\le1\) restriction.

This verifies a step of the comparator. A value ratio alone gives no corresponding lattice increment. Even an endpoint-dependent cubic correction can reverse a single step. For example take \(x_0=y,\ x_1=x-2qx^3\). At fixed width, the local estimate gives \(x_1=y-qy^3+O(y^5)\) as \(y\to0\). A single monotone scheme transformation applied to both endpoints preserves their order. The formal premises also do not construct an interval of existence from high-momentum initial data. Given `WeakLaw` and a sufficiently weak **lower** endpoint, `direction` supplies weakness throughout. If quoting that as a formal implication, add the bridge to `WeakInterval` and the separate \(3qx^2\le1\) condition. For an upper-endpoint formulation one can use the following paper argument. Take \(0<r\le\mathrm{weakCut}\) with \(3qr^2\le1\). If \(y^{-2}>r^{-2}+3q\), a crossing of \(r\) on the way down from \(v\) would contradict \(d(f^{-2})/d\log t\le3B\) between the crossing and \(v\). This needs the comparator defined over the step.

### Fixed comparator and fixed compact sets

[Basic.lean](../critique/faizal-shabir/formal/FSComment/Basic.lean), lines 25–39 and 70–85, grants (10.55) on a positive tail. Telescoping bounds the sum of cubes and implies \(x_k\to0\). Entry into an absolute-value polydisc alone does not ensure positive iterates. FS explicitly use positive couplings in Theorem 10.7 and claim subsequent decay. The audit grants the positive tail without deriving it from entry or mixed remainder bounds.

[Scales.lean](../critique/faizal-shabir/formal/FSComment/Scales.lean), lines 63–154, uses one fixed positive continuous \(f\) on \((0,M]\), with common \(C\ge0,\delta>0\) and the derivative bound wherever \(f\le\delta\) in the interior. There is no condition at zero or differential assumption in the strong region. At a lower momentum with \(f(u)\le\mathrm{weakCut}\) and \(u<v\), if \(f(v)\ge f(u)\), a minimum occurs before \(v\) where the derivative is negative, impossible even for a minimum at \(u\). Consequently \(f\ge\min(f(M),\mathrm{weakCut})>0\). This proves `no_ratio` for arbitrary eventual samples in the bounded domain and `down_no_ratio` even for closed cells. A smaller positive \(M\) suffices for a tail. A solution terminating at a positive momentum cannot supply the postulated infinite comparison. A purely ultraviolet asymptotic with no weak law at small momenta is outside this reading.

`scheme_ratio` needs positive comparator samples tending to zero. Small lattice data alone do not select that branch. For example, \(f=1\), \(\delta<1\), \(0<x_k\le1\) satisfy the weak law vacuously and \(|x_k-f|\le f^3\). A bound uniform only for small comparator values cannot be applied there.

The fixed-compact wording after (10.57) has no family index at a fixed momentum once both functions are specified. `cells_escape` verifies that testing just the current cell against a fixed compact eventually tests the empty set. Truncating a fixed interpolation instead leaves its values there unchanged once covered. For an actual family, [Intervals.lean](../critique/faizal-shabir/formal/FSComment/Intervals.lean), lines 118–132, proves `compact_pair` by passage of order to the limit. It assumes eventual \(F_n(u)\le F_n(v)\), fixed \(0<u<v\le M\), fixed \(f\) and \(f(u)\le\mathrm{weakCut}\). This rules out even pointwise ratio convergence on the two points. To apply it, ensure coverage and decrements between their cells in each sufficiently late row. An eventual tail chosen separately for each row need not cover either point. Choose \(v<M\) unless the missing endpoint is assigned consistently. No theorem here builds the interpolants or derives their order from cell indices. One anchor alone is inconclusive. For nonvacuous weak pairs take \(f=\mathrm{running}(B)\), choose \(u\) sufficiently large and \(M\ge v>u\).

### Finite runs

`finite_length` (Intervals, lines 13–116) works under the full `WeakInterval` hypotheses on a single nondegenerate interval \([M/b^m,M]\), with \(x_0,\ldots,x_m>0\), the decrement for \(j<m\), and both endpoint bounds \(|x_j-f(d_j)|\le A f(d_j)^3\), \(A f(d_j)^2\le1/2\), \(A\ge0\). No interior matching is assumed. Put \(h_j=x_j^{-2}\), \(H_j=f(d_j)^{-2}\). Convexity gives \(h_{j+1}-h_j\ge2c\). The log mean value estimate gives \(H_0-H_m\ge Bm\ell\). Each endpoint costs at most \(6A\), yielding
\[
 (2c+B\ell)m\le(h_m-H_m)-(h_0-H_0)\le12A .
\]
The theorem proves the outer bound. It does not require \(c,B>0\) in its signature. Use a uniformly positive denominator and bounded \(A\) to exclude unbounded lengths. In particular \(c=0\) suffices for fixed \(B,b\). Curves, cutoff and error constants may change if the interval conditions still hold. For the literal first and last included **lower** cell endpoints of \(m\ge2\) cells use \(m-1\) steps starting at \(M/b\), with data \(x_0,x_{m-1}\).

Two checks on the endpoint hypothesis are useful.

* **Nonvacuity.** Take \(f(t)=(D+2B\log t)^{-1/2}\) on \([1,b]\), \(D\ge4a>0\), \(x_j=(D+2a+2aj)^{-1/2}\), \(j=0,1\). The starting match is exact. The other costs at most \(2a f(1)^3\) by the mean value theorem. Thus \(A=2a,c=a/2\) work, including the threshold. This is a scalar example. Taking \(D\) large also meets the local step smallness test \(3a/D\le1\).
* **Failure without relative control.** Extend the same \(f\) to \([1,b^m]\) and take \(x_j=(D+2a(m+j))^{-1/2}\). `profile_decrease` gives the decrement with \(c=a/2\). The upper match is exact and the lower mismatch is less than \(f(1)=D f(1)^3\) for every \(m\). Here \(A=D\) has \(A f(1)^2=1\), even for arbitrarily large fixed \(D\). Thus a uniform cubic inequality by itself need not bound the length. A uniform relative margin below one would give other constants. This example only assumes matching at the endpoints.

### Moving windows

[Windows.lean](../critique/faizal-shabir/formal/FSComment/Windows.lean), lines 11–114, shows what changes when the window moves. Put \(p=m(m+1)\), \(d_j=b^{p-j}\), \(x_j=(1+2a(p+j))^{-1/2}\), \(f=\mathrm{running}(B)\). For \(m\ge1,0\le j\le m\) all nodes are above 1. One fixed curve obeys the exact equation on every window, the rows have a common decrement \(a/2\), and
\[
 |x_j/f(d_j)-1|\le2/(m+1),\qquad x_j^{-2}-f(d_j)^{-2}=4aj .
\]
The final difference grows for fixed \(a>0\). The starting scale, row data and lowest momentum \(b^{m^2}\) change with \(m\). This gives neither a single descending tail nor coverage of a fixed physical pair.

**Recommended Lean extension if claiming cell convergence.** For \(j<m\), \(d_{j+1}\le t<d_j\), use `window_interval`, `WeakInterval.order`, `profile_decrease` and `window_ratio` to prove
\[
 1-2/(m+1)\le x_{j+1}/f(d_{j+1})\le x_j/f(t)\le x_j/f(d_j)\le1 .
\]
The last inequality follows from the inverse-square identity and positivity. The other two use the node estimate and the opposite orders of the two profiles along the grid. On this cell the inverse-square discrepancy is \(4aj+2B\log(d_j/t)\). At \(d_m\) the literal interpolant gives \((4m-2)a\), whereas \(4ma\) is the node comparison. This extension is a paper check. A further control rescales \(t=b^p s\). Then \(f_m(s)=f(b^p s)\) and the corresponding rescaled steps approach ratio one uniformly on each compact in \((0,1)\), since eventually \(s\ge b^{-m}\). Both values vanish. This explains why fixing the positive comparator in `compact_pair` is essential.

## Other attempted rescues and precision limits

* **Almost-everywhere interpretation.** `HasDerivAt` throughout the specified weak interior excludes a merely a.e. law. For the latter, continuity alone fails. With \(t=\log\mu\le0\), write \(-t/\ell=n+s\), \(0\le s<1\), and let \(P\) be the Cantor staircase. Set \(f(e^t)^{-2}=D+2Bt+4a(n+P(s))\), \(D>2a\). The reciprocal square is positive and continuous, has derivative \(2B\) in \(t\) a.e., and equals \(D+2an\) at \(t=-n\ell\). It matches the decreasing samples exactly. Local absolute continuity rules out the singular part. For a claim at that generality formalize the integrated drift and the weak-region crossing argument.
* **Increasing convention.** [Profile.lean](../critique/faizal-shabir/formal/FSComment/Profile.lean) supplies genuine positive samples and the full fifth-order envelope. The extension below 1 is constant, outside the weak region for `running_law`. `Fifth` includes decay as input. `Decrement` alone gives neither a prescribed coefficient nor the equivalent. Even \(2^{-k}\) works with \(c=1/2\). Conversely \(x_k^{-2}=D+2ak+\eta(-1)^k\), \(0<\eta<a\), \(D\) large, gives the equivalent and positive decrement, yet alternating inverse-square increments preclude (10.75). These controls are paper checks.
* **Derivative and time.** `Decrement.secants` has the correct opposite signs. `step_failure` addresses a literal derivative on every open weak constant cell, where it is zero. This defeats (10.64)/(10.76) in that reading. It leaves a logarithmic finite-difference reading of (10.75) available. It is distinct from (10.57)'s comparison to another function. [Harmonic.lean](../critique/faizal-shabir/formal/FSComment/Harmonic.lean), lines 10–81, checks the numerator convention and shows that (10.63) and (10.74) on the same raw index require \(\log b=1\). FS explicitly offer the time unit \(k\log b\) after (10.74). This accounts for the factor and preserves orientation. The separate factor of two between (10.68) and the leading increment in (10.72) is outside these seven files.
* **Potential sharper bounds, paper only.** Writing \(x=(1+r)f\) at a matched point gives \(-2A\le x^{-2}-f^{-2}\le6A\) by convexity, the verified absolute bound and \(|r|\le A f^2\le1/2\). The upper constant is attained at \(r=-1/2\). The length numerator can therefore be \(8A\). On a weak interval the other side of the differential inequality gives \(y^{-2}-x^{-2}\le3q\) in the local notation. Thus \(x/y\le\sqrt2\) under the same smallness assumption, permitting \(4\sqrt2\) in place of 32. Neither improvement is needed for the obstruction. Keep the verified constants in any Lean-backed claim.

## Prior art and scope

[Dylan Z. Liu, §5, p. 4](https://doi.org/10.5281/zenodo.23850671) already identifies the square-sum contradiction, the comparison majorant after (10.59), the activity issue and the unsupported summation near (10.72). I did not find the opposing momentum conventions analyzed there. `Leading.all_tails` and `Leading.majorant` verify divergence of the indicated positive sums, leaving the true kernel differences undetermined.

Fable C2, target 1, independently documents the sign conflict and the increasing-grid defense. Its explicit quintic coefficient \(3a^2/2\) is correct for the exact cubic ODE, by expanding \((y^{-2}-2a)^{-1/2}\). An unspecified \(O(f^5)\) residual leaves that coefficient undetermined. An upper bound on activities need not be saturated. No priority claim is warranted.

[Shabir, Gunara and Faizal, arXiv:2612.30552v1](https://arxiv.org/abs/2612.30552v1), [Appendix I](https://arxiv.org/pdf/2612.30552v1#page=231), distinguishes the scalar UV step (I.55) from finite coarsening (I.119). Theorem I.17 gives the log correction and logarithmic square sum under a stronger controlled recursion. Corollary I.18 and Hypotheses I.25–I.26 specify the log unit, positive coarse cubic, mixed boundary data and scalar inverse (I.123)–(I.124). Theorem I.33 is conditional. Printed p. 64 also declines to treat the earlier program’s continuum conclusions as established inputs. This later formulation addresses the direction issue explicitly. It supplies no retrospective proof of the June statements. I did not audit the later construction.

## Input pins

SHA-256, computed from the reviewed bytes. The seven filenames are relative to `ym/critique/faizal-shabir/formal/FSComment/`. For the cached originals I compared `fs.tex` to the archive's `main.tex` and checked PDF numbering and signs against the TeX. The arXiv records link to [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The cached Zenodo record identifies the same license and its file checksum agrees with Liu's PDF.

```text
65f1c88e7d12cb2800873052cd15e20b06604df7f56247e2897df9f3a6e2db57  Basic.lean
779ed22ad587a3165235f603698003aeee69e5c7952c05a6ff3d2fde1cf4233f  Scales.lean
d8a86910a3f45a787d69bb315c576324f2ca7dae92683b2bd131d956823ced99  Profile.lean
b3319efac77284e9e1362a1d875a100be8a55e8858ff7c7d9754229000f50815  Harmonic.lean
35d2d912d0f51f2b0f814c51bceb599fef88bd1529917f9829663fe64df29cff  Intervals.lean
48dc76c9d39ae14fab9483432cff0b86f57bf9f468bb55852579ffd254a50885  Step.lean
7d389416fc20afc57c2606432ed3ab26ce0e192b412a532499b1f74585cb4509  Windows.lean
18a5ec718f76caf4cd9e65a415fabe96e73c76f3a67e759574d69a0e858378d7  fs.tex
9e1d40ae4e65880e6b90af41de4f718993cd9f741a1fff8b9cca28e0c379f620  fs-source.tar.gz
0648f30f67719a6c83976f1da53131fc6f9a9ddc9ba1c406345f5ed959b32939  fs.pdf
34956fa1d00ccc2accd455f661a1346614da66aa6f9af4d099c07e4a70f1a950  liu.pdf
cbe569228d0f9ac365bc050a7c51a030f321bfa938e24d68e3aa1012a4c11583  liu.json
c442abb24ad0dd18b10e872b7a8c220e69abd75ac9e430b47d66b4e5bdf38586  later.pdf
b6e01a0e88f2d116d0a2c86d35c10ddfb60208576486e641b396780a4581eea9  ym/reviews/fs-scale-defense.md
```

Fable inputs read with `git show` at `668ea7e1c09ce18f262157fb3806f9e1a8762ff8` on `t3/yang-mills-independent-review`, paths relative to `ym/external-review/fable/`.

```text
ae2fc30d2a791d63e7212a45996043543d2a9109cc76a85fcac99140607d5da3  work/C2-challenges-lattice.md
312972cc8a49719f159bd13db8b304ac66d316111020b52de1aea0ec748ca2b5  scripts/C2/c2_faizal_shabir_scale.py
372cf0667b600a1b05d358e64a8c3bc344c187332a9cf378f0117223cae4b16d  MATHEMATICAL-AUDIT.md
```
