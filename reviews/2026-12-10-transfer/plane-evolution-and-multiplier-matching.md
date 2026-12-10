# Independent review of plane evolution and multiplier matching

Examined revision `f4413143cbe2e92712affa549d93c56e4382b7c5` with GPT-6.2 Astra at high reasoning effort. The decisions concern LV2/P2 and LV2/P4. I tested whether changing numerical variables or extracting the tide from another curvature component breaks the packet result, and whether eliminating the multiplier first removes the matching signal.

| Note | Disposition | Relevance and novelty |
| --- | --- | --- |
| [415](../../research/415-plane-packet-evolution.md) | Accept the registered, sampled trajectory as **computed** and the sufficient Jacobian criterion as **proved-math under its smoothness and expansion hypotheses**. The 256-point independent replay agrees within 2.1×10⁻⁷ on all seven registered extrema across 65 outputs. | Supporting for P2. The packet and its fixed-winding cross-check are a specific new computation. The plane Einstein and radiation equations are established. The maximum estimate is a corollary of the global response. |
| [416](../../research/416-multiplier-matching.md) | Accept **proved-math, conditional** for a proper-volume potential added to the fixed-charge action. The finite positive-coupling budget and first-order failure of two-scale closure survive elimination of the multiplier. Generation or protection of its coefficient in the base quantum theory is **open**. | Supporting for P4. The independent shape and budget are model-specific corollaries of the charge Hamiltonian. They do not establish a quantum instability. |

## Plane geometry and stresses

Write the spatial metric as dl² + bₚ²(dy²+dz²) on each leaf, dl = aₚ dx, aₚ = exp L, bₚ = exp B, D = ∂l and q = D ln bₚ. The spatial sectional curvatures are −(Dq+q²) in either longitudinal plane and −q² in the transverse plane. Their contractions give the quoted spatial Ricci tensor. With Kⁱⱼ = −diag(U,V,V), θ = U+2V, the Hamiltonian constraint is (³R + θ² − U² − 2V²)/2 = E+ρ. The divergence of Kⁱⱼ−δⁱⱼK gives J = 2[DV+q(V−U)] in the orthonormal frame. These signs assume positive J is momentum in the increasing x direction and M²=1. Initially q=0, 2UV+V²=3H₀² and J=2∂xV, including its sign. The profile is a periodic derivative with zero mean.

In the evolution equation for mixed Kⁱⱼ the time derivative of the inverse spatial metric cancels the covariant equation's quadratic matrix term. Writing Hᵢ = (U,V,V), each diagonal expansion then obeys

    ∂t Hᵢ = Hessⁱᵢ N + N[−³Rⁱᵢ − θHᵢ + Sᵢ + (ρ−p)/2],

where Sᵢ is the radiation stress alone. The Hessian entries are D²N and q DN. The common dark term follows from its isotropic pressure, and the radiation has zero trace. I recover both mixed evolution equations without using either Einstein constraint in this step.

For rest-frame pressure r>0, E = 4rγ²−r, J = 4rγ²v and Sₓ = Jv+r. Solving gives v=J/(E+r) and r=(E²−J²)/(√(4E²−3J²)+E). The other root is unphysical. On E>|J| one has |v|<1 and Sₓ+2r=E. Let ν=aₚbₚ². The normal energy projection and covariant x momentum balance give

    ∂t(ν E) + ∂x(bₚ² N J) = −ν[N(USₓ+2Vr)+J DN],
    ∂t(ν aₚ J) + ∂x(ν N Sₓ) = ν[N(Sₓ∂xL+2r∂xB)−E∂xN].

Expanding the first flux produces the second factor of J DN. Dividing the second equation by νaₚ gives the (θ+U)J dilution and the (E+Sₓ)DN acceleration term. The model assumes collisional ideal radiation permitting a local isotropic rest stress, smooth flow and one common matter metric.

