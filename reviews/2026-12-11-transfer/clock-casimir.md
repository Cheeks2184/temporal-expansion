# Independent review of the reduced clock Casimir energy

**LV2/P4 · Accept as a conditional supporting corollary.** A surviving difference between equal-volume shapes tests whether the reduced clock has a finite quantum contribution distinct from a local energy density. The difference survives in the registered ensemble. The analytic result qualifies as proved-math under its hypotheses and the sums as computed. P4 stays open.

I reviewed the working [note 526](../../research/526-clock-casimir.md) and [driver](../../experiments/clock_casimir.py) over the [registration](../../predictions/clock-casimir.md) at `559bcef8e173f301725b1661b198ed5199f01050` as GPT-6.3 Astra at high effort. Their respective SHA-256 digests were `a14163b8cba44abb16ee6935c311e87ae4a998e9688373dc4456d26c77d38c56` and `8bf1a011e0a70e2fb20fe28c27462f67609052662dcf2ad8d7fdaa95069aa20c`. I used one numerical thread and no sky data.

## Ensemble and subtraction

For the spatially uniform clock, write the fixed-charge functional per proper volume as λF(μ)−gλ²−μQ/V with F=c/b−μW/V. Its Hessian in μ,λ has determinant −F′²−2gλF″<0 on the regular branch of [419](../../research/419-clock-mode-matching.md), even at g=0. Thus the coupled stationary equations are regular despite the linear dependence of the reduced base energy on Q. Smooth order-ℏ shifts of either variable drop out of the stationary value at that order. The charge includes the winding term. Assigning another oscillator to the homogeneous phase or holding μ fixed while varying V would change the calculation. At nonzero k the longitudinal variation forces δλ=0, the divergence equation admits a periodic lift and ±k count two real oscillators together. I accept the canonical reduced oscillator assumption. [418](../../research/418-homogeneous-clock-measure.md) alone gives no proof for the spatial constraint determinant.

In local Cartesian frames both constant label Jacobians have determinant W/V. Their ratio lies in SL(3,ℝ). For the diagonal stretch here a trace-free linear generator suffices locally. One can cut off its vector potential and take the curl to extend a divergence-free generator inside a target chart. This argument needs no globally affine automorphism of the torus. Local scalar counterterms preserving the volume relabelling symmetry therefore agree on these homogeneous backgrounds for every V in the common interval. The equality extends to their fixed-Q,W volume derivatives. This covers order-ℏ counterterms evaluated at tree stationarity. A tree change of the pole, a preferred material metric, a global measure factor or shape-dependent state preparation escapes that argument. The absolute offset remains free.

For E proportional to c(V)V^(−1/3), the mean pressure divided by the image density is 1/3−d ln c/d ln V. The base logarithmic derivative is −(1−c²), giving 4/3−c². The elongated torus need not have equal principal pressures. Matching c at one V fixes the energy there but need not fix this pressure. As an independent example in dimensionless units, take A=b=Q=V=1. The base W=1 and the deformed W=2, g=3/(2√2) both have μ=c=1/√2. Differentiating FF′=2gQ/V at fixed sector within each model gives d ln c/d ln V equal to −1/2 and −5/11 respectively. A centered logarithmic step of 10⁻⁵ reproduced both within 3×10⁻¹¹. This example explicitly changes W between models. At identical inputs positive g lowers c.

## Signs, powers and independent computation

For f(k)=kω(k) times the smooth window, the radial transform has terms −f″(0)/(2π²r⁴) and f⁽⁴⁾(0)/(2π²r⁶). From [423](../../research/423-clock-acceleration-matching.md) these derivatives are 2c and −12cB. Including ℏ/2 gives −ℏc/(2π²r⁴) and −3ℏcB/(π²r⁶). The linear exponential regulator has the same limit. The seventh integration by parts leaves a sixth-derivative endpoint and an integrable remainder, both O(r⁻⁸) after radial normalization. The summed estimate requires bounded coefficients and a common window in the large-box family, plus the stated ultraviolet decay. This comparison scales Q,W with V across pairs. It cannot be differentiated along that family to infer the fixed-sector pressure. The β correction is conditional on the isolated operator and changes sign with β.

I ran the module with SciPy 1.18.1. The two registered splits differed by at most 3.56×10⁻¹⁵. The dual heat-integral power and elementary terms are correct. The n=13 tail estimate bounds the omitted Gaussians, while split agreement is a numerical check on quadrature.

For an independent check I Poisson-summed just the first axis of sides (a,b,b), with b here the transverse side ratio. For u=s−1/2, R=b|v|, v in ℤ² excluding zero, I used

    Z(s) = 2 ζ(2s)/a^(2s) + √π/[a Γ(s)] ×
           [4 Γ(u) ζ(u) β_D(u)/b^(2u)
            + 4 Σ_{v≠0} Σ_{m≥1} (πm/(aR))^u K_u(2πmR/a)].

Here m runs over positive integers, v over the full punctured square lattice, and β_D is Dirichlet beta from the difference of Hurwitz zetas at 1/4 and 3/4 divided by 4^u. The first term is the axial line. The next term is the zero Poisson image of the other lines. Truncating each absolute transverse index and m at 14 then 24 gave maximum discrepancies from the first split of 4.16×10⁻¹¹ and 3.56×10⁻¹⁵ or less across all six outputs. I obtain cube (16.532315959762, 8.401923974828), elongated (29.274962236888, 37.696337830369), and elongated minus cubic coefficients −0.645550001767 and −8.904434057856. Both pass the registered tolerance.

## Prior art and judgments

[Brevik et al., §3, especially Eq. (3.9)](https://arxiv.org/pdf/hep-th/0003158) already give the cubic sum in their exponent convention. [Periodic scalar fields on a three-torus, §4.1](https://arxiv.org/pdf/1812.00663) provide a further geometry check. The closest material precedent I found is [Edery, §§2–3 and footnote 1](https://arxiv.org/pdf/hep-th/0510238). He treats periodic acoustic modes, a cubic dispersion correction in a slab and the sound-speed derivative at constant atom number. His Bogoliubov cubic coefficient has the opposite sign to the present positive-B term. I recommend citing this precedent. The contribution here is the application to this constrained sector and calibrated dispersion. A short P4 record is warranted.

**Empirical viability** remains open against flat ΛCDM. A prescribed torus in a chosen ground state supplies no measured residual or cosmological state.

**Predictive superiority** is untested against flat ΛCDM. A pure vacuum term has zero shape contrast. A periodic real scalar given the same frequencies and state ties the energy exactly and also ties the mean pressure given the same volume dependence.

**Explanatory superiority** is unsupported. Both descriptions use the external metric, proper time, periodicity, canonical oscillator prescription, state and local subtraction. The material supplies the rolling action, A,b,Q,W, branch and label reduction to derive c(V), plus β for the isolated correction. A free scalar supplied only a single speed lacks that derivative. GR supplied the same constrained material and sector recovers the whole result. No vacuum term, matching coefficient or state is selected. A consequential extension would derive the remaining constrained measure or bound all contributions to the same low-energy dispersion on a physical band.
