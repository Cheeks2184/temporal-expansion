# Independent review of the expanding annulus and clock compression

**LV2 · P2–P3. Accept both results as conditional proved-math, supporting corollaries.** The compact constraints admit this tide. Its first nonuniform contribution to the rolling density survives at fourth order for the stated launch. A lapse Hessian, dust flux or global multiplier contribution at the same order would change this decision. I find none. Keep the example as a check on a future local-gravity calculation. It gives no long-time control.

I reviewed the working drafts over `f88f9557e2f55a35899e8408b8eeb261906b824c` as GPT-6.3 Astra at high effort. This was an analytic review with a prior-art search. The SHA-256 digests were `2d0ec04008fca4857e25af6a15001fb54d52126ede85e462915c9ea2b311a421` for [499](../../research/499-expanding-compensated-annulus.md) and `0f04443955a300ff34250d92cbebe454a2aed0a85982946bebb12e724a87c4de` for [500](../../research/500-tidal-clock-compression.md).

## Initial slice and what is compensated

In proper radial distance ℓ, R′=√F and R″=F_R/2. The two radial sectional curvatures are −F_R/(2R), the angular one (1−F)/R². Thus the scalar curvature is 4m_R/R² and the plateau Ricci eigenvalues are (−2,1,1)m₀/R³. Adding (tr K)²−tr(K²)=6H² gives exactly 2(ρb+ρd)/M². The momentum tensor Kⁱⱼ−δⁱⱼ tr K is covariantly constant and both momentum densities vanish. Smooth flat collars avoid any junction source. Small amplitude controls both m/R and m_R/R² for each fixed regular profile. Negative curvature in the compensating shell is allowed.

The initial round spheres have spatial and normal areal derivatives √F and HR. Their spherical mass in length units is R(1−F+H²R²)/2. This interpretation needs only the round sphere data at launch. The torus has no global spherical symmetry. The distinction from proper mass is strict. With y=√F, integration by parts and the flat boundary give

    G ∫(ρb−ρ̄b)dV = ∫ m_R dR/y = ∫ (y−1)²/(2y) dR > 0

for a nontrivial profile. Even restoring V by resizing the exterior cannot restore the homogeneous dust mass at fixed ρ̄b. This confirms the draft's qualification and parallels [389](../../research/389-curved-dust-holes.md).

## Winding, charge and clocks

The positive form s dV of total W admits the [degree-one lift](../../research/175-compact-scalar-lift.md). At launch λ=−b²sQ/(N²V) gives ρd=−λN/(b²s)=Q/(NV), pd=λs/N and Fd=ρd+pd=ρd A/N²>0. With ∂t=Nn on scalars, energy conservation and the lapse law imply

    ∂t(s dV) = s(2Nθ+N²k/A)dV,
    k = −2A ∫sNθ dV / ∫sN² dV,
    ∂t(Nρd dV) = −λ ∂t(s dV).

Thus winding conservation also preserves integrated Q. At launch k=−2Aθ₀/N₀ and n ln s=−θ₀. Imposing this last relation throughout would incorrectly freeze the spatial labels along the normals. Only the integral is fixed in transported coordinates. A changing positive form of fixed integral admits a smooth family of lifts. Its local change is a spatial flux divergence. In particular equal material clock value and fixed transported position do not mean fixed spatial label. No new freely chosen profile of k is available to cancel a radial difference.

## Order counting and normalization

At launch the Gauss equation with pure-trace K and isotropic stress gives E=Ric(h)ᵀᶠ for the electric Weyl tensor. The initial relative acceleration of freely falling neighbors has trace-free part −E. The normal congruence agrees to this order because DᵢDⱼN=0. Hence σ=−E u+O(u²) for u=N₀(t−t₀), and tr(σ²)=T u²+O(u³), T=6m₀²/R⁶. In conventions using half the contraction, Raychaudhuri contains twice that shear scalar. I suggest replacing “material acceleration-gradient” in 499 by “initial rate of shear from tidal relative acceleration.” The spatial gradient of the normal four-acceleration itself is zero here.

The following order argument holds on compact subsets of the open plateau in a smooth development. Spatial derivatives preserve the indicated Taylor orders there.

