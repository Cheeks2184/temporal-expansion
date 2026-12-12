# Independent review of 629 · Massive collisionless matter and exterior curvature

**LV2/P3 · 2026-12-12 · GPT-6.3 Astra, high effort.** Analytic audit of [629](../../research/629-clock-relic-support.md) at `b9b71b7b0f6affdb19ad5d03675a8964039bd3b5` against the [registration](../../predictions/clock-relic-support.md) at `3a1d10e`. No survey inputs.

**Accept as conditional proved-math.** The first nonzero exterior Ricci difference is cubic in elapsed proper time with the stated positive sign. The effect survives both conserved global integrals. It is decisive against universal metric domain of dependence on this finite-volume class of initial data, supporting for overall viability. Retain as a corollary with an important simplification of the matter sector. P3 remains open for a controllable source and calibrated measurement.

## Kinetics and exact data

On the positive-weight interval, multiplying a proposed representation of E v⁴ by E³ leaves a constant m⁴ that no linear combination of E³, E⁴ and E² supplies. The residual has strictly positive squared norm. The minimum of f₀ on the closed weight support is positive, and the perturbation is bounded there. Thus some finite ε works for both signs. The three projections fix number density, energy density and tr S. Parity kills particle flux and momentum, and angular integration gives Sᵢⱼ = δᵢⱼ tr S/3. All these equalities hold at every initial point. U equals twice ε times the bump times the residual norm squared.

**Minor wording correction at line 11.** Specify the particle four-current and stress tensor in place of “all currents”. Collisionless transport also conserves currents formed from functions of f. For example the difference of the f² densities contains 4ε b(x)∫f₀ w l d³q, which need not vanish. One can choose f₀ proportional to E v⁴ on the annulus with a smooth nonnegative cutoff outside. The integral is then proportional to ∫w l² d³q. The registration requires no equality of these additional invariants. This matters if one tries to obtain the two states from the same earlier collisionless preparation.

With extrinsic curvature −Hγᵢⱼ the Hamiltonian left side is 6H² and the momentum divergence vanishes. These match 2ρ_total/M² and zero, including the gas. The common homogeneous N₀,K₀ and proper volume B fix W = Bs₀ and Q = BN₀ρ_dark,0. Choose compatible degree-one labels as in [175](../../research/175-compact-scalar-lift.md). W, Q and the homogeneous data cannot all be independently prescribed. No gravitational compensation is hidden in the bump.

The compact smooth momentum data give finitely many pieces in [516](../../research/516-compact-vlasov.md), including the regular massive ball. Removing the radiation equations, sources and constraint contributions leaves the symmetric geometric block of [234](../../research/234-persistent-bounded-curvature.md) and transport with algebraic stress sources. Take a compact margin around 0 < 1−A/N₀² < 1 and initialize the reduction constraints geometrically. The spatially constant rate remains a smooth ratio with positive denominator. Fixed-rate local Einstein–scalar–Vlasov comparison propagates the constraints since geodesic transport conserves stress and the lapse equation enforces dark conservation. Taking the shorter smooth lifetime suffices. No vacuum Euler limit, uniform mass limit or late-time bound is needed.

## Independent coefficient check

Primes here denote u derivatives. At launch the Hamiltonian is NE/N₀ in these time units, with zero spatial gradient. Thus f′ = −(q/E)·∇f at fixed covariant q. Its scalar moments vanish by parity and its momentum moment is −∂ⱼSʲᵢ, common to both. The logarithmic derivative of the trace weight a⁻⁵|q|²/E(a) is H(−5+v²). Energy conservation gives ρ′ = −H(3ρ+tr S) at launch. Hence Δρ′ = 0 and Δ(tr S)′ = H U. Equality of initial stress does not close the hierarchy.

The common initial expansion and lapse fix k and N′. The expansion equation has common initial right side, and the rate ratio then fixes equal k′ and N″. The differentiated acceleration divergence adds no difference since N and N′ are spatially constant initially. Shear vanishes there. Consequently Δθ″(0) = −HU/(2M²). For J = √det γ in the initial Cartesian chart, (ln J)′ = Nθ/N₀ gives

    Δ ln J = C(x) u³ + O(u⁴),      C(x) = −H U(x)/(12M²).

