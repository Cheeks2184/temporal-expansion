# 437. Does the full calibrated Hessian interaction reach an ordinary radiation clock?

**LV2/P4.** An [independent reviewer](../reviews/2026-12-10-transfer/derivative-regularity-and-radiation.md) exhibited a polynomial in the clock gradient and Hessian that preserves every aligned rolling background and the linear tensor action but shifts a frozen scalar pole. A cosmological perturbation also carries momentum through the Einstein shift constraint. Test whether the complete polynomial changes the curvature at a fixed radiation density on the low-energy branch, holding the *total* initial densities and momenta fixed. The [registration at 8a9bd7b](../predictions/combined-clock-radiation.md) fixes the epochs, modes, columns and numerical controls. This is an expansion to first order about zero coupling. [Scalar-tensor operator basis](https://arxiv.org/abs/1510.06930) · [Geometric decomposition](https://arxiv.org/abs/2012.10218)

## Clock-slice stress and momentum

Use the notation of the review, metric signature −+++, matter proper time t, H=ȧ/a, q=k/a, μ=√Y, s=1−AY, h=ρ+p, and the extrinsic curvature with background trace K=3H. Add λI/2 per proper volume. Retain the minimally coupled physical metric. In uniform-clock slicing let N=1+α, γᵢⱼ=a²(1+2ζ)δᵢⱼ in the scalar spatial gauge, and let Nⁱ be the shift. Then δK=3ζ̇−3Hα−∂ᵢNⁱ. For the normal n, T=n·∂μ and S=−μK. The mixed Hessian b has squared length μ²|∇α|²/a² at quadratic order. The background obeys μ̇=3Hμs and ṡ=−6Hs(1−s). Expanding gives δ(T+sS)=−μU and

    U = α̇+s δK+Bα,       B=3H(2−s),
    L₂ = a³ W [U²−V q²α²]/2,       W=λY²,       V=(1+s)².

Here L₂ uses a real mode of unit mean square. Both the polynomial and its first variation vanish on the aligned background. W has units of density times time squared. Vary the quadratic action with compact time support before using any equations of motion. Write jᵢ=−n^μ Tᵢμ for the normal-frame momentum. The additions to the clock-slice stress are

    ρ₁ = (a³WU)˙/a³ − W(B−3Hs)U + WVq²α,
    p₁ = −(a³WsU)˙/a³,                 j₁ᵢ=∂ᵢ(WsU).

The lapse derivative in U contributes to ρ₁. The sign of the shift response follows from δK=−∂ᵢδNⁱ at fixed lapse and spatial metric. Only the trace of the spatial metric variation enters, so the linear traceless stress vanishes. The base constraints still give δρ_base=−hα/s and δp_base=−hα for k>0 on the periodic clock slice. The nonzero mode leaves the integrated winding fixed. No unconstrained homogeneous multiplier perturbation has been introduced.

Define the conformal velocity potential by θ=k²u, so a fluid momentum in these coordinates is jᵢ=−ah∂ᵢu. On the clock slice the total dark energy-frame velocity is u₁=−WsU/(ah). Rest densities are δρ+3aHhu and δp+3aHh c_a²u, with c_a²=ṗ/ρ̇=−3s. Transforming the two stress components gives the excess total rest pressure above the bare closure:

    Π = δp_rest − s δρ_rest
      = W [−2s U̇ + 6Hs(1−4s)U − s V q²α] + O(λ²).

In particular the shift response contributes +12HWs²U. Omitting it would change the cosmological source at the same order as the claimed signal.

## Order reduction in the physical variables

Every term in Π already contains λ, so evaluate its right hand side on the bare solution with the original clocks and metric. Write D=δρ_rest/h. On the bare clock slice α=−sD. Bare normal energy conservation n·∂ρ+hK=0 gives α̇=sδK−3H(2+s)α after varying. Therefore U=2(α̇+6Hα)=−2s(Ḋ+6HsD). The radiation can carry independent momentum. In conformal Newtonian gauge use the unperturbed conservation equations and both constraints of [note 430](430-acceleration-radiation-transfer.md). With reduced Planck mass M, hγ=4ργ/3, they give

    F = −k²u_d/a + 3a hγ (uγ−u_d)/(2M²),
    Ḋ = F − 9HsD,           U=−2s(F−3HsD).

For the response, evolve the derivative of the total matter and metric state about λ=0. In the conformal-time equations for dark density δρ/h and u_d, the extra sources are −3aHΠ/h and Π/h respectively. The Einstein momentum and radiation equations retain their original forms in total variables. Set **all** total tangent data to zero at launch. The clock lapse and normal velocity may therefore change with λ. This prescription has the same radiation and metric readout across couplings and needs no higher-derivative initial data. It applies to the perturbative branch continuously connected to the bare theory.

On a prescribed flat static metric with constant coefficients, U=−2sḊ and D̈=−sq²D at zeroth order. Hence Π/h=(W/h)s²(1−s)²q²D. The dispersion shift is +(W/h)s²(1−s)²q⁴, as obtained from the full polynomial on the bare pole with kinetic Hessian h/(Ys). A finite term proportional solely to the bare equation or a boundary term would give zero on that pole. This cross-check fixes a sign and normalization independent of the cosmological integrator.

## Fixed radiation-density event

Use H*=1, ρcrit,*=3M²H*²=1 in the numerical equations, and use clock units A=1 so Y=1−s. The dimensionless coupling varied below is λH*²/(A²ρcrit,*). Launch the unit dark-rest-density column or u_d=1/k counterflow at a=1 and match radiation to cancel total comoving density and total momentum. At a=1.25 read Z=−Φ+δγ/4 at the specified radiation density. Its intrinsic spatial curvature amplitude is 4q²Z. The table gives the bare value followed by its first derivative at zero coupling.

| k/H* | Z, density column | ∂Z, density | Z, counterflow | ∂Z, counterflow |
| ---: | ---: | ---: | ---: | ---: |
| 4 | −0.107303 | −0.00556587 | +0.191175 | −0.00943050 |
| 8 | −0.0592433 | −0.0322459 | +0.212089 | −0.0525770 |
| 16 | +0.0685458 | −0.221927 | +0.165971 | −0.201686 |

All six derivatives clear the registered numerical threshold. The largest refinement change is below 7.0×10⁻¹¹ and the largest reported fine-grid constraint or continuity residual is below 3.7×10⁻¹⁴. The bare solve agrees with the earlier implementation and removing the insertion yields exactly zero tangent signal. The [driver](../experiments/combined_clock_radiation.py) runs offline with standard Python using `python3 -m experiments.combined_clock_radiation`. These tests verify integration of the proposed stress response. Independent verification of the stress and the physical preparation is needed.

**Judgments.** Empirical viability relative to flat ΛCDM remains open on the observable survey domain. The calculation predicts conditional separation of two rolling-material actions at matched synthetic initial data. Flat ΛCDM has no independent rolling-material entropy column. Neither the size nor the sign of λ follows from homogeneous or tensor calibration. Equal-input GR reproduces the result with the same metric, matter, winding, material charges, A, λ, truncation and initial perturbations. Explanatory superiority remains unsupported for this comparison. Computed, conditional, supporting, corollary, pending independent scientific review. Reopen a physical error budget with an independently bounded range and correlated basis of matching coefficients, a validity cutoff and a physical initial covariance. This finite derivative does not control a finite-coupling nonlinear solution or an extra high-frequency branch.

**Independent disposition.** The [review of 184316f](../reviews/2026-12-10-transfer/combined-hessian-radiation.md) derives the ADM stress and rest-frame transformation separately and reproduces all six signed derivatives. At k/H*=8, omitting the rest-frame correction changes the density column from −0.0322459 to −0.0225836 while preserving its sign. A final scalar event has a blind direction on the two-dimensional launch space. These qualifications limit its use without an initial covariance.
