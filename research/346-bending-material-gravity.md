# Does gravity remove the long-wavelength instability of the stress-free material?

**LV1/D47 and LV2.** The [test at ec4f35f](../ROADMAP.md) restores the metric equations in the proposed [bending material](345-bending-phase-foliation.md). Keep its action, a cubic periodic Minkowski background, T=t, isotropic winding q=2πn/L and vanishing homogeneous stress. Ordinary probes are minimally coupled to the metric with unit limiting light speed. Write the Einstein action as P²∫√−g R/2 with P>0. Study nonzero periodic Fourier modes. The lapse may vary spatially. Boundary terms on the torus integrate to zero. The nonprojectable foliation and its lapse-gradient term have established gravitational dynamics. The nonzero material winding adds another momentum source to the shift constraint. [Blas, Pujolàs and Sibiryakov](https://arxiv.org/abs/0909.3525v1) · [Jacobson](https://arxiv.org/abs/1001.4823)

## Constraint reduction at fixed physical wave number k

Work in foliation time T=t and spatial gauge with scalar spatial metric γᵢⱼ=e²ζδᵢⱼ. Transverse traceless modes are treated below. Let N=1+α, Nᵢ=∂ᵢb. Choose a cosine Fourier component for ζ,α,b and a sine component π along the longitudinal angle direction. The other quadrature yields identical equations. After suppressing the common spatial norm, the scalar quadratic Lagrangian is

    2L = P²(−6ζ̇²−4k²ζ̇b+2k²ζ²+4k²αζ)
         + M²[k²α²−(2/3)s² k⁴ b²]
         + F²(π̇+qkb)² − K(k²π+qkζ)².

The first line follows by expanding KᵢⱼKⁱʲ−K_tr² and the intrinsic spatial curvature. The trace-free part of ∂ᵢ∂ⱼb gives the second line's shear term. The spatial Laplacian on e²ζδ in three dimensions is e⁻²ζ(Δθ+∇ζ·∇θ), giving the term proportional to qkζ. This term is required even though the unperturbed material stress vanishes.

At k>0 the lapse equation gives α=−2P²ζ/M². Define

    G = P²−M²s²,        D = (2/3)M²s²k²−F²q².

The b-dependent terms in 2L are −k²Db²+2kb(F²qπ̇−2P²kζ̇). For D≠0 eliminate b to obtain kinetic and restoring quadratic forms in (π,ζ):

    kinetic = F²π̇²−6P²ζ̇²+(F²qπ̇−2P²kζ̇)²/D,
    potential = K(k²π+qkζ)² + 2P²(2P²/M²−1)k²ζ².

The determinant of the kinetic matrix is 4F²P²k²G/D. In the regular domain G>0 and M²<2P² the potential is positive definite. When D>0 the first kinetic diagonal and the determinant are both positive. When D<0 there is one negative kinetic eigenvalue, hence one negative generalized squared frequency for this positive potential. Gravity leaves the critical wavelength of the fixed-metric calculation intact in this domain. At D=0 the shift is a Lagrange multiplier for F²qπ̇−2P²kζ̇=0. The original equations have a static solution with nonzero periodic b, constant in time, and all three other scalar amplitudes zero. Its extrinsic shear need not vanish, so it is distinct from a homogeneous time relabeling. This boundary does not qualify for strict positivity. No inverse-D expression was used there.

For a transverse phase π_T take the transverse spatial metric vector to zero by the spatial diffeomorphism and call the transverse shift B_T. Then

    2L_T = G k² B_T²/2 + F²(π̇_T−qB_T)² − K k⁴π_T².

The reduced kinetic coefficient is F²Gk²/(Gk²+2F²q²)>0 for G>0. Each of the two tensor polarizations has kinetic normalization proportional to G and spatial normalization proportional to P². The affine phase Laplacian varies with the divergence and trace of the metric perturbation, so it supplies no transverse traceless mass term. The two tensor modes have c_T²=P²/G. There are two scalar, two transverse material and two tensor propagating modes away from the degenerate surfaces. The constant moduli of the box and homogeneous cosmologies require different boundary data.

## A tensor propagation cost

With 0<M²<2P² and 0<M²s²<P², stability of every nonzero mode requires D(k_min)>0, where k_min=q/n. Define δ_T=1−1/c_T², the fractional difference of the tensor and Einstein kinetic coefficients. The necessary and sufficient remaining condition for positive nonzero-mode quadratic forms in this box is

    (3/2)n²F²/P² < δ_T = M²s²/P² < 1.

For example M=P/2, s=1, F=P/10 and n=1 satisfy all the strict inequalities; any K>0 is allowed for the sign test. For fixed F/P and increasing n the lower limit can exceed even the permitted upper limit. For arbitrarily small F/P the bound on δ_T can be arbitrarily weak. If a propagation measurement supplies an upper limit on δ_T applicable to this same theory, background and matter metric, it also limits F/P for any specified n. No value of F, winding density, present cosmological propagation speed or observational likelihood is assigned here.

**Assessment.** The equal-input Einstein comparator has the same dynamical time, tensor normalization, angle kinetic and bending coefficients, omitted operators, torus shape, scalar boundary data and wound preparation. Its gravitational constraints give identical mode signs and tensor speed. The finite-volume viability result is stronger than the fixed-metric test because it includes all inhomogeneous metric modes. It is a classical quadratic result in a static box. It gives neither nonlinear stability, quantum control, a rolling cosmological source nor a calibrated vacuum threshold. A viable microscopic route needs the mechanism that selects the material operators and sets its winding scale relative to matter. The [independent referee](../reviews/2026-12-09-transfer/bending-material-gravity.md) identified an additional global condition. On the closed stationary slice the integrated lapse constraint has zero first variation and the quadratic energy of an isolated standing tensor with fixed homogeneous initial geometry cannot be supplied by a second-order correction. A first-order mean expansion can contribute the opposite sign. Hence these mode tests do not establish that arbitrary waves extend to exact compact initial data. An independent intrinsic-curvature coefficient also changes the tensor speed; [note 347](347-cell-stability-and-gravity-calibration.md) tests the joint static and cosmological response.
