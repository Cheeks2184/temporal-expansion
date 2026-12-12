# Independent review of 682 · Exterior expansion

GPT-6.3 Astra, high effort, 2026-12-12. I checked [682](../../research/682-clock-exterior-expansion.md) at `b97c799c6790ea4e0d77a64f0719d9d8c1f1fb00`. The [protocol](../../predictions/clock-exterior-expansion.md) is unchanged from its parent `084d2a7`.

**Accept as conditional proved-math, LV2/P3 supporting corollary.** Both integral bounds and the registered 0.001 test pass. I recommend stating the short duration forced by the buffer explicitly. With a nonempty buffered core, the hypotheses already imply **a ≤ 1.006689**, even if no disturbance has yet reached the exterior.

## Domain and duration

Use the entire complement of the transported launch set. Its past local cones must stay in the homogeneous launch data, which include the homogeneous part of the buffer. For the local Einstein–scalar–dust equations supply each solution's actual smooth K(φ). The [regular scalar cone](../../research/131-induced-volume.md) lies inside the metric cone. Local uniqueness then preserves flat FLRW there, with one scale factor and comoving dust. Local uniqueness does not select K or set it equal to the homogeneous reference coefficient. A single protected observer would be insufficient to infer the exterior volume. A moving cut admitting new normals would change the launch budget.

On this complement L=a³, θ=3H and H stays positive by flatness, positive densities and the expanding initial sign. Thus B=3 ln a. On a smooth slab B is continuous in the launch label, since it integrates the positive part of a continuous function along a smooth flow. On a connected leaf a nonempty proper tube and its exterior share a boundary in label space. Taking limits from both sides gives

    3 ln a ≤ 0.02,     a ≤ exp(0.02/3) = 1.00668893835…

This bound applies even if the boundary is omitted from the interior inequality. Also d ln ρ_e/d ln a = −3(1−c_e²) ≥ −3. Dust scales as a⁻³, so H_e ≥ H₀ a⁻³ᐟ² and H₀ Δτ_e ≤ (2/3)(exp(0.01)−1) < 0.006701. These are upper limits. Smoothness and positive buffer width allow a short interval for each assumed regular development, with no common positive lower lifetime. Contact, large positive expansion in a transition layer, dust crossing or clock breakdown may intervene earlier. The empty-set homogeneous control has no interface and needs no such cap.

## Conservation, signs and margins

With λ=−K>0 and p=−ρc², set x=Nθ. Along each normal the three derivatives with respect to φ are

    (ln L)′ = x,    (ln ρ)′ = −(1−c²)x,    (ln(ρL))′ = c² x.

Hence L≤exp B, ρ≥ρ₀ exp(−B) and ρL≤ρ₀ exp B. Contraction raises density and decreases the transported energy. Reversals cannot defeat these one-sided bounds. A final small volume alone would fail to control the accumulated positive part.

From [175](../../research/175-compact-scalar-lift.md), W=∫s dV and Q=∫Nρ dV are fixed on whole leaves. W positivity implies s_e/s₀≤a⁻³/(1−δ). The log slopes of N and c with respect to s are c² and 1−c². Even when s_e<s₀, monotonicity gives c_e/c₀≤1/(1−δ). Since ρ_e≤ρ₀, λ=bρ_e c_e≤λ₀/(1−δ). This step precedes any estimate on interior N and avoids circularity.

Write F=exp(0.04)/(1−δ)². On the core c²≤g₀F and (N/N₀)²≤(1−g₀)/(1−g₀F). The latter has derivative (F−1)/(1−g₀F)² in g₀. Both maxima are therefore bounded at g₀=0.9, δ=0.0001. My independent 50-digit decimal evaluation gives upper bounds 0.936917071 and 1.259053181 respectively for c² and N/N₀. Using the author's relaxed 1.27, the interior fractions obey

    Q_I/Q ≤ δ · 1.27 exp(0.02) < 1.295656 δ,
    W_I/W ≤ δ · 1.27 exp(0.04)/(1−δ) < 1.321962 δ

for δ>0. The first uses ρL once. The second uses sL/s₀=(N/N₀)(c/c₀)L. Both vanish at δ=0. Neither partial integral is conserved. An attempted winding concentration at c→1 contradicts the first speed bound. Arbitrarily small positive c does not spoil either estimate.

## Matching the observable

Match the same launch dark state **including g₀**, clock calibration and exterior dust density. Matching ρ₀ alone would leave the transition free. The reference has s_b=s₀a⁻³ and N_bρ_b=N₀ρ₀a⁻³. Subtract each interior integral from its total and divide by (1−δ)V₀a³. This recovers both ratios in 682 with the stated minus signs. Using 1.4δ, the extreme log deviations are −0.000040004801 and +0.000100005001 rounded outwards. With ε=0.000101 the errors in ln N and ln c are each below ε, in ln ρ below 2ε, in ln λ below 3ε and in ln |p| below 4ε.

At equal exterior dust density the total density ratio is a convex combination of unity and ρ_e/ρ_b. The positive square root gives |ln(H_e/H_b)|<ε. For a>1 the duration ratio is an average of H_b/H_e with positive weight da/(aH_b) from 1 to a, so it obeys the same bound. At launch both durations vanish. This argument requires the hypotheses at every intervening scale, and gives no estimate at equal clock coordinate, on pressure derivatives or across a singularity.

## Prior art, relevance and judgments

[Barvinsky, Kolganov and Vikman, Eq. 4.17](https://arxiv.org/pdf/2011.06521#page=7) give the lapse-weighted charge. [Nesterov and Lyamkina, Eqs. 23 and 30](https://arxiv.org/pdf/2412.16139) discuss the spatially nonlocal stress. [Buchert](https://arxiv.org/abs/gr-qc/0102049) treats averaged perfect-fluid evolution. Here H is local to a homogeneous exterior. I found no corresponding two-integral tolerance in these sources. Retain the result because it extends [681](../../research/681-clock-interior-budget.md) beyond instantaneous inversion without fresh momenta. [678](../../research/678-clock-trapped-memory.md) concerns exact predictions with extra massive gas. Its unrestricted data need not satisfy this dust test.

- **Empirical viability remains open versus flat ΛCDM.** The bound controls approximation to homogeneous κ=2 on a short prepared slab. No observed expansion history or frequency of qualifying cores was tested.
- **Predictive superiority is unestablished.** No withheld measurement enters. Local GR with Λ or a shared prescribed scalar coefficient preserves its own homogeneous exterior exactly before contact. That comparison does not equate the models' background histories.
- **Explanatory superiority is unsupported.** Give both sides Einstein gravity, minimally coupled dust, flat expanding exterior data and causal protection. The compact model also uses the rolling mode, calibrated volume law, fixed sector and a bound on the interior history. A local scalar can reproduce the exterior given the actual K as extra functional input. Λ needs a vacuum density and no interior integral. The estimate derives neither dark scale nor the preparation. A longer application would require controlling the expanding buffer separately or replacing its absolute expansion budget with a justified relative bound.
