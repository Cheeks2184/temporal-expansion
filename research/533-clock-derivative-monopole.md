# 533 · The regular derivative amplitude and the exceptional zero pair

**LV2/P4.** [Protocol 5972ac9](../predictions/clock-derivative-monopole.md). Use [530](530-expanding-clock-hessian.md) in a static flat torus with a=1. Take g=β=0, no gravity and no additional matching terms. This is the frozen derivative problem, separate from the time-dependent potential interaction in [165](165-restricted-early-interactions.md). Use the angular convention of [113](113-early-scalar-window.md) and [Baumann et al.](https://arxiv.org/abs/1502.07304). Set x=c², v²=1−x, F=ρv² and tension τ=ρc. All parameters are in the interior.

## What the global equation changes

In inverse clock time write t=t₀(T)+χ(T,y), ⟨χ⟩=0, Y=t₀′. With spatial average brackets define

    G(Y,χ)=⟨√[(Y+χ′)²−v²+v²|∇χ|²]⟩.

The winding equation is G=c. It solves smoothly for Y near 1 since G_Y=1/c there. The homogeneous cyclic momentum per volume is −ε=λG_Y/b, the negative conserved matter-time energy density. At fixed ε the Routhian per volume is εY after imposing the constraint. At background ε=ρ. The remaining clock charge fixes the energy of the T evolution. Changing ε to enforce the original Q for a perturbed preparation can change the overall normalization. The shape equations from εY are exactly independent of this constant. At quadratic order a conserved normalization shift has support on opposite-frequency pairs, not a pair of two positive frequencies. Frequencies below refer to linear asymptotic matter time T=t on the background.

Compare a local square-root action with constant λ/b=−τ. Reduce its homogeneous translation at the same momentum. Its Routhian is −τ(G−c)+ρY evaluated at G_Y=1/c. On the constrained Y it equals ρY exactly. Thus their difference starts at quadratic order in the difference of their stationary and constrained Y values. Write A=⟨|∇χ|²⟩, B=⟨χ′²⟩. Expanding G around Y=1 gives G₂=v²(A−B/x)/(2c), ∂_Y G₂=v²(−A+3B/x)/(2c³), G₀″=−v²/c³. The second-order shifts are

    δY_con=−v²(A−B/x)/2,    δY_loc=−(A−3B/x)/2.

The constrained minus local quartic density is therefore +F(δY_con−δY_loc)²/(2x). All ordinary cubic vertices agree. This comparison includes the homogeneous exchange of the local theory through its stationary Y. It applies to mixed nonforward response with no extra incoming homogeneous wave.

In coordinates ỹ=y/c and canonical field ψ=√(Fc)χ the extra action per rescaled volume and time is

    [x⟨|∇̃ψ|²⟩−(2+x)⟨ψ′²⟩]²/(8F c⁵).

Every pair in this term must have zero spatial sum. With four distinct external waves, incoming opposite momenta of energy E and outgoing opposite momenta at a different angle, the incoming contraction without permutation factors is 2(1+x)E², as is the outgoing one. The two orderings of each pair and the interchange of pairs give an extra +4(1+x)²E⁴/(F c⁵) in the box vertex with the overall volume stripped. This is not a smooth angular term applicable to generic incoming packets. For localized smooth fields with fixed spatial derivative norms over a fixed time interval, the integrated extra term is O(1/V) as V grows. Alternatively keep a nonzero total pair momentum until after the local amplitude is extracted. The exceptional plane-wave order of limits cannot be used to set a universal partial-wave threshold.

## Regular amplitude

For the local constant-tension problem embed the graph in flat space with one extra spatial coordinate Z=vT. The induced area density is precisely the integrand of G. The boost t*= (t−vZ)/c, Z*=(Z−vt)/c gives t*=cT+χ/c and Z*=−vχ/c. Regraph in t* and use coordinates (t*/c,y/c). At linear order the time is T, and the canonically normalized height √τ c Z* is −ψ. The coordinate correction is a local field redefinition starting at quadratic order in the regraphed height, invertible perturbatively. For localized scattering it gives the same external on-shell amplitude. The action becomes −τc⁴√[1+(∂ψ_rest)²/(τc⁴)] with Minkowski contraction. There is no cubic vertex. The quartic coefficient is 1/(8ρc⁵). This boost is a device for the local action only.

Consequently in acoustic center-of-momentum variables with scattering cosine z and Mandelstam invariants s,t,u the regular amplitude is

    M=(s²+t²+u²)/(4ρc⁵)=(6+2z²)E⁴/(ρc⁵).

The projections ∫P_l M dz/(32π) give a₀=5E⁴/(12πρc⁵), a₂=E⁴/(60πρc⁵), ratio 25. The half-unit thresholds satisfy E₀⁴=(6π/5)ρc⁵ and E₀=E₂/√5. This reproduces the earlier quadrupole. Adopting H/E₀≤0.01 would tighten the upper bound in [532](532-acoustic-running-window.md) by 25, leaving the late hierarchy loss intact. This is a convention-specific diagnostic of the regular derivative channel. It is not a determination of the full cutoff.

**Judgments.** Conditional proved-math supporting corollary. A matched local scalar copies the regular amplitude. The winding equation gives a distinct exceptional response within the stated box preparation. No finite-volume experiment, empirical advantage over ΛCDM or explanation of the winding sector follows. A detector calculation would need the finite-time observable, the original time calibration and physical preparation.

**Fixed-Q qualification.** The [independent derivation](../reviews/2026-12-11-transfer/clock-derivative-monopole.md) instead fixes the original charge with mean matter time as parameter. The off-shell quartic difference there is F(−xA+B/x)²/(2x), in the corresponding mean-time variables. Opposite spatial momenta with equal signed frequency have B=−xA as a bilinear contraction, so both reductions give the stated mixed vertex. A general excitation changes ε at fixed Q. The two unperturbed charges must not both be imposed on excited waves. This equivalence excludes the opposite-frequency forward case. Compare [Grall et al.](https://arxiv.org/abs/2005.12937) on the local boost and exchange cancellation.
