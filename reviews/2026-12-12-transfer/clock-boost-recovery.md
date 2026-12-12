# Independent review of 613 · Homogeneous recovery after a speed change

**LV2/P1 · Accept as conditional proved-math, supporting corollary.** GPT-6.3 Astra at high effort. I checked [613](../../research/613-clock-boost-recovery.md), [589](../../research/589-clock-local-offset.md) and [580](../../research/580-clock-local-basin.md) at `cea467ed3949b334bc7831047ab6b7c14145d6d9` against the [registration at 8d50a83](../../predictions/clock-boost-recovery.md). An exit from the .04 box at a=10⁻⁶ or a log expansion error reaching .001 on [b,1] would defeat recovery. Neither occurs for any multiplier in [1,2]. This is worth retaining because the changed momentum used for the earlier clock test could otherwise have spoiled the calibrated expansion. P1 remains open.

## Calibration and launch

Use the expanding flat [local scalar](../../research/576-clock-local-tracker.md), b=10⁻¹⁰, d=2×10⁻⁸, 0<r≤.4, m≥.1ρ⋆ and 0<m/R≤5000. Hold m,R,ρ⋆,r and the field label at b fixed. The proper normal speed is v=dY/dτ. Multiplying it changes **both** ρ and P=b³ρv. H²=(m/a³+R/a⁴+ρ)/(3M²) changes with them. The reference H_b uses D(a)=ρ⋆√g(a), g(u)=1/(1+ru⁶). Its occurrence at the field label t in the action still uses the original reconstruction. Here b as a launch scale is distinct from the subscript on H_b.

I checked the cited speed bounds directly, without using any random-field calibration. Write f=ρ/ρ⋆, T=t²H_b(t)/Hᵣ, A=a²H/Hᵣ and C=ρ⋆√r. The exact 589 force gives

    P_a/(C d a⁴) = 6(t/d)(T/A)g(t)^(5/2)/f.

On the original branch to b, 589 gives t/d≤[1+5(2.41)(b/d)⁴/(4×.998)]^(1/5)<1.000001. Thus T≤1.000051, A≤1.000001 and .99999999<g≤f≤1 using ρ⋆/R≤50000. Integrate from zero and divide by f(b) to obtain

    1.2(.99999999)^(5/2)/1.000001 ≤ v_i/(√r d b²)
       ≤ 1.2(1.000001)(1.000051)/.99999999.

These endpoints lie inside [1.19999,1.2001]. Even 2v_i<3.04×10⁻²⁸, so f_α=g(t_i)/√(1−α²v_i²) lies in [.99999,1.00001]. It follows that P_α(b)/(C d b⁵) lies between 1.199978 and 2.400225. The proof needs no monotonicity of the later solution in α.

## Uniform continuation and entry

While d≤t≤2d and b≤a≤d, positive momentum keeps t increasing. Conservation gives f≤f_α(b), while f≥g>.99999. The normalized H factors lie in [1,1.001]. The force coefficient therefore lies between 6(.99999)^(5/2)/(1.001×1.00001)>5.993 and 12(1.001)=12.012, using g/f≤1 above. The larger interval [5.98,12.02] divided by five contains the initial coefficient. Integration preserves [1.196,2.404] for P/(C d a⁵) since the initial weight is (b/a)⁵.

With L=√r/Hᵣ, Y_a/(L d a³)≤2.404/.99999<2.41 and Y_t/(L t⁴)=√g/T>.998. Add the original field increment up to b to the new one from b. Their sum bounds t/d by [1+5(2.41)(a/d)⁴/(4×.998)]^(1/5)≤1.32073. This excludes first exit. For each fixed r>0 the finite positive chart, bounded P and positive V/ρ permit continuation. No impulse joining two physical histories or bounded-energy past for the new speed is implied.