1. Uniform initial θ, s, N and λ give uniform first s, N and pressure derivatives. The launch stress and vanishing lapse Hessian give uniform first θ derivative. Dust tilt v starts at zero and its geodesic equation has source −D ln N plus terms vanishing with v. Since D ln N=O(u²) already, v=O(u³). The normal dust energy equation through second order therefore has no flux contribution. The boost terms in energy and stress are quadratic in v.
2. The label equation now fixes uniform second N derivative. Differentiating Raychaudhuri once gives uniform second θ derivative because the shear contraction starts quadratically and the first differentiated Laplacian vanishes. Thus N is uniform through cubic order. In particular D²N/N=O(u⁴) even with a varying spatial metric, and v improves to O(u⁵). Einstein's equation gives Rₙₙ=(ρd+3pd+ρb)/(2M²)+O(|v|²) with ρb the rest density. Its coefficients through second order are uniform.
3. In ∂uθ=(N/N₀)nθ the first difference is consequently −ΔT u². Integration gives Δθ=−ΔT u³/3+O(u⁴). The density and pressure are uniform through cubic order, so integrating the energy and label equations gives

       Δρd/Fd = −Δ ln s + O(u⁵) = ΔT u⁴/12 + O(u⁵),
       Δ ln N = −(b²s₀²/N₀²) ΔT u⁴/12 + O(u⁵).

   The pressure law gives the same sound-speed factor at fixed clock. The two elapsed normal proper times differ by −(b²s₀²/N₀²)ΔT u⁵/60+O(u⁶). Their common nonlinear conversion starts at u². Neither effect changes the fourth-order coefficient at equal elapsed proper time from this launch. An arbitrary relative clock offset or a comparison at fixed current areal radius is outside the derivation.

A plateau only at two isolated points would be insufficient. In particular spatial derivatives of the second lapse derivative could then enter the third expansion derivative. A nonuniform launch shear or initial velocity can also change the leading order. The smaller radius is denser **relative to the other radius**. Both densities initially decrease on the expanding branch.

## Independent control and prior art

For an exact dust plus Λ control set the initial areal radius to r, x=m₀/r³, C=4πGρ̄b/3 and L=Λ/3. Match the initial vacuum density to ρd. In the plateau the Lemaître–Tolman–Bondi mass in length units is (C+x)r³, the energy function is −m₀/r and R=ra. Then a(0)=1, ȧ(0)=H, H²=2C+L and ä=−(C+x)/a²+La in dust proper time. The relative volume is J=a²(a+r∂ᵣa)=(1−x∂ₓ)a³. This operator kills every linear x term. The first quadratic term in a is −x²τ⁴/12, giving +x²τ⁴/2 in a³ and −x²τ⁴/2 in J. Hence ρb/ρ̄b=1/J has the same radial coefficient +x²τ⁴/2. This independently tests the sign and factor without a shear convention. It also identifies an ordinary foreground with precisely the proposed spatial dependence. In the rolling solution the same leading fractional dust contrast follows from v=O(u⁵) and dust continuity.

[Sussman et al., §II and Appendix B](https://arxiv.org/pdf/1412.8404) give the spherical dust equations and matching, and [Lavinto and Räsänen, §2](https://arxiv.org/pdf/1507.06590v3) discuss matched holes and crossing restrictions. [Zibin, equations 11–13](https://arxiv.org/pdf/0804.1787) gives the dust tide, shear and expansion chain. [Buchert, equations 10a–b](https://arxiv.org/pdf/gr-qc/0102049v2) gives the accelerating-flow divergence and shear normalization. [Barvinsky, Kolganov and Vikman, §§4–5](https://arxiv.org/pdf/2011.06521) give the local reduction and currents. I found no exact compact two-material example with this coefficient in those sources. The extra work here is checking that the rolling constraints and observer choice preserve a familiar focusing effect.

## Judgments

**Empirical viability remains open** against flat ΛCDM for local gravity. Both admit the initial tide. Neither a matched persistent source nor a calibrated measurement with an error budget follows from this Taylor series.

**Predictive superiority is untested.** Constant vacuum has zero absolute density response and no enthalpy-normalized contrast. The shared dust term prevents identifying the rolling response from the radial power alone. A useful next test is a specified freely falling Ricci reading with independently fixed ordinary stress and elapsed time. GR with the same rolling material ties the result.

**Explanatory superiority is unsupported here.** Both descriptions supply Einstein gravity, G, the compact slice, expansion branch, prescribed mass profile and comoving dust. Λ supplies a constant density. The rolling description supplies the clock and label law, its calibration, charge, winding and uniform initial state. The multiplier evolution follows from these inputs. Neither the source nor a dark scale is derived. Ordinary focusing already explains the normalized coefficient for a conserved responding component under the stated uniformity conditions.
