# 466. A correlated neutrino wave drives a second cold wave

**LV2/P2 and LV3/O1.** With a physical adiabatic neutrino distribution at z=3, a nonparallel applied force generates both a direct mixed neutrino density and an induced cold density. The largest sum of their absolute source fractions is 0.01054% of one incoming cold source. Both fits clear the 0.025% allowance for this particular quadratic omission. This result and the larger *linear* incoming term in note 465 refer to different orders in the wave amplitudes and different reference fields. [Registration at 0933ec5](../predictions/correlated-neutrino-cold-pair.md) · [All settings and signed results](../data/correlated-neutrino-cold-pair.csv)

## Kinetic term and its normalization

Take two distinct real waves i,j with angles μ and final Newtonian-gauge cold contrast A in each. Normalize the entire early perturbation and the linear temporal potential to unit final cold contrast separately at each incoming wavenumber, with their signed relative phases supplied by the regular adiabatic mode. The late cold contrast is the background-mass-weighted baryon and CDM density. The normalization cancels the arbitrary amplitude of the common primordial scalar.

In superconformal time ds=dt/a² set the launch at s=0. For a nonrelativistic collisionless particle with comoving velocity variable **u**=**q** T₀/m, dx/ds=u and du/ds=−a²∇Ψ. Write **k**=**k**ᵢ+**k**ⱼ. The term linear in both an applied force at **k**ⱼ and a freely streaming incoming distribution at **k**ᵢ follows by integrating the force derivative in velocity by parts. The thermal tail kills the surface term. Its contribution to the mixed rest-number cosine per A² is

    Xν(s_f) = −(1/2) Σᵢ≠ⱼ (k·kⱼ) ∫₀ˢᶠ ds a² Ψⱼ(s) (s_f−s) Mᵢ(K),
    K = k (s_f−s) + kᵢ s.

Here vectors appear inside dot products and K, and the sum has two ordered terms. Mᵢ is the normalized velocity Fourier transform of the incoming perturbation on the z=3 slice. The factor 1/2 converts the ordered Fourier terms to one real sum-wave cosine. This is the first variation of the trajectory acting on the primordial distribution; the part arising from a previously driven *late* distribution has a different source. The applied potentials retain their native linear noncold content exactly once.

For initial multipoles hℓ(q), the angular average giving Mᵢ is a sum of (−1)^ℓ(2ℓ+1) hℓ(q) jℓ(|K| q T₀/m) Pℓ(K̂·k̂ᵢ), then a radial average with normalized q² f₀ dq. At z=3 the hℓ follow by integrating the early relativistic source −s_q[Φ̇ jℓ + k Ψ jℓ′/v], where s_q=d ln f₀/d ln q, with the primordial monopole and dipole of note 465. Thus the calculation supplies the relative angular phase. At orthogonality a separate angular integral averages the transverse component over azimuth with the cylindrical J₀ and integrates the polar cosine directly. The independent free-flight control moves the entire late phase inside the early line-of-sight integral without an intermediate multipole expansion. [Angular characteristics](465-incoming-thermal-neutrino-source.md) · [Massive-neutrino contributions to the tree-level bispectrum](https://arxiv.org/abs/1804.06849) · [Vlasov response and linear initial conditions](https://arxiv.org/abs/1803.09854)

For N=ln a evolve a cold contrast coefficient with zero incoming density and divergence differences,

    Xc″ + [2+(ln H)′] Xc′ − (3/2)Ωcb Xc = (3/2)Ων,rest Xν.

The common cold growth operator includes the induced cold gravity. The right hand side includes only the specified mixed term. The final direct and induced Poisson density source fractions are A(ρν,rest/ρcb)Xν and A Xc. The absolute sum excludes cancellation between the two unknowns. A nonlinear neutrino response to the newly induced quadratic potential would require a further retarded source at the same perturbative order. The split does not close the coupled second-order Einstein–Boltzmann system.

## Finite-mode result

For A=0.2, p=0.005 and q=0.020 per Mpc, the final absolute sums at μ=(−0.5,0,0.5) are (0.0014062%, 0.0062548%, 0.0105317%) in flat ΛCDM and (0.0014091%, 0.0062590%, 0.0105374%) in fixed κ=2. At the κ=2 maximum the direct piece is 0.0093980% and the induced cold piece is 0.0011394%. The maximum change under the registered numerical refinements is below 5.79×10⁻⁹ of one cold source. The separate angular check at μ=0 agrees within 2.18×10⁻¹⁹ in the final direct fraction. The fine free-memory control agrees within 3.40×10⁻¹⁴ in rest-number contrast per unit incoming cold contrast.

**Judgments.** Conditional, computed, supporting corollary. The specified one-way quadratic source is small enough on these configurations. Absolute growth and lensing adequacy and comparative predictive performance on survey data remain open. Equal-input GR with the same sources, thermal occupation, adiabatic mode, pressureless laws, potentials and two preparations supplies the same response. The linear transfer and the kinetic forces are shared theory inputs. A further test must include the two gravitational deflections acting on the homogeneous population, the physical incoming quadratic state and the response to the total second-order metric. [Replay](../experiments/correlated_neutrino_cold_pair.py)
