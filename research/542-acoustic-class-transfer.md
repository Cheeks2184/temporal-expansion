# 542 · Smooth late growth with a multi-species incoming state

**LV2/P2 and LV3/O1.** [Registration 5eac48f](../predictions/acoustic-class-transfer.md). Use the two fixed primary points of [535](535-wigglez-growth-geometry.md), β=0 and their linear adiabatic CLASS solutions with baryons, cold dark matter, photons, relativistic species and a massive neutrino. Replace the analytic dust boundary of [541](541-acoustic-growing-bound.md) by model-dependent incoming data at redshift one. This changes both background and normalization. See [CLASS](https://arxiv.org/abs/1104.2932) and the [build manifest](../data/class-growth.json).

From Newtonian-gauge transfers average δ and θ of cold matter and baryons with physical density weights. Form M=δ+3ℋθ/k², P=−θ/ℋ and Weyl potential W=(Φ+Ψ)/2, keeping the two potentials distinct. M is the pressureless comoving combination. Use H in inverse Mpc and ℋ=aH. Evolve the approximation from the computed solver values M_i,P_i at a_i=1/2 with prime denoting d/d ln a,

    M_s′=P_s,    P_s′=1.5 Ω_cb M_s−(2+H′/H)P_s,    W_s=W_i (M_s/M_i) a_i/a.

The source includes only the cold and baryon density fraction. The actual H and initial Weyl calibration include all species. In particular this tests the evolution of the potential after calibration and cannot detect an error in its initial amplitude.

## Registered replay

Run python -m experiments.acoustic_class_transfer /path/to/class with one thread, the build and package setup of 535 and the [driver](../experiments/acoustic_class_transfer.py). Use k/H₀=150×4^(j/8), j=0,…,8, converted to h/Mpc by multiplying by 100/299792.458. Interpolate the signed transfer combinations with cubic splines in ln k and log H with a cubic spline in ln a. Evaluate at z=1, 0.73, 0.60, 0.44 and 0. Double the CLASS background sampling from 40000 to 80000 alongside the power and transfer refinements of 524. All six largest absolute errors occur at z=0 and k/H₀=150. Entries are signed approximate/full minus one.

| Cosmology | M | P | W | Maximum change on refinement |
| --- | ---: | ---: | ---: | ---: |
| Rolling | −0.00008519 | −0.00040417 | −0.00035896 | 0.000001412 |
| ΛCDM | −0.00008292 | −0.00039570 | −0.00034447 | 0.000000051 |

**Judgments.** Conditional computed supporting corollary. Both pass the registered 1% screen and 0.0001 refinement requirement. A similar residual occurs without a dark wave. Assigning the whole error to the rolling field would require a separate decomposition. This is a linear solver check at discrete points. It neither validates the primordial state, nonlinear matter transfer or survey response nor scores another observation. The smooth description is supplied the expansion and three initial transfers at every mode. It does not derive them. Neither a predictive preference nor an explanatory saving follows.

**Numerical scope.** [Independent replay](../reviews/2026-12-12-transfer/acoustic-class-transfer.md) tested a separate massive-relic hierarchy without the fluid switch. The largest sampled discrepancy rose to 0.0481%, still below 1%. This additional sensitivity exceeds what grid refinement alone suggests. Neither run guarantees exact kinetic evolution.
