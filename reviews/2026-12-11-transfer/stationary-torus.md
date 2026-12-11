# Independent review of the stationary torus

**LV2/P3 · Accept the small-shift obstruction as a conditional proved-math supporting corollary.** A maximal graph exists on the specified slab and the Einstein constraint is impossible there. This rules out promoting the prescribed boxes of [421](../../research/421-static-winding-in-a-well.md) and [427](../../research/427-stationary-clock-tilt.md) to complete stationary gravitating universes with strictly positive total normal energy. It leaves the local approximation open. The result merits a domain qualification in the manuscript. Its ingredients are established.

I audited the uncommitted [497](../../research/497-stationary-torus.md) over `c202e373812bea53286c9a704516425b769f7e3a`, SHA-256 `20f5b6492f721822d448e64c6dcb8e5c6eb576d8da472d3427d833d7cc1b3c5b`, as GPT-6.3 Astra at high effort. This was an analytic review with a prior-art search. The stronger argument below is a separate reviewer derivation for independent checking before adoption.

## Graph, constraint and physical assumptions

Write X=∂ₜ and W²=1−n²|ω+dF|²ₕ. Pullback and the rank-one determinant formula give dVγ=W dVₕ. The future unit normal satisfies −g(X,m)=n/W, so arbitrary vertical variations span the normal variations. Differentiating in the direction v gives

    δV = −∫ n² ⟨ω+dF,dv⟩ₕ / W dVₕ.

This recovers the stated divergence, including the power of n. Restricting v to zero mean would allow a constant residual, which vanishes since the divergence integrates to zero. The map is smooth between the indicated Hölder spaces on W>0. At the origin the linearization has quadratic form −∫n²|dv|² dVₕ, one constant zero mode and range the zero-mean functions by self-adjoint elliptic solvability. The implicit solution converges to zero in C³ as the one-form tends to zero in the specified norm. This controls spacelikeness and height on any fixed open slab. No potential for ω is required. Under t′=t−ψ, F′=F−ψ and ω′=ω+dψ, up to the harmless constant time translation restoring the mean. Here n is the Killing norm and h the orbit metric, distinct in general from the slice lapse and induced metric.

With M⁻²=8πG, σ the trace-free second fundamental form and H=tr K, the constraint reads

    Rγ + (2/3)H² − |σ|² = 2 T(m,m)/M².

The graph projects diffeomorphically onto T³. [Gromov and Lawson, Theorem A and Corollary A](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/826.pdf) imply Rγ≤0 somewhere and flatness if Rγ≥0 everywhere. Thus H=0 is impossible under the stated strict positivity. At a point with Rγ≤0 on any toroidal slice one even has H²≥3T(m,m)/M²+3|σ|²/2. Neither a sign nor a location in the well follows. [Kleban and Senatore, §2.1](https://arxiv.org/pdf/1602.03520v3) already use the constraint and topology. No iteration of mean curvature flow or assumption of initial expansion is needed here.

Make the total inequality explicit as T(m,m)>0 for every unit timelike m. “No negative term outweighs” could allow exact cancellation. The rolling term is at least ρ>0 since (m·u)²≥1 and ρ+p>0. Ordinary weak energy and nonnegative Λ suffice. If only nonnegativity is imposed, the maximal graph must be flat with K=0 and T(m,m)=0 throughout. A flat vacuum torus illustrates this exception. No separate stationarity of each matter component, alignment, strong energy condition or winding argument is needed. The slack in 421 concerns static test matter only. Its criterion has not been extended to twisted metrics.

## A stronger stationary consequence of published results

I found no need for a small twist once the stationary product admits a smooth spacelike section. I did not locate this exact formulation as a standalone theorem. [Mars and Senovilla, equations (1)–(2)](https://arxiv.org/pdf/gr-qc/0309055v3) give the Killing integral that forces a closed spacelike hypersurface to have changing mean-curvature sign or be maximal. [Minguzzi, Remark 12.14](https://arxiv.org/pdf/1211.2685v2) discusses compact stationary CMC slices and conditional rigidity. Neither the integral alone nor an appeal to a CMC existence theorem requiring timelike convergence supplies existence here. Positive Λ can violate that convergence condition. Instead apply [Gerhardt, Definition 2.1 and Theorem 2.2](https://www.math.uni-heidelberg.de/studinfo/gerhardt/H-surfacesLorentz.pdf) with an auxiliary prescribed curvature.

1. Extend the stationary coefficients to ℝ×T³. Translate the assumed section t=F₀(x) to t′=0 and rename t′ as t and ω+dF₀ as ω. Now n|ω|ₕ<1 everywhere. Future causal tangents obey dt≥(1/n−|ω|ₕ)|dx|ₕ with a uniformly positive coefficient. Hence t is temporal and a finite endpoint in t would give a spatial limit and an extendible curve. Its compact levels are Cauchy.
2. Any connected closed embedded spacelike hypersurface projects locally diffeomorphically along X, hence as a finite cover of the base. Sorting the distinct heights over each point separates its sheets globally, so connectedness gives a single graph. Its height oscillation is at most D=diamₕ(T³) max(1/n+|ω|ₕ) by the spacelike inequality. This also applies to graphs produced using a different time splitting.
3. Choose L>a>0 with 2a>D. In Gerhardt’s sign convention take a smooth f(t) equal to zero for |t|≤a, positive below −a and negative above a. At −L and L set its values to B and −B, with B exceeding the absolute mean curvature of either level everywhere. These are strict lower and upper barriers respectively. The cited theorem gives a closed spacelike graph with H=f(t) between the levels. Smoothness follows by elliptic regularity.
4. The oscillation bound prevents the graph from sampling both signs of f. Killing invariance of volume gives ∫H g(X,m) dVγ=0, with g(X,m) of fixed strict sign. Thus H vanishes everywhere. This uses no limit of almost-null graphs.

The resulting maximal graph may **fail to fit inside the original short slab**. For the no-go result only, M²G(m,m)>0 for all timelike unit m transfers pointwise by stationarity from the slab to the auxiliary product, where G is the Einstein tensor. The same contradiction follows there without continuing the individual matter fields. For an in-slab existence assertion keep the draft’s smallness condition. A large shift alone therefore offers no escape if a spacelike section exists. A timelike Killing vector alone does not ensure such a section. For instance, a constant ω=c dx with |c|≥1 on a unit flat torus at n=1 violates the strict graph inequality after integration round the x cycle.

## Judgments

**Empirical viability** stays open for the rolling model and flat ΛCDM on local measurements. The excluded stationary global preparation is a consistency failure shared with positive Λ and ordinary weak-energy matter. A finite patch has boundary terms. An expanding exterior lacks the assumed stationary symmetry.

**Predictive superiority** is untested against flat ΛCDM. Both share this exclusion. It gives no calibrated force, lensing signal, time variation of G or withheld-data comparison.

**Explanatory superiority** is unsupported here. Both sides supply the Einstein law, Planck mass, minimally coupled ordinary sources, stationary compact geometry, absence of spatial boundary and the energy inequality. Λ supplies positive vacuum density directly. The rolling action supplies a positive contribution given its branch, calibration and state. Its charge and label periods never enter the geometric obstruction. GR given that same stress recovers the result without an extra law. The next useful P3 test is to match a finite well to an expanding solution and bound the effect of incoming data on a calibrated observable.
