# Independent review of the radial power ratio

**LV3/O1 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [559](../../research/559-cold-radial-ratio.md) at `77860e34861777c81d90d925544933c2925c65dd` against its [registration](../../predictions/cold-radial-ratio.md) in parent `b185faf`. Accept the pointwise β theorem and window counterexample as a **conditional proved-math supporting corollary**. Clarify the growth statement on line 17 before applying it. The registered β result stands. I used no sky powers, validation vectors or survey fits.

## Independent inversion and Gaussian challenge

For a displacement U independent of the original tracer process and independent across tracers, the phase average for a distinct pair is |E exp(i k∥ U)|². A self-pair contributes one. The factorization concerns ensemble power with that diagonal removed. A single realization need not satisfy it. Here x has units of length squared, y inverse length squared and xy = μ². A Gaussian single-tracer variance s² gives exp(−s²y) in power, including both particles.

Write a = x₁y₂, c = x₂y₁ and h = (x₁−x₂)(y₁−y₂). For β>0 the measured positive root obeys

    h/(R−1) − a − c = 1/β + acβ.

Thus two distinct solutions have product 1/(ac). Since ac < 1, the right side decreases strictly on (0,1]. The unrestricted turning point 1/√(ac) has a double root for ac>0 and is itself ill conditioned. Changing one positive column changes ac, excluding a second common solution. For y₂=0, R=(1+βx₁y₁)/(1+βx₂y₁) increases from 1 toward x₁/x₂ and gives the stated inverse. For finite β, R=1 uniquely identifies zero.

Equality of R makes the positive entrywise quotient of Kaiser powers rank one. Its column factor ratio fixes a real difference of Gaussian variances by taking a logarithm and dividing by the column spacing. Adding a common variance makes both positive. The row factors remain free. As an exact check in reciprocal units, take x=(1,½), y=(1,½). Compare

- β=1, A=(1,1), s²=1
- β′=4, A′=(25/64,625/1024), s′²=1+2 ln(25/16).

After cancelling exp(−y), the second damping factor is (16/25)^(2y). I checked all four powers by rational arithmetic. They agree entrywise and R=10/9. This proves existence with two admissible laws. It does not imply that every specified Gaussian data set has a second fit with nonnegative variance.

## What can be called growth

The ratio alone gives β on the identified branch. To infer f use f=βb. To infer fσ₈ use β times **bσ₈**, requiring an amplitude measurement or prior for that combination. At y=0, D(0)=1 anchors A=b²Pₘ at the sampled k. A calibrated Pₘ there and positive bias then suffice for f. Inferring bσ₈ from two transverse powers alone still requires a shape or equivalent information for the top-hat integral.

Even fixing all of Pₘ cannot in general recover f from finitely many **positive** columns with unknown independent damping. For each sampled qⱼ=√yⱼ take an independent uniform variable on [−π/qⱼ,π/qⱼ]. Their sum has zero characteristic function at every qⱼ. Add to each tracer an independent displacement equal to this sum with probability 1−1/λ and zero otherwise, λ>1. This multiplies D by λ⁻² on every sampled column and preserves D(0)=1. Replacing (b,f) by (λb,λf) leaves all those powers unchanged at fixed Pₘ. This is an identifiability example within the stated nuisance class, with no claim about the physical size of velocities. A calibrated matter amplitude alone is therefore too weak as a general prescription.

## Window, prior art and relevance

At β=0 the proposed mixing multiplies P₁₂ by 1−ε+εD₁/D₂ and has determinant 1−ε. For nonzero Gaussian variance and 0<ε<1 the raw ratio increases. Since R′(0)=h>0, small mixing mimics a positive β. This disproves automatic invariance. The invertible example leaves the original information recoverable in the noiseless limit.

[Blake et al. 2011, §2.2 and Fig. 1 caption](https://arxiv.org/pdf/1108.2637) fit window-convolved models by region. They correct points **before** stacking using the best-fit unconvolved/convolved model ratio for visualization. The bins use (k,μ), so equal μ across rows generally changes k∥. The [2012 joint analysis, §§2.3 and 3.1](https://arxiv.org/pdf/1204.3674v2) uses three overlapping slices, unlike the earlier four-slice illustration. The [535 compression](../../research/535-wigglez-growth-geometry.md) cannot reconstruct the required rectangular powers or window matrices.

[Gabrielli, Eq. 23](https://arxiv.org/pdf/cond-mat/0409594) gives the independent-displacement transformation including the self term. [Jing and Börner, §§3–4](https://arxiv.org/pdf/astro-ph/0009032) study collapse of the damping onto kμσᵥ(k). Scale-dependent dispersion already threatens common columns. [Wilson et al., Eq. 3 and §2](https://arxiv.org/pdf/1511.07799) discuss the dispersion model and survey masking. I found no exact two-column reciprocal ambiguity in these sources. The finite design criterion is worth retaining as elementary algebra with a practical failure test. No priority claim follows.

- **Empirical viability remains open** for κ=2 and flat ΛCDM at survey level. A measured window, calibrated covariance, controlled nonlinear band and test of separability are needed. The existing compression screen is unchanged.
- **Predictive superiority is untested.** Both models admit the same inversion at supplied geometry. No held-out outcome or uncertainty on a model difference was evaluated.
- **Explanatory superiority is unsupported.** Give flat ΛCDM the same geometry mapping, linear bias, constant Kaiser ratio, independent displacements and power convention and it reproduces the cancellation. The rolling field, charge and volume calibration play no role in the proof. Neither a velocity law nor a growth normalization follows from the geometric premise.
