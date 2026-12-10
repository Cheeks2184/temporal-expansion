# 417. Can a compression of the released finite-angle modes remove arbitrary high-k power exactly?

**LV3/O1, decision before choosing compression weights.** [The fixed fiducial](414-kids-finite-band-vector.md) responds to two sharp cuts. An alternative is to choose weights across all modes and source pairs to eliminate the unknown power. The test is whether fixed real weights can retain a response to low-k matter power while annihilating every localized change above a physical cutoff. Give both cosmologies the same angular statistics, source kernels and uncertainty class. This is a statement about the continuum projection at fixed background and calibration. It uses neither the measured shear vector nor a parameter scan.

## Continuum response

Use the flat-sky, flat-geometry Limber projection of note 412 with ℓ≥1, k=(ℓ+1/2)/χ, and real fixed radial weights Lᵢ(χ), including a scale-independent alignment factor if used. Assume integrable response to each test spectrum. For a finite set of real angular filters with ∫θ|Tₙ(θ)|dθ finite on a common compact interval define

    Wₙ(ℓ) = ∫ θ Tₙ(θ) J₀(ℓθ) dθ.
    B_w(χ,ℓ) = Σᵢⱼₙ wᵢⱼₙ Lᵢ(χ)Lⱼ(χ) Wₙ(ℓ).

The compression response to a change δP is ∫dχ∫dℓ [ℓ/(2π)] B_w(χ,ℓ) δP((ℓ+1/2)/χ,χ). At any fixed χ>0 with finite weights, B_w is entire in complex ℓ: compact θ support permits integrating the globally convergent Bessel series uniformly on each bounded complex disk. No source-kernel independence or absence of tomographic cancellations is assumed. The [COSEBI construction](https://arxiv.org/abs/1002.2136v2) gives these finite-support filters. The [BNT transform](https://arxiv.org/abs/1312.0430) nulls selected lens distances, while [k-cut shear](https://arxiv.org/abs/1809.03515) also uses explicit redshift-dependent multipole cuts on harmonic-space spectra. Those operations have different support hypotheses.

Suppose the integral vanishes for all smooth compactly supported δP on k>k_c, localized freely in both χ and k. It suffices to test nonnegative bumps, since the hypothesis is zero response even to adding power. The change of variables dℓ=χ dk has a strictly positive measure factor when ℓ≥1 and χ>0. Testing with bumps implies B_w=0 almost everywhere on the high-k region. By Fubini, for almost every χ it vanishes almost everywhere on a real open multipole interval. The identity theorem gives B_w(χ,ℓ)=0 for all ℓ at each such χ. The compression then annihilates every integrable low-k power response as well. The same argument applies to an open high-k subband wherever it covers a nonempty multipole interval at each lens distance that contributes to the desired low-k signal. There is no claim that all coefficients w must vanish; an exact geometric null can have nonzero weights and zero power response. A statistic constructed at one geometry may respond when geometry changes.

## Finite error budgets

For the physical question, exact nulling is stronger than needed. Let B(k,χ)≥0 be an externally justified envelope with |δP|≤B at k>k_c. In the same projection the maximal absolute bias in a scalar compression for this signed box of functions is

    ∫high dχ dk χℓ |B_w(χ,ℓ)| B(k,χ)/(2π),      ℓ=kχ−1/2.

This is an upper bound by the triangle inequality, attained in the measurable signed class by δP=B sign(B_w); for positive-spectrum or dynamically constrained perturbations it can be conservative. A divergent integral yields no finite budget by this route. Normalize wᵀCw=1 to express the bound in noise standard deviations. Weights chosen using training or mocks can be tested for simultaneous low-k response and a bounded bias before opening validation. Cancelling one or two fiducial tail templates imposes only finitely many linear constraints and supplies no such bound for arbitrary shapes. Without even a finite amplitude limit, any surviving positive bump with nonzero response can be scaled without limit in the mathematical uncertainty class.

**Judgments.** The result eliminates a particular way of declaring exact eligibility of a power-sensitive linear compression. It supplies no quantitative minimum leakage for approximately nulled modes. Redshift-linked nonlinear evolutions, jointly restricted matter and alignment shapes, other angular data or a tested response envelope may allow a useful comparison. Empirical adequacy and predictive performance for both models remain open. GR with the same source kernels, windows, covariance and uncertainty class inherits the identical obstruction. There is no explanatory saving. This is a supporting corollary of the finite-interval transform, subject to independent review. Next calibrate a common physical envelope and test the resulting loss in low-k information before evaluating measurements.
