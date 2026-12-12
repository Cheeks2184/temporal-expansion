# 645 · Two equal excitations of a single decreasing spectrum

**LV2/P3.** [Registration 2c20eea](../predictions/clock-relic-monotone.md). [Energy minimization](630-clock-relic-casimirs.md) excludes matching even the local energy of an untouched decreasing gas by rearranging its levels. See [Helander](https://arxiv.org/abs/1706.05219) on ground states and [Hadžić and Rein](https://arxiv.org/abs/1205.6198) on dynamical accessibility. Compare two excited states instead. We need exact equality of stress, including the first independent anisotropy constraint, on a canonical orbit. The auxiliary Hamiltonian need not be the physical one.

## Translate level balls

Use mass units and a homogeneous smooth radial occupation f₀(r), r=|q|, strictly decreasing for r>0 with rapid decay of all derivatives. For instance take 1/(1+exp[(√(1+r²)−μ)/T]) at T>0. Each level is a filled ball. Replacing its center by c(x,r) leaves the layer volume unchanged. Require c smooth, compactly supported away from r=0 in a bounded radial interval, supported in a spatial ball, with |∂ᵣc|<1. Each c(·,r)=∇ₓS(·,r) for a jointly smooth primitive of the same radial support, zero outside the spatial ball.

The balls of radius r centered at s c(x,r) for 0≤s≤1 nest strictly. Their boundaries foliate each punctured momentum fiber. Let R_s(x,q) denote the unique radius given by |q−s c(x,R_s)|=R_s. The implicit derivative denominator is 1+s n·∂ᵣc>0 with n the translated radial unit vector. Near zero and infinity R_s=|q|. The Hamiltonian

    G_s(x,q)=−S(x,R_s(x,q))

is smooth with compact support. Along its flow the vector field from the chain-rule term −S_r dR_s is tangent to R_s levels. At fixed label r the remaining vector field is (0,c(x,r)), transporting |q−s c(x,r)|=r exactly. Thus dR_s/ds=0 along the full characteristics. The flow transports f₀ to f₀(R₁) canonically. This justifies different level translations even when the occupied balls overlap. Holding x fixed on every level in the full flow would generally be wrong.

## Moment rank

At fixed x translate along one direction by τ=λ a(r). Integrate normalized unit-probability ball moments against dν=−f₀′(r)4πr³ dr/3. Use the notation R,P,Z,U,D of [635](635-clock-relic-homogeneous.md) for the translated energy, stress trace, anisotropy, fourth weight and corrected anisotropy, independent of the radius-label notation above. At fixed r the expansions of R,P,U about zero translation start their changes with A,B,F times τ². D starts with C τ⁴. Each coefficient is the filled-ball average of the corresponding shell coefficient in 635. The current along the shift is R′(τ), by differentiating energy. The transverse current vanishes and the momentum is τ.

The four functions A,B,C,F are linearly independent on every open interval of r>0. Indeed multiplying by r³ and differentiating any zero combination would give the same zero combination of the shell coefficients times 3r². In terms of X=(1+r²)^(−1/2), these are

    (2X+X³)/6,   (2X+X³)/6+X⁵/2,   −3X⁹/20,   (2X+X³)/6+2X⁵−5X⁷/2.

Successive distinct highest powers prove independence. A is strictly decreasing by averaging the strictly decreasing first coefficient.

For a given profile a integrate the following six rows against ν, extending by Taylor expansion at λ=0,

    a,   R′(λa)/λ,   [R(λa)−R(0)]/λ²,   [P(λa)−P(0)]/λ²,
    D(λa)/λ⁴,   [U(λa)−U(0)]/λ².

Choose a smooth compact profile a₀ equal to one on an open subinterval, zero on another and adjusted by a third disjoint bump to have zero ν integral. At λ=0 the derivatives with respect to profile changes have weights

    1,   2A,   2Aa₀,   2Ba₀,   4Ca₀³,   2Fa₀.

The zero interval separates the first two weights and the unit interval separates the other four. Because ν has full support, six smooth compact variations thus have an invertible derivative matrix. For example choose independent point evaluations then approximate them by ν-normalized bumps. Restrict to their affine span through a₀.

By the parameter-dependent implicit function theorem there is a smooth second profile a₁(r,λ) for all sufficiently small |λ| whose six outputs equal those of a₀ plus (0,0,0,0,0,δ) for a fixed sufficiently small δ>0. All divisors were removed before this step. The two momenta are exactly zero. Particle number is unchanged, the first derivative of energy gives matching particle flux, and matching R,P,D fixes the entire axially symmetric stress. The exact U contrast is δλ².

## Spatial and gravitational constraints

Take λ a small smooth radial spatial bump supported in a chart annulus, e the radial spatial unit vector and c=λ a_j(r,λ)e. Integrate in spatial radius from the exterior to obtain S, constant in the central hole. The compact derivatives of both profiles ensure the nesting margin at small enough amplitude. Both states agree outside the ball. Each has identical positive excess energy over the homogeneous gas wherever λ≠0 by strict radial minimization, or by strict convexity of translated energy.

Supply the same initially resting positive radiation fluid in both preparations. Reduce its density from a homogeneous positive value by precisely that common gas excess. This is a spatial adjustment of an extra ordinary component, with no new coupling. It remains positive for small λ. Flat geometry, common isotropic expansion and homogeneous clock data then solve both constraints as in [629](629-clock-relic-support.md). The smooth tails and positive radiation fit [516](516-compact-vlasov.md). The radiation pressure gradient is common and its first stress derivative agrees by its local equations. The anisotropic gas stress is common as well. In the first derivative of its trace the extra streaming term is a periodic divergence as in 635. Thus ⟨Δθ″⟩=−Hδ⟨λ²⟩/(2M²). Common initial θ, lapse and first derivatives suffice in the difference of the global integrals. The local exterior is initially homogeneous for each prescribed multiplier. At equal geodesic proper time before contact,

    ΔR_ext(τ)=−p_dark,0 h H δ⟨λ²⟩ τ³/M⁴ + O(τ⁴),

strictly positive for sufficiently small τ>0 at each fixed nonzero preparation. The comparison with an untouched minimum remains forbidden.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-relic-monotone.md). This removes the need for a nonmonotone *seed* in 635. Both final distributions are excited, and the compensating radiation, isotopy and state design are supplied. Collisionless evolution of exactly homogeneous Einstein data would remain homogeneous. Neither controlled intervention nor detectability follows. A local GR scalar at common prescribed potential has zero exterior difference. No observation establishes predictive preference and the construction explains no additional scale or law.
