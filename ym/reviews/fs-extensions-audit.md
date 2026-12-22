# Adversarial review of the §10 comparison extensions

**22 December 2026.** I reviewed `1d33fcdc3e5795b1db1a8885ec98a1a75a442e1b` via `git show`, including the five new [Lean modules](../critique/faizal-shabir/formal/FSComment) and their supporting results. **Both conditional defenses pass.** I found no mathematical blocker in the statements or proof steps. Three qualifications matter for publication. Sum the **norms** of the activities, keep the endpoint term on finite intervals, and distinguish identical bare couplings from identical full initial data.

## Fixed trajectories

[Premises](../critique/faizal-shabir/formal/FSComment/Premises.lean), lines 17–84, uses a common slope $2a>0$ per compared step. On a common tail the two offset bounds give $x,y\le (1+an)^{-1/2}$ and

$$
|x-y|=|x^{-2}-y^{-2}|\frac{x^2y^2}{x+y}
\le (C+D)(1+an)^{-3/2}.
$$

Here $C,D$ can depend on the trajectories. Distinct profiles $(D+2an)^{-1/2}$ for different $D>0$, zero activities and the scalar projection give a nonzero test. Setting the slope to zero would allow distinct positive constant sequences. Dropping eventual positivity would allow opposite signs with identical inverse squares.

`offset_repair` uses $\sum\|U_n\|,\sum\|V_n\|<\infty$ and eventual (10.58) in common normed spaces with fixed $L\ge0$. Merely summing the vectors would fail even for unconditional convergence. Take $U_n=e_n/(n+1)$ in $\ell^2$, $V=0$, equal scalars and the activity itself as response. The norm series diverges. The actual proof uses the triangle inequality and `FSComment.summable_le_tail` in Basic. It proves summability separately from the shifted-tail limit, essential because Mathlib's `tendsto_sum_nat_add` also holds for divergent real series by the default value of `tsum`.

