# 459. Nonlinear neutrino deflection in a prescribed mode of each fitted cosmology

**LV2/P2 and LV3/O1.** [Note 455](455-restricted-weyl-source.md) shows why dropping the massive-neutrino source can fail even the linear lensing budget. Here the full deflection of a thermal test population by one externally prescribed growing plane wave generates a second harmonic. Its source stays below 0.00344% of the applied fundamental in all eight registered finite-amplitude cases. This isolates one kinetic correction. The calculation leaves self-gravity, incoming neutrino correlations, nonlinear cold forcing and other wave directions open. [Registration](../predictions/neutrino-plane-force.md) · [Perturbative nonlinear neutrino dynamics](https://arxiv.org/abs/1412.2764) · [Independent literature comparison of second-order Vlasov and characteristic approaches](https://arxiv.org/abs/2404.11295)

## Force history, trajectories and controls

Use the two archived nominal backgrounds and one massive 0.06 eV species with temperature Tν₀=0.71611 Tγ₀. At redshifts 3, 2, 1, 0.5 and 0.25 define the signed applied field per unit final cold contrast by W₁=P_Wc(z)/√[P_cc(z)P_cc(0.25)], at fixed physical k. Interpolate W₁ in ln a with the registered cubic. The imposed Newtonian potential is A W₁ cos(kx)/k², approximating Ψ by the Weyl potential and omitting any newly generated gravitational field. It is a synthetic force specification using linear transfer ratios. It neither reuses the primordial stochastic normalization nor conditions on the observed sky.

In superconformal time dτ=dt/a², use angle X=kx, initial uniform phase, and X′ᵢ=k pₓ/m where pₓ is comoving momentum. Write F(τ)=−a²W₁>0. The exact nonrelativistic characteristics of this prescribed problem obey X″=−A F sin X. For each harmonic the density cosine coefficient is 2⟨cos(nX)⟩. The linear response at n=1 per unit A is

    ∫ dτ (τf−τ)F(τ) ⟨j₀[k (τf−τ) p/m]⟩thermal .

It vanishes at n=2 to first order by the uniform initial phase. The linear integral averages the angular directions analytically and performs radial and time quadrature. For the distinct full propagation use the one-dimensional marginal of the isotropic initial distribution: for u=|pₓ|/Tν₀ its probability density is [∫ᵤ∞ y/(eʸ+1)dy]/[(3/2)ζ(3)]. The marginal is evaluated by a dilogarithm. Reflection symmetry permits positive u with all initial phases. Evolve the phase with a time-centered kick-drift-kick scheme. Increasing marginal nodes from 64 to 128, phases from 64 to 128 and time steps from 192 to 384 changes the normalized force error by at most 2.55×10⁻⁸. At A=0.001 the fundamental per A agrees with the integral within 0.00366%. The full computation treats comoving speed as p/(ma) in matter proper units; typical particles are nonrelativistic even at z=3. No relativistic tail uncertainty or self-consistent metric transfer is included.

## Source budget at z=0.25

The contribution of the neutrino rest density to (nk)² times the Newtonian potential at harmonic n is −(3/2)a²ρ̃ν,rest δν,n, using CLASS physical-density units. Convert the native energy density to rest density by the thermal number-to-energy integral. The denominator is |A W₁| for both harmonics, including the second harmonic where the imposed potential vanishes. The entries below are signed percentages of that denominator at A=0.2. The fundamental subtracts the continuum linear response. The second column of errors is the entire generated 2k source.

| Cosmology | k per Mpc | Fundamental error | Second-harmonic error |
| --- | ---: | ---: | ---: |
| ΛCDM | 0.02 | +0.0000393% | −0.003432% |
| κ=2 | 0.02 | +0.0000390% | −0.003419% |
| ΛCDM | 0.1 | +0.00000238% | −0.0000948% |
| κ=2 | 0.1 | +0.00000236% | −0.0000944% |

The smallest quoted fundamental discrepancies are comparable to the numerical refinement; their signs are descriptive. Both source errors at both finite amplitudes are far below the registered 0.25% screen. The 2k density at k=0.02/Mpc in ΛCDM changes from 0.00037470 to 0.00149790 on doubling A. These density harmonics are correlated with the imposed phase, unlike independent Gaussian modes. There is no power-spectrum or bandpower estimate in this test. [All amplitudes and refinements](../data/neutrino-plane-force.csv)

**Judgments.** Conditional, computed, supporting, corollary. Nonlinear deflection in this single applied field and finite-start state passes an internal source allowance in both cosmologies. The two responses share the same approximation and do not establish survey adequacy or comparative predictive performance. Equal-input GR has the same Vlasov dynamics. The spatial phase, force history, mass distribution, finite incoming state and expansion are inputs. Next include the neutrino's own gravitational force or a controlled bound on it, then vary the cold force and incoming perturbations before projecting the result. [Single-thread replay](../experiments/neutrino_plane_force.py) takes the patched CLASS binary used in note 455 and a CSV output path. Output SHA-256 76ce61111f8bff2fa9f021826020ad42f6dd0ac16d58da58fabfbd55f0f403f3.

**Independent precision check.** A Cartesian thermal marginal and independently integrated trajectories reproduce the largest second harmonic at 0.00343187% of the applied fundamental. At k=0.1/Mpc and A=0.1 the ΛCDM fundamental residual falls from 1.175×10⁻⁸ to 4.006×10⁻⁹ in fractional source units. A finite-step subtraction dominates the A=0.001 control there. The original estimates remain archived. Both registered screening decisions survive. [Independent planar review](../reviews/2026-12-10-transfer/plane-vlasov-sources.md)
