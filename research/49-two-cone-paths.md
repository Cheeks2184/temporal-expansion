# Can a variable matter-clock rate hide sustained acceleration on two signal paths?

The [constant-coupling bound](48-kinetic-cones.md) concerns characteristic speeds at an instant. Drop the constant coupling and ask whether *integrated* arrival data still discriminate. The benchmark has a canonical, free scalar as the only gravitating stress, a flat expanding Einstein metric with no cosmological constant, and test matter coupled to g+D(φ)dφ² (the last term denotes the tensor product of gradients). Two sources emit both signals on the same radial path at each source, and the tensor receptions define a common reference epoch for the first calculation. Independent source lags will be allowed in mapping the result to clocks. A smooth D making both comoving residuals zero with material acceleration throughout would refute a two-path obstruction. Time-dependent tensor propagation and population-dependent delays have prior analyses. [Romano and Sakellariadou](https://arxiv.org/abs/2309.10903v4) · [Nishizawa](https://arxiv.org/abs/1601.01072v2)

## A local coincidence and a one-source counterexample

In natural units, normalize a=1 at the reference epoch; ignore probe stress. The Einstein equations and scalar charge give H_E=H₀a⁻³, u=J/a³, φ=φ₀±√6 M ln a. Thus any smooth positive lapse b on the compact sampled interval is realized by D=(1−b²)a⁶/J² along this monotonic field. The material proper time is dτ=b dt, H_m=H_E/b and q_m=2+dln b/dln a. Test light travels at b in Einstein units, while the canonical scalar and tensor travel at one. Both metrics remain Lorentzian. A common time coordinate and the conserved vacuum scalar charge persist even if D changes sign. The use of test matter is essential here. No potential-energy reservoir or microphysical derivation of D is assumed.

Equality of all cones at reception, b(1)=1, permits q_m(1)<0. More strongly, take a smooth f supported near 1 with f=−K(a−1)²/2 near reception and K>2. Put b=1+f′(a)/a. A scaled smooth cutoff on a sufficiently narrow interval keeps b>0. Then q_m(1)=2−K, but ∫ a(b−1)da from *any earlier source outside the support* to 1 is zero. Acceleration must persist along the paths for the following test.

## Two nested path lengths

Let 0<a₁<a₂<1 be tensor emission scale factors. Define Lᵢ=ln(1/aᵢ), Uᵢ=(1−aᵢ²)/2 and Fᵢ=∫ₐᵢ¹ a(b−1)da. Uᵢ/H₀ is the tensor comoving travel length and Fᵢ/H₀ is the extra distance a photon would travel between those *same* endpoints, in light-time units. Under q_m<0, h=a²b strictly decreases in a. Therefore (Fᵢ+Uᵢ)/Lᵢ, the logarithmic mean of h, is larger on the longer interval. The logarithmic mean Uᵢ/Lᵢ of a² is smaller on that interval. Set N=L₁U₂−L₂U₁>0. It follows that

    L₂F₁−L₁F₂>N,        max |Fᵢ| > N/(L₁+L₂).

An individual path can be exactly matched during strict acceleration. For h=C a^(−ε), ε>0, choose C=Uᵢ ε/(exp(εLᵢ)−1) to set its Fᵢ to zero. To approach the two-path lower bound, let Vᵢ=expm1(εLᵢ)/ε and take C=(U₁+U₂)/(V₁+V₂). This balances F₁=−F₂ and approaches the bound as ε↓0. The infimum is attained in the enlarged coasting class. The common-clock normalization has been optimized.

Two other normalizations have direct operational uses. Dividing each residual by its tensor distance gives the sharp infimum N/(L₁U₂+L₂U₁) of max |Fᵢ/Uᵢ|, with C=2/(V₁/U₁+V₂/U₂). If only the material Hubble rate at reception is independently calibrated, put Gᵢ=Fᵢ/b(1). The logarithmic mean of h/b(1) is at least one and larger on the longer interval. Hence U₂G₁−U₁G₂>N, giving the sharp infimum N/(U₁+U₂) of max |Gᵢ| using the first balanced family. Gᵢ/H_m(1)=Fᵢ/H₀ is the same physical residual. At illustrative a₁=0.8 and a₂=0.9 at least one fractional path mismatch exceeds **5.56%**. These are prospective design values. [Numerical approach to all three bounds](../experiments/two_cone_paths.py)

## A path residual becomes a timing test only with endpoint information

Let Eᵢ,O be tensor emission and reception in material time, ℓᵢ be the source's photon delay and Δᵢ be the measured reception delay. Equality of the actual photon and tensor comoving paths gives exactly

    Fᵢ/H₀ = ∫ from Eᵢ to Eᵢ+ℓᵢ dτ/a − ∫ from O to O+Δᵢ dτ/a.

These signed integrals account for redshift and finite endpoint durations. Bounds on the two lags and on a during the endpoint intervals give bounds on |Fᵢ|; e.g. |Fᵢ|≤H₀(|ℓᵢ|/a_min,source+|Δᵢ|/a_min,receiver). Thus a fractional distance failure is not an equally sized fractional arrival delay. Unconstrained intrinsic lags absorb a propagation shift. Spectroscopic redshift ordinarily dates the photon emission rather than the tensor emission; identifying their scale factors requires the lag and a clock expansion history. Noncommon reception epochs require new limits in the path integrals. Lensing, unequal source paths, runaway matter backreaction or independently altered atomic clocks would need new dynamics and calibration.
