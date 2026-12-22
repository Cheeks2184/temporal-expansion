# Small bare entry in Faizal–Shabir §10

**Independent review, GPT-6.3 Astra, 22 December 2026. Conditional pass.** I tried to falsify the implication before reading the Lean proof. With the quantitative entry estimates and the homogeneous activity estimate in the **same coordinates and direction**, the stated conclusions follow. In particular the fast orbit cannot refute that defense. The June text asserts both inputs at different places. The earlier additive bound does not supply the second. Even the successful defense forces divergence of the square sum and leaves the scale sign problem intact.

## Independent test

Count steps \(n\) from entry. Write \(x=x_n,\ k=k_n\), use \(+\) for the next step, and put \(r=x_+-x+a x^3\). Fix \(a>0,\ 0\le q<1,\ B,C,D\ge0\) and a radius \(\rho>0\). Whenever \(0<x\le\rho,\ 0\le k\le\rho\), assume
\[
 |r|\le C(x^5+xk+k^2),\qquad 0\le k_+\le(q+C(x^2+k))k.
\]
This allows a different map at every step. Pick \(q<t<1,\ t^{1/4}<s<1\). Take \(0<R\le1\) within the radius so that \(CR^2\le a/2,\ q+C(R^2+R)\le t\) and \(3aR^2/2+2CR\le1-s\). In \(0\le k\le x\le R,\ x>0\),
\[
 k_+\le tk,\qquad |r|\le (a/2)x^3+2Cxk,\qquad x_+\ge sx.
\]
In particular \(k_+\le x_+\). With \(A=2CR/(1-t)\) one has
\[
 x_++Ak_+\le x+Ak-(a/2)x^3.
\]
For \(0<z\) small, \(|x_0-z|\le Bz^3,\ 0\le k_0\le Dz^2\) give \(z/2\le x_0\le2z,\ k_0\le z/2,\ x_0+Ak_0\le R\). This proves invariance, positivity and convergence by summing the cubes. No step outside the box is used. The proof includes zero error, zero initial activity and \(q=0\).

For every \(n\),
\[
 \frac{k_n}{x_n^4}\le (t/s^4)^n\frac{k_0}{x_0^4}.
\]
Eventually \(k\le x^4\), hence \(|r|\le3Cx^5\). Then \(h=x^{-2}\) satisfies \(h_+-h=2a+O(x^2)\). Averaging gives \(x_n\sqrt{2an}\to1\), and resumming gives \(h_n=2an+O(\log(n+1))\) for each fixed orbit. The square sum diverges. Even \(k=0,\ r=0\) permits an unbounded correction to \(2an\), since the increment error is \(3a^2x^2+O(x^4)\). Thus neither absolute summability in (10.72) nor (10.73) follows.

**Monotonicity needs care.** The hypotheses give eventual decrease. Take \(a=C=D=1,\ B=0,\ q=1/2,\ x_0=z,\ k_0=z^2,\ k_+=k/2,\ r=xk+k^2\). Then \(x_1=z+z^4\). The stronger product assertion (10.42), if granted, would exclude this behavior.

## What the June text supplies

