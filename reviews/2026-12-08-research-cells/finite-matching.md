# D42 independent finite-epoch matching review

**Decision.** Retain the registered 2.32% common-primordial-amplitude contrast as robust to the specified finite-band scalar offsets at either matching epoch. The largest computed relative upper bound on the centered growth statistic is 8.97×10⁻¹¹ (rounded upward), against the registered threshold of 10⁻³. This is a conditional transfer calculation. The observable, primordial calibration and ordinary-species Cauchy data are fixed. No survey data entered this review. [Registration](../../predictions/finite-epoch-matching.md)

**Revision and assignment.** Astra 6.2 high, independent constraint, numerical stability and prior-art review, 8 December 2026. Examined registration commit `aa7a4f533bd108cc58cdd9fa08b6e8274b7c29bd`, the note 111 patch and the additional working matching patch with SHA-256 `165df4fabb13f1d6b8bddcd0a641157e7c10f3b8046c9296419400c1c9ec85de`. Audited the finite-difference procedure and ran independent point-transfer and infrared controls.

## Initial data and norm bound

In flat CDM-comoving synchronous gauge the Hamiltonian and momentum constraints give ℋh′/2 = k²η + 4πGa²δρ and k²η′ = 4πGa²Σ(ρ+p)θ. Primes here denote conformal-time derivatives. Fixing η and the ordinary evolved hierarchy leaves h′ and η′ to be recomputed from the changed stress. The two response directions add (ΔS,ΔV)=(1,0) and (−3,1), yielding the intended unit changes in S+3V and relative velocity V. The additive solution decomposes into the unaltered regular solution plus two separately evolved response vectors. Pure response data set the ordinary fields and η to zero. These are alternative Cauchy evolutions, with no assertion about physical junction conditions across a time-dependent transition. [Ma and Bertschinger, Eq. 21](https://arxiv.org/abs/astro-ph/9506072)

The patch converts the fixed scale factor to conformal time and splits the integration interval containing that time. A new multistep integration starts from the reset state. The ordinary CLASS approximation changes retain their original intervals, and CLASS recalculates constrained metric derivatives, algebraically reconstructed radiation moments and cb-comoving density. The NDF integrator begins sampling again at the first requested time on or after the new interval start. All power values used in this statistic are sampled much later than the reset. The baseline has the same restart with zero additions. The script uses the default unit curvature normalization, so the offsets are per curvature amplitude before multiplication by the common primordial power. [CLASS perturbation equations](https://github.com/lesgourg/class_public/blob/v3.3.4/source/perturbations.c) · [CLASS NDF sampling](https://github.com/lesgourg/class_public/blob/v3.3.4/tools/evolver_ndf15.c)

Let ‖T‖ be the cb transfer norm weighted by positive curvature power and the squared spherical window. The reverse triangle inequality gives |‖T₀+ITᵢ+JTⱼ‖−‖T₀‖| ≤ ‖Tᵢ‖+‖Tⱼ‖ at each redshift. The same result holds for the positive weights of the numerical quadrature. Adding the two endpoint bounds and dividing by 2Δln a bounds the full coefficient box for the centered finite difference without needing the unmeasured signs of the basis powers. The fine bound rises when the derivative step is halved because the bound discards endpoint cancellation. It bounds the specified estimator without controlling the limit of arbitrarily short derivative steps. Multiplying either initial basis by −100 provided a direct homogeneity test of tiny responses. Nominal and fine bounds, in increasing matching epoch order, were (7.23×10⁻¹³, 1.43×10⁻¹²) and (4.55×10⁻¹¹, 8.97×10⁻¹¹), rounded upward. Numerical convergence and amplitude rescaling support the gate decision. Their spreads are diagnostic, without a certified floating-point or continuum integration error.

## Independent transfer and infrared controls

I independently evolved pressureless dust, one perfect radiation fluid and the logistic scalar in a flat background with Ωₘ=0.31489759, Ωᵣ=0.0000936, h=0.66824149 and the registered scalar parameters. I used the two synchronous constraints directly. For reproducibility let N=ln a, Q=k/ℋ, j=d ln ℋ/dN, c=cₛ², b=c−cₐ², u=1+w, and F=h′/(2ℋ)=Q²η+3(Ωₘδₘ+Ωᵣδᵣ+ΩₓuS)/2. With Vᵣ=ℋθᵣ/k² the six derivatives with respect to N were

    δₘ,N = −F
    δᵣ,N = −4(Q²Vᵣ+F)/3
    Vᵣ,N = jVᵣ+δᵣ/4
    η,N  = 3(4ΩᵣVᵣ/3+ΩₓuV)/2
    S,N  = −F−Q²V−3b(S+3V)
    V,N  = (j−1+3c)V+cS.

The ordinary independent fields and η start at zero. Evolving both basis columns from each matching epoch to a=1/1.51 with DOP853 at relative tolerances 5×10⁻⁸ and 5×10⁻¹⁰ (absolute tolerance 10⁻⁸⁵) changed the selected long-wavelength amplitudes by less than 10⁻⁷ fractionally. For a separate extraction of CLASS transfers I ran the patched solver at tolerance 10⁻⁷ and recovered |T| from the dimensionless power divided by primordial curvature power. The following unit-J transfers have no primordial power multiplier.

| Matching a | k (Mpc⁻¹) | Independent perfect-fluid dust | Full CLASS cb magnitude |
| --- | ---: | ---: | ---: |
| 0.0001 | 0.000100742 | 2.8366×10⁻¹¹ | 2.8373×10⁻¹¹ |
| 0.0001 | 0.00100742 | 1.9459×10⁻¹¹ | 1.9462×10⁻¹¹ |
| 0.001 | 0.000100742 | 1.7794×10⁻⁹ | 1.7822×10⁻⁹ |
| 0.001 | 0.00100742 | 1.2211×10⁻⁹ | 1.2229×10⁻⁹ |

At k=0.0100742 Mpc⁻¹ the perfect-fluid and full CLASS values at the later match differ by a factor of two, both of order 10⁻²¹. Scalar acoustic oscillations make individual small-scale samples sensitive to phase. The perfect-fluid control omits baryon-photon coupling and neutrino phase-space evolution. It checks the scale and sign conventions governing the long-wavelength stress response, and supplies no high-k accuracy estimate.

I changed the nominal integration band by lowering CLASS's minimum k from 1.05371×10⁻⁵ to 1.05371×10⁻⁶ h/Mpc, keeping the upper edge at 5.20135 h/Mpc. At z=0.51 the unit-J rms increased from 3.20464×10⁻¹⁵ to 3.98002×10⁻¹⁵ at the early match, and from 2.01307×10⁻¹³ to 2.50010×10⁻¹³ at the later match. Thus even the small response has measurable dependence on the infrared convention. A finite CDM-comoving density response is allowed as k approaches zero in this entropy prescription. A red primordial tilt then need not yield a convergent basis norm if extended to zero wavenumber. The gate applies to offsets on the stated finite band.

**Prior art and relevance.** Ballesteros and Lesgourgues already explained weak dependence on initial dark energy perturbations using radiation- and matter-era attractors in a constant-w, constant sound speed model. Doran et al. classified regular early-time modes for tracking quintessence. Here the scalar has a different pressure law, and Cauchy data are prescribed at finite a without imposing past regularity on the new modes. The numerically bounded cb response at these two fitted epochs is a project-specific corollary worth recording against the otherwise unresolved early-transfer assumption. It gives no classification of pre-matching microphysics or of completions that also excite ordinary species. D3-A and D3-J retain their previous standing. [Ballesteros and Lesgourgues](https://arxiv.org/abs/1004.5509v3) · [Doran et al.](https://arxiv.org/abs/astro-ph/0304212v2)
