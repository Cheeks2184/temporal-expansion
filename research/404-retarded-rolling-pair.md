# 404. How much of a generated dark wave returns to the outgoing mode?

**LV2, gate P1.** For the quartet in [note 401](401-early-tensor-exchange.md), test whether the free dark waves launched at the initial surface supply an additional resonant exchange, or whether the rolling background converts an inverse-enthalpy pair amplitude into a comparable source for gravity. Either result would undermine power counting based on particular solutions alone. Use the leading canonical potential sector of the reconstructed scalar, then insert the resulting pair field once into the scalar stress. No validation data enter this test.

### Retarded scalar response

Use local matter proper time, ℏ and the matter light speed equal to one, and unit kinetic coefficient for the dark field q. Fix the same plane-wave amplitudes and phases on a compact slice in the scalar control. The selected mixed derivative has two positive-frequency incident branches and one conjugated branch. Take vanishing independent second- and third-order scalar Cauchy data. This is an initial-value experiment with incident waves already present at t=0. It specifies neither an adiabatic switch-on from the remote past nor a spatially localized pulse. A unit incident amplitude below means the coefficient per amplitude derivative. The perturbation expansion is about zero amplitude.

Let E be the common proper carrier energy, z=Et, N=ET, h=E/H and g=V''' and λ=V'''' evaluated on the frozen reference history. Use the massless leading propagators. The [early reconstruction](165-restricted-early-interactions.md) gives g=24H³/√F and λ=−216H⁴/F to leading order, where F=ρ+p. Its quartic forcing per product of distinct input amplitudes is −λ exp(−iz). The factors from permuting these inputs cancel the factorial in the equation of motion. Keep the hierarchy of note 401, including xh⁴≪1, E≪E₂, N≫1, 14N/h≪1 and N²/h≪1 for a frozen proper phase. These are conditions on the reference calculation. Its remainder is not an error budget for the coupled cosmology.

For each internal pair write b for its signed driving frequency in units of E and d for its natural frequency in the same units. The sum gives (b,d)=(2,√2) and both differences give (0,1). After division by its two incident amplitudes, the pair field is −g R/E², where

    R(z) = [exp(−ibz) − cos(dz) + i(b/d)sin(dz)]/(d²−b²).

Indeed R''+d²R=exp(−ibz) and both initial data vanish. The free oscillations must be kept even for a static difference. The final oscillator has proper frequency E and forcing S. For its generated field y with zero initial data, define the quadrature

    C(T) = exp(iET)[ẏ(T)−iE y(T)]/T
         = (1/T)∫₀ᵀ exp(iEt) S(t) dt.

Divide by the three incident amplitudes throughout. This quadrature removes a free negative-frequency output exactly and gives −λ for the contact. It calibrates the output to a unit resonant force in the canonical external mode. It is a field quadrature in the frozen scalar control.

The remaining arm carries frequency (1−b)E. Iterating the cubic force gives C_pair=(g²/E²) Σ average[exp(ibz) R(z)] on [0,N]. The constant terms sum to −1/2+1+1=3/2. There is no free internal frequency equal to its driving frequency. Both signs of the transient appear in the error. Using |average exp(iuz)|≤2/(N|u|) gives

    |C_pair E²/g² − 3/2| ≤ (2+3/√2)/N.

For each static pair the endpoint is exactly −sin(N)/N, so its magnitude is bounded by 1/N. For the sum, split the cosine and sine into the two free carriers. Their bound is [|1+b/d|/|b−d|+|1−b/d|/|b+d|]/(N|d²−b²|). Thus the coherent exchange adds to the contact with relative coefficient +4/h² at leading order, with an absolute complex endpoint error bounded by (8/3)(2+3/√2)/(Nh²) in that ratio. The limit here is a many-cycle estimate inside the hierarchy, not a limit of infinite proper duration at a fixed expanding epoch.

### Where the inverse enthalpy goes in the stress

The generated pair amplitude per incident product is O(H³/(√F E²)). Both R and its z derivative are bounded by fixed constants at these three nonzero pair momenta, for the entire observation interval. In Newtonian gauge the canonical contributions linear in this pair to the density and pressure at prescribed metric are v ∂ₜq_pair ± V' q_pair, where v=∂ₜq_background. The momentum density has magnitude |v K q_pair| at pair wave number K. The anisotropic stress from one homogeneous background leg vanishes. These follow by varying the canonical scalar stress tensor. The lapse term proportional to v² is a separate metric insertion. On the radiation-era early branch, v=√F[1+O(x)] and V'=−6H√F[1+O(x)], obtained by differentiating the reconstructed potential in q. The canonical quintessence control has the same leading coefficients.

Consequently these specific density, pressure and momentum terms per incident product are O(H³/E). Relative to the characteristic E² size of a quadratic kinetic stress, they are O(h⁻³). The momentum correction to the comoving density costs another H/K times the momentum density. In particular the inverse √F of the retarded field has cancelled before one uses an Einstein propagator. This estimates terms in a constraint source. They need not be separately conserved. Applying a covariant graviton exchange formula to this subset, or omitting the metric and radiation data required by the constraints, would not give a physical amplitude. The quadratic potential stress V''q₁q₂ is a different term, of order H² per incident product.

### Decision and next test

The finite-time scalar control retains its large contact even with the freely generated internal waves. A rolling insertion of this potential-driven pair into the stress does not restore its inverse √F. The full outgoing observable remains open. The dark kinetic and metric terms, the induced radiation (including free sound), the nonlinear observable and its initial hypersurface must all be evaluated with the same constrained data. For the next test, take radiation worldlines identified at launch, compare at fixed elapsed proper time, and expand the readout of a specified dark scalar along them. A contribution of order λ in the calibrated mixed readout, or the failure to realize the common initial data, would change the early-domain interpretation. A detector that reads the dark field would require a specified coupling.

Empirical viability at thermal epochs remains open. The calculation supplies no test against withheld observations. Its field coefficients and retarded preparation are also available to Einstein gravity with the identical reconstructed material and supplied history. Flat ΛCDM has no rolling dark incident mode. The test removes no independent physical input and earns no explanatory advantage.

[Quartet and domain](401-early-tensor-exchange.md) · [Einstein and first radiation response](403-hard-einstein-radiation-response.md) · [Noncanonical stress perturbations, Garriga and Mukhanov](https://arxiv.org/abs/hep-th/9904176)

[Independent finite-time replay and sharper endpoint bound](../reviews/2026-12-09-transfer/retarded-dark-pair.md) · [Offline replay](../experiments/retarded_dark_pair.py)

**Physical review.** An [independent stress and readout calculation](../reviews/2026-12-09-transfer/rolling-pair-stress-and-readout.md) accepts the h⁻³ suppression relative to a characteristic kinetic stress. A component of that reference stress can vanish. The reviewer proposes measuring the Ricci scalar at the same elapsed proper time along radiation worldlines using ordinary gravitational probes. Its explicit potential and kinetic terms already partly cancel in the frozen canonical limit. The proposed coefficient still requires its own verification and the constrained comparison. Real regular clock data also require a margin on the incident gradients relative to √F. A diverging response per infinitesimal amplitude alone does not imply a large curvature signal from such preparations.
