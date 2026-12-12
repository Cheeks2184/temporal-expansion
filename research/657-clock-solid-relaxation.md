# 657 · A fast unstable band in the matched elastic construction

**LV2/P2.** [Registration dc45372](../predictions/clock-solid-relaxation.md). The positive principal energy in [656](656-clock-driven-solid.md) does not guarantee stability at finite wavelength. Test the actual sequence on a prescribed smooth expanding FLRW metric. The mechanism is related to the [adiabatic instability of coupled matter](https://arxiv.org/abs/0709.1128). Here a trial displacement along the rolling history suffices, without assuming instantaneous equilibration of any scalar.

## Matter equations and a forced direction

Take finitely many canonical scalars with energy potential U(n,q) including all unsheared solid energy and a shear modulus μ. No entrainment here. Write v=q̇, M=nU_n, K=n²U_nn, b=nU_qn and C=U_qq. On the matched target history with g>4/9,

    M=W−|v|²,   v̇+3Hv=−U_q,   ṅ=−3Hn,   Ẇ=−3H(1−3g)W.

The last relation uses the target derivative dp/dρ=−3g. Differentiate the first two relations on the trajectory to get the exact identities

    b·v=3H(K+3gW−|v|²)−2v·v̇,
    C v=3H b−v̈−3Ḣv−3Hv̇.

For a real longitudinal mode with comoving label displacement ξ (choose sine sign so δn/n=kξ in the cosine mode), let Q be the scalar perturbation amplitude. The quadratic matter Lagrangian up to a common spatial factor is

    a³/2 [ M a² ξ̇² + |Q̇|² − (K+4μ/3)k²ξ² − 2kξ b·Q − Qᵀ(C+k²/a²)Q ].

Indeed n/n_background=1+div ξ−a²|ξ̇|²/2 through second order for this rank-one gradient. The shear term has vanishing first variation. This calculation varies all dark fields with the metric held fixed and makes no subhorizon Einstein constraint claim.

## A wavelength below the principal regime

Use a star for evaluation at a fixed interior epoch. Send δ=|v_*|/√W_* to zero, along a sequence of matched theories. Assume |v|, |v̇|/H, |v̈|/H² are O(δ√W) on a common neighborhood. Assume K/W, μ/W, δb/(H√W), δ²C/H² and their first e-fold derivatives are bounded uniformly. Require the principal inequalities of 656. These assumptions permit bounded turning at bounded speed derivatives but exclude singular transverse masses beyond this scaling. They hold in 656's construction with constant v, ε tending to zero, since there n²A=K+3gW−v², b=3Hn²A/v and C=9H²n²A/v²−3Ḣ.

Set τ=H_*(t−t_*)/δ, x=a_*√M_* ξ, and choose a comoving torus harmonic nearest k/a_*=rH_*/δ for fixed r>0. The scaled wavenumber error is O(δ) at fixed period. Pass to a subsequence where the bounded starred coefficients and e=v_*/|v_*| converge. Write their limits as

    l=lim (K+4μ/3)/W,   m=lim μ/W≤1,   B=lim δb/(H√W),   D=lim δ²C/H².

On any fixed finite τ interval the equations converge uniformly in first-order coefficients to Y''=−S Y for Y=(x,Q), with

    S = [ l r²     r Bᵀ    ]
        [ r B      D+r² I  ].

The scale factor and M change fractionally by O(δ) there, the friction coefficients vanish in scaled time, and bounded scaled derivatives freeze the other entries. The identities give B·e=3(l−4m/3+3g_*) and De=3B. Thus the vector (1,−r e/3) has quadratic form

    r²(4m/3−3g_*+r²/9) ≤ r²(−d+r²/9),   d=3g_*−4/3>0.

Every 0<r<3√d forces a negative eigenvalue. At r²=9d/2 the growth exponent in τ is at least 3d/(2√(1+d/2)). This is a band of modes in the small-δ limit, even when the separate short-wave characteristics are all real. For the explicit one-clock family the scalar mass tends in scaled units to 3√d as ε tends to zero, so this choice has physical wavenumber below the scalar mass.

## What grows

Normalize a growing eigenvector with initial |Y|²+|Y'|²=1, including its growing derivative. The limiting phase-space norm increases exponentially. For any prescribed finite gain choose a finite scaled time giving twice that gain. Continuous dependence of the finite-dimensional linear system then gives the desired gain for all sufficiently small δ on the subsequence. A failing sequence would itself have a convergent subsequence obeying the same strictly positive lower exponent, excluding failure uniformly for each fixed gain. One can multiply both initial and final amplitudes by any common small factor, including δ to keep initial physical gradients bounded. Time elapsed in Hubble units tends to zero. This is failure of a uniform linear estimate across the family, not infinite growth at fixed coefficients.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-solid-relaxation.md). The construction approaching the principal bound is a poor stability witness for these finite wavelengths. If a fixed physical cutoff lies below the tested band the limit does not prove an instability inside that effective theory. Self-gravity, generic kinetic mixing, rapidly turning paths and actual fluctuation amplitudes remain outside the proof. No physical failure of the original compact law or the single scalar of 576 is implied. No survey comparison, predictive gain or explanatory saving follows.
