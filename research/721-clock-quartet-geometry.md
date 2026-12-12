# 721 · Initial geometry and the tilted Einstein system

**LV2/P1 and P2.** [Protocol 53d9587](../predictions/clock-quartet-geometry.md). Keep [720](720-clock-quartet-finite-roll.md)'s graph notation and constants. Add Einstein gravity with reduced mass M and a perfect radiation fluid. Use the [ADM equations](https://arxiv.org/abs/gr-qc/0703035) in a chart with zero shift and time-only lapse, now with Cauchy data on a tilted graph. Separate the coordinate unit normal n to t slices from the clock normal. In units of Hᵢ⁻¹ use

    ds_metric²=t²(−dt²+G_ij dXⁱdXʲ),   ∂₀=t∂_t,   ∂̄_i=t∂_i at fixed t,
    L=∂₀G/2,   C_i=∂̄_i G/2,   A=G⁻¹L,   θ=tr A,   H_b=Hᵢ/t².

The physical expansion tensor mixed in these coordinates is H_b(I+A). All matter variables below refer to n, with spatial components in the frame Hᵢ∂_i/t, whose metric is G. Divide stresses by ρ_b=3M²H_b². Write E=1+δ and j_i for radiation energy and momentum (minus the mixed normal-spatial contraction with both indices down). Its stress is EG/3+Π. If w denotes radiation rest pressure in these units then

    w=(√(4E²−3j²)−E)/3,   Π=(j⊗j−G j²/3)/(E+w),    j²=j·G⁻¹j.

This is obtained by eliminating the velocity j raised and divided by E+w. Write e,J_d,S for the normalized dark energy, momentum and stress. With l=G⁻¹v, m=v·l and h=ψ_s Hᵢ/(tp), one has

    U²=h²(1−m),    (e,J_d,S)=V/(ρ_b c) · (c²+h², h²v, h²v⊗v−c²G).

In particular the small dark pressure cannot simply be omitted from the tilted momentum constraint.

## Geometry and radiation

Before changing time coordinates the evolution equations are

    ∂₀G=2L,   ∂₀C_i=C_i+∂̄_i L,
    ∂₀L=2LA−(1+θ)L−θG−t²Ric[G]+δG+3Π+3[S+(e−tr_G S)G/2],
    ∂₀δ=−4Eθ/3−tr(A G⁻¹Π)−t div_G j,
    ∂₀j_i=−θ j_i−∂̄_i δ/3−t D_j Πʲ_i.

Here D_j is the G connection at fixed t, with the usual trace in the divergence. These follow from K=−H_b(I+A), ∂₀H_b=−2H_b and ∂₀ρ_b=−4ρ_b. In Ricci and the fluid equations replace all first spatial derivatives of G by 2C_i/t and use the symmetric Ricci expression for second derivatives. For example its linear part times t² is Σ_k(∂̄_k C_i,kj+∂̄_k C_j,ki−∂̄_k C_k,ij−∂̄_i C_j,kk), symmetrizing i,j. At G=I and vanishing perturbations the ordinary radiation term cancels the background expansion. A finite dark density still sources the evolution.

Collect these variables in Z. Write the system as ∂₀Z=F+Σ A_i ∂̄_i Z. For the shift to clock leaves the spatial derivative at fixed s will be written ∂_i. The graph system is

    (I+Σ v_i A_i) Z_N = (p/Y)F + sp Σ A_i ∂_i Z.

Indeed ∂₀=(Y/p)∂_N and ∂̄_i=sY∂_i−v_i∂₀. This first-order reduction is for analytic continuation. No smooth-data hyperbolicity assertion about this gauge is required.

## Clock equation

Let J=√det G. Exact normalized winding and charge use

    B=J Y⁴p c√(1+X),   p=Y⁻⁴√[(B²/J²+X Y⁶(1−m))/(1+X)],
    P=J²Y⁶(1−m)/B,   B/c²=B+XP,    V=ρ⋆/(1+X⟨P⟩).

The metric determinant multiplies both original currents. Inverting as in 720 gives

    P_N+6P+s div(J²Y⁶ p l/B)=λ(B+XP),   λ=−(ln V)_N/X.

Here div is coordinate divergence with the density inside. Use D_N=5(Y⁴p−1−D), v_N=s∇p and

    b_N=B[2J_N/J+6p/Y−m_N/(1−m)+s div(J²Y⁶ p l/B)/P]−λ(B²/P+XB).

Take the mean of the first term divided by the mean of the last coefficient to determine λ. This preserves ⟨B⟩=1 and integration of the flux equation fixes λ consistently with charge. Use G_N=2pL/Y, m_N=2l·v_N−l·G_N l, s∂_iY=v_i and s∂_iG=2(C_i+v_i L)/Y when expanding all spatial products. Thus the clock sees geometry without spatial derivatives of Z in these expanded equations. The gradient constraints must be propagated to use this reduction.

## Compensated data

Use the same D,b,v as 720 on s=1 and set G=I,L=C=0 there. These data are the first geometric jet induced by the graph in exact radiation FLRW. The Hamiltonian and momentum constraints require precisely that the change in total stress annihilate its graph normal proportional to n+vⁱHᵢ∂_i/t. Thus solve

    δ=−e+(j+J_d)·v,    j=−J_d+(δI/3+Π+S)v.

This is a local change of ordinary radiation, after the charge has fixed V. It need not preserve radiation entropy between preparations. For the analytic norm of 717 with initial radius .40/(7×10⁻⁶), d₀,b₀≤.024 exp(.40)<.036 and v₀<10⁻⁷ by the initial bandwidth. With ρ⋆=2.72×10⁻¹¹ eV⁴ and the registered M,Hᵢ, the ratio ρ⋆/(3M²Hᵢ²)<8.1×10⁻³⁷. Each dark component norm is below 2×10⁻³⁶ by the formulas above. In the componentwise ball of radius 10⁻³⁴ the inverse enthalpy norm is below one, Π is quadratic and its derivative norm is below 10⁻³¹. The right sides contract with factor below .001 and map the ball inside itself. This supplies positive timelike perfect radiation and both exact constraints. The probability of the required initial event is above .999996 as in 715.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-geometry.md). The background metric is now dynamical. This construction alone gives no duration. The radiation reset is a special choice tied to the dark realization. It excludes independent primordial curvature from this test. A scalar with the same stress on the graph permits the same compensation, while pure radiation admits the reference geometry without it. No observational comparison, predictive advantage or independent mechanism for initial conditions follows.
