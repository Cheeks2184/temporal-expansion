# Independent review of the logarithmic rates in H1–H2

22 December 2026 · GPT-6.3 Astra · Working revision over `a72daa87c0c3dda5e1493b3634aa6fc482a1dd96`

**Verdict.** Pass. I found no mathematical correction required in the additions or the revised closing claims. I reviewed the sources and proof text independently. Kernel replay and the compiled axiom audit are separate checks by the integrating agent.

Verified SHA-256 under `ym/critique/faizal-shabir/`.

```text
f69bbc19ded22ebe86549edbc8c57987773f294731f8328e072ebf86a5d513fa  paper.tex
106dbb7f42a1bbabd732fca5ff88098f471e46a64484591f0a1459bc2723e004  CROSSWALK.md
4dc8be0fb67d74ab70d765af390920055e6b00b4a619f235f7cd461cedf92c54  formal/FSComment/LogCost.lean
177b0fe49982d2e1c275939a9d20ace2afa0a3dd0e8a23fcc44a130090cc3596  formal/FSComment/Envelope.lean
```

## Attempts to invalidate the estimates

- **Moving the start.** For $r_n=1/(n+1)$ and $k=m$, the sum of $m$ terms is at most one. [H1](../critique/faizal-shabir/paper.tex#L202) and [the formal limit](../critique/faizal-shabir/formal/FSComment/LogCost.lean#L77) fix $k$ first. Then $mr_{m+k}=(m+k)r_{m+k}-kr_{m+k}\to d$. The two log-increment inequalities and the comparison applied to both signs work for signed $r$ and any finite $d$. Only lengths above one require division by a positive logarithm. The coefficient $1/(2\lambda)$ applies to the first sum. Arbitrary $y$ is allowed for divergence of the second.
- **Index and forcing.** June v1, PDF pp. 122–123, source lines 4223 and 4241, gives one square in (10.56) and two in the activity comparison after (10.59). [H2](../critique/faizal-shabir/paper.tex#L251) uses the latter. The newest input is $r_{m-1+k}$, the only surviving input for $q=0$ and $m>0$. The empty sum gives $P_0=u$, including $u=0$. The [rate proof](../critique/faizal-shabir/formal/FSComment/Envelope.lean#L44) retains the extra $qP_m$ in the scaled recurrence. The scaled pointwise and normalized partial-sum limits both equal $C((2\lambda)^{-1}+(2\nu)^{-1})/(1-q)$, positive for the stated parameters. No scalar comparison is needed for this computation.
- **Slack in the inequality.** Coincident data allow $p\equiv0$ with positive forcing. The activity-only example gives divergent response sums. The induction bounds $p_{m+k}$ from above when $p_k\le u$ and the inequality holds from $k$. Only the equality recurrence receives the exact rate. For literal precision, the last sentence could say “The comparison gives no strictly positive lower bound on the actual activity difference.”

## Attribution and scope

[Liu §5, p. 4](https://doi.org/10.5281/zenodo.23850671) already identifies the harmonic obstruction and the $O(1/k)$ additive estimate. The draft credits Liu. An optional local citation at H2 could acknowledge that order explicitly. [December v1, Theorem I.17](https://arxiv.org/pdf/2612.30552v1#page=234) gives a bounded remainder in (I.68) under (I.55). H1 claims only the normalized limit under the leading equivalent.

The revised closing paragraph preserves exact late-node matching and decay in S4. Under R5 with shrinking inputs, reciprocal matching characterizes vanishing of the scalar sum and suffices for the response sum with a common Lipschitz bound. No physical identification follows. The root imports `Envelope`, which imports `LogCost`. All 253 explicit theorem names, including the 11 additions, occur once in the cross-reference. All 65 row links reach their first declarations.
