# 717 · A finite-amplitude clock with the compact constraint active

**LV2/P1 and P2.** [Protocol a383d60](../predictions/clock-quartet-graph.md). Work in [716](716-clock-quartet-winding.md)'s leading system on prescribed ideal radiation. The clock leaves, rather than constant radiation-time slices, are the Cauchy surfaces. The change of preparation at second and higher order is part of the result. For the underlying multiplier see [Nesterov](https://arxiv.org/abs/2505.13548) and for the analytic method compare [608](608-clock-boost-development.md).

## Inverse equation

Use z=s⁵, t=T(s,X), N=ln s, p=T_s and v=∇T. Introduce

    Y=T/s=(1+D)^(1/5),   B=1+b=Y⁴p,   L=B²Y⁻⁶/(1−|v|²),   R=LB.

Thus ⟨B⟩=1 is winding. Write 5A_z/s=6+ℓ. In the coordinates of 716, at fixed t the spatial derivative is ∇−(v/p)∂_s and ∂_t=p⁻¹∂_s. Substitution into the field equation gives

    p_N=4p+[2p²/Y+s(p² div v−2p v·∇p)−(6+ℓ)Y²p³]/(1−|v|²).

Using s∇p= sY⁻⁴∇b−4Bv/(1+D) then gives the following closed evolution.

    D_N = 5(b−D)
    v_N = −4Bv/(1+D)+sY⁻⁴∇b
    b_N = −6b+1.2D+J+sP−ℓR
    J = L[6(Y−B)+4Y|v|²]+6b−1.2D
    P = Y⁻⁴[B² div v−2B v·∇b]/(1−|v|²)
    ℓ = ⟨J+sP⟩/⟨R⟩.

Both mean perturbations remain zero from zero initial means. The difference v−∇T obeys the homogeneous equation with coefficient −4B/(1+D). The flux identity in 716 recovers the required A with its additive constant fixed by the initial charge flux, so the system has not fitted a free time function. At zero perturbation A=s⁶. At first order ℓ vanishes, leaving the usual linear equation. The mean projection retains products of opposite momenta at finite amplitude.

## Initial preparation and analytic bound

Set D=−d and b=−u at s=1 for the [715](715-clock-quartet-nonlinear.md) samples and v=∇Y. These are exactly zero-mean D,b and give the prescribed first-order perturbations by inversion. No higher corrections are added in these graph coordinates. On the event in 715 each initial scalar sup norm is below .024. For a scalar or vector use

    ‖f‖_λ = Σ_{j≥0} λʲ/j! max_{i₁,…,iⱼ,component} sup |∂_{i₁}…∂_{iⱼ} f_component|.

This component maximum is submultiplicative for scalar products with a scalar factor. Dot products pay three. Each coordinate derivative costs at most ∂_λ of the norm. Use λ=.30/κ−3.5(s−1), κ=7×10⁻⁶, so λ>7800 through s=10000. Write d₀,b₀,v₀ for the three norms of D,b,v and M=b₀+3v₀. Initial scalar norms are at most .024 exp(.30) by repeated Bernstein, with each gradient norm at most κ times that. Thus initially d₀,M<.033, including the factor (1−d₀)^(−.8)/5 for ∇Y.

Bootstrap d₀,M≤a=.038 and write V=a/3. Absolute binomial series give

    l=(1+a)²(1−a)^(−1.2)/(1−3V²)<1.130,   r=(1+a)l<1.173,
    ‖L−1‖≤l−1,    ‖R−1‖≤r−1,    y=1−(1−a)^.2<.007719.

The map f↦f−R⟨f⟩/⟨R⟩ has norm at most F=1+r/(2−r)<2.417. In particular

    F‖J‖ ≤ F[(l−1)(6b₀+1.2a)+l(6(y−.2a)+12(1+y)V²)]
         ≤ 1.88 b₀ + .022.

For the undifferentiated remainder in 3v_N beyond damping, the cost is at most 8a/(1−a) times 3v₀, below .317 times 3v₀. The spatial terms of M_N together cost at most 3.30 s ∂_λ M. Indeed the coefficients of s ∂_λ b₀ and s ∂_λ(3v₀) are bounded respectively by

    (1−a)^(−.8)[3+6F(1+a)V/(1−3V²)],     F(1−a)^(−.8)(1+a)²/(1−3V²).

These are below 3.30 and 2.74. The radius derivative −3.5s absorbs both. Retaining the linear damping separately therefore gives

    D⁺M ≤ −3.68 M +1.2a+.022,      D⁺d₀ ≤ 5(M−d₀).

The first right side is strictly negative at M=a. The second norm follows by integration. Neither bound requires discarding the mean feedback or assuming the evolved field stays band limited.

## Existence and coverage

For a direct approximation replace derivatives in P and in the b gradient of v_N by symmetric translation differences with step ε>0, leaving the local coefficients and average projection unchanged. They are bounded operators at fixed radius and satisfy the same derivative estimate by integrating translations. The approximate v need not equal the graph gradient. Its equation and the norm proof used it as an independent variable. Each approximant is a locally Lipschitz ODE in the analytic norm while denominators stay separated. One may start at a slightly larger radius and continue at the shrinking radii by the above bound. In detail, for fixed ε the ODE lifespan from bounded data in these balls has a positive lower bound independent of the current radius on the finite s interval, since the difference cost is at most 1/ε. On each step restriction to a strictly smaller radius justifies termwise upper derivatives. Restart at the current radius before the step expires. This gives the uniform estimates through the endpoint.

The residual positive radius bounds every spatial derivative uniformly, and the equations bound one time derivative at every spatial order. Compactness and diagonal extraction now pass to the classical equations including all averages. The compatibility equation recovers v=∇T. Uniqueness among such analytic solutions follows by subtracting equations at a smaller radius. Coefficient differences there cost a finite constant times the difference norm since the other solution's first derivatives are bounded with the radius reserve. Derivatives on the difference cost a finite constant times the radius derivative of its norm, including in the average. Decrease the smaller radius at that speed and apply Gronwall, restarting from equality on successive short intervals.

We have p>0 and |v|≤√3 V<.022. The level graphs are spacelike, and the relative departure |z/t⁵−1|≤a/(1−a)<.040 on the entire covered slab, with probability above .999996. It includes all constant times from (1+a)^.2 to 10000(1−a)^.2. It need not include the complete constant-time endpoint slices.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-graph.md). This supplies a nonlinear example for the limiting constrained material with early classical growth-band amplitudes. The fixed radiation geometry, shell, graph data and statistical interpretation are supplied. Unlike [715](715-clock-quartet-nonlinear.md), the level source is determined by the spatial constraint. A local scalar given that resulting function reproduces the trajectory. No tested observation, predictive preference or independent origin of the scales follows. Finite rolling corrections, gravitational and plasma feedback and the validity of the classical ensemble for a quantum state remain open.