At d, P_b=C d⁶g(d). For y=ln(t/a), w=ln(P/P_b) and z=max(|y|,|w|/2.5), z(d)≤max(ln 1.33, ln(2.404/.99999)/2.5)<.351. I rechecked the 580 contraction with the changed H. At fixed a, for G=V²/ρ² and Ω=ρ/(S+ρ),

    δ ln ρ = −6hG δy + (1−G)δw,     δ ln H = (Ω/2)δ ln ρ.

In the .36 box to 10⁻⁶, h=1−g(t)<3.57×10⁻³⁶ and 1.48<E≤2 by the dust floor. Substitution in the two log rates gives signed exponent bounds (−4.47+2.5)z and (1.53−2.5)z. The inward rates divided by z are minimized at .36 by concavity and exceed 1.41 and 1.96 respectively, including the factor 6g(a)/2.5 on the momentum face. This also controls ties. Thus z≤.36d/a, giving .0072 at entry.

## Expansion and objections

* Up to d the boosted density stays within the stated allowance by conservation and the potential floor. From d to 10⁻⁶, 1−g(t)<3.57×10⁻³⁶ and (P/(a³ρ⋆))²≤.4 exp(1.8)a⁶<2.42×10⁻³⁶. The identity f²=g²+(P/(a³ρ⋆))² confirms the allowance. With identical positive spectators, the worst log H difference is bounded by ln(1.00001/.99999)/2<.000010001.
* In the .04 box, the inward rates per z exceed 1.8 to a=.1, giving z≤4×10⁻¹¹ there. In the .001 box thereafter h<.29 gives outward coefficients at most 2.98 exp(.00298) and 6(.85)exp(.00085)/2.5, both below 4. Thus z≤4×10⁻⁷ through today. The early log H allowance is 11(.4)(.1)⁶(.04)/2=8.8×10⁻⁸ and the later one is (6×.29+2.5)(4×10⁻⁷)/2=8.48×10⁻⁷. This requires the same S at fixed a and its extension at displaced labels. The ideal dust and radiation law supplies both.
* **Reference ambiguity resolved.** The 8.48×10⁻⁷ bound is relative to the matched H_b. If comparing directly to the unboosted displaced solution, the same early plateau estimate holds and the triangle inequality gives ≤1.696×10⁻⁶ after entry, also below .001. No recalibration of today's expansion or radiation compensation is allowed in this comparison. A factor of two acts on a very small absolute speed. This supplies no uniform tolerance to additive physical velocity errors as r tends to zero.

## Prior art and decisions

[Gorini et al.](https://arxiv.org/abs/astro-ph/0504576v2) study stability of fluid trajectories inside reconstructed field theories and the dependence of early entry on initial data. [Guo et al.](https://arxiv.org/abs/hep-ph/0304236v2) treat nonzero initial momentum in tachyon-dominated inflation. [Aguirregabiria and Lazkoz](https://arxiv.org/abs/hep-th/0402190v1) study tracking for an inverse-square tachyon potential with a barotropic fluid. I found no identical finite calibrated velocity interval in these works. The comparison method is familiar and the main quantitative work here is already in 589 and 580.

**Empirical viability.** The registered internal background tolerance passes for the homogeneous local model. No absolute comparison to observations or flat ΛCDM follows. This calculation does not evolve the inhomogeneous constrained preparations of [610](../../research/610-clock-boost-paired.md), their compensating radiation, or a thermal change of species. It leaves fluctuation control, clock persistence on those histories and survey transfer open.

**Predictive superiority.** Exact tie with GR given the same reconstructed scalar and state. No held-out observation or speed distribution selects α or distinguishes this result from flat ΛCDM observationally.

**Explanatory superiority.** Unsupported. Both local descriptions supply Einstein gravity, minimally coupled conserved spectators, zero vacuum offset, one square-root scalar, the density and transition scales, and a potential calibrated to those same spectators. They select the displacement and now the normal speed at a fixed launch. GR with these inputs reproduces the entire estimate. Flat ΛCDM supplies a vacuum density and needs no rolling preparation. No law derives the speed choice or restores the compact winding constraint.
