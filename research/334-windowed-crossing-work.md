# Does a finite spatial window measure the crossing impulse from its energy change?

**LV2/D42.** The [registered comparison](../ROADMAP.md) at 767d41c replaces the periodic whole-box readout by a real spatial window w of integral one in infinite flat space. Use a Schwartz weight, which includes smooth compact support; the canonical minimally coupled real scalar stress; the same ideal incoming vacuum, prescribed mass m²=b²t², and endpoints ±T with T>0. This is a quantum readout calculation on the external trajectory. The window averages an energy or momentum *density*. Smearing composite stresses in space and time has a substantial literature. [Fewster and Ford](https://arxiv.org/abs/1909.07295) · [Homogeneous work and noise](332-finite-crossing-force-noise.md)

## Finite mass work, even for sharp times

The local Ward identity is ∂ₜρ+∇·j=b²t χ², with j=−χ̇∇χ (symmetrized) and the matched c-number subtractions of note 327. For smooth spacetime tests integrate by parts; for sharp times first impose a common momentum regulator. If E_w(t)=∫wρ and W_w=∫₋ᵀᵀdt∫w b²t χ², then

    W_w = E_w(T)−E_w(−T) − ∫₋ᵀᵀdt∫∇w·j .

The mean transport vanishes in the homogeneous state. Its fluctuations need separate treatment. Write u_p(t) for the dimensionful, in-vacuum normalized mode, with commutator measure d³p/(2π)³. Define the mass-work pair coefficient
I(p,k)=∫₋ᵀᵀ b²t u_p(t)u_k(t) dt, depending only on the magnitudes. Wick contraction gives

    Var(W_w) = ∫ d³K/(2π)³ |ŵ(K)|² S_W(K),
    S_W(K) = 2∫ d³p/(2π)³ |I(|p|,|K−p|)|² .

At fixed T the incoming Weber modes have the large-momentum adiabatic expansion on the compact time interval. Up to a constant phase they are (2p)⁻¹ᐟ²[e⁻ⁱᵖᵗ+O_T(p⁻¹)], and their infrared limits are finite, including at t=0. For p,k both large and comparable, integration by parts on the leading oscillation gives |I|=O_T(p⁻²). The integrated errors obey the same bound. At fixed K this makes the relative-momentum integral absolutely convergent, uniformly on bounded sets of K. For |p|≤2|K|+1 one can use bounded mode amplitudes on the interval, giving at most polynomial growth with |K|. Outside that ball the comparable-momentum tail bound is uniform. These estimates prove finiteness for the chosen weights and continuity of S_W at zero. The result concerns the spatially averaged, time-integrated mass source; the field square at a spacetime point is a different observable.

## Why an endpoint energy measurement fails at sharp times

For the canonical energy density the pair coefficient (with the usual one-half outside the pair term) is
J= u̇₁u̇₂+(m²−p₁·p₂)u₁u₂. Take p₁=p+K/2, p₂=−p+K/2 at fixed nonzero K and large p=|p|. The adiabatic logarithmic derivative is −iω−ω̇/(2ω)+O_T(p⁻³), with ω²=pᵢ²+m²; the derivative corrections to J are O_T,K(p⁻²). The numerator of the leading term is m²−p₁·p₂−ω₁ω₂=−[K²−(K·p̂)²]/2+O_T,K(p⁻²). Thus J at a fixed endpoint has a leading pair amplitude −K_perp²/(4p) times the adiabatic phase. The leading term vanishes identically in the whole-box sector K=0.

Between −T and +T the phase difference is 4pT+O_T,K(p⁻¹). On any compact band of nonzero K and directions with K_perp bounded away from zero, the squared endpoint difference has leading radial integral proportional to ∫dp sin²(2pT+O(p⁻¹)). It diverges linearly with the ultraviolet cutoff. The O(p⁻²) corrections to the amplitude cannot cancel this divergence. Since ŵ(0)=1, every normalized test window considered here samples a band of such K. C-number subtractions leave the connected variance untouched. Consequently the sharp endpoint energy difference by itself has no finite vacuum variance. The regulated transport term carries the same singular part; their Ward-identity combination has the finite work variance above. Subtracting two separately assigned unregulated variances would lose their covariance.

With a smooth compact temporal switch h(t) the measured boundary-energy term becomes −∫h′E_w, and the transport becomes ∫h∫∇w·j. In the incoming Hadamard state these stress terms have finite variance when smeared in spacetime. Equivalently, the high-momentum pair phases have no time stationary point at large relative momentum, and integration by parts with smooth switches suppresses every fixed power in the compact-interval adiabatic expansion. A smooth time resolution therefore permits the two measurements to be assessed jointly. It changes the endpoint readout.

## Physical size of a force measurement

For w_R(x)=R⁻³w(x/R) and R√b→∞ at fixed S=√b T, rescale K and apply the continuity and polynomial bound above. Parseval gives Var(W_{w_R})=[S_W(0)+o(1)]/V_eff with V_eff=1/∫w_R². At K=0 the integral reduces exactly to the continuum zero-total-momentum pair kernel of [note 332](332-finite-crossing-force-noise.md). The homogeneous mean is Δρ. Thus the large-window necessary count criterion of that note uses the effective volume with the weighting squared; inserting a finite aperture directly in the exact periodic-box sum is unjustified. The calculation gives no small-window approximation and does not establish a Gaussian distribution.

**Standing.** Conditional extension of the finite-volume viability test, independently reviewed below. The finite mass work can be locally averaged with a sharp temporal switching in this free model. An endpoint-only interpretation has an ultraviolet failure for every finite smooth spatial window under the canonical stress. A detector or classical modulus needs a specified kernel, time resolution and spatial dynamics before these variances determine its response. The equal-input theory gives the same Ward identity and fluctuation spectrum; the result yields no cosmological preference, vacuum matching or absolute prediction.

The [independent review](../reviews/2026-12-09-transfer/local-work-and-quaternionic-rank.md) derives a positive sharp-cutoff coefficient |K|⁴/(60π²) at fixed K, verifies both transport identities by evolving individual modes, and gives the necessary asymptotic effective count of about 261.4 for ten-percent relative rms. Its coefficient refers to the canonical energy density and a spherical cutoff on relative momentum.