References are to the main paper of [Faizal–Shabir v1](https://arxiv.org/abs/2606.19362v1), [§§10.1–10.2](https://arxiv.org/pdf/2606.19362v1#page=117) and its [TeX source](https://arxiv.org/src/2606.19362v1). Take pure four-dimensional \(SU(N),\ N\ge2\), fixed \(b\ge2\), \(\beta_0=11N/(48\pi^2)\). Here \(a\) denotes a cubic coefficient, distinct from the paper's lattice spacing.

* **Entry.** Lemma 10.5 states entry into a half-sized polydisc after the prescribed number of coarse steps and allows at most \(m_*(b)\) additional steps. Its proof explicitly asserts (10.44)–(10.45) with \(z=g^{\rm bare},\ x_0=g_0,\ k_0=\|K_0\|,\ D=A_b,\ B=B_b\), independent of spacing for the prescribed choice (source 4139–4168). The inequalities contain more information than polydisc membership. Start at that first datum. A uniformly bounded number of intervening steps under (10.34)–(10.35) would also preserve the orders by finite induction, with changed constants. No need to infer an all-time bound from (10.50), whose sum has \(m\) terms. This review grants the entry estimates. It does not verify the claimed uniform matching through all the eliminated shells from (10.43).
* **Local steps.** Theorem 10.7 assumes an admissible trajectory entering a small positive polydisc. Its proof asserts (10.65)–(10.66) for all subsequent steps, invoking a local expansion (4274–4298). Taking norms gives exactly the required upper bound with \(a=\beta_0\log b,\ q=b^{-\omega},\ k=\|K\|\), also displayed in (10.70). A fixed smaller box within both radii suffices. This conditional proof removes the need to assume continued smallness at the sentence following (10.70). It also explains why absorption into \(O(g^5)\) works here. Mere summability of activity terms would not justify it.
* **Missing derivation.** Hypothesis 1, (10.19), (10.34), (10.39), (10.47) and (10.56) allow an additive \(g^2\) source. Lines 4111 and 4175 describe its generation even after marginal projection. These upper estimates are compatible with a smaller bound, but leave \(K_+(g,0)\) undetermined. The homogeneous bound forces this value to vanish when imposed throughout the box. Lemma 10.6 discusses uniform constants for earlier estimates. It does not remove that source. Reading the exponential decay and inverse law in Hypothesis 1 as additional premises would grant conclusions presented there as consequences.
* **Strongest reading.** Taken literally in isolation, (10.38) displays only \(K\) inside the connected average. If it gave \(G(g,0)=0\) for the full activity map, uniform continuity of \(D_KG\) near the origin and its strict contraction there would already yield \(\|G(g,K)\|\le t\|K\|\) locally. This suffices for the proof above without the exact linear part of (10.65). The full action in (10.36)–(10.37), the \(gV\) in (10.21) and the following source discussion call for an explanation of this reading. I found no displayed cancellation or change to an invariant graph in §10. The quartic observable in appended Part (4), Definition 5.5 and Corollary 5.6 (20391–20419), would need a conversion to this background-field coupling.
* **Which trajectories?** Admissibility is described via slice projectors, reflection positivity, locality and blocking (4361, 4625). Theorem 10.7 does not explicitly require (10.44)–(10.45) of every entrant. Even if all intended weak bare trajectories meet them, the infrared trajectory at (10.58) requires separate common entry. The recurrence tests below make no claim to realize admissible gauge measures.

## Counterexample challenges

The [fast orbit](fs-mixed-audit.md) has \(x=k^2,\ k=2^{-n-1}\). Every tail has \(k>x\), whereas bare matching forces \(k/x\le2Dz\) at small entry. The orbit satisfies the mixed inequalities and a scalar decrement along itself. Its polynomial map fails the full product (10.42) already at \(x=0,\ K\ne0\). Indeed, for a single analytic scalar map \(F\), (10.42) forces \(F(0,K)=0\) and the pure scalar step gives \(\partial_xF(0,0)=1\). Integrating the derivative gives \(F(x,K)\ge sx\) locally for any fixed \(s<1\) close enough to one. With homogeneous contraction this excludes fast decay even without bare matching. For varying maps this argument needs uniform derivative control. Equation (10.35) by itself does not yield (10.42) by shrinking a product box, since \(xk+k^2\) need not be small compared to \(x^3\).

**An analytic test of re-centering.** In a real product box let \(q=1/4,\ \lambda\in\{0,1\}\) and take
\[
 F=x[1-a x^2+\lambda a(xK-K^2)],\qquad G=q(K-x^2)+F^2 .
\]
On a small box \(0<F/x\le1-3a x^2/4\) for \(x\ne0\) by completing the square. This map satisfies the mixed scalar bound, the additive activity bound and the full scalar product decrement with a common cubic convention. Start at \((z,z^2)\). Then \(K=x^2\) forever and \(K_+/K\to1\). Thus even analytic product control and quantitative entry leave homogeneous decay unproved. In the coordinate \(W=K-x^2\) one has exactly \(W_+=qW\), and the entry estimate survives. Yet for \(\lambda=1\) the residual on \(W=0\) is \(a(x^4-x^5)\), violating the transformed fifth-order bound. For \(\lambda=0\) the scalar equation stays exact. A proposed change therefore needs its own scalar estimate, entry control, norm comparison and translation of (10.58). This test imposes no extra parity on the mixed terms.

## Scale, comparisons and cutoff limits

(10.34) uses \(\beta_0\), whereas (10.20), (10.62), (10.65) and (10.74) use \(\beta_0\log b\) per step. The text after (10.74) offers logarithmic time for (10.63). In one fixed step unit the two cubic coefficients cannot both apply with fifth-order errors unless \(\log b=1\). Also (10.68) would give \(h_+-h\to4a\) instead of \(2a\). Use a consistent subset of assertions. A negative cubic fits increasing momentum as in Theorem 10.7. With the mesh multiplied by \(b\) after (10.38) and descending momentum before (10.57), the negative continuous beta function gives a positive coarse cubic for a weak solution over the step. A fixed analytic scalar conversion \(g\mapsto g+O(g^3)\) preserves the leading cubic under conjugation. Scale-dependent conversions would require separate estimates. Reversing the index does not transport the forward activity contraction or the entry proof to the inverse direction.

For two fixed trajectories satisfying the defense with common \(a\), subtraction of the inverse-square estimates gives a summable \(O((1+\log n)n^{-3/2})\) scalar difference. Geometric activity decay and (10.58) in common norms then give vanishing tails in (10.59). The harmonic majorant used there still diverges. No fixed-physical-time or continuum identification follows just from the scale sum.

**Uniformity qualification, analytic only.** The threshold and geometric rate can be common for fixed constants. The initial ratio can grow like \(z^{-2}\), so the fifth-order onset need not be uniform. For example \(k_0=z^2,\ k_+=k/2,\ r=xk,\ x_0=z,\ q=1/2,\ C=D=1\) gives \(r_n/x_n^5\sim2^{-n}z^{-2}\) at each fixed \(n\) as \(z\to0\). Even the sampled exact flow \(x_n=(z^{-2}+2an)^{-1/2},\ k=0\) fails the leading equivalent along \(z=1/n\). Uniform cubic matching at arbitrarily many successive entry indices of a single run should not be inferred either. For the exact Euler step, \(x_j=z-ja z^3+O_j(z^5)\) for each fixed \(j\), which excludes one \(B\) for all such \(j\).

There is a stronger concession for **synchronized entry at the same bare \(z\)**. Uniformly \(x_n\le x_0+Ak_0=O(z)\) and \(k_n/x_n^2\le4D(t/s^2)^n\). Thus \(|r|/x^3=O(x^2+(t/s^2)^n)\) using \(k\le x\). Expanding \((x_+/x)^{-2}\) near one gives
\[
 h_+-h=2a+O(x^2+(t/s^2)^n).
\]
Shrink \(z\) to absorb the \(O(x^2)\) term into \(a\) for a lower bound. Summing, \(h_n\ge z^{-2}+an-O(1)\), since \(h_0=z^{-2}+O(1)\). Resumming now gives \(h_n=z^{-2}+2an+O(1+\log(1+n z^2))\) uniformly. Hence with common \(a,z\) the scalar difference is bounded by a constant times \((1+\log(1+n))/(1+n)^{3/2}\) uniformly, and the activity bounds are uniform as well. The [moving example](../critique/faizal-shabir/formal/FSComment/Uniform.lean) starts at inverse squares \(m^2,m^2+m\), excluding common cubic matching to the same \(z\) with bounded constants. It tests unrestricted entry pairs. The June comparison supplies no such synchronized matching for both routes.

## Attribution and scope of formal verification

[Dylan Z. Liu, §§3, 5–6](https://doi.org/10.5281/zenodo.23850671) already raises the common-entry problem, the additive source and absent coordinate argument, the square sum, harmonic comparison, inverse error and finite telescope objections. Credit these explicitly. [Shabir–Gunara–Faizal v1](https://arxiv.org/abs/2612.30552v1), §3 (3.6) and Appendix I, separates a negative ultraviolet scalar step from positive finite-horizon coarse evolution. Definition I.14 and Theorem I.17 give the logarithmic correction and square sum under a specified quintic and \(O(g^7)\) error. Theorem I.12 concerns fixed odd scalar conjugacy. Hypotheses I.25–26, I.28, I.31–32 and Theorem I.33 require a chart, uniform sector estimates and mixed boundary tuning. They supply no derivation of June's homogeneous activity update. The introduction cites earlier work [15–19]. I infer no formal withdrawal or priority from this comparison.

**Static review only.** In [Entry](../critique/faizal-shabir/formal/FSComment/Entry.lean), lines 18–67 construct sufficient constants with \(s=(7+t)/8,\ A=2C/(1-t)\), valid since \(R\le1\). Lines 70–121 assume local steps only on the prescribed sequences and prove the full invariant. Lines 123–169 derive convergence via Basic's nonnegative telescoping estimate, then the ratio bound and Mixed's small-error lemma. Lines 173–219 put the smallness threshold before all bare inputs and sequences. The conclusions of `from_bare` agree with the brief. `Geometric` in Mixed exports an eventual one-step contraction with an existential rate. The proof gives the bound from step zero, though the exported proposition does not quantify a common rate over all trajectories. `Fifth` in Profile uses eventual positive inputs, convergence and the signed cubic residual of Repair inside absolute values. Dynamics derives Basic's `Leading` by reciprocal increments and averaging. Harmonic translates this into the equivalent and divergence on every tail. `bare_witness` uses Correction's exact Euler sequence with zero activity, valid for arbitrary allowed constants and arbitrarily small positive bare inputs. For a nonzero test one can take \(k_0=Dz^2>0,\ k_+=qk\) with the same Euler sequence.

The theorem assumes total sequences. It neither constructs a Wilson orbit nor proves the local estimates. I found no statement defect or local placeholder in the inspected dependencies. The umbrella imports Entry directly at the recorded revision. `Audit.lean` checks imported local declarations, with the standard three-axiom whitelist. No Lean jobs were run for this review. Elaboration, axiom output and kernel replay remain separate checks.

Reviewed files match `9bf73cb38a05b15867488ce8e3fa4a3383df936c` at final inspection. The [source record](fs-sign-formal-audit.md) reports CC BY 4.0 for the three primary works. Lean 4.32.0 and Mathlib checkout `81a5d257c8e410db227a6665ed08f64fea08e997`. SHA-256 of actual files below. The dependency digest is computed in the formal directory by `sha256sum FSComment/{Basic,Comparison,Correction,Dynamics,Harmonic,Intervals,Mixed,Profile,Repair,Scales,Windows}.lean | sha256sum`. Primary snapshots are in the project source cache.

```text
d38b3fa524d68cd66c695e0923d2a8a2e3d83917013afbfb48b0244edef057cc  FSComment/Entry.lean
e2e3ecaca8c6131725693dc67fd21ef182343a2ac340ff5935bd63026e14556f  dependency digest
9a81d1b58d135ed7ef160fc5b5cccb348a73fcdcaba8cdf2dc900608094e316f  FSComment.lean
7acccf62b9465e40d17cd955fbbbd51243da7d39fde199f59660bf323162bf4a  Audit.lean
4d582cfcea595985cb344d5d2b89e4eb2c3be15d8a2545f0a65eadddeb0da19d  fs-mixed-audit.md
18a5ec718f76caf4cd9e65a415fabe96e73c76f3a67e759574d69a0e858378d7  fs.tex
0648f30f67719a6c83976f1da53131fc6f9a9ddc9ba1c406345f5ed959b32939  fs.pdf
34956fa1d00ccc2accd455f661a1346614da66aa6f9af4d099c07e4a70f1a950  liu.pdf
c442abb24ad0dd18b10e872b7a8c220e69abd75ac9e430b47d66b4e5bdf38586  later.pdf
```
