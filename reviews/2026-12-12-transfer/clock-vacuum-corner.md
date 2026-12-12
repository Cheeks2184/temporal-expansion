# Independent review of 751 · A vacuum precursor with a conserved clock flux

**LV2/P1 and P4 · Accept as a conditional proved-math supporting corollary, with two wording qualifications below.** GPT-6.3 Astra, high effort. I examined [751](../../research/751-clock-vacuum-corner.md) at `f3a93d544b6aa5f7882224291b584fd01a4db994` against the [protocol](../../predictions/clock-vacuum-corner.md) at `f651405`. A surviving field or displacement variation, a mismatch in the compact charge, or a bulk equation violated by the example would defeat the construction. I found none for the stated free interface with compatible traces. This is an analytic review without sky data.

## Free the traces before imposing alignment

Take A,b>0 and the oriented branch. In a Gaussian normal chart set B_A=∂Z/∂(∂τφᴬ). These cofactors depend only on the shared tangential derivatives and induced volume. They coincide on both sides even if all four normal derivatives jump. Expanding a determinant along its normal row, or replacing that row by a tangent row, gives

    B_A ∂τφᴬ = Z,        B_A ∂iφᴬ = 0.

Outer endpoints and winding are fixed. Small arbitrary local variations of the common trace can be extended into both collars, preserving orientation and the winding class. The multiplier constraint is imposed by variation, so one must allow off-shell trace variations. In particular the clock trace must not be restricted in advance to constant functions.

For displacement f and transported trace variation ψᴬ the two Eulerian traces are ψᴬ−f∂τφᴬ_±. With [F]=F₊−F₋ the dark surface integrand per proper volume is

    −[π_A] ψᴬ + [π_A ∂τφᴬ − L] f.

The multiplier gives only its bulk constraint. Tangential motion adds no condition once the common trace and momentum equations hold. For matched geometry the gravitational canonical boundary terms cancel with opposite orientations, using the Einstein action with its boundary terms in first-order normal form. The gravitational normal Hamiltonian depends on the same induced metric, intrinsic curvature and extrinsic curvature on either side. Ordinary matter has no conversion or singular surface term.

An independent test starts with a possibly tilted clock. The trace equations alone give

    (C−λ) B_A = 2λ P_X ∂τφ₊ δ_A⁰.

The right side for A=0 is strictly positive. Hence C≠λ, B₀≠0 and all three B_a vanish. Contracting with any tangent forces ∂iφ=0. This recovers the alignment without assuming stress continuity. Equivalently the momentum flux of a perfect fluid with ρ+p>0 against a vacuum forces its four-velocity to be normal. These are consistent checks of the same junction, not extra tunable conditions.

Now B₀=s=NP and P_X=A/(2b²P). The kinetic momentum is λA/(b²s), while the full momentum is λ(A+b²s²)/(b²s)=Nρ. Thus Cs=Nρ and C−λ=CA/N². In particular zero relative coefficient fails on this branch. The displacement equation gives Λ₋=ρ since the earlier determinant cancels by the cofactor identity and the later on-shell L vanishes. It imposes no equality of the two clock rates or of the pressures. The Einstein normal and mixed constraints then have the same sources. The inference would change with a fixed trace, a prescribed interface functional of the fields, an impulse or vanishing rolling enthalpy.

## Charge, volume and sufficiency

On the connected leaf the regular spatial equations imply tangentially constant λ. Since d(N/s)/dN=−A/(b²s³)<0, constant ρ fixes N and s. Integrating gives W=sV and Q=VNρ=CW in the stated convention. Eliminating N gives the claimed density. For positive Q,W the exact admissible range for a finite positive volume is

    0 < Λ₋ < Q/(bW),        V² = ((Q/Λ₋)²−b²W²)/A.

Equality with the plateau gives no regular finite-volume switch. Conversely, with the asserted regular rolling solution, aligned common traces and these relations, its uniform N and λ give ρ=Q/(VN)=Λ₋ pointwise and π₊=Q/V=Cs. Every surface coefficient vanishes. The [compact lift](../../research/175-compact-scalar-lift.md) supplies labels for compatible volume forms with freedom to choose the maps. An integrated test on one leaf cannot ensure a full future lift, accommodate arbitrary prescribed endpoint maps, or prove existence for general inhomogeneous data.

