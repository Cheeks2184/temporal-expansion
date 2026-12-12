# 628 · Free streaming in the nonlinear onset problem

**LV2/P2.** [Registration 71288ae](../predictions/clock-thermal-streaming.md). Replace the massless perfect fluid of [626](626-clock-thermal-development.md) by collisionless massless particles with that same background. Keep the massive plasma, dust and scalar unchanged. Use the [516](516-compact-vlasov.md) covariant momentum convention. For background on integrated radiation transport see [Pitrou, Bernardeau and Uzan](https://www2.iap.fr/users/pitrou/publi/yskyPBU2.pdf). We use an exact characteristic equation for this massless distribution.

## Direction and brightness

Write n=p/|p| for the Euclidean direction of the covariant spatial momentum, A=m̄⁻¹ and r²=nᵀAn. Here r is a directional factor, unrelated to the fixed potential parameter. Use the time s and spatial derivative D of 626. The physical normal energy is ε=|p| exp(−ζ)r/(La). With ∂_n denoting ambient directional derivatives, the Liouville derivative on direction and space is

    T = ∂_s + V·D + W·∂_n,
    V = (x/h) exp(−ζ) An/r,
    W = (x/h) exp(−ζ)(I−nnᵀ)[r Dζ − (DA)[n,n]/(2r)].

Indeed Hamilton's equation for p has the negative spatial derivative of ε divided by H_*. Projecting off n gives W. Along a ray only explicit time differentiation of ε enters its total change since its Hamiltonian is ε/H_*. Thus d ln(a ε)/ds=−Q with Q=nᵀA B_l A n/r². Normalize the directional fourth temperature power to that of the massless reference species. Its perturbation I₁ satisfies

    T I₁ = −4Q(1+I₁).

At launch I₁ is the direction-independent fractional density compensation of 626. In the continuum 1+I₁ stays positive by the characteristic equation. The Fermi occupation with temperature Tν(1+I₁)^(1/4) then solves Liouville exactly, since ε divided by this temperature is constant on each ray. The zero momentum point has zero measure. Exponential decay makes the stress finite.

For normalized Euclidean angular average the local orthonormal solid angle has weight J=√det(A)/r³. This is the radial projection Jacobian of A^(1/2)n, obtained by taking the determinant on a cone. The dimensionless excess energy and mixed stress are

    Δe = ⟨J I₁⟩,      ΔP = ⟨J I₁ (An)⊗n/r²⟩.

The isotropic part integrates to unit energy and I/3 for every real positive metric. The spacetime trace vanishes. Only ΔP enters the expansion equation from this species. Initial momentum is zero by angular symmetry. The mass-shell construction gives conservation including the momentum equation, as required for constraint propagation.

## A shrinking complex direction domain

Keep 626's Fourier weights. For a scalar or tensor series in ambient n sum the Frobenius lengths of its symmetric coefficient tensors of degree j with weight R^j, R=1.10−.02s>1.08, also summing over spatial frequencies. Denote this norm for I₁ by N, and the same sums with an extra j or spatial multiplier by N_ang and N_sp. Products use symmetric tensor products, whose symmetrization is contractive. Contraction **between** factors costs at most the product of the Frobenius lengths. For an internal trace include √3. Derivatives in n cost N_ang/R. Extend r² as 1+nᵀ(A−I)n off the real sphere, so all powers are analytic near its closed unit ball. Only the restriction to the sphere is physical. W is tangent there.

Replace the massless pair norm in E by N/2, retaining the 10⁻⁵ bootstrap. Then ‖A−I‖<.000101 and ‖r²−1‖<.000123. Binomial bounds give ‖r‖, ‖1/r‖<1.001. With ‖DA‖≤1.003E, ‖Dζ‖≤.026κ and ‖exp(−ζ)‖≤1.027 the coefficient costs are

    ‖V‖<4,    ‖W‖<.0001,    ‖Q‖≤1.22‖B_l‖.

For V use ‖An‖≤(√3+.000101)R. For W use √3+√6 R² for the projection (the symmetric quadratic coefficient tensor has squared Frobenius norm 6) and R²‖DA‖ for the differentiated quadratic form. For Q take the matrix product first, using the identity plus small perturbations on both indices before multiplying by R². At fixed real unit n the spatial norms of J and (An)⊗n/r² are below 1.003 each by the determinant expansion and unit length. Thus ‖ΔP‖≤1.01N. The order of estimates matters here. Integrate on the real sphere after evaluation rather than charging angular series norms to the stress.

## Coupled bound and limit

The brightness cost in the ordinary energy inequality is bounded by

    ½ D⁺N ≤ (4κ−.01)N_sp/2 + (.0001/R−.02/R)N_ang/2 + 2.45‖B_l‖.

The source estimate uses N≤.00002. The reference fraction for this species is below .50 since .404/.9²<.50. Its expansion forcing is ≤3×.50×1.001×1.01N<3.04E. The plasma's corresponding cost is ≤2.71 times its own pair norm, so the combined stress costs ≤3.04E by addition in E. The remaining algebraic costs in 626 are 4.6 for expansion, 2.35 for one fluid's expansion terms, 1.1 for redshift, .22 for dust and metric and .001 for dust stress. Even with 2.45 from brightness and 3.04 from stress the sum is below 14. The spatial derivative coefficient 200κ still covers all rows with the new weighting. Hence the 16E inequality and the scalar bootstrap of 626 hold unchanged.

Project the ambient coefficient equation onto finite total angular degree and all rows onto finite spatial frequencies. Keep the isotropic stress subtraction exact. These projections contract the norms, and the derivative estimates act before projection. On strictly smaller radii still containing the real sphere, tails and derivatives converge along a compact subsequence by the same time equicontinuity as in 608. In particular the angular integral converges and the limiting transport equation restricts to the tangent flow. The finite approximants need not solve the constraints or preserve positivity. The limiting distribution has the stated positive representation and conserved stress, and the Einstein constraints propagate from the original compensated data.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-thermal-streaming.md). The same event gives relative metric drift below .000036, regular radicand and increasing timelike gradient on [1.25,1.5] with probability above .999495. This establishes agreement on a binary criterion, without asserting that perfect-fluid multipoles approximate the kinetic ones. The ideal split, initial directional isotropy, compensation, scalar displacement and finite band remain prescribed. No transport through decoupling, survey inference, explanatory saving over vacuum or resolution of compact nonlocality follows. A local GR scalar with the same input gives the same result.
