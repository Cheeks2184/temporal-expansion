# 409. How accurately does the first Weyl response propagate two finite-start entropy modes?

**LV2/P1, decision before numerical replay.** On a flat expanding background with only perfect radiation and the fixed-history square-root scalar, compare the exact linear constrained evolution with the first compensated radiation response of note 407. Choose a finite interval with nonzero modes, radiation-only horizon ratio at most two, and both the transition variable and the plateau-to-radiation density ratio at most 0.0001. Compare at equal background scale factor. Test a uniform absolute error of 0.002 per unit launch in the four dimensionless outputs below. This is an internal approximation budget for a horizon-entry band. A viable thermal likelihood requires its own budget and physical initial-data norm. No observed data enter.

## Exact coupled system

Use natural units, reduced Planck mass M and N=ln a. Let x=r a⁶, R=ρ⋆/ρᵣ, s=1/(1+x), ρ_d=ρ⋆√s and F=ρ_d+p_d. On the expanding rolling branch x,R>0. Then β=ρ_d/(ρᵣ+ρ_d), α=F/(M²H²)=3βxs, α₀=3Rx and t=α/α₀=(1−β)s³ᐟ². The radiation-only expansion rate satisfies 3M²Hᵣ²=ρᵣ. Set Kᵣ=k/(aHᵣ), K²=(1−β)Kᵣ², e=2β−α/2. The exact conformal Hubble rate ℋ=aH has (ln ℋ)_N=−1+e. Radiation conservation gives (ln α₀)_N=10. Here s is the rest sound speed squared. The adiabatic pressure derivative is −3s. [Restricted material law](165-restricted-early-interactions.md)

In conformal Newtonian gauge the two Bardeen potentials agree. Define v=ℋθ_d/k², d=δρ_d/F and y=d+4v, with θ_d the divergence of the dark coordinate velocity in the Ma–Bertschinger convention. At launch choose any (v,y) in the unit maximum norm. Choose radiation density and momentum to cancel total perturbed density and momentum on that slice. For k>0 the two Einstein constraints give Φ=Φ_N=0. This comparison fixes d and dimensionless v on both backgrounds. At leading order the field coordinates of note 407 have u=5v and u_N=5d+u, so y=(u_N+3u)/5. At finite abundance equal v need not represent equal dimensional peculiar velocity. Other launch conventions require a boundary conversion. [Initial constraints and stress closure](../reviews/2026-12-09-transfer/finite-start-compensated-transfer.md)

Define P=Φ/α₀ and J=Φ_N/α₀. Write the scalar conservation equations using δp_d/F=s d+12s v. The energy equation gives d_N=−12s d−(36s+K²)v+3Φ_N. The momentum equation gives v_N=(−2+e+3s)v+s d+Φ. Eliminate radiation density from the spatial Einstein equation with its Hamiltonian constraint and δpᵣ=δρᵣ/3. The potential obeys Φ_NN+(3+e)Φ_N+(K²/3+2e)Φ=(α/2)[(s−1/3)d+12s v]. The momentum constraint fixes the radiation velocity and conservation follows from the Einstein identity. Changing variables gives the full system for this fluid closure:

    v_N = (−2+e−s)v + s y + α₀P
    y_N = [8(s−1)+4e−K²]v − 8s y + α₀(4P+3J)
    P_N = −10P + J
    J_N = (t/2)[(8s+4/3)v + (s−1/3)y] − (K²/3+2e)P − (13+e)J.

The leading matrix A₀ sets s=t=1, K=Kᵣ and e=0 and drops α₀P and α₀(4P+3J) in the dark equations. P and J retain their common normalization. This triangular system is precisely the first forcing in [note 407](407-compensated-radiation-metric.md). Dropping only the induced metric feedback while retaining the exact background would give a different comparison.

## Uniform remainder

Use the complex maximum norm on (v,y,P,J). For a real matrix its logarithmic norm is the largest diagonal entry plus the sum of absolute off-diagonal entries in that row. This follows by differentiating the modulus of a component attaining the maximum, with an upper right derivative at ties. On Kᵣ≤2 these four row bounds for A₀ are −2, −4 or less, −9, and at most −13+4/3+5. Thus every homogeneous leading propagator contracts by at least exp[−2(N−Nᵢ)] in this norm. This conclusion uses the growing α₀ in the output normalization.