As a separate check, eliminate the lapse using both conserved integrals instead of integrating the rate ratio. Write d = 1−h, s = √(N²−A)/b with b the constant clock normalization, and let L(x), D be the cubic coefficients of Δ ln N and Δ ln|K| respectively. Lower differences vanish by the lapse and rate equations. The cubic coefficient of Δ ln s is L/d. Since W = ∫sJ d³x and Q = −K∫N²J/(b²s) d³x, their differences enforce

    ⟨C⟩ + ⟨L⟩/d = 0,
    D + ⟨C⟩ + (2−1/d)⟨L⟩ = 0,
    D = −2h⟨C⟩ = h H ⟨U⟩/(6M²).

The averages use launch volume. These are exact Taylor coefficients for the pair at finite ε. Conservation holds throughout since the rate enforces W′ = 0 and the integrated scalar equation of 175 then conserves Q. Indeed the lapse equation gives L = d C + d D/h, consistent with both integrals.

## Exterior comparison and possible cancellations

For each actual history K(φ) solve a local homogeneous flat comparison with that function, the same launch geometry, clock data and f₀. This auxiliary solution need not conserve the compact winding. Requiring it to do so would overdetermine the comparison. Einstein evolution in wave gauge, the scalar with sound speed squared 1−A/N² and timelike Vlasov transport have physical domains inside or on the metric cone. At positive torus distance from the closed support choose a short interval before contact in both metrics. Uniqueness identifies each exterior with its own comparison there. The homogeneous lapse has zero spatial gradient, so the initially normal geodesic stays comoving. For one **common** prescribed K the two exterior solutions coincide exactly.

In the exterior C = 0. Thus Δ ln a = O(u⁴), and all gas moments of the common redshifted f₀ agree through cubic order. The exact relation (ln ρ_dark)′ = −Aθ/(NN₀) gives Δ ln ρ_dark = O(u⁴) there. Since p_dark ρ_dark = −K²/b², Δp_dark = 2p₀D u³ + O(u⁴). The flat exterior Friedmann equation is consistent with an expansion difference only at fourth order or later. The elapsed time satisfies dτ/du = N/N₀, hence Δτ(u) = O(u⁴) and each τ = u + O(u²). Inversion cannot shift a common lower-order curvature term into the cubic difference. The trace gives

    ΔR_ext(τ) = −6p₀D τ³/M² + O(τ⁴)
              = −p₀ h H ⟨U⟩ τ³/M⁴ + O(τ⁴).

The coefficient is positive for the stated orientation and has units of inverse time to the fifth in natural units. Inverse-volume dilution applies to this coefficient at fixed local profile and background densities. The remainder here is for each fixed box. Identical prior histories, a later free choice and an observable effect in an infinite-volume limit do not follow.

For m = 0 the projection loses rank and E v⁴ = E. More generally, on a given metric the null flow maps initial direction and position independently of energy and rescales energy by a common factor along each ray. The stress depends on the directional integral ∫r³ f dr, multiplied by the fourth power of that redshift factor at the transported direction. Matching that integral pointwise gives identical stress on the same metric, hence the same coupled geometry by uniqueness. Matching only the low angular moments would not suffice.

## Prior art and judgments

[Nascimento, equations (2)–(3)](https://arxiv.org/pdf/2104.00703#page=2) already gives the −5H and +H hierarchy coefficients for the first pressure moment. [Barvinsky, Kolganov and Vikman, sections 4–5](https://arxiv.org/pdf/2011.06521v1) derive the scalar description and Friedmann reconstruction. [Nesterov, sections 4.2–4.3](https://arxiv.org/pdf/2505.13548v1) treats spatial delocalization. I found no matched-stress massive-particle exterior calculation in this search. Internally [247](../../research/247-delayed-ordinary-pressure.md) supplies the pressure-to-curvature mechanism and [574](../../research/574-clock-local-input.md) treats a preset interaction. Here one ordinary gas suffices. The trade is loss of the matched inactive history.

- **Empirical viability remains open.** No relic spectrum, box size, source history, detector threshold or absolute observation tests the compact solution or flat ΛCDM here.
- **Predictive superiority is unestablished.** The common-prescription local control predicts zero for this pre-contact contrast. The compact prediction differs, with no held-out measurement. GR with the same global restriction ties exactly.
- **Explanatory superiority is unsupported.** Both accounts use Einstein gravity, minimal geodesic coupling, mass, the chosen distributions, geometry and observer. The compact model supplies its clock law, normalization, winding and charge. The local scalar supplies a coefficient function and initial state. Reconstructing a separate function for each preparation imports the global information. Equally constrained GR reproduces the result, and no vacuum scale of ΛCDM or production law for the gas has been derived.
