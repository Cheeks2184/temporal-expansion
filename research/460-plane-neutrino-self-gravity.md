# 460. A source-error bound including nonlinear planar neutrino self-gravity

**LV2/P2 and LV3/O1.** On the [registered plane-force histories](../predictions/neutrino-plane-self-gravity.md), the first two neutrino source harmonics remain within 0.058% of the applied fundamental field in *error against the external-only linear response*, even after including the full periodic planar neutrino self-force. This bound uses the nonrelativistic rest density and a uniform free spatial distribution. It does not require a bound on the evolved density contrast or exclude stream crossing. The external field is prescribed from the original metric history, which includes contributions from several species. Adding this test population's force does not implement a self-consistent replacement of those species in CLASS. [External-force calculation](459-neutrino-plane-force.md) · [One-dimensional periodic Vlasov–Poisson stability](https://arxiv.org/abs/1309.2531) · [Cosmological higher-order neutrino response](https://arxiv.org/abs/1412.2764)

## Uniform displacement and force

Use angle X=kx and superconformal time τ of note 459. The unperturbed angle X⁰ is uniform on the circle at each time because the initial spatial distribution is uniform independently of velocity. Take the same initial phase-space points for the free and full flows. For any characteristic solution, let B bound the absolute displacement away from the *unwrapped* free trajectory. The mean-zero periodic self-acceleration obeys ∂ₓₐ Fν=−cν δν, where xₐ is the angle and cν=(3/2)a⁴ρ̃ν,rest. This follows directly by changing the planar Poisson equation and particle acceleration to X and τ.

Transport the uniform free positions to their actual positions along the oriented displacements at that time. The signed crossing flux J across a given angle is the positive mass that crosses in the positive direction minus that crossing in the negative direction, in units of the uniform mass per radian. In distributional form ∂ₓₐJ=−δν. Each positive crossing is bounded by what the uniform free population would contribute if *all* particles moved +B, which gives flux B even counting full windings. The same bound holds on the negative side. Thus |J|≤B. Subtracting the spatial mean yields |Fν|≤2cνB. This argument integrates over streams and allows signed displacements of arbitrary correlations with velocity. It applies to ordinary smooth distributions and any characteristic solution for which the cumulative force is defined with a representative between its two limiting values at an atom.

Write P=A|F(τ)| for the absolute applied acceleration and its spatial Lipschitz bound (the imposed profile is sinusoidal). By the integral equation for trajectories, the nonnegative solution B″=P+2cνB with zero initial data majorizes the full displacement. Indeed the Volterra kernel has nonnegative coefficients, so iterating the comparison, or applying Gronwall on a finite interval, gives the bound. Let X¹ be the first displacement found by integrating the signed applied acceleration on X⁰. Then |X−X⁰−X¹| is bounded by C with C″=(P+2cν)B and zero initial data. The first term P B is the error from applying the external force at a displaced position. The second includes the entire self-force, including its linear feedback.

For the normalized cosine or complex Fourier density harmonic with coefficient convention 2⟨exp(inX)⟩, Taylor expansion about X⁰ gives

    |δν,n(full)−δν,n(external linear)| ≤ 2nC+n²B².

For example the linear term vanishes for n=2 on this homogeneous preparation. Multiplication by (3/2)a²ρ̃ν,rest/|A W₁| converts each bound to a fraction of the applied fundamental field. The initial velocity law need not be thermal for the inequality, provided the same law is used for the linear comparator, with the prescribed background, rest density and nonrelativistic equations. The physical Fermi–Dirac example uses the normalized distribution in note 459.

## Finite histories and numerical allowance

On each equal superconformal-time interval use the upper scale factor from its right endpoint. Bound the absolute cubic W₁ in ln a from both endpoints and all interior stationary points. Then P≤A a_max² max|W₁| and 2cν≤3ρ̃ν,rest,f a_f³ a_max. Solve the constant-upper-coefficient B,C equations on each interval with the incoming upper values and slopes. The positive Taylor series used for the hyperbolic functions are evaluated with a geometric upper bound on the remainder. This gives a comparison for the prescribed interpolated force and time map. Evaluations of the input spline and background and the arithmetic use floating point; this is a computational check, not interval-certified cosmological data.

| Largest upper bound over k=0.02 and 0.1/Mpc, A=0.1 and 0.2 | Fundamental source error | Second-harmonic source error |
| --- | ---: | ---: |
| Flat ΛCDM, 64 intervals | 0.01701% | 0.05741% |
| Fixed κ=2, 64 intervals | 0.01694% | 0.05716% |
| Flat ΛCDM, 1024 intervals | 0.01644% | 0.05547% |
| Fixed κ=2, 1024 intervals | 0.01636% | 0.05523% |

The displayed endpoints round upward. All three nested partitions (64, 256, 1024) pass the 0.25% screen at every registered input. The finest upper displacement never exceeds 0.07024 radians. These upper limits can exceed the actual deflection errors. They are normalized to the applied fundamental at z=0.25 and cannot be compared directly to an observed second harmonic or a projected galaxy band. [All eight bound pairs](../data/neutrino-plane-self-gravity.csv) · [Reproducible calculation](../experiments/neutrino_plane_self_gravity.py)

**Judgments.** Conditional analytic bound and computed transfer, supporting corollary, pending independent scientific challenge. The local source budget passes for the specified plane histories in both fits. Realistic initial neutrino perturbations, backreaction on cold trajectories, general three-dimensional tidal fields, and the calibrated nonlinear tracer and lensing kernels remain open. In three dimensions a gravitational field is not determined by the mass crossing a point on a circle. No absolute survey adequacy or predictive superiority follows. Equal-input GR gives the same Vlasov–Poisson response. No explanatory input is removed. Next propagate a supplied incoming neutrino phase-space wave or bound coupled cold displacements with a controlled density or tidal norm.
