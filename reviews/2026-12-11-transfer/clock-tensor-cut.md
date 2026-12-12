# Independent review of the clock pair contribution to tensor propagation

**LV2/P4 · 2026-12-11 · GPT-6.3 Astra, high effort.** I examined [528](../../research/528-clock-tensor-cut.md) and its [radial replay](../../experiments/clock_tensor_cut.py) at `b2d59c2dbf0dedf3d56f4cfa2f550e086beddb4c` against [registration 343bd12](../../predictions/clock-tensor-cut.md). Accept the leading external-source cut and projected logarithm as a conditional proved-math and computed supporting corollary. The absolute normalization survives an independent loop calculation. One numerical limitation outside the registered grid is worth documenting. P4 stays open.

## Could charge reduction change the vertex?

With the assumptions of [419](../../research/419-clock-mode-matching.md) and [527](../../research/527-clock-constraint-measure.md), a homogeneous rolling field has no spatial derivative, and exp(h) has unit determinant even when h varies in time and space. Hence no linear tensor source drives a scalar or changes the homogeneous charge equation. The label constraint still kills the nonzero multiplier modes at linear order in the material fluctuations. The homogeneous adjustment multiplies the stationary fixed-charge Routhian derivative. This leaves one real Gaussian scalar whose spatial quadratic form contains exp(−h). No extra longitudinal degeneracy enters. A single real polarization with e:e=2 has canonical coordinate γ for h=√2 eγ/M_P. These statements assume the prescribed geometry and the two-derivative truncation.

## Direct one-loop check without two-body phase space

I expanded the Euclidean real-scalar determinant ½ Tr log A. Its bubble term is −¼ Tr(G δA G δA). Taking two γ derivatives gives −½, and the squared kinetic insertion gives 2/M_P² after rescaling loop spatial momentum by c. The measure supplies c⁻³. Write P=(Ω,c **k**), extend e by zero time components, and put Δ=x(1−x)P². Transversality removes every shift of the loop momentum along P. Apart from local terms the Euclidean inverse-kernel correction is

    −1/(M_P² c³) ∫₀¹ dx μ^(2ε) ∫ dᵈl/(2π)ᵈ (eᵢⱼ lᵢ lⱼ)²/(l²+Δ)²,    d=4−2ε.

The angular contraction is 4(l²)²/[d(d+2)]. The radial gamma-function factor d(d+2)/4 cancels this prefactor. The remaining integral before the overall minus sign is μ^(2ε) Γ(−d/2) Δ^(d/2)/(4π)^(d/2). Since Γ(−2+ε)=1/(2ε)+O(1) and ∫₀¹ x²(1−x)² dx=1/30, the nonlocal term is +C(P²)² log(P²/μ²), with C=1/(960π² M_P² c³). The seagull has one internal line and no pair discontinuity.

Continuing Ω to −i(ω+i0) gives Π_R in the note's convention. At ω>0 the imaginary part is −πC s² above threshold and zero below. At s=0 the product tends to zero. The weakly shifted positive-frequency pole has imaginary part −D/(2ω), so occupation decays at D/ω. Away from the free pole the replay returns a normalized spectral weight D/ω. It has no automatic particle lifetime interpretation there.

## Independent numerical challenge

I ran the committed driver with Python 3 and one numerical thread. The six positive cases and both nulls passed. I instead integrated over u, the cosine between the first daughter and **k**. With a=ω/c>k the energy delta fixes p=(a²−k²)/[2(a−ku)] with Jacobian q/[c(a−ku)]. Varying u from −1 to 1 gives exactly the stated daughter interval, reversed for q. For M_P=1 this yields

    D/ω = c/(32πω) ∫₋₁¹ du p⁵(1−u²)²/(a−ku).

Composite Simpson integration with 10,000, 20,000, 40,000 and 80,000 equal panels gave maximum relative differences from the driver of 7.55×10⁻¹¹ or less, 4.72×10⁻¹², 2.95×10⁻¹³ and 1.80×10⁻¹⁴ respectively (rounded upward). The numbers test the replay. The determinant calculation checks the overall factor separately.

**Nonblocking code finding.** At ω=1 and c=1/2, k=0 raises ZeroDivisionError and k=10⁻¹⁶ overestimates D/ω by 87.5%. The angular integral has a regular k→0 limit. Subtraction in the longitudinal momentum also loses precision near the sound cone. For a general-purpose replay one can cancel k analytically in dp/k=dx/2 and use c²p_perp²=(ω−ck)(ω+ck)(1−x²)/4 at each Gauss node. The unit-k registration is unaffected.

## Running, prior art and scope

For Π_R containing +b(μ)s², independence of the subtraction scale requires db/d ln μ=+2C from this channel with the other inputs held fixed at this order. The sign reverses for a coefficient defined directly in the Lorentzian inverse propagator. Fixed-k dispersion alone allows subtraction functions of k. A local EFT expansion and a choice of operator basis are needed to interpret them as local couplings. Even then, different invariants can coincide on this background and projection. A measured finite band of absorption alone would determine neither the full dispersive part nor a unique Wilson coefficient. No running of the homogeneous vacuum density, clock normalization or low-frequency tensor speed follows here.

[Creminelli et al., Eqs. 36–45 and 60](https://arxiv.org/pdf/1809.03484v2) already exhibit the subluminal pair kinematics, identical-particle factor and optical check with a higher-derivative vertex. [Calmet, Eq. 1](https://arxiv.org/pdf/1410.2807) gives the spin-two propagator logarithm with one real scalar contributing G_N/(120π)=1/(960π² M_P²) for reduced M_P at c=1. Only its one-loop coefficient is needed. The useful step for LV2 is carrying that scalar result through the constrained clock reduction and acoustic rescaling. I see no basis for priority on a new decay mechanism.

**Empirical viability.** Open against flat ΛCDM. No detector data enter. The entire daughter interval must be controlled, especially at small c where its upper end grows as ω/(2c)+k/2. Expansion, metric mixing and the physical state remain to be specified.

**Predictive superiority.** A pure cosmological constant has no such material pair channel. The distinction is conditional and has no held-out observational score. A real scalar with the same speed, state and spatial metric coupling ties the cut exactly.

**Explanatory superiority.** Unsupported here. Hold the geometry, Einstein normalization, vacuum preparation and validity band common. The clock action and fixed charge and winding densities supply the oscillator and c. GR with one real scalar supplied that same quadratic action reproduces the whole calculation without labels. The loop fixes a nonanalytic response but derives neither the clock premise nor a finite matching condition. The result is worth retaining for the quantum consistency inventory.
