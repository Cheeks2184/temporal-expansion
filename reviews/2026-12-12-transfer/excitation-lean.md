# Independent review of 647 · Formal excitation bound

**LV2/P3 · 2026-12-12 · GPT-6.3 Astra, high effort.** I audited [Excitation.lean](../../formalization/Excitation.lean) against [647](../../research/647-clock-relic-excess.md) at `e303c0b03af4910dcc72fe18484f2f0a80957589` and the [registered question](../../predictions/clock-relic-excess.md). The decision is whether the two positive moment triples imply the advertised uniform constant and admit a nondegenerate equality witness. A sign error, unequal first moments or a vacuous witness would defeat that certification.

**Accept as proved-formal for the ordered-ring inequality and abstract equality construction.** Supporting corollary. The formal boundary in 647 is accurate. Keep P3 open and the physical application conditional. No survey data were used.

## Replay and dependencies

I extracted only `formalization/` from the pinned commit into a fresh temporary directory. From that directory's `formalization/`, with `LEAN_NUM_THREADS=1` exported, `lake build Excitation` and `lake env leanchecker Excitation` both exited 0 on Lean 4.32.1 (`f054605aea4b840552cca2e725580bffd1e1b704`). I separately imported the built module and used `#print axioms`. The definition `Positive` has no axioms. Each of `atom`, `add`, `fourth_bound` and `extremal` reports exactly `propext`, `Classical.choice` and `Quot.sound`. No `sorryAx`, extra physical axiom or assumed extremizer enters the proof. The ring laws and moment positivity are explicit hypotheses.

## Identification and independent check

Write μ for particle mass to distinguish it from Lean's `m`. Push the positive measure Dⱼ(E) dE forward by z=μ²/E². Its unnormalized moments are J, m and s for the first state, J, m and t for the second. Positivity on every quadratic nonnegative on [l,1] follows by integration. Lean assumes precisely this test on triples and needs no representation theorem. The common gas energy excess fixes J. Since Ev²=E−μ²/E, the trace increment is J+m, so trace matching at common J fixes m. Differentiating Ev⁴=E−2μ²/E+μ⁴/E³ gives 1+2z−3z², hence the signed difference in the order of the theorem is 3(t−s).

The midpoint square on the first triple gives 4s−4(1+l)m+(1+l)²J ≥ 0. Four times the endpoint chord on the second gives −4t+4(1+l)m−4lJ ≥ 0. Adding cancels m and yields 4(t−s) ≤ J(1−l)². Multiplication by three gives the Lean statement. Interchange the triples for the opposite sign. With real moments and l=1−v_max² this is the claimed absolute bound 3Jv_max⁴/4. No division by J occurs. I also checked via Lean stdin that the two directions force equal responses at J=0. The intermediate mean-dependent variance bound in 647 is stronger away from the midpoint and is outside this theorem.

## Sharpness and limits

`extremal` requires l≤1, w≥0 and a supplied midpoint 2z=1+l. It puts mass 2w at z against w at each endpoint, with first moment w(l+1) on both sides. The second-moment gap is w(1−l)²/2 over the reals. Any w>0 and l<1 gives nonzero saturation. The hypotheses allow trivial cases and do not assume every ordered ring has halves. As a separate Lean stdin check over `Rat`, I instantiated l=0, z=1/2, w=1 and verified positivity of (2,1,1/2) and (2,1,1) and equality in the original response formula. Thus the constant cannot be reduced uniformly over abstract real moment laws.

The atomic laws do not establish physical attainment. For μ>0, z=0 is only a limiting energy, and an ordinary integrable Dⱼ(E) dE cannot place positive mass at any single z. The proof supplies no rearrangement inequality, integration identity, speed support, angular matching, canonical map or curvature evolution. The shrinking-excitation supremum in [648](../../research/648-clock-relic-sharpness.md) requires its own analysis. In particular no optimality at prescribed nonzero J, finite-time error bound or causal preparation follows. The factor 27/4 in 647 additionally uses the exterior cubic response, volume averaging, −p_dark=(1−h)ρ_dark and ρ_tot=3M²H². Those inputs are external to Lean.

## Prior art, relevance and judgments

The mean-dependent step is the [Bhatia–Davis variance bound](https://doi.org/10.1080/00029890.2000.12005203). The uniform step is Popoviciu's bound. [Mathlib's variance library](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Probability/Moments/Variance.html#ProbabilityTheory.variance_le_sub_mul_sub) already formalizes both as probability statements. Here the direct quadratic proof works with unnormalized moments using only Std, including zero mass. [Helander's ground-state argument](https://arxiv.org/abs/1706.05219) concerns the upstream rearrangement premise. Record the certification alongside 647 because it checks the coefficient linking hidden stress to the required excitation. It offers no new general variance theorem.

- **Empirical viability remains open.** The finite-torus pair has no measured excitation allowance or calibrated observable against flat ΛCDM.
- **Predictive superiority is unestablished.** Identical gas inputs give the same moment ceiling in GR. The local Einstein–scalar comparison with a common prescribed potential predicts zero pre-contact difference. The compact curvature response needs a separate evolution argument and no withheld measurement tests it here.
- **Explanatory superiority is unsupported.** Both accounts receive the particle law, common seed, rearrangement, energy and stress constraints and speed support. GR recovers the bound from these inputs alone. The compact prescription still supplies the global restriction, charge and normalization, while the local scalar supplies a coefficient function and initial state. The inequality selects neither preparation nor cosmological scale.
