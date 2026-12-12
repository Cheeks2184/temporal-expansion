# 564 · The clock-volume acceleration through second order

**LV2/P2.** [Protocol 3503889](../predictions/clock-volume-general.md). Compare smooth families of actual constrained data about flat homogeneous expansion. Use the dark material and single minimally coupled dust of [562](562-clock-volume-acceleration.md), the same connected periodic leaves and dT=N̄ dt. Hold V,W,Q and the conserved dust mass fixed at comparison. A dot means d/dT following the normals in zero shift. Compare [Buchert](https://arxiv.org/abs/gr-qc/0102049) for the averaged equations and [178](178-compact-pressure-response.md) for the material lapse law. No assumption of shear-free, constant expansion or normal dust is made away from the background.

## Exact cancellation of homogeneous expansion and spatial curvature

Let θ be normal expansion, Σ its trace-free shear with |Σ|² the full tensor contraction, R spatial scalar curvature and S the trace of total spatial stress. Let ℰ be the total normal energy density. With proper averages and α=N/N̄ write b=overline(αθ), Y=αθ and A_V=ä_V/a_V. The normalized volume derivative of any average adds the covariance with Y. Raychaudhuri and integration by parts give

    3 A_V = (2/3) Var(Y) + overline(θ α̇)
            − overline[α²(|Σ|²+R_nn)] − overline(|∇α|²),
    overline(α̇)=−Cov(α,Y).

The constraints are ℰ/M_P²=R/2+θ²/3−|Σ|²/2 and R_nn=(ℰ+S)/(2M_P²). Split α²ℰ into ℰ plus a weighted correction and substitute the Hamiltonian constraint **only in the correction**. The exact result is

    3 A_V = −(overline(ℰ)+overline(α²S))/(2M_P²)
          + (2/3) Var(Y) + overline(θ α̇) − overline(|∇α|²)
          − overline[(3α²+1)|Σ|²]/4
          − overline[(α²−1)(R/4+θ²/6)].

In particular no pure second-order average of the spatial curvature is required.

## First-order fields suffice

Write ℓ=α−1, t=θ−overline(θ), θ₀=3H₀, h=1+w_hom, g=1−h. In quadratic products below use only first-order fields. The dust tilt vector v is the physical peculiar velocity relative to the normal, in light units. R starts at first order. From 178

    ∂_T ln N=(N²/A−1)∂_T ln|λ|+(1−A/N²)αθ.

Here A is the constant in the lapse law. The homogeneous logarithmic multiplier rate is −2hθ₀. Its first variation is spatially constant. Subtracting the spatial mean gives

    α̇₁ = g t − (2+g)θ₀ ℓ.

The multiplier term supplies −4θ₀ℓ, the other term (2−g)θ₀ℓ+g t. For the second-order mean of α̇ use the exact covariance above. A spatially uniform redefinition of time cannot supply this result with a different slice normal.

Let ρ₀ denote the homogeneous dark density and d₀=M_d/V. Tilt with Lorentz factor Γ gives dust mass density per slice ρ_rest Γ, normal energy ρ_rest Γ² and spatial stress trace ρ_rest(Γ²−1). Thus the mean extra energy is d₀ overline(|v|²)/2 and the mean weighted trace is d₀ overline(|v|²) through second order. The dark corrections from [561](561-clock-average-stress.md) and the corrected [563](563-clock-curvature-response.md) are

    Δoverline(ρ)=ρ₀ h overline(ℓ²)/(2g),
    Δoverline(α²p)=−ρ₀ (g−h−gh/2) overline(ℓ²)/g,

since the first label-volume variation is −ℓ/g. Collecting terms, with averages on the background on the right,

    ΔA_V = [(2+3g)/9] overline(t²) − [(7+3g)/9] θ₀ overline(ℓt)
           − θ₀² overline(ℓ²)/6 − overline(|Σ|²)/3
           − overline(ℓ R)/6 − overline(|∇ℓ|²)/3
           − d₀ overline(|v|²)/(4M_P²)
           + (ρ₀/M_P²)[1/2−h(7/(12g)+1/4)] overline(ℓ²)
           + O(ε³).

Here ε scales a smooth family at fixed wavelength. All terms have units of inverse proper time squared. The formula compares with the uniform state of equal integrated inputs. It is insensitive to second-order homogeneous fields under precisely that comparison. A comparison at the same clock reading with different V has an additional contribution.

## Tests and scope

For t=Σ=v=R=0 this gives the Taylor expansion of 562, including the pressure factor B. For ℓ=−ζ and R=−4Δζ at linear order it adds overline(|∇ζ|²)/3, recovering 563. For initially uniform lapse and fluctuating expansion the coefficient of overline(t²) is 2/9 plus g/3. Dropping the material rate of the lapse would miss g/3 even on the uniform-lapse leaf. Momentum constraints still restrict t, Σ and v. The [symbolic check](../experiments/clock_volume_general.py) also derives the kinematic coefficients from the derivative of the weighted mean using Raychaudhuri directly. Run python -m experiments.clock_volume_general with SymPy.

**Judgments.** Conditional proved-math supporting corollary after [independent derivation and constrained tests](../reviews/2026-12-12-transfer/clock-volume-general.md). The result permits a quadratic growth calculation without prescribing an unconstrained second-order mean. It assumes an actual growing family if applied to growing modes. The formula is not a many-species solver or a light-cone observable. GR with the same clock, physical charges and initial data obtains the identical volume diagnostic. Predictive, empirical and explanatory advantage remain unestablished.
