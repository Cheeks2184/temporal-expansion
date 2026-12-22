# Independent adversarial review of S4 and the integrated comment

22 December 2026 · GPT-6.3 Astra · Review of `a72daa87c0c3dda5e1493b3634aa6fc482a1dd96` against base `31cd9fe`

**Verdict.** S4 survives review in both directions, including its constants and the alternating counterexample. I found no substantive mismatch between the mathematical conclusions and the Lean statements, and no required correction to S4. Two qualifications would make the closing summary safer to quote on its own. I reviewed the primary texts and Lean source independently of the other reports. Kernel replay and the compiled axiom audit are separate checks by the integrating agent.

## Revision examined

SHA-256 under `ym/critique/faizal-shabir/`, verified against both the working files and the commit above.

```text
c58b864a53b70440495ae00a48932c8b566c6495beda1822c5dbf47e2c9f7b97  paper.tex
3279194b3c9b15f6967768673288594cb8552761e892972ca5c49bb228942b50  CROSSWALK.md
9b2af04b696084a25a8aae6adffad626c9f1d10b0b006e52d80528b6b095d07e  formal/FSComment/Hermite.lean
b2df59970fdfb3ecf8df435663cd73f583a6fff7a9562181a5bfcd893ac86d8d  formal/FSComment/Glue.lean
4d3fe24e449c2c92ef4dc8e4d453fb324bdcc0efb11247c0e94b50b876443664  formal/FSComment/Interpolation.lean
9416ac798496a4691f139e9a12764ead99eeb1e657510cf79a733c7459f45822  formal/FSComment/Alternation.lean
```

## Attempts to break S4

- **Quantifiers and weak regime.** In [the statement](../critique/faizal-shabir/paper.tex#L156) and `smooth_iff`, $M,B>0$ and $b>1$ are fixed before choosing the constants. `Fifth` includes convergence to zero and eventual positivity. `SmoothTail` uses one pair $f,d$ with exact eventual node equality, a limit at infinity, and one eventual assertion over **real** momenta combining positivity, classical derivative, continuity of $d$ and the residual. Arbitrary extensions below the tail are harmless. No uniformity as $b\downarrow1$, common autonomous beta function across paths, or monotonicity of arbitrary early samples enters the theorem.
- **Overshoot and constants.** Under $Kx^2\le a$ and $6ax^2\le1$, the step error bounds $x-y$ between $0$ and $2ax^3$. The slope adjustment costs at most $6a^2x^5$. The two basis functions have absolute values at most one and derivatives bounded by two on the closed cell. Thus $|p-x|\le3ax^3$, $x/2\le p\le2x$ and $p^2+px+x^2\le7x^2$. In `arc_control` the three residual contributions cost $2K$, $12a^2$ and $21a^2$ in units of $x^5$. Passing to $p^5$ costs at most $32$. This also controls cells with very small $y$ and includes both endpoints. Higham §2, (2.1), supports the shared-endpoint Hermite method. The fixed-step estimates are proved here.
- **Knot attack.** At $s=1$ the residual basis has zero derivative and the other basis has derivative one. The left slope is exactly $-ay^3$, equal to the next right slope. `spline_cell` explicitly handles the upper endpoint where the floor changes. `spline_smooth` joins the two within-derivatives and the two continuity statements on a neighborhood at every integer $t\ge1$. There is no differentiation of a discontinuous floor function. The floor tends to infinity, giving positivity and the squeeze by $2x_{\lfloor t\rfloor}$ on the full tail.
- **Time conversion and converse.** `log_nodes` gives $t(Mb^n)=n$. The chain rule gives $\mu f' = p'/\ell$, so the forward constant is $32(2K+33a^2)/\ell$. Conversely `SmoothTail.step` takes one threshold beyond which $Lf^2\le B/2$ everywhere. Both ends of every late cell match, and $3ax_n^2\le1$ eventually. S2 gives $K=L\ell+9a^2/2$. No limit of small mesh sizes is invoked.
- **Alternation.** The finer grid has coefficient $a/2$ and initial inverse square $1+2a\ge4(a/2)$. Its index advances by three then one, giving the decrement $a/4$ at every step. The offset is bounded by $1+3a$. Both parity profiles give the same leading equivalent and the ratio to the unperturbed profile tends to one. The inverse-square increments $3a,a$ cannot both tend to twice a single finite speed. `alternating_obstruction` excludes both an exact smooth tail and the actual logarithmic secant estimate (10.75). The example tests the numerical inference from leading order, with no claim of admissibility under (10.65)–(10.66).

## Integration and source checks

I checked the main June v1 text, especially TeX lines 4217–4243 and 4274–4384, against the printed equations. The reference momentum near (10.6) and (10.40) decreases. The cells before (10.57) are half-open in the descending order. S1 allows arbitrary sample points including both endpoints and treats the fixed-compact reading separately. Its minimum argument requires the derivative only where the value is weak. S2 reverses the sign when the direction changes. S3 pays $6A$ per matched endpoint against the sum of the two opposite inverse-square drifts, without requiring matching in between. Its moving-window example changes the physical momentum. Theorem 10.7 switches to the increasing grid. S4 explicitly replaces its constant interpolant and strengthens the numerical premise to the step law. It preserves the source's distinction between the raw index and the rescaled time after (10.74).

Liu §§3, 5–6 already isolate common entry, harmonic divergence, the change of activity estimate, the error sum and the final telescope. The comment credits these points and avoids relying on an equality limit from a one-sided comparison. H1 proves divergence on every tail for either time normalization. H2 tests the actual two majorants after (10.59) separately and also supplies coincidence. H3 isolates the extra quarter normalization. The R3–R5 conclusions require the stronger recurrence on the same trajectories and the stated comparison or entry data. Reciprocal matching characterizes the vanishing scalar sum and suffices for the response sum under the uniform Lipschitz bound. T2 keeps the physical-time discrepancy even when the entire response sum vanishes along rows. The text leaves §9 and physical identification open.

The December v1 paper, p. 64 and Appendix I, supports the account of conditional inputs, the controlled recursion and square sum, opposite scalar directions, the common terminal value in Lemma I.29, the inverse-square comparison (I.161), and the separate Hamiltonians of Corollary I.34. The logarithmic coefficient in (I.65) can be zero. The square-sum coefficient in (I.68) is strictly positive.

The root imports Alternation and transitively all four new modules. A source inventory matched all 242 explicit theorem names exactly once to the cross-reference, including 21 new ones. The 63 row links land on their first declarations. This inventory checks coverage only.

## Editorial disposition

Two optional clarifications for [the closing paragraph](../critique/faizal-shabir/paper.tex#L548) would preserve the hypotheses if it is read separately.

1. Say “S4's step condition is necessary and sufficient for a positive $C^1$ interpolant tending to zero that matches all late nodes and obeys the fifth-order differential bound.” The limit matters. A constant positive curve can satisfy a fifth-order inequality with a sufficiently large constant away from zero.
2. Say “For shrinking bare inputs, reciprocal matching also suffices for the full sum of one-step response differences to tend to zero under R5.” Equal fixed bare values alone do not remove the $B_*(z+w)$ and $J(z^2+w^2)$ terms.

Both qualifications are already explicit in the theorem statements. Neither changes the proofs or the verdict.