On connected regular slices λ is spatially constant. Since ρ+p=Aρ/N² and ρ=−λN/(b²s), dark energy conservation implies ∂t ln s=N²k/A+Nθ, where k=∂t ln|λ|. Differentiating W=∫s dV gives k=−2A∫sNθ dV/∫sN² dV. The sign, both factors of N, and the weighting follow from ∂t dV=Nθ dV. Differentiating D₀=∫(N²/s)dV gives D₀′+kD₀=(b²/A)∫s(N²k+2ANθ)dV=0. Thus λ=−b²Q/D₀ obeys the same logarithmic evolution and preserves the fixed charge. The spatial Euler equation follows from Dp=−(ρ+p)D ln N. This test uses the whole compact slice and its supplied sector. An imposed universal λ history would miss this feedback.

For the electric Weyl tensor measured by the clock normal, the trace-free spatial Gauss equation gives [³Rⁱⱼ+K Kⁱⱼ−KⁱₖKᵏⱼ−Sⁱⱼ/2]ᵀᶠ. Subtracting the transverse eigenvalue from the longitudinal eigenvalue gives −Dq+V(U−V)−(Sₓ−r)/2. An independent extraction uses the spacetime transverse sectional curvature V²−q². Subtract its Ricci traces to get C_yzyz = V²−q²−r−ρ/3 in an orthonormal frame. Tracelessness and plane symmetry give the same eigenvalue difference as −3C_yzyz/2. The two expressions differ by half the Hamiltonian residual in magnitude off the constraint surface. In isotropic homogeneous evolution both tides vanish, s=1/ν, ρ=2/√(1+ν²), E=3ν^(−4/3) and U=V=+√[(E+ρ)/3]. The replay checks the expanding root.

## Independent computation and failed control

The [review solver](plane_evolution_review.py) evolves aₚ, bₚ, θ, U−V, νs, νE and νaₚJ. It differentiates Fourier modes on the periodic grid, uses the conservative radiation equations above, and reads the physical tide from C_yzyz. It shares the prescribed initial state, clock gauge and periodic domain with the author. There is no filtering, constraint projection or observational input. The nonlinear spectral products are collocated and the replay is limited to this smooth test. The source replay's maximum Hamiltonian, momentum and winding residuals fall within the published table's rounded upper bounds.

| Points | Independent maximum Hamiltonian / H₀² | Maximum momentum / H₀² | Maximum homogeneous relative error | Largest difference from author across seven extrema and 65 times |
| ---: | ---: | ---: | ---: | ---: |
| 64 | 1.25×10⁻⁹ | 7.33×10⁻¹⁰ | 3.56×10⁻¹⁰ | 5.16×10⁻⁵ |
| 128 | 7.81×10⁻¹¹ | 4.60×10⁻¹¹ | 2.20×10⁻¹¹ | 3.29×10⁻⁶ |
| 256 | 1.23×10⁻¹¹ | 1.09×10⁻¹¹ | 1.37×10⁻¹² | 2.07×10⁻⁷ |

The maximum independent winding drift is 2.23×10⁻¹⁶. At 256 points the final 1/s range is [4.48605893,4.57671423], ν is [4.52117141,4.56803329], N is [1.02359225,1.02454386], peak |J|/E is 0.00898338 and the tide ranges from −0.00412334 to +0.00412858 in H₀² units. The largest discrepancy between the two tidal extractions on this replay is 6.11×10⁻¹². Agreement concerns coordinate-grid extrema at the registered clock outputs. A common proper-time endpoint, a continuum supremum and a first shock time would require additional work.

