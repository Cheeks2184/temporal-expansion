# 672 · Reference resolution limits the number of usable noise readings

**LV2/P4.** [Protocol 840f417](../predictions/clock-rod-resolution.md). In [671](671-clock-receiver-short-distance.md) an unbounded sequence of localized fluctuations compares geometry to material labels. Ask what happens if each cell must first admit good ordinary reference fields. Use a prescribed flat slice with ℏ=c=1 and physical coordinates y. This is a test of two necessary criteria for a specified protocol. It does not promote semiclassical references to a solution of quantum gravity.

## One material axis

Take one of [573](573-clock-local-action.md)'s three equal rods with physical gradient b>0 along y₁, mean normal rate zero. Quantize its canonical periodic fluctuations about the winding. On a cube centered at the origin of side ℓ take a smooth nonnegative normalized even weight w supported inside. Put v=(1+2y₁/ℓ)w, also nonnegative and normalized. In separate settings measure

    G=∫ w ∂₁X d³y,       P=∫ v ∂_normal X d³y.

Demand probabilities ≥.99 for |G−b|≤b/2 and |P|≤b/2 in the same preparation. These are design tolerances, not consequences of invertibility. Both are local derivatives, so a choice of lift of the circle-valued field does not affect them. Their canonical commutator has magnitude

    c = |∫ v ∂₁w d³y| = ℓ⁻¹∫ w² d³y ≥ ℓ⁻⁴.

Dropping the homogeneous mode leaves this unchanged. Use the regular Weyl representation for linear fluctuations. The spectral projections on two intervals of lengths b,b for this pair have product norm bounded by b/√(2πc). In the Schrödinger representation this follows by the Hilbert–Schmidt norm of the restricted Fourier transform, and multiplicity does not increase the operator norm. The sum of the probabilities is at most one plus the product norm by the [projection inequality](https://arxiv.org/abs/0707.4450) used in [640](640-clock-resolution-global.md). No joint measurement or Gaussianity is needed for the rods.

Consequently b²ℓ⁴≥2π(.98)². The homogeneous Friedmann budget 3b²/2≤3M²H² for the three equal gradients gives

    ℓ ≥ (π × .98²)^(1/4) / √(MH).

Here H is the rate entering the energy allowance, for example the launch value on the unperturbed expanding reference history. We grant the rods the entire background budget and assume no compensating negative density. This argument uses a canonical continuum field for the smeared derivatives. A regulator changing the commutator requires a new bound.

## One noise number per cell

Inside a physical cube of side L let n disjoint cells each pass the above width requirement, allowing arbitrary correlations. Then n≤[x√(M/H)/(π × .98²)^(1/4)]³, x=HL. Model the data as one centered real Gaussian vector with known positive definite covariance C versus exp(2δ)C. This idealizes the leading material scaling of 671 across a finite set. It omits mean shifts, changes of shape, state-dependent correlations and any additional readout from the rods. The supplied |δ|≤x⁴ f is generous for the opposite linear shifts in [664](664-clock-receiver-duration.md): twice its log-Jacobian derivative ceiling divided by six is below .515 x⁴ f when the mean source is bounded by f M²H². No bound on finite nonlinear remainders is inferred.

Whitening removes C. The relative entropy in the direction scaled versus unscaled is n[exp(2δ)−1−2δ]/2 ≤ nδ²exp(2|δ|). Pinsker's inequality and equal priors therefore bound excess success above chance by √(n/8)|δ|exp(|δ|). Run python -B -m experiments.clock_rod_resolution using the [driver](../experiments/clock_rod_resolution.py) and 534's rounded units.

| x | Cell ceiling rounded up | Excess at f=1 at most | Excess at f=x³ at most |
| --- | ---: | ---: | ---: |
| 10⁻¹⁶ | 9.606×10⁴¹ | 3.466×10⁻⁴⁴ | 3.466×10⁻⁹² |
| 10⁻¹² | 9.606×10⁵³ | 3.466×10⁻²² | 3.466×10⁻⁵⁸ |

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-rod-resolution.md). Identical weights give a zero commutator, so the specified tilt matters. The specified covariance-only protocol fails .99 in every case, even granting ideal signal transfer and independent access to the joint statistic. No measured limits on this hypothetical instrument enter. This does not bound all uses of quantum references, overlapping smearings or the number of modes per cell. It leaves empirical viability, predictive and explanatory advantage open.