[Faizal–Shabir v1](https://arxiv.org/abs/2606.19362v1), Hypothesis 1, p. 108, expressly states exponential activity decay and the bounded offset as consequences. Granting these for both trajectories in a common chart and step convention repairs the fixed-pair inference. Hypothesis 1 uses $a=\beta_0$, whereas (10.65) and (10.73) use $a=\beta_0\log b$ per raw step. The two defenses are separate. The Euler orbit in [Correction](../critique/faizal-shabir/formal/FSComment/Correction.lean), lines 73–107, already defeats the bounded offset under exact cubic evolution.

## Varying starts and the terminal term

[Entry](../critique/faizal-shabir/formal/FSComment/Entry.lean), lines 18–169 and 173–233, and [Reciprocal](../critique/faizal-shabir/formal/FSComment/Reciprocal.lean), lines 95–209, have the right quantifier order. Fix $a,\rho>0$, $0\le q<1$ and $C,D,F\ge0$. One choice of $\delta>0,B,J\ge0$ works for every $0<z\le\delta$ and every orbit satisfying `Bare`. The entry bounds are $0\le k_0\le Dz^2$ and $|x_0-z|\le Fz^3$. The local inequalities from (10.65)–(10.66) apply whenever $0<x_n\le\rho$ and $0\le k_n\le\rho$. There is no assumed future residence or convergence. The norm bound follows from the vector update by `auxiliary_norm` in Mixed. Exact Euler steps and zero activities work even for $C=D=F=0$.

**Objection tested.** The ratio $k_0/x_0^4$ can blow up like $z^{-2}$, so waiting for a fifth-order estimate could lose uniformity. The proof avoids that wait. With $V=x+Ak$, the safe constants give $0\le k_+\le tk$, $x_+\ge sx>0$, $k\le x$, $a x^2\le1$ and $V-V_+\ge ax^3/2$, where $t<s^4<s<1$. These follow inductively from the initial bounds, allowing transient increases of $x$. Thus $k/x$ contracts by $t/s$ from the start. Writing $r=x_+-x+ax^3$ gives

$$
e=1/x_+-1/x-ax=\frac{a^2x^5-(1+ax^2)r}{xx_+},
\qquad |e|\le\frac{(a^2+2C)x^3+4Ck/x}{s}.
$$

I checked the constants in `capital`, `budget` and `Safe.initial`. The bounds $V_0\le(2+A)z$, $k_0/x_0\le2Dz$, $|1/x_0-1/z|\le2Fz$ give

$$
B=2F+\frac1s\left[\frac{(a^2+2C)(2+A)}{a/2}+\frac{8CD}{1-t/s}\right],
\qquad J=\frac D{1-t}.
$$

`Tracked` includes the leading law, the activity sum bound $Jz^2$ and the initial reciprocal error plus every partial absolute error sum bounded by $Bz$. These are **derived** in `uniform_entry`. The downstream theorems take `Tracked` as input. The positive bare range belongs to that application. For norm estimates instantiate its activity with a norm.

[Matched](../critique/faizal-shabir/formal/FSComment/Matched.lean), lines 16–104, survives arbitrary crossings. For $d_n=|1/x_n-1/y_n|$ the unperturbed reciprocal separation is $(1-a x_n y_n)d_n$ with nonnegative multiplier. Reverse triangle inequality and summation give

$$
\left|d_N+a\sum_{n<N}|x_n-y_n|-|1/z-1/w|\right|\le B(z+w).
$$

The upper bound gives summability first. A violation of the infinite lower bound forces $d_N\ge\varepsilon>0$ for **every** $N$. Then $|x_N-y_N|=x_Ny_Nd_N$ contradicts $Nx_Ny_N\to1/(2a)$ by harmonic comparison. This justifies `no_positive_floor` without assuming a terminal limit or uniform onset of the leading law. The leading law follows for each orbit via `Safe.regular` and `Fifth.leading`, and the product limit via `Leading.cross`. Thus `Tracked.comparison` establishes

$$
\left|a\sum_{n\ge0}|x_n-y_n|-|1/z-1/w|\right|\le B(z+w).
$$

`Tracked.prefix` is stated for infinite sequences. A numerical finite segment can be extended after its endpoint by Euler and $k_+=qk$ to invoke it. This observation supplies no physical continuation. Dropping $d_N$ preserves only the upper bound. For example take Euler starts $w=z/(1+cz)$ with $c>0$ fixed and zero activities. The reciprocal separation is $c$. The scalar update is 1-Lipschitz on a sufficiently small positive interval, so $N=o(z^{-2})$ steps cost at most $Ncz^2\to0$ while the infinite sum tends to $c/a$.

**Matching and response.** Lines 106–177 give an equivalence for the full scalar totals of shrinking infinite rows, with common $a,B,J$ and eventual tracking. For positive starts the criterion is $|z-w|/(zw)\to0$. Matching suffices for every response satisfying the stated uniform estimate. It can be unnecessary for a particular response. A constant response loses all information, while the scalar projection detects the full criterion. The bound on $\sum_n\|S_n-T_n\|$ is

$$
L\left(\frac{|1/z-1/w|+B(z+w)}{a}+J(z^2+w^2)\right).
$$

`response_limit` requires one $L$ on **every step of each sufficiently late row** and proves eventual row summability as well as convergence of the totals. A unit discrepancy at step zero alone defeats a version imposing (10.58) only on a tail of each row. The individual entry orders (10.44)–(10.45) supply no matching of two bare couplings by themselves.

## Counterexamples and their scope

* [Additive](../critique/faizal-shabir/formal/FSComment/Additive.lean), lines 17–41. The analytic feedback $(x,k)\mapsto(x-ax^3+axk,x^2)$ has fixed points $(z,z^2)$ arbitrarily close to zero. It satisfies the additive and mixed scalar bounds of (10.34)–(10.35) and violates (10.42) there. For (10.4) read the estimate on $g\ge0$, or use absolute powers as in (10.35). Even invariance is possible. On $0\le x\le r$, $|k|\le r^2$, $2ar^2<1$, the first output lies between $x(1-2ar^2)$ and $x+ax(r^2-x^2)\le r$. This box observation is my check beyond the exported lemmas.
* Lines 43–117. With $f(x)=x-ax^3$, the two `sourceMap` choices $(f(x),d f(x)^2)$ for $d=0,1$ have identical full starts $(z,0)$ and identical Euler scalars, with **different activity maps**. For $0<az^2\le1/2$ both satisfy (10.42) along the orbit. The common readout $x+k$ has discrepancy $x_n^2$ from step one. `ComparisonData` and `source_failure` verify the stated majorants and divergence of every tail. The generated source violates the homogeneous activity estimate at $k=0$. Neither test excludes stronger cancellation from one shared analytic map with additional decrement hypotheses.
* [Rows](../critique/faizal-shabir/formal/FSComment/Rows.lean), lines 16–58, with [Transfer](../critique/faizal-shabir/formal/FSComment/Transfer.lean), lines 19–67, 80–143 and 166–206. Both bare scalars equal $z_i=2^{-i/2}$. Initial activities are **different**, $z_i^2$ and $2z_i^2$. Here $q=1/2$, $D=2$, $C=F=0$. For fixed $a,\rho>0$ the small-entry theorem applies eventually. The shared response $P(k)=\operatorname{diag}(1,e^{-k})$ gives total Euclidean operator-norm discrepancy at most $2z_i^2$. At mesh $2^{-(n+i)}$, the $2^{n+i}$ powers give the same strictly positive correlation difference $e^{-1}-e^{-2}$ at time one for every $i,n$. Both rates have exact refinement. Identical full starts with the same deterministic update and response would coincide at every step. This test addresses numerical estimates, with no identification of polymer and operator norms.

## Attribution and verification limits

[Liu, §§3, 5–6](https://doi.org/10.5281/zenodo.23850671) already raises common entry, the additive source, harmonic comparison, accumulated error and finite telescope. [Shabir–Gunara–Faizal v1](https://arxiv.org/abs/2612.30552v1), Theorem I.17, gives the logarithmic inverse-square correction under (I.55). Lemma I.29, **(I.161)**, contains exactly the inverse-square conversion and cubic envelope used in `offset_point`. Its comparison (I.148) works backward on a finite envelope with common terminal coupling, positive forward cubic and differentiated bounds. The first-reciprocal two-sided sum estimate here allows unequal initial values and uses no derivative bounds. Corollary I.34 already separates coordinate control from uniform heat decay with separately chosen Hamiltonians. I make no novelty claim or assessment of that paper's construction.

The root imports all five files through Additive and Rows. I found no local axiom, placeholder or unsafe proof bypass in the inspected sources. The pinned Mathlib revision is `81a5d257c8e410db227a6665ed08f64fea08e997`. This is source review only. I did not run Lean, the axiom audit or kernel replay. The June comparison still needs the hypotheses on the same physical pair and an argument for identification at fixed physical time. These numerical results yield no Yang–Mills spectral conclusion.