**Failed substitution.** Evolving θ directly by normal Raychaudhuri, with the shear equation fixed, agrees on exact Einstein data. It crosses the 10⁻⁴ Hamiltonian tolerance at output 30 of 0–64 on the 256-point independent grid. Peak normalized Hamiltonian and momentum residuals reach about 291 and 190. The 64- and 128-point versions pass that threshold. Let C and M denote the signed Hamiltonian and momentum residuals in note 415. The mixed ADM trace gives θ_t = (Raychaudhuri RHS) − 2NC. Omitting −2NC adds 2NC/3 to V_t. In a frozen normal orthonormal frame the standard principal constraint equations are C_t ≃ −NDM and M_t ≃ −NDC. The substitution changes the second sign and coefficient to M_t ≃ +(N/3)DC. A Fourier error can therefore grow at rate N|k|/√3. The independent replay retains the standard mixed trace, and the switch `--raychaudhuri-only` preserves the failed comparison. This diagnoses a continuum propagation problem for errors away from the constraint surface in that alternative evolution. It gives no physical growing mode of the exact packet. Constraint propagation depends on the chosen off-constraint extension, as Frittelli demonstrated. [Frittelli, *Note on the propagation of the constraints in standard 3+1 general relativity*](https://doi.org/10.1103/PhysRevD.55.5992)

**Jacobian criterion.** Let m be the average of θ/N in the positive measure sN²dV. At every maximizer of s, the lapse attains Nmax, m≥θmin/Nmax for θmin≥0, and ∂t ln s≤Nmax(θmax−2θmin). The upper Dini derivative of the spatial maximum obeys the same bound on compact smooth slices even at multiple maximizers. Leafwise pinching therefore makes Nmax nonincreasing. Since m≤θmax/√A, integration along normal coordinates gives s≥smin(0)exp[−2Nmax(0)²∫θmax dt/√A]. Positive smooth initial s on a compact leaf supplies the initial two-sided bounds. The metric volume follows by integrating Nθ. On the independent 256-point packet the sampled expansion stayed positive and θmax/θmin peaked at 1.03142 rounded upward. Point samples cannot prove the hypothesis at intervening points and times. A smooth homogeneous contracting solution over a short regular interval already shows that pinching with nonnegative expansion is only sufficient. Control of a volume determinant leaves shear, spatial derivatives, the smooth existence interval and individual metric eigenvalues as further continuation conditions. Moving between periodic normal coordinates and spatial labels requires a regular oriented map. A volume per unit label differs from the metric volume of a fixed coordinate cell.

Plane relativistic hydrodynamics, covariant material reduction and the possibility of spatially nonlocal generalized unimodular descriptions are prior art. The cited sources do not provide this particular registered compensated packet. The regularity estimate uses elementary maximum inequalities once winding is imposed. [Anninos](https://doi.org/10.1103/PhysRevD.58.064010) · [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) · [Nesterov](https://arxiv.org/abs/2505.13548v1)

## Fixed charge and the multiplier

At fixed V,W and clock velocity v in matter proper time, write F(v)=√(1−Av²)/b−Wv/V. The homogeneous Lagrangian per unit volume is λF−gλ². Then Q=VλF′. With Q>0, λ<0 and Q+λW>0 the increasing clock has 0<v<1/√A. Its fixed-charge Hamiltonian is H₀+Vgλ² with H₀=√[(Q+λW)²/A+λ²V²/b²]. This includes the winding contribution to Q and the clock endpoint Legendre term. In particular the quantity held fixed is the physical conserved charge, not a clock speed.

H₀″=Q²V²/(Ab²H₀³)>0 follows from the squared area spanned by the two-vector inside the norm and its constant derivative. On (−Q/W,0), the full slope changes from negative to positive at the endpoints for g≥0. Its unique root obeys λ₀≤λ_g<0 with strict first inequality for g>0. The tree root is −q y², q=Q/W and y=[1+AV²/(b²W²)]^(−1/2). Its density is Q y/(bW). For a smooth U and small ε, the positive Hessian yields a local stationary branch at every finite V>0. Its envelope derivative is U(−q y²). Uniform validity extending to V=0 or ∞ would require additional estimates.

Independently, eliminate λ at g>0 first. The resulting proper-volume Lagrangian is F²/(4g); its physical solution has F<0. The velocity is the unique solution of Q=VFF′/(2g) between the tree root of F and 1/√A, since F′<0 and F″<0. The density is Qv/V−F²/(4g). Bisection on this interval for y=(1,2,3,4)/5 and g=(0.001,0.1,1) gave agreement with the source multiplier minimizer within 2.23×10⁻¹⁶ for A=b=W=Q=1. Repeating with (A,b,W,Q)=(3.5,0.7,1.4,0.8) also satisfied the strict bounds. Across these 24 points the ratio shift/(gq²y⁴) ranged from 0.559050 to 0.999847, rounded outward.

The envelope along the full positive g branch gives dρ_g/dg=λ_g². Implicit differentiation gives dλ_g/dg=−2Vλ_g/(H₀″+2Vg)>0. Thus integrating a positive, strictly decreasing derivative gives 0<ρ_g−ρ₀<gλ₀² at finite V and g>0. Division by ρ₀ yields the stated relative bound. This also proves perturbative sharpness from below as g→0⁺. Negative g loses the global convexity argument. The conclusion applies before refitting, at common physical volume, couplings and charge, and only to the background. Flat Friedmann evolution then changes H² by Δρ/(3M²) at fixed ordinary densities.

For one physical sector, a vacuum shift, a normalization and a log transition shift span 1, y and y³. Composing the inverse λ=−q y² recovers exactly the three local forms in the note. Analyticity through zero on a connected interval eliminates the half-integer powers. At the four registered nodes the integer weights give moments (0,0,0,−14/125) for powers (0,1,3,4). One physical volume or a readjusted clock/matter calibration would lose this test. The result rules out absorption of the standalone response into those three inputs over an open volume range. A different operator basis may redistribute the same response across correlated terms, and an unconstrained new equation of state could reproduce it at the cost of that function.

**Exact-constraint objection.** Writing F=P−Z covariantly, a regular multiplier redefinition λ→λ+g h changes the leading Lagrangian by g hF. It vanishes at F=0, whereas λ² is nonzero on the rolling fixed-Q solution. A singular h∝λ²/F fails as a field redefinition there. The density witness tests the stronger physical objection with the same matter metric, volume and charges. Conversely, a theory defined by a functional delta enforcing F=0 can exclude an independent softening parameter by its definition. In a local formal Lorentzian Fourier representation, integrating a real multiplier with unit weight gives δ(F); including the finite quadratic phase instead gives a kernel proportional to exp[i ΔV₄ F²/(4g)] for a regulated cell of proper four-volume ΔV₄, up to its normalization in units ℏ=1. This illustrates the change of support. It is not a computation of the actual diffeomorphism-fixed measure, its determinant, contour, counterterms or Ward identities. A quadratic term in a partially integrated or off-shell action could be canceled or moved into other terms while the complete on-shell observables retain the exact constraint. The isolated term is physically effective in the declared action; whether the exact theory allows it as an independent matched parameter remains undecided. Multiplier loop terms in ordinary unimodular gravity provide a precedent only for the question. [Álvarez et al.](https://arxiv.org/abs/2304.05188v2) · [Criado and Pérez-Victoria on on-shell field redefinitions](https://arxiv.org/abs/1811.09413v2)

## Comparative verdict and reproduction

* **Empirical viability.** The packet uses synthetic ideal radiation and dimensionless wavenumber. The multiplier comparison concerns conditional homogeneous densities. Neither supplies a measured matter or lensing transfer, absolute fit, or physical EFT cutoff.
* **Predictive superiority.** GR given the same Einstein action, matter metric and constrained material, A,b,Q,W, boundary ensemble and initial packet yields the same observables. The matching comparison also requires giving GR the same g. Predictive tie for these equal-input cases. Performance against flat ΛCDM on data is open.
* **Explanatory superiority.** Neither pass derives the rolling degree of freedom, density normalization, transition, physical initial perturbation or vacuum prescription. The quadratic effective action would additionally require g or an identity fixing its effect. Explanatory superiority over the matched GR construction is unsupported.

Run the following at the repository root. For the inter-solver differences above I compared columns 0–6 of the two independently evolved 65-row arrays at each resolution. No survey or data processing was run.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=/home/joshua/.cache/uv/archive-v0/cvMpfk87MyQ9ZNXJ/bin/python3
"$py" reviews/2026-12-10-transfer/plane_evolution_review.py
"$py" reviews/2026-12-10-transfer/plane_evolution_review.py --raychaudhuri-only
"$py" -m experiments.plane_packet_evolution
"$py" -m experiments.multiplier_matching
```

The enclosing cgroup was `/user.slice/user-1000.slice/user@1000.service/app.slice/app-t3code.slice`. At the initial check pids.current/max was 446/2769 and pids.events max was 30487153. After the final numerical calculation it was 487/2769 with the same event count. All numerical jobs ran serially with one numerical-library thread.
