# LV2/P4 · Independent review of the derivative monopole and zero pair

I reviewed [533](../../research/533-clock-derivative-monopole.md) at `43a476f87fd70c64abb7abd7f3e78f2848be597d` against the [registration](../../predictions/clock-derivative-monopole.md). Assignment was GPT-6.3 Astra at high effort. I derived the response at fixed original clock charge, expanded the unboosted local action and checked derivatives, contractions and projections with single-threaded SymPy in memory. These are analytical and algebraic checks, with no formal replay or measurement.

**Verdict.** Pass the regular tree amplitude and the extra positive box vertex for the stated four distinct waves. Retain as a conditional proved-math supporting corollary. The strongest objection was the change from fixing Q to fixing the momentum of the mean matter time. The two reductions give different quartic expressions off shell. Their difference vanishes in the channel tested. I recommend recording that qualification alongside the box result. LV2 and P4 remain open.

## Fix Q directly

Use the spatial mean matter time s as evolution parameter on the clock levels of [530](../../research/530-expanding-clock-hessian.md). Write t=s+σ(s,y), ⟨σ⟩=0, φ=μT(s), h=dT/ds and d=v²=1−x. Near the background the change of parameter is invertible. Per coordinate volume, before imposing the winding equation, the Lagrangian is (λ/b)C with

    C = ⟨√[(1+σ̇)²−d h²(1−|∇σ|²)]⟩ − c h.

Here dots denote s derivatives. The last term follows from bμW/V=c. Keeping it fixes the charge convention of [419](../../research/419-clock-mode-matching.md). Translation of T has momentum (λ/b)C_h=μQ/V=ρ, since C_h=−1/c and λ/b=−ρc on the background. The constrained fixed-Q Routhian is −ρh on C=0. For the local comparison use −τC−ρh at its stationary h. The linear term τch in this comparator is a total derivative which shifts the canonical momentum to the same convention.

With A=⟨|∇σ|²⟩, B=⟨σ̇²⟩ and k=√(1−dh²), the quadratic piece is C₂=dh²(A−B/k²)/(2k). At h=1, C₀″=−d/c³. The two second-order shifts are

    δh_con = d(A−B/x)/2,
    δh_loc = [(1+x)A−(3−x)B/x]/2.

The local stationary curvature is +F/x. Evaluating the local Routhian on the constrained solution and subtracting its stationary value gives

    ΔL₄|Q = F(−xA+B/x)²/(2x).

This check retains the local homogeneous exchange. In the variables of 533 one can also write μQ/V=ε⟨u²/R⟩/⟨u/R⟩ with u=Y+χ′ and R the integrand of G. This follows from the negative T Hamiltonian on G=c and the momentum of the mean t. The ratio is 1−d(A+B/x)/2 through quadratic order. Thus a real wave generally changes ε at fixed Q. Fixing both conserved quantities to their unperturbed values would discard the positive quadratic excitation energy.

For each incoming or outgoing pair with opposite spatial momenta and equal signed frequencies, B=−xA as a bilinear contraction. The quadratic energy shift vanishes on that contraction. Both reductions give F(1+x)²A²/(2x) for the corresponding square. At opposite signed frequencies B=+xA for a zero spatial sum, and one cannot make the same identification. This is a restriction on comparing reduced vertices, with no claim about an invariant forward observable.

In acoustic variables the fixed-Q term is [−x⟨|∇̃ψ|²⟩+⟨ψ̇²⟩]²/(2Fc⁵). Only one partition has both spatial sums zero for distinct nonforward waves. Each bracket gives −(1+x)E² before permutations. Multiplicity 2×2×2 gives **+4(1+x)²E⁴/(Fc⁵)** after stripping the volume. The squared average gives an integrated contribution bounded by a constant times 1/V for fixed duration and uniformly bounded spatial L² norms of both time and space derivatives, at fixed intensive background. A pair of exact box modes need not obey those bounds at fixed field amplitude. Taking a nonexceptional total momentum to zero also avoids this term. Neither argument controls arbitrarily long observation times growing with V.

## Check without a boost

For the local theory the boost sends the full graph to t*/c=T+(t−T)/x and Z*=−v(t−T)/c. The mean displacement must be included if present. On linear nonzero legs √τ c Z*=−ψ. Regraphing is perturbatively regular at fixed 0<x<1. The boost supplies no symmetry argument for eliminating the winding response.

I checked the sign and normalization separately in the original graph coordinates. Before eliminating the local homogeneous velocity, put q=∂_Tψ, D=q²−|∇̃ψ|² and K=Fc⁵. Up to constant and linear terms the local densities are

    L₂=D/2,    L₃=−qD/(2√K),    L₄=[dD²+4q²D]/(8K).

In units E⁴/K the two contacts give d(6+2z²) and +16 by summing the 24 assignments. At zero exchanged energy the crossed cubic vertices vanish by equal external momentum magnitudes and opposite signed energies. In the direct channel the homogeneous velocity couples to −(3q²−|∇̃ψ|²)/(2√K). Completing its kinetic square contributes −⟨3q²−|∇̃ψ|²⟩²/(8K), hence −16 on the distinct quartet. This cancels the second contact. The remaining amplitude agrees with the boosted result since d/K=1/(ρc⁵). The direct channel has nonzero exchanged frequency 2E, so its regular local limit is smooth at zero spatial momentum.

The [113](../../research/113-early-scalar-window.md) projections yield (a₀,a₂,a₄)=(5/12,1/60,0)E⁴/(πρc⁵). Thus E₀⁴=(6π/5)ρc⁵ per incident quantum, E₀/E₂=1/√5. Requiring H/E₀≤0.01 divides the [532](../../research/532-acoustic-running-window.md) ceiling by 25 to about 6.21×10⁻⁸ **on the smaller domain**. The late a³ growth of H/E₀ persists. These are conventional tree diagnostics. Potential exchange, metric and radiation mixing, matching and a physical validity band remain unresolved.

## Prior art, relevance and judgments

[Grall, Jazayeri and Stefanyszyn, §§4.1–4.2](https://arxiv.org/pdf/2005.12937#page=31) already derive the DBI exchange cancellation and the all-orders change of frame on a rolling background. I used their contact structure in Eq. 4.15 as a cross-check and counted the contractions explicitly above for the overall factor and sign. [Baumann et al., Eqs. 3.21–3.22](https://arxiv.org/pdf/1502.07304#page=14) give the partial-wave convention and quadrupole test. [Nesterov, §2](https://arxiv.org/pdf/2505.13548#page=7) separates the homogeneous and average-free constraints in generalized unimodular gravity. I found no direct calculation there of this fixed-winding quartet. The useful contribution is specifying which limit transfers the known local amplitude to the restricted material and which retains a global response. No priority claim is warranted for the boost or regular coefficient.

- **Empirical viability remains open** against flat ΛCDM. The prescribed static torus contains no calibrated detector, cosmological transfer or observed residual.
- **Predictive superiority is unsupported.** The matched constant-tension scalar ties the regular channel. The fixed-winding box differs in this preparation, but no held-out readout tests it. A pure vacuum has no corresponding scattering state.
- **Explanatory superiority is unsupported.** Both descriptions use the supplied metric, square-root law and rolling calibration. The local comparator needs the tension and background velocity. GR given the same constrained material, reference map, Q and W recovers the extra vertex as well. Neither scale, the constraint itself nor a vacuum prescription follows from the comparison.

A finite-volume claim would require a finite-time preparation and readout at fixed physical Q,W, including conversion to the detector's matter time and the homogeneous response of the comparator. A local cutoff claim needs the other channels on the same controlled band.
