# 529 · Independent curvature check of the tensor logarithm

**LV2/P4.** [Protocol 8458f47](../predictions/clock-acoustic-running.md). Keep the two-derivative constrained sector on a prescribed spatial metric g with det g=1 pointwise, unit lapse and vanishing shift. Use periodic space and smooth deformations of compact time support. Then the homogeneous charge density, winding density, μ, λ, K and c stay constant as in [419](419-clock-mode-matching.md). The divergence equation for the labels uses the coordinate measure. Zero spatial mean is preserved by the divergence-form spatial Laplacian. The homogeneous field drops out of this shape variation. Work with the canonical reduced scalar functional determinant, omitting gravity, matter and nonlinear measure corrections.

The acoustic line element is −dt²+c⁻²gᵢⱼdxⁱdxʲ. Its volume density is c⁻³. Rescaling the canonical material field by c^(3/2) gives a minimal real scalar in that metric. For the bulk Euclidean calculation use real smooth Riemannian perturbations and analytically continue the quadratic flat-space kernel. This requires no complex extension of a given finite-duration pulse.

For a scalar Laplacian plus potential m², strip off (4π)⁻² and discard integrated divergences in the fourth heat coefficient. [Vassilevich Eq. 4.28](https://arxiv.org/pdf/hep-th/0306138) with E=−m² gives

    b₄ = (Riem²−Ric²)/180 + (R/6−m²)²/2
       = C²/120 − Euler/360 + (R/6−m²)²/2.

For Γ_E=½ log det(D/μ_R²) the bulk scale derivative is −∫√G b₄/(16π²), from differentiating the zeta prescription. Global zero-mode counting and boundary terms are separate. The Euler integral has zero variation here. At quadratic order around flat space transverse traceless h gives R_linear=0 and Ric_linear=−□h/2 in acoustic orthonormal components. Thus ∫C²=2∫Ric² at this order. Since m²=0, the integrated coefficient is ∫√G (□h)²/240.

Use the Einstein normalization h:h=4γ²/M_P² of [528](528-clock-tensor-cut.md). With Euclidean acoustic squared momentum P²=ω_E²+c²k² the resulting quadratic action has scale derivative

    −∫ dt d³x γ (P²)² γ / (960π² M_P² c³)

in Fourier multiplier notation. Equivalently the inverse kernel in ½γΠ_Eγ has twice this derivative. The coefficient of (P²)² log(P²/μ_R²) in Π_E is therefore +1/(960π² M_P² c³). After taking the large-volume limit, analytic continuation P²→c²k²−(ω+i0)² gives exactly the retarded cut of 528. This uses scale-free propagation in the idealized channel. The local coefficient can also be represented by other operator bases on this restricted geometry. Shape variations do not measure the independent scalar-curvature response.

**Judgments.** Conditional proved-math supporting cross-check. The scalar coefficient is standard. A matched acoustic scalar ties both calculations. Neither data nor a finite matching prescription entered, and no predictive or explanatory advantage follows. Extending to time-dependent volume requires rederiving the kinetic factor and mass.
