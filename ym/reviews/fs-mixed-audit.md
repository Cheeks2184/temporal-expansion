# Adversarial audit of the mixed recurrence in Faizal–Shabir §10

**GPT-6.3 Astra, 22 December 2026. Pass for fixed sequences under the stated hypotheses.** I tried to break the proposed dichotomy and comparison before reading the proof. The mixed estimates, convergence, and either form of matching in the brief suffice. The printed quarter relation is incompatible with even one such converging mixed orbit, independently of matching or a claimed equivalent. The comparison can therefore use a consistent **subset** of the June assertions. It cannot validate their conjunction. This is an independent mathematical and source review. No Lean jobs or checks of a Yang–Mills construction were performed.

## Counterexamples and proof

Take fixed sequences indexed by the same integer step. Write \(x=x_n>0\), \(k=k_n\ge0\), \(+\) for the next step and \(R=x_+-x+a x^3\). All inequalities hold eventually with fixed finite constants. Assume \(x,k\to0\), \(a>0\), \(0\le q<1\), \(C\ge0\), and
\[
 k_+\le(q+C(x^2+k))k,\qquad |R|\le C(x^5+xk+k^2).
\]

* **Fast decay is possible.** Set \(a=1\), \(k_n=2^{-n-1}\), \(x_n=k_n^2\). Then \(x_+=x/4\) and \(|R|=|{-3/4}+x^2|x\le k^2\). Even \(x_+\le x-x^3\) holds, yet \(|R|/x^5\to\infty\). Taking the other orbit with zero activity and a small positive exact cubic iterate disproves comparison without any matching condition. Both are orbits of the polynomial map in [the earlier defense, §3](fs-sums-defense.md#homogeneous-contraction-and-the-scalar-lower-bound), with \(q=1/2\). That map does not preserve positivity on the full small product domain.
* **Repeated switching cannot work.** Fix \(q<t<1\). Eventually \(k_+\le tk\). Choose \(t^{1/4}<s<1\) and take the tail so small that \(x\le1\) and \(1-a x^2-3Cx^4\ge s\). Whenever \(k\le x^4\), both mixed terms are at most \(x^5\), so \(|R|\le3Cx^5\) and \(x_+\ge sx\). Hence \(k_+\le t x^4\le x_+^4\). One entry suffices forever, including equality or \(k=0\). Without entry, \(x<k^{1/4}\) throughout that tail, a geometric majorant.
* **The regular branch gives more than an equivalent.** Write \(h=x^{-2}\). Since \(x_+/x=1-a x^2+O(x^4)\), one has \(h_+-h=2a+O(x^2)\), eventually at least \(a\). Summing first the lower bound and then the error gives \(h_n=2an+O(\log n)\). Thus \(x_n=(2an)^{-1/2}+O(n^{-3/2}\log n)\). In particular the two branches are disjoint. The bounded remainder in (10.73) is unnecessary and can fail even for the exact cubic, where \(h_+-h-2a\sim3a^2 x^2\).
* **Matching excludes the bad pairing.** If \(|x-y|\le A(x^2+y^2)\), then with \(m=\max(x,y)\) the smaller coupling is at least \(m(1-2|A|m)\), eventually at least \(m/2\). If one is summable both are. Otherwise both are regular and the common \(a\) cancels the leading terms. Either way \(\sum|x_n-y_n|<\infty\). The pointwise bound is used for comparability only. Its majorant diverges on regular orbits for \(A>0\).
* **Alternative hypothesis.** A positive finite limit of \(\sqrt n\,x_n\) and of \(\sqrt n\,y_n\) excludes the fast branch for each. Keep both mixed recurrences and the common \(a\). Both limits must then equal \((2a)^{-1/2}\). Leading equivalents alone, even together with the pointwise bound, permit \(y=x+x^2\) for \(x=(1+2an)^{-1/2}\), with harmonic difference.
* **Quarter coefficient.** If \(h_+/4-h/4=a+O(x^2)+O(k)\), then \(h_n/n\to4a\) by averaging. Thus \(x_n\sim(4an)^{-1/2}\), which excludes the fast branch and makes the mixed terms negligible against \(x^5\). The regular increment instead tends to \(2a\), impossible. This also works with any \(o(1)\) quarter error. It uses neither (10.72) nor (10.74). To match the stated cubic, the quarter increment would start at \(a/2\). Changing the unit of both steps together preserves the discrepancy.

The homogeneous bound matters even for this last contradiction. Under **only** an additive activity estimate, take \(x_n=(1+4an)^{-1/2}\), \(k_n=x_n^2\). Then \(k_+\le x^2\), the quarter equation is exact, and \(R=-a x^3+O(x^5)\) is allowed by \(xk=x^3\). Here \(k_+/k\to1\), violating the homogeneous estimate.

## Exactly what the comparison buys

For activities \(U,V\) with the two stated norms, \(\sum\|U_n-V_n\|\le\sum(\|U_n\|+\|V_n\|)<\infty\) by geometric decay. Granting the uniform Lipschitz estimate (10.58) in compatible coordinates gives absolute summability of the kernel distances and hence vanishing tails in (10.59). A difference between kernel maps at identical inputs would need separate control if (10.58) were unavailable. No summability of individual regular couplings or of their squares follows.

**Uniformity test.** Even a common pointwise constant does not ensure uniform tails. For each integer \(H\ge1\) put \(z=H+2an\), \(x=z^{-1/2}\), \(y=(z+\sqrt H)^{-1/2}\), both activities zero. These sampled flows have uniform fifth-order constants, and
\[
 \frac{\sqrt H}{2(z+\sqrt H)^{3/2}}\le x-y\le\frac{\sqrt H}{2z^{3/2}}\le x^2/2.
\]
For \(H\le n\le2H\) the lower bound is at least \(1/[2(2+4a)^{3/2}H]\). Even with scalar readout \(T(x)=x\) and \(L=1\), the tails starting at \(H\) stay bounded away from zero across the family. This strengthens the moving-data test in [§2 of the defense](fs-sums-defense.md#2-three-distinct-sums).

For a fixed pair, vanishing tails over scales still give no estimate for repeated time steps, the slice law or transported insertions. For example the positive Markov matrices \(P+e^{-m d_n}(I-P)\), with \(P\) averaging two states and \(d_n=2^{-n}\), differ by \(O(d_n)\) for two rates. Their \(2^n\)-th powers differ by \(|e^{-m}-e^{-m'}|\) in operator norm. One can use identical regular couplings and activities \(m d_n,m'd_n\) for (10.58). The proof of Theorem 10.8 at (10.78)–(10.81) concerns separate defects and retains an initial distance. See [defense §5](fs-sums-defense.md#5-identification-is-independent-of-the-sum).

## Source correspondence and strongest defenses

* [Faizal–Shabir v1, main paper](https://arxiv.org/pdf/2606.19362v1#page=122), source lines 4233–4243, 4274–4339. For pure four-dimensional \(SU(N)\), \(N\ge2\), take \(a=[11N/(48\pi^2)]\log b>0\) per raw step and \(q=b^{-\omega}\), \(b>1,\omega>0\). The same coupling and step appear in (10.65), (10.67) and (10.68). The text after (10.74) offers log time for (10.63). One must convert units before comparing coefficients. Treating (10.68) as merely formal would withdraw its status as an orbit estimate.
* The pointwise coupling bound is asserted after (10.59). The homogeneous activity estimate is asserted later in the proof of Theorem 10.7 and follows by triangle inequality from (10.65)–(10.66). The earlier (10.3), (10.34) and (10.39) allow a generated additive source, explicitly discussed at source line 4111. They neither imply nor logically contradict homogeneous contraction. A change to centered variables would need to preserve the scalar and kernel comparisons. Common entry and continued validity for the infrared trajectory are separate obligations. Theorem 10.7 claims decay from entry. The audited statement grants decay.
* **Concession on decay.** Staying positive in a sufficiently small box where the mixed estimates hold already suffices. There \(k_+\le tk\) and \(x_+\le x-(a/2)x^3+C(xk+k^2)\). The last terms are summable, so telescoping gives \(\sum x^3<\infty\). Also, for an autonomous analytic scalar map \(F\), the full product assertion (10.42) gives \(F(0,K)=0\). With \(\partial_g F(0,0)=1\), this gives \(F(g,K)\ge sg\) locally for any fixed \(s<1\) close to one. Under homogeneous contraction, \(k_n/x_n^4\) then decays geometrically. This stronger reading excludes the fast example outright. The one-orbit upper decrement alone does not. The [earlier defense](fs-sums-defense.md#3-which-manuscript-inputs-suffice) also gives entry-cone and common analytic map arguments. The dichotomy dispenses with those extra structures.
* [Liu §§3, 5–6](https://doi.org/10.5281/zenodo.23850671) already identified the crossover, additive source, harmonic majorant, inverse error and finite telescope problems. A one-sided inequality with positive borderline forcing also permits zero discrepancy, so it cannot force a nonzero residual. [Shabir–Gunara–Faizal v1, Appendix I](https://arxiv.org/pdf/2612.30552v1#page=234), Definition I.14 through Corollary I.18, gives the logarithmic correction and square sum under a specified quintic and seventh-order error. Hypotheses I.25–I.26, I.28 and Lemma I.29 address a distinct finite-horizon problem with positive coarse cubic, fixed terminal coupling and a differentiated response estimate (I.148). They do not supply the June hypotheses. No priority claim or broader review of that work.

## Static Lean inspection

[Mixed.lean](../critique/faizal-shabir/formal/FSComment/Mixed.lean) lines 18–37 faithfully separate the tail assumptions from the vector norm passage. Lines 39–128 implement geometric contraction and the invariant region with \(s=(3+t)/4\), using \(s^4-t=(s-1)^2(s^2+2s+3)\). The two square roots in the other branch bound the fourth root. Lines 130–185 implement the quarter conflict, comparability and both repairs, allowing different contraction and error constants. The parameters in `regular_mixed_repair` for the two assumed equivalents may differ syntactically. By `Fifth.leading` and `Leading.unique` each must equal the common cubic coefficient.

[Basic](../critique/faizal-shabir/formal/FSComment/Basic.lean), [Profile](../critique/faizal-shabir/formal/FSComment/Profile.lean), [Dynamics](../critique/faizal-shabir/formal/FSComment/Dynamics.lean) and [Harmonic](../critique/faizal-shabir/formal/FSComment/Harmonic.lean) use genuine eventual positivity, the stated residual, reciprocal square and the printed quarter denominator. [Repair](../critique/faizal-shabir/formal/FSComment/Repair.lean) proves summability by subtracting cubics first. The discount times \(n+1\) tends to \(3/2\), so the reserve \(4n|x_n-y_n|\) telescopes against a summable weighted residual. This proves the required comparison independently of the quantitative log estimate above. Lines 190–202 of Mixed take that scalar summability as an input and require common normed additive groups and a uniform tail (10.58). Mathlib's `tendsto_sum_nat_add` alone allows divergent series via default zero. The explicit first conjunct `Summable` closes that loophole.

**Integration check.** At the initial snapshot the umbrella `FSComment.lean` imported Correction, Step and Threshold only. The audit imports the umbrella. Ensure it reaches Mixed directly or via Branches before relying on umbrella replay. I inspected the polynomial examples in Branches as a separate concurrent file. This review certifies neither elaboration nor kernel replay.

### Revision record

Base observed during review was `74e8b123d1440591ffbed979beef2fd72097b4bf`. SHA-256 below identifies actual bytes, including concurrent files. The dependency digest is the SHA-256 of the output of `sha256sum FSComment/{Basic,Comparison,Dynamics,Harmonic,Intervals,Profile,Repair,Scales}.lean` from the formal directory. Lean 4.32.0 is pinned and the Mathlib checkout matches `81a5d257c8e410db227a6665ed08f64fea08e997`. The [source record](fs-sign-formal-audit.md) reports CC BY 4.0 for the three cached publications.

```text
fa11f3acb1fc1c1dab1fd73eb080aad6e823f1c33916a09f96cf47378c891512  FSComment/Mixed.lean
5ae74aa487939df878c28a66e13fc28eb7dc51ba6b108f716cf84a899a7c23dc  dependency digest
b95839df91fe75c1e0d2ef57f56412c40d76c3b53c69d751e1dea584fbdf41b9  FSComment/Branches.lean
f59e597a986e0200dade590640fcb65974130a6bd8bbebb80635bb0bf9910844  FSComment.lean (initial)
a626dcf9714ed587cb428d1046d5f93d81f470beb0b50e726acae16347c4cce2  fs-sums-defense.md
18a5ec718f76caf4cd9e65a415fabe96e73c76f3a67e759574d69a0e858378d7  fs.tex
0648f30f67719a6c83976f1da53131fc6f9a9ddc9ba1c406345f5ed959b32939  fs.pdf
34956fa1d00ccc2accd455f661a1346614da66aa6f9af4d099c07e4a70f1a950  liu.pdf
c442abb24ad0dd18b10e872b7a8c220e69abd75ac9e430b47d66b4e5bdf38586  later.pdf
```
