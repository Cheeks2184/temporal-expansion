# 706 · Positive spatial averages retain the four-site obstruction

**LV2/P1 and P4.** [Protocol eaa2114](../predictions/clock-quartet-positive.md). Use [705](705-clock-quartet-uncertainty.md)'s linear radiation-slice rates and gradients, now allowing any additional harmonics in the state. In torus angles X,Y,Z each of period 2π consider a real translated kernel of unit spatial average and only the homogeneous and quartet Fourier coefficients. In complex notation it is

    W=1+2 Re[exp(iZ) D(X,Y)],
    D=d₁ exp(iX)+d₂ exp(−iX)+d₃ exp(iY)+d₄ exp(−iY).

Normalize by the physical volume when integrating. Nonnegativity for every Z is equivalent to |D|≤1/2. Convolution multiplies each signed nonzero coefficient by its corresponding weight up to conjugation. All still change sign under the axial half translation. The axial commutator at a quarter translation becomes c_W=c Σ|dᵢ|²/4, where c is 705's signed-filter value. The same-center gradient and rate still commute. Quarter translation maximizes the absolute axial bracket for that weight by the sine bound.

By Parseval Σ|dᵢ|²≤1/4. A single traveling spatial harmonic plus its conjugate attains it, for instance W=1+cos(Z+X). Equality requires |D| constant. For any support of at least two nonzero coefficients choose a linear functional on the transverse lattice with unique distinct extremes. In |D|² the Fourier coefficient at their difference is the single nonzero product of the extreme coefficients. Hence the maximum ratio c_W/c is 1/16 and requires only one pair. If all four gains must be nonzero, 1/16 is a supremum by mixing in the positive quartet kernel below. This concerns Fourier support, without fixing a direction of propagation in time.

With equal magnitudes d, choose X,Y independently so each opposite transverse pair has magnitude 2d. Flipping one pair by π gives both relative signs, so at least one resultant has squared magnitude at least 8d² by the parallelogram identity. Thus d≤1/(4√2). The nonnegative weight

    W=1+(cos Z cos X−sin Z cos Y)/√2

attains this and c_W/c=1/32. The projection inequality of 705 then gives p≤3/4+4π μ√Z_kin/E² with Z_kin the velocity Hessian. Since μ√Z_kin/H²<3 at the same local benchmark, h≥13 excludes .99 in this prescription. This uses the displayed maximizing equal-magnitude kernel. Positive weights arbitrarily close to unity suppress the commutator and need not fail. At h=10⁶ the upper bound is below .750000000038. These bounds hold with arbitrary spectator entanglement because the finite probability test only uses the smeared quadratures. The same physical box and homogeneous charge convention as 705 are required at each h.

**Scope.** Each weight covers the torus. There is no assertion that a sharply localized detector implements the average. At linear order the spatial axes can be identified with the background orthonormal frame. Any classical field with everywhere future timelike gradient in that frame retains this property after positive normalized averaging by convexity. The same statement for a signed projector would fail. The quantum argument uses separate measurement choices and a fixed homogeneous rate. It supplies no joint pointwise law for noncommuting field operators, and replacing the exact gradient by its linearization need not preserve causal type.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-positive.md). Equal Fourier gain and positivity impose a precise cost in this finite family. The linear obstruction survives that cost. The comparison uses the same canonical law in the reconstructed matter description, a specified spatial filter and a supplied reference state. It determines neither a measured cosmological effect nor a causal failure of the classical action. No predictive or explanatory advantage follows.
