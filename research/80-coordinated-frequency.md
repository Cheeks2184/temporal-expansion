# Using only redshifts on a coordinated schedule of light returns

At 7bfe9c8 the question is whether N designed redshift measurements can resolve local acceleration at coasting to the order already obtained by N timed returns. The benchmark with uncoordinated quasi-uniform emissions is N⁻³⁄⁴. The two last-return anchors and local clock calibrations are retained. No interior reception date may be supplied to the reconstruction. The test is whether the unknown displacement of the true reception survives differencing two parallel sequences of prescribed launches. The earlier empty-arc construction is a counterexample to any rate faster than N⁻¹ in the exact experiment. [Finite-cadence experiment](66-winding-cadence.md) · [Timed rotation schedule](71-coordinated-returns.md) · [Slater on rotation gaps](https://doi.org/10.1017/S0305004100042195)

## Frequency and reception geometry

Use the same flat FLRW metric, comoving proper clock, fixed positive scale t₀ and identified null paths of lengths a,b in ct₀ units. On a fixed closed log-proper-time slab [A,H] of width at least a+b let y=log(t/t₀), B′=g>0 and S=log g. The scale factor is exp(y)/g(y); at the calibrated event y=0 use g(0)=1, g′(0)=0. The target dimensionless signed tidal acceleration is −g″(0). Assume fixed upper/lower bounds on g, uniform bounds on |g′|, |g′′′| and slack around coasting. These control g″ as well on a fixed nonzero slab by Taylor interpolation. In particular S has three bounded derivatives. Assume a/(a+b) is an irrational of bounded type. The specified calibration and anchors use material clocks; a change of time coordinate does not alter the observations.

For a pulse of length ℓ the true log reception Y solves B(Y)−B(e)=ℓ. The observable is redshift relative to coasting in log units,

    fℓ(e) = Y−e−ℓ + S(e)−S(Y).

Write Dℓ(e)=Y−e−ℓ. The derivative of the proper-time reception map exp(e)↦exp(Y) is exp(ℓ+fℓ), and Dℓ(H−ℓ)=0 is the last-return anchor. Select a uniform support grid with O(q) points on each visible launch interval. If each report agrees with coasting to log tolerance δ, interpolation of the C³ residual through three neighboring grid points gives sup|fℓ|≤C E, E=δ+q⁻³. The map Y has three bounded derivatives from the implicit equation and the rate priors. The frequency derivative identity gives Dℓ′=exp(fℓ−Dℓ)−1. Integrating the proper-time map from its anchor first gives sup|Dℓ|≤CE, and the identity then gives sup|Dℓ′|≤CE.

A nominal edge from e to e+ℓ obeys

    S(e+ℓ)−S(e) = Jℓ(e)−fℓ(e),
    Jℓ(e)=Dℓ(e)−[S(e+ℓ+Dℓ(e))−S(e+ℓ)].

Crucially, |Jℓ′|≤CE by the two bounds on Dℓ and the bounds on S′,S″. This smoothness of the unobserved displacement lets a second launch word cancel its leading effect without timing the pulses.

## Two walks on the same interval

Start at zero on the length a+b rotation circle. Take q steps of +a modulo a+b, using either +a or −b on a length-(a+b) subslab containing the event. Each signed edge is observed by launching a forward pulse at its lower endpoint. For a convergent giving inward signed displacement η with |η| comparable to q⁻¹, the endpoint is η; at an interior event this representative agrees for large q. Successive suitable denominators have bounded ratios. The q+1 distinct phases have circular gaps bounded below by c/q. The distances between their extreme representatives and the two slab boundaries sum to one such gap. Move every vertex by the same signed k with |k| comparable to 1/q toward the boundary with greater clearance. Both words have identical signed increments and lie entirely in the slab. The choice of k is known in advance. At an upper boundary take the representative closed at that end and the opposite convergent. Count two q-edge words, the support grid and the two anchors, all O(q) observations.

Sum the nominal-edge identity on the two words and subtract. On the sampled launches |fℓ|≤δ; on the translated pair |Jℓ(e+k)−Jℓ(e)|≤CE|k|. This proves

    |S(η+k)−S(η)−S(k)+S(0)| ≤ C q (δ+|k| E).

Dividing by |η k| gives the mean of S″ over a signed difference rectangle, differing from S″(0)=g″(0) by at most C(|η|+|k|). Therefore |g″(0)|≤C(q³δ+q²E+q⁻¹). With q comparable to min(N,δ⁻¹⁄⁴), and order N for exact measurements, the optimal-design ambiguity is **Θ(max(N⁻¹,δ¹⁄⁴))**. The matching finite-count lower history in note 71 has identical durations and frequencies for every queried edge, including on the coasting transcript of a deterministic adaptive schedule. The [anchored continuous ripple](65-winding-slab.md) gives a separate δ¹⁄⁴ lower bound even with continuous frequency coverage. These are deterministic set bounds at coasting, with uniform tolerances, known path labels and a priori regularity. They do not measure cosmological acceleration.

With both observables independently bounded by δₜ and δ𝓏, a union of the timed and frequency schedules costs only a fixed count factor. The *same* anchored ripple has amplitude n⁻¹ in acceleration, uniform duration error O(n⁻⁵) and frequency error O(n⁻⁴). Taking a denominator large enough to meet both tolerances, and using the empty-arc history for exact data, gives **Θ(max(N⁻¹,min(δₜ¹⁄⁵,δ𝓏¹⁄⁴)))**. Neither a timing-frequency covariance model nor access to extra intermediate clock readings enters this result.

The schedule can be fixed before δ is known. Include both words at every inward convergent up to cN and use one shared support grid. Denominators grow at least geometrically every two levels, so the total count remains O(N).

The [numerical check](../experiments/coordinated_frequency.py) uses a smooth anchored noncoasting history with g″(0)=−0.05083. The mixed slopes are −0.03216 and −0.04788 at q=21 and 144. It solves the implicit time of every pulse strictly to check the edge identity. Individual displacements reach 0.00747 in log time, while the two telescoping sums agree with their endpoint differences within 2×10⁻¹³. No reconstructed flight time is an input to the acceleration bound.