Write X=sup x and B=sup R. Then 1−s≤X, β≤B, 0≤e≤2B, α₀≤3BX and 0≤1−t≤B+3X/2. By direct absolute row sums, the induced maximum norm of Δ=A−A₀ is bounded by the largest of

    2X+2B+3BX,     16X+12B+21BX,     0,     12X+(37/3)B.

For example the y row includes both the difference of the two diagonal damping rates and the change of K². For the J row the two source coefficients contribute at most 5(1−t)+9X/2, the remaining entries at most 4B/3+6B. The estimate includes the background density even if enthalpy is arbitrarily small. At X,B≤0.0001 all rows are bounded by D=0.00280021. The exact propagator then contracts at rate at least 2−D. With identical launch, variation of constants against the exact propagator gives, writing Z for the four-vector,

    ||Z−Z₀||∞ ≤ D [1−exp(−(2−D)(N−Nᵢ))]/(2−D) · ||Zᵢ||∞
              < 0.001403 · ||Zᵢ||∞.

The integral uses ||Z₀||≤||Zᵢ|| and holds at every epoch on the stated band. Hence the absolute Weyl-potential error and its N-derivative error each lie below 0.001403 α₀ times the initial norm. This bound remains meaningful at a zero of the leading potential. It covers every linear combination of the two compensated columns, including transient radiation. An uncompensated incoming metric mode, larger k, or an unbounded input amplitude requires a different estimate.

## Scientific scope and evidence

Empirical viability remains open. The bound controls a particular ideal-fluid approximation at horizon entry. It supplies neither the thermal plasma with free-streaming species nor a measured shear or primary spectrum. Predictive superiority remains untested. GR with the same gravitational and matter couplings, square-root material, plateau, transition, radiation normalization, wavenumber and two scalar launch data gives the identical transfer. Flat ΛCDM lacks the rolling entropy mode. Explanatory superiority from this estimate is unsupported. The choice of compensated slice and permitted physical amplitude remains an input. For the regular nonzero torus harmonic, the [preferred-coordinate construction](110-preferred-shift.md) gives the linear lift. A time shift v/ℋ to uniform dark clock gives lapse perturbation Φ−v_N+(−2+e)v=−s(d+3v). The scalar label-volume perturbation must therefore be d+3v since w=−s. Its zero mean permits the periodic longitudinal relabelling in note 110, with induced shift and fixed total charge to first order. Realization by finite-amplitude, fixed-charge families and the EFT error at launch remain open. A next test is the transfer to a surface of measured radiation density including its event shift, followed by a realistic species hierarchy on a specified observational band.

Dark-fluid initial-state attractors and the Einstein–species equations are prior art. The contribution here is the explicit two-density error budget for the fixed material and a finite-start subhorizon cutoff. The replay uses dimensionless synthetic inputs only. [Ballesteros and Lesgourgues](https://arxiv.org/abs/1004.5509v3) · [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072v1)

**Numerical check.** Set a_final=1, start at a=1/4 and take x=10⁻⁴a⁶, R=10⁻⁴a⁴ and Kᵣ=2a. The [standalone replay](../experiments/finite_abundance_matching.py) integrates the unrecombined density and momentum conservation equations. For (v,y)=(1,0) and (0,1), the maximum sampled absolute component errors are respectively 1.064×10⁻⁶ and 2.136×10⁻⁷ (rounded up). Refining from 512 to 1,024 equal N steps changes the endpoint differences by less than 1.5×10⁻¹⁵. The [independent replay](../reviews/2026-12-10-transfer/finite-density-numerical-replay.md) recovers all eight signed endpoint differences. The mathematical bound, rather than this one synthetic background, covers the stated domain.

[Independent analytic review of the matrix estimate, boundary norm and linear charge lift](../reviews/2026-12-10-transfer/finite-density-and-free-streaming.md)
