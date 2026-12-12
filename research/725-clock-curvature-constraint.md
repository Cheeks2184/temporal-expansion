# 725 · Independent scalar curvature on the tilted initial leaf

**LV2/P1 and P2.** [Protocol f5d03bf](../predictions/clock-quartet-curvature.md). Use the notation, units and matter of [721](721-clock-quartet-geometry.md). The initial metric and second fundamental form of the clock graph now come from the auxiliary spacetime t²(−dt²+G★), with the common Hᵢ⁻² understood. Only the induced data and initial coordinate jet use this prescription. Compare [Harada et al.](https://arxiv.org/abs/1503.03934) on long-wavelength initial conditions. The following constraint calculation retains spatial derivatives exactly.

## Seed and probability

With the [593](593-clock-offset-box.md) curvature spectrum set

    G★=exp γ,    γ_ij=2δ_ij ζ−6∂_i∂_j Δ⁻¹ζ.

The mean-zero inverse uses the periodic Euclidean Laplacian. The second term is a spatial gauge transformation at linear order. The intrinsic scalar curvature of G★ is −4Δζ to first order, and det G★=1 exactly. This separates the scalar spatial curvature from a coordinate density in the winding. The exponential is an input beyond linear order. This sign convention uses +2ζ in the conformal spatial perturbation. The graph's intrinsic metric additionally includes the factor T² and the tilt subtraction v⊗v. We supply no independent shear in the t frame.

Write σ≤5.376·10⁻⁵ for the curvature rms. In a diagonal component the variance multiplier is 4 times the shell average of (1−3n_i²)² for wave direction n. Permutation symmetry and n_i⁴≤n_i² bound it by 8. Off diagonal, the six ordered n_i² n_j² sum to at most 2/3, giving multiplier at most 4. Thus the spatial suprema obey

    max |γ_ij|≤.00125,    |ζ|≤.00045

except on a set of probability below .00010. Indeed use [715](715-clock-quartet-nonlinear.md)'s 1024³ grid, continuum factor .985 and Gaussian union bound, paying 12·1024³ exp[−(.985·.00125)²/(16σ²)] for the six entries and 2·1024³ exp[−(.985·.00045)²/(2σ²)] for ζ. Including both clock fields gives joint success above .99989.

Use the initial radius .40/κ of [722](722-clock-quartet-coupled.md), κ=7·10⁻⁶. Repeated Bernstein gives component norms below .00187 for γ and .000672 for ζ, with each extra derivative costing κ on these seeds. Hence G★−I and G★⁻¹−I have entry norms below .00189 by the matrix exponential, paying three per contraction. The first two derivatives of G★ cost less than .00190 κ and .00191 κ² by differentiating the series. In particular each Christoffel component costs below .00287 κ and each first derivative below .00292 κ² by differentiating the inverse. Consequently Ricci entries cost below .018 κ² and the scalar below .055 κ², using six derivative terms, eighteen products and inverse row sum below 1.006.

## Exact radiation reset

At s=1 use G=G★, L=0 and C_i=T∂_iG★/2. Directly from the conformal metric, the auxiliary Einstein tensor in radiation units has energy 1+e★, zero momentum and stress G★/3+S★, with

    e★=T² R★/6,    S★=T²(Ric★−R★G★/2)/3.

Contract the difference of stress and this tensor with the graph normal. Put l=G★⁻¹v. The exact constraints reduce to

    δ=e★−e+(j+J_d)·l,
    j=−J_d+[δG★/3+Π+S−S★] l.

The winding still fixes p by 721 with J=1. Charge uses the actual m=v·l before solving for radiation. With ‖T²‖<1.02, ‖v‖<10⁻⁷, the curvature terms have entry norms below .010 κ² and .016 κ² respectively. The normalized dark components remain below 3·10⁻³⁶. In the ball max(‖δ‖,‖j‖)≤.011 κ² the inverse enthalpy costs below one, the anisotropy costs below 10⁻²³ and its derivative below 10⁻¹⁰ by the formula in 721. Thus the right hand side maps the ball into itself with Lipschitz factor below .00001. The resulting positive radiation has timelike velocity. This procedure fixes its density and momentum, without an independent entropy condition.

## Evolution with a constraint added

To remove the large algebraic radiation source in 722 add G times one sixth of

    ℋ=t²R+4θ+θ²−tr(A²)−6(δ+e)

to ∂₀L in 721. This is the Hamiltonian constraint in H_b² units. The ADM source becomes

    2LA−(1+θ)L−θG/3+[θ²−tr(A²)]G/6
    −t²(Ric−RG/6)+3Π+3S+(e−3 tr_G S)G/2.

For verification let E_ab be the Einstein residual in H_b² units. Its normal energy ε is ℋ/2. The spatial trace-reversed residual is now εG/3, since the spatial Ricci tensor of spacetime contains +∂₀L in these units. Taking the trace gives spatial residual stress εG/3 as well. With the momentum convention of 721 the graph constraints imply ε=J_res·l and J_res=εv/3, hence zero. Conservation and Bianchi give the linear homogeneous subsidiary system with principal rows ∂₀ε+div J_res and ∂₀J_res+grad ε/3 in a local orthonormal frame. Weighting the latter by three symmetrizes it and the graph time matrix is positive for m<1. This propagates the constraints once auxiliary compatibility holds. See [Frittelli](https://www.andrew.cmu.edu/user/rgomez/preprints/prd55.5992.1997.pdf) for the dependence of the subsidiary system on constraint additions. The change introduces no physical sound speed or parameter.

In weighted components ((G−I)/2,L,4.25C,δ/4,j/4) at the flat radiation origin without dark forcing the algebraic rows are L, −L−tr(L)I/3, 4.25C, −tr(L)/3 and zero. The absolute row norm is at most two, the logarithmic row norm at most one. The principal row cost is at most max(18/4.25,4.25,3)=4.25 from 722's twelve Ricci terms plus 36/6 for the trace. These meet the registered origin tests. The reduction applies in the analytic class and supplies no general smooth hyperbolicity theorem.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-curvature-constraint.md). Both GR with the same scalar stress and the compact theory admit the same constraint data. Flat ΛCDM requires no rolling ensemble and can take the same curvature construction with the vacuum stress substituted. The new independent curvature realization uses an existing normalization but the nonlinear metric prescription, zero shear and correlated radiation reset remain assumptions. No empirical parity, predictive gain or explanatory saving follows. Finite duration requires a bound on deviations from the static seed.
