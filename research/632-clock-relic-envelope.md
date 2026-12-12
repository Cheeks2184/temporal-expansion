# 632 · A speed-sensitive ceiling on the compact curvature coefficient

**LV2/P3.** [Protocol 7ca1445](../predictions/clock-relic-envelope.md). Retain only the common number, energy and isotropic stress of [629](629-clock-relic-support.md). This is a truncated moment problem. For principal representations see [Dette and Schorning](https://arxiv.org/abs/1306.4872). The envelope applies also to more restricted pairs, but sharpness below concerns only the stated moment constraints.

## Exact pointwise extrema

Let ρ be particle energy density, n particle number density, P particle pressure. Take ρ>0 and use the probability measure E f d³q/ρ. Put X=m/E in [l,1], with l=√(1−v_max²) or zero without a cap. The shared moments are

    μ=⟨X⟩=mn/ρ,    ν=⟨X²⟩=1−3P/ρ.

Thus U/ρ is the difference of fourth X moments since v⁴=(1−X²)². A zero variance or maximal variance (μ−l)(1−μ) fixes the measure in X, giving zero difference. Otherwise set

    t=(ν−lμ)/(μ−l),        s=(μ−ν)/(1−μ).

Then l<s<μ<t<1. The two probabilities supported on {l,t} and {s,1}, each with mean μ, have second moment ν. For a<b write L(a,b)=[(b−μ)a⁴+(μ−a)b⁴]/(b−a). The exact bound is

    |U|/ρ ≤ L(s,1)−L(l,t).

Indeed the quadratic interpolating X⁴ at l and twice at t has residual (X−l)(X−t)²(X+l+2t)≥0. The analogous residual with 1 and s is nonpositive. All measures with the given moments integrate each quadratic identically. The two specified measures saturate opposite inequalities.

For smooth approximants move each endpoint slightly inward and solve the same moment equations by moving its companion and the mixing weight. Smooth each point by a translated even compact probability bump inside the interval. The Jacobian in weight and companion for the first two moments has absolute determinant equal to the companion weight times the squared separation. It remains nonzero, so choose the smoothing width sufficiently small after each endpoint change. Mapping back to momentum with the radial Jacobian and division by E is smooth away from both limiting endpoints. Both states have exactly the same chosen ρ,n,P. Spatially interpolate by a common bump between either state and their average. This gives compact differences and homogeneous stress, with arbitrarily near extremal pointwise contrast on the plateau. No uniform lifetime in the sharpening limit is claimed.

## A short universal bound

Let w=1−l, c=1−w/2 and y=X−c. Discard any quadratic in the contrast. The residual can be taken as

    4c(y³−3w²y/16) + y⁴−w²y²/4.

The first term is c w³/8 times the third Chebyshev polynomial at 2y/w. The second ranges from −w⁴/64 to zero. Therefore the difference of expectations is bounded by the range

    c w³/4 + w⁴/64 ≤ 9/64.

The last polynomial increases on [0,1]. At small v_max this bound is v_max⁶/32+O(v_max⁸). Matching number as well as pressure removes the generic fourth-power scale. The simple 9/64 ceiling need not be optimal over all μ,ν.

For the two-component flat launch of 629, let f_B be the initial fraction of proper volume supporting the difference. Write |p₀|=(1−h)ρ_dark and 3M²H²=ρ_dark+ρ. Then

    lim_{τ→0+} |ΔR_ext|/[H²(Hτ)³]
        ≤ 9 h(1−h) ρ_dark ρ/(ρ_dark+ρ)² × f_B (c w³/4+w⁴/64)
        ≤ (81/1024) f_B.

This uses the homogeneous launch densities. No elapsed time has been inserted in place of the limit.

**Judgments.** Conditional proved-math supporting corollary. The upper bound separates the strict support violation from possible observability. A detector, admissible state change, actual volume and finite-time errors are still required. A common local GR control gives zero. No empirical exclusion or explanatory or predictive advantage follows.
