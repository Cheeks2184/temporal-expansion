# 751 · A vacuum precursor with a conserved clock flux

**LV2/P1 and P4.** [Protocol f651405](../predictions/clock-vacuum-corner.md). A separate two-phase action avoids applying the [early rolling expansion](165-restricted-early-interactions.md) arbitrarily far back. A vacuum-to-fluid conversion and its physical hypersurface have precedents in [Niedermann and Sloth](https://arxiv.org/abs/1910.10739) and [Deruelle and Mukhanov](https://arxiv.org/abs/gr-qc/9503050). Here the extra test is the compact label current at a freely varied corner.

## Free traces and displacement

Use the oriented variables of [130](130-covariant-family.md) with signature −+++ and Einstein gravity on both sides. Let Σ be a single smooth spacelike torus separating an earlier and a later slab. Vary its location independently of the four continuous reference fields. Hold the outer endpoints fixed. Permit piecewise smooth first derivatives with one-sided traces, invertible reference maps and a regular future rolling branch. Take the dark Lagrangian per metric volume

    before Σ      −Λ₋ + C Z,
    after Σ       −λ(P−Z),       P=√(1+AX)/b,    λ>0.

Here Λ₋ is an energy density. There is no early multiplier equation. The label four-form is metric independent and its compactly supported variation inside either constant-coefficient region is a divergence. Keep ordinary matter piecewise smooth with matched traces and no conversion. Match the induced metric and extrinsic curvature, using the gravitational action with the usual boundary terms or a common C¹ metric in Gaussian normal coordinates.

Conservation without a surface layer requires continuous normal stress flux. In the surface frame the vacuum has zero momentum. Positive rolling enthalpy forces the post-transition fluid to be normal to Σ. Thus φ is constant there and ρ₊=Λ₋. The other components of stress may jump. This is compatible with both Einstein constraints.

Use increasing proper normal time τ. Write s for the oriented spatial label volume per proper volume on Σ. The spatial label momenta vanish on both sides since the tangential clock derivative vanishes. The clock momenta per proper volume are

    π₋=Cs,       π₊=2λP_X/N+λs=Nρ₊,

where ∂_τφ₊=1/N and s=NP=√(N²−A)/b on the rolling side. The equality uses [681's full shifted momentum](681-clock-interior-budget.md). Variations of the shared field traces at fixed surface require π₋=π₊ pointwise. In particular C=0 fails even when the vacuum density matches. For a displacement δτ at fixed transported trace δφ_Σ the Eulerian boundary variations are δφ_Σ−∂_τφ_± δτ, and likewise for the other labels. Thus the remaining coefficient requires equality of Σ_A π_A ∂_τφᴬ−L. Before the corner this is Λ₋, with the topological term canceling. Afterwards L=0 and it is ρ₊. These are all the dark first-variation conditions. No derivative of λ appears in the surface variation because its variation is algebraic.

## A volume condition, with an explicit solution

On this connected clock leaf λ is constant by the spatial label equations. Since ρ₊=λN/(b²s) and N/s is strictly decreasing for N>√A, N and s are uniform. With V the proper volume, winding W and charge Q, the necessary relations are

    s=W/V,    N²=A+b²W²/V²,    Q=CW,
    Λ₋=Q/√(AV²+b²W²).

They are sufficient for the dark corner given regular bulk solutions with the indicated alignment and common traces. The required spatial labels exist by [175](175-compact-scalar-lift.md). In particular take flat expanding FLRW with unit coordinate volume, V=a³, and comoving labels of Jacobian W. Choose C=Q/W and the displayed Λ₋ at a_m. On the earlier side use a smooth increasing clock with the desired terminal value, for example constant proper rate 1/N_m. On the later side integrate dφ/dτ=1/N(a) and use λ=b²sρ₊/N with ρ₊(a)=Q/√(Aa⁶+b²W²). Friedmann expansion is continuous, and the pressure jump Λ₋ A/N_m² gives a finite jump in its derivative. This realizes a stationary corner of the action, without a delta-function source.

Adding a common constant times Z to both phases shifts the conventional charge by that constant times W and leaves the momentum *difference* unchanged. The relative term is essential. Equivalently the early integral of CZ contributes C∫_Σ φ Ω, with Ω the pulled-back spatial volume form of integral W, up to the fixed outer endpoint, with dU the pulled-back label three-form. It supplies a boundary coupling, not a dynamical production process. No local early oscillator carries that charge.

## What remains supplied

For fixed A,b,Q,W the vacuum density selects a volume, or one can supply a_m and infer Λ₋. At a_m=10⁻⁸ and A/(b²W²)≤1 the fractional separation from the plateau is at most 5·10⁻⁴⁹. This follows from 1−1/√(1+x)≤x/2. Treating the two densities as independent microscopic inputs would require this precision. The rule also assumes one switch, a rank change of the kinetic system and the relative boundary coefficient. The free corner fixes no local photon temperature. Linear zero-mean displacements around the homogeneous slice preserve its volume to first order, and the clock has no early bulk equation selecting those displacements. [750's thermal alignment](750-clock-pair-surface.md) is an additional initial prescription. Its compensated comparison of two rolling solutions does not establish a matched incoming vacuum trajectory. At finite amplitude the actual volume must still agree.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-vacuum-corner.md). This construction gives a classical homogeneous matching option for a modified theory. It leaves the physical trigger, inhomogeneous predictivity, quantum state at kinetic onset and observational transfer open. Flat ΛCDM with the same ordinary matter needs only its constant density and no switch. The free corner derives neither the vacuum scale nor the chosen temperature. No empirical, predictive or explanatory advantage follows.