For the homogeneous example Z=W/(a³N)=P, a³π₊=Q and the spatial label equations hold by homogeneity. The earlier determinant gives a pure boundary variation even with an independently chosen increasing early clock. The later density obeys d ln ρ/d ln a=−3A/N², as required by p/ρ=−1+A/N². Thus [p]=Λ₋A/N_m² and [Ḣ]=−4πG[p] for unchanged ordinary stress. Continuous a,H give no distributional curvature layer. The plateau separation follows directly from x=Aa_m⁶/(b²W²)≤10⁻⁴⁸ and 1−(1+x)⁻¹ᐟ²≤x/2. This is a conditional sensitivity to independent density inputs, not a probability estimate.

Two wording qualifications matter for reuse.

- Denote the pulled-back spatial volume form by Ω. For W≠0 it cannot literally be d of a globally defined two-form on the torus. Reading “dU” as volume notation works because dΩ=0 and dφ∧Ω=d(φΩ) for the real clock. The earlier endpoint then contributes with the opposite sign. A common addition D Z shifts both momenta by D B_A and Q by DW. With this convention the density formula uses Q_shifted−DW. The relative interaction survives even if the early current is removed by moving it into the boundary action. It supplies the rolling charge sector and should not be counted twice as independent C and Q at fixed W.
- Read “ordinary matter smooth across Σ” as regular matched matter with the requisite continuous traces and piecewise smooth evolution. Literal all-orders smoothness generally fails. For example conserved radiation obeys [ρ̈_r]=−4ρ_r[Ḣ] at nonzero density. This does not spoil the first variation or imply any conversion.

## Prior art, relevance and limits

I searched for free-interface variational jumps, sudden cosmological vacuum conversion, scalar measure terms and generalized unimodular clock charges. [Demoures, Gay-Balmaz and Ratiu, Eqs. 31–32](https://doi.org/10.1017/fms.2016.17) give the vertical and horizontal jump structure in nonsmooth continuum mechanics. [Deruelle and Mukhanov](https://arxiv.org/abs/gr-qc/9503050) treat cosmological matching. [Niedermann and Sloth, Eqs. 12–14](https://arxiv.org/pdf/1910.10739) already obtain fluid perturbations from a triggered vacuum transition. [Barvinsky et al., Eqs. 4.12–4.18](https://arxiv.org/pdf/2011.06521) give the shift currents and Nρ integrand. [Guendelman et al.](https://arxiv.org/pdf/1403.4199) discuss metric-independent total-derivative measures. These precedents preempt broad novelty claims for the ingredients. I found no corresponding free compact two-phase calculation imposing both Cs=Nρ and the finite-volume selection law. Retain the application because stress matching alone would falsely admit the zero-coefficient precursor.

For an FLRW normal displacement f at fixed background, δV=3H∫f dV. This leaves every zero-mean shape unconstrained by the linear volume condition. It does not prove that each shape extends to a coupled solution. A homogeneous thermal history can assign a temperature to the selected volume. No local isotherm condition follows in general. Imposing one directly in the varied action would require rechecking the allowed variations and matter terms. [750](../../research/750-clock-pair-surface.md) compares two rolling preparations and supplies no incoming vacuum development.

- **Empirical viability remains open.** Against flat ΛCDM with the same ordinary matter the example verifies a classical matching limit only. There is no observed thermal transfer, validation of perturbative control at onset or absolute fit.
- **Predictive superiority is untested.** No withheld measurement enters. GR with identical stress histories and junction data reproduces the same homogeneous readings. The volume restriction alone supplies no inhomogeneous initial ensemble or prediction of the thermal slice.
- **Explanatory superiority is unsupported.** Einstein gravity, minimal ordinary couplings, geometry and ordinary initial data are common. Flat ΛCDM supplies a constant density. The extension supplies the induced law and scales, oriented reference sector, rolling scalar and multiplier constraint, an earlier density, a relative coupling fixing Q/W, and a single free change of kinetic rank. Trading the earlier density for the target volume saves no input. Equal-input GR with the same two-phase matter action recovers the derivation. A mechanism selecting the transition and outgoing state with controlled errors could change this assessment. Neither P1 nor P4 closes.
