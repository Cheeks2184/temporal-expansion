# 702 · Finite gravitational feedback on the standing quartet

**LV2/P1.** [Benchmark 7f29a44](../predictions/clock-quartet-benchmark.md) with the compact preparation of [699](699-clock-quartet-launch.md). We first give a conditional estimate for the geometry and perfect radiation. It uses exact field equations for the derivatives at zero incident amplitude. Compare the ADM and matter decompositions in [Gourgoulhon](https://arxiv.org/abs/gr-qc/0703035) and the linear radiation equations in [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072).

## Variables and margins

Work in synchronous coordinates of launch normals, scaled by E, from z=0 to 50. For fixed positive parameters such coordinates exist in a sufficiently small amplitude neighborhood by smooth dependence about FLRW. We use this chart only on solutions, without asserting a hyperbolic synchronous reduction. Use [700](700-clock-quartet-trace.md)'s α derivatives. Take the Fourier sign selection (+,+,−) and all nonempty subsets. Their spatial frequencies have norms 1 or √2. In the algebra of three commuting generators with each square zero the coefficients are precisely the distinct derivatives. Other spatial signs cannot contribute to this projection. Use the sum of Euclidean or Frobenius norms of the seven coefficients, adjoining the constant norm when needed. Products contract submultiplicatively, spatial derivatives cost at most 2, and a product of four perturbations vanishes. Assume the normal-frame dark energy, momentum and spatial stress perturbations each have norm ≤10⁶ F. This hypothesis is on scaled derivatives, not on the homogeneous density.

Write spatial metric a²G=a²(I+B), expansion tensor −Kⁱⱼ=ℋI+L with ℋ=a′/a, T=tr L. Set δ=E_r/ρ_r−1 for normal radiation energy relative to the homogeneous rest density and j_i=J_i/(aρ_r) for covariant momentum J_i=−T_{0i} of radiation. The exact spatial stress in these units is (1+δ)I/3+Π in mixed indices, with Π trace free. The background satisfies 1≤a≤1.001, 0<ℋ≤10⁻⁶, ρ_r/(M²E²)≤3×10⁻¹², F/ρ_r<10⁻⁸⁵ and F/(M²E²)<10⁻⁹⁷. Direct substitution gives the last ratio about 6.1×10⁻¹⁰⁰. Initially B,L,j vanish and ‖δ‖≤10⁻⁷⁹ by compensation.

## Bootstrap

Assume ‖B‖,‖L‖≤10⁻⁵⁶ and ‖δ‖,‖j‖≤10⁻⁵¹. In these variables the leading equations with controlled remainders are

    B′=2L+2BL,
    T′+2ℋT=−ρ_r δ/(M²E²)+r_T,
    δ′=−4T/3−div j/a+r_δ,      j′=−grad δ/(3a)+r_j,
    div L−grad T= −aρ_r j/(M²E²)+r_m,
    L_TT′+3ℋL_TT=−k² B_TT/(2a²)+r_g.

Use minus for the momentum equation with the J convention above. Divergence contracts the first index, and TT projects the symmetric part orthogonally to the wave vector and removes its transverse trace. The first trace equation is normal Raychaudhuri. The last equation uses mixed spatial Einstein evolution and projects out all scalar pressure and spatial trace terms. The linear spatial Ricci TT term is k²B_TT/(2a²). The Euler equations use normal energy and covariant momentum, so the homogeneous pressure has zero spatial covariant derivative even in the perturbed metric.

For clarity all five remainders have norm below 10⁻⁸⁸. Here are sufficient bounds to check this coarse allowance. G⁻¹=I−B+B²−B³, its perturbation is below 2×10⁻⁵⁶ and the spatial Christoffel norm below 10⁻⁵⁴ by the three-term formula. Removing the linear part leaves below 10⁻¹⁰⁹ in the connection and 10⁻¹⁰⁵ in mixed spatial Ricci by differentiating once, adding the two connection products and raising the index. The radiation anisotropy is the trace-free part of (G⁻¹j)⊗j/(1+δ+p_r/ρ_r), below 10⁻¹⁰⁰ since the denominator starts at 4/3 and p_r/ρ_r=(1+δ)/3+O(j²) by the perfect-fluid trace. In the Taylor algebra the inverse through degree one suffices for this product. After the linear terms the energy equation contains 4δT/3, tr(LΠ) and the difference between covariant and flat divergence of j with its index raised. Momentum contains Tj and the covariant divergence of Π. Each is below 10⁻⁹⁷ by these bounds. The geometric equations retain tr(L²), TL, connection times L, the nonlinear Ricci remainder, radiation anisotropy times ρ_r/(M²E²), or dark stress times 1/(M²E²). Even ten times the latter is below 10⁻⁸⁹. This also controls the dark momentum in the constraint.

The damped trace estimate gives ‖T‖<2×10⁻⁶¹. Radiation propagation is skew in (δ,√3 j) per Fourier mode, so each radiation norm is below 2×10⁻⁵⁹ by integration. The TT pair (k B_TT/(2a), L_TT) has skew off-diagonal terms and nonpositive diagonal terms, hence ‖L_TT‖<10⁻⁸⁵. The momentum constraint now controls the longitudinal row. In an axis along k, the first row differs from (T,0,0) by less than 10⁻⁶⁹, since k≥1. The opposite column follows from symmetry of GL to error below 2×10⁻¹¹¹. The transverse trace is T−L₁₁. Thus ‖L‖<10⁻⁶⁰ and ‖B‖<2×10⁻⁵⁸ by integration. These strict improvements close the bootstrap wherever the dark bound holds. No grid or large-box limit enters.

**Judgments.** Conditional draft pending review. These estimates bound the mixed metric and radiation variations under a specified dark input. They do not bound independent incident radiation modes. The same argument applies to canonical matter with the same stress budget. There is no thermal likelihood, scattering cutoff, empirical preference or explanation of the preparation.
