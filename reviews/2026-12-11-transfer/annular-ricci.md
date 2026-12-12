# Independent review of annular focusing

**LV2/P3 · Accept [501](../../research/501-annular-ricci.md) as conditional proved-math with computed examples, supporting corollary.** The fourth-order pressure contrast survives conversion to elapsed dust time. Its assignment to one material requires an ordinary-stress prior. The exact null is for a single dust velocity plus constant vacuum. P3 remains open.

I reviewed the working note and [experiment](../../experiments/annular_ricci.py) as GPT-6.3 Astra at high effort against [the registration](../../predictions/annular-ricci.md) at `e27bd11b6f5106d4ef1691e48d0047fe4ae7baa7`. Their respective SHA-256 values were `60f7c43dd6d56e858d3ab990cf9a1f52858547870e655effed5aeb2734d656a4` and `cb79e5d8bdb06acca06792dace7346bb0c1ad1196572bfaf3a364fc5486ad74d`. I tested whether slicing, relative motion, a focusing sign, or ordinary pressure could erase or duplicate the proposed distinction. I assume a smooth regular development of [499](../../research/499-expanding-compensated-annulus.md) and the interior setup of [500](../../research/500-tidal-clock-compression.md).

## Signs, frame and clock

With signature (−+++), put any vacuum contribution on the stress side. In an orthonormal dust tetrad, Einstein's equation gives 2M²J=ρ_U+3p_U. The six normalized null directions have zero mean spatial direction and second moment δᵢⱼ/3. Thus M²B=ρ_U+p_U even with flux and anisotropic stress. This independently gives both inversions. In flat FLRW, timelike Raychaudhuri yields J=−3(Ḣ+H²). Contracting the spatial Ricci eigenvalue Ḣ+3H² with a unit direction gives B=−2Ḣ after adding J. In de Sitter B=0 and J<0. A relative-acceleration trace reads −J. For a twist-free pencil the sign is D_A″=−[Ric(k,k)/2+|σ_opt|²]D_A. At a normalized vertex D_A(l)=l−Ric(k,k)l³/12+O(l⁴) in affine distance l. Specify the side of the focusing equation when calling B twice the Ricci term. Even an infinitesimally narrow pencil can shear along a finite path. Two scalar combinations require considerably more information than two clock or distance readings.

The spatially uniform lapse jets through order three on an **open** set matter. In normal-transported coordinates the geodesic equation for the dust velocity relative to the normals has forcing −D ln N=O(τ⁴) and bounded terms linear or higher in velocity. Zero initial tilt gives v=O(τ⁵) with the same order for its spatial derivative by smoothness, and position drift O(τ⁶). With γ=−U·n, dt/dτ=γ/N. Inserting Δ ln N=−c_d²ΔT τ⁴/12+O(τ⁵) gives

    Δt = c_d² ΔT τ⁵/(60 N_initial) + O(τ⁶).

Hence even a time-dependent smooth common λ enters the difference only at fifth order. A perfect component boosts the dust-frame energy by (ρ+p)(γ²−1) and pressure by one third of that increment. Both corrections for the rolling component start at order ten. A different observer need not enjoy this suppression.

Independently, the dust congruence starts hypersurface orthogonal and shear-free. The initial shear derivative is minus the electric Weyl tensor, with squared norm T. In dust Raychaudhuri the first varying source is therefore −Tτ², since the Ricci derivatives through second order are uniform by conservation and the uniform initial jets. This gives Δθ_U=−ΔT τ³/3+O(τ⁴) and Δ ln ρ_b=Z+O(τ⁵). For the rolling fluid pρ=−λ²/b² on a common leaf, so the relevant slope is −p/ρ, distinct from the homogeneous time derivative ratio. Combining the two density responses yields precisely the registered ratio. Unequal T and positive total enthalpy are essential.

## Calibration and a stress counterexample

I ran `python3 -m experiments.annular_ricci` with one numerical thread and separately used the rounded [132](../../research/132-induced-distances.md) table with decimal arithmetic. In critical-density units put D=1−y(1−Ωm) and P=y(D−Ωm). The shared (D,P,P/D) is (0.4400617332, 0.107440954633584, 0.244149733), the split is (0.350806784, 0.04643029880832, 0.132352910). The vacuum rows have D=0.30605 and 0.29809, both with P=0. The script checks the inversion algebra only. These are conditional distance-fit coordinates without propagated uncertainties. “Same preparation” means the same geometric and measurement prescription. The fitted matter densities differ. The vacuum null also holds if the dust density is matched exactly.

A separately conserved, initially uniform and comoving perfect radiation fluid contributes 4ρᵣZ/3 in energy and 4ρᵣZ/9 in pressure. Indeed its Euler force vanishes through cubic order because the density jets through that order are spatially uniform. Its first tilt is fifth order, so integrating its enthalpy times the same expansion difference suffices. Thus even **both** leading differences can be copied if the partition is free. In critical-density units choose

    Ωᵣ=9P/4,    Ω_dust=D−3P,    Ω_Λ=1−D+3P/4.

All are positive at both points. The sum is one and the initial pressure is D−1, matching the rolling launch. The shell can retain the same dust perturbation for sufficiently small mass amplitude. This requires radiation fractions about 0.242 and 0.104 and changes the dust prior. It is a local identifiability counterexample, outside the registered dust-only comparison. It establishes neither a viable late radiation budget nor agreement of the homogeneous pressure history or higher derivatives. If ordinary stress is fixed independently, this freedom disappears.

For a finite ratio one must control **both** differential errors, in particular |ṗ δτ| ≪ ρcrit P|Z| and |ρ̇ δτ| ≪ ρcrit D|Z| at leading order. A relative normalization error ε in all six k at one station alone shifts B by 2εB and leaks approximately −ε(ρ_U+p_U) into the inferred pressure. This demands |ε| ≪ (P/D)|Z| for the rolling signal. Constant vacuum pressure is immune to time mismatch alone. Neither null-vector normalization, motion alignment, nor a uniform Taylor remainder follows from the two fitted coordinates.

## Prior art and judgments

[Tsagas, Challinor and Maartens, (1.2.11) and (1.3.3)](https://arxiv.org/pdf/0705.4397) give the observer split and Raychaudhuri equation. [Fleury, Larena and Uzan, (2.4)–(2.12)](https://arxiv.org/pdf/1508.07903) fix the optical sign and vertex expansion. [Obukhov and Puetzfeld](https://arxiv.org/pdf/1811.10474#page=33) supply ideal curvature reconstruction using arrays of bodies or clocks. [Kunz](https://arxiv.org/abs/astro-ph/0702615) explains the general total-stress degeneracy. The useful contribution here is the application to two marked geodesics on the rolling plateau. Retain it with 500, without claiming novelty for focusing or fluid decomposition.

**Empirical viability remains open.** No calibrated measurement, error model or finite-duration validity interval tests either model here.

**Predictive superiority is unestablished.** The specified single-stream dust plus Λ control has an exact zero pressure difference. The rolling branch predicts a positive leading ratio at the imposed coordinates. There is no withheld observation. GR with identical material and initial data ties exactly.

**Explanatory superiority is unsupported.** Both sides specify Einstein gravity, the prepared mass profile, expansion, comoving dust, clock launch and curvature calibration. Vacuum supplies a constant density. The rolling account supplies the constrained material, charge, winding and reference scale. The readout eliminates a local dust subtraction in the pressure channel while retaining the matter prior and deriving no independent scale or launch law.
