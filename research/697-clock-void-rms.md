# 697 · Equal dispersion does not control the full spherical average

**LV2/P2.** [Registration 2565a4d](../predictions/clock-void-rms.md). Keep [696](696-clock-void-smoothing.md)'s unselected mass sampling and common rolling f. Replace its Gaussian by a smooth common independent error of the same variance. We construct a failure of the .01 probability guarantee. The mathematical mechanism is the distinction between convergence against fixed smooth observables and total variation. For general streaming models compare [Scoccimarro](https://arxiv.org/abs/astro-ph/0407214).

## The two shell laws really differ

For small enclosed deficit write w=1+b(a)u+O(u²). The regular solution of [693](693-clock-void-shell.md) depends analytically on seed near zero, with invertible first derivative of u at any fixed positive a. Its equations give

    db/d ln a=f[2/3−(λ+2)b],     b(0)=4/21.

If C is the past dark density divided by today's matter density, then m=1−Ca³+O(a⁶), x=1+O(a⁶). Substitution into the growth equation and then the b equation gives

    f=1−6Ca³/11+O(a⁶),   λ=1.5+3Ca³/22+O(a⁶),
    b=(4/21)[1−(3/143)Ca³]+O(a⁶).

C is .69/.31 for vacuum and larger by 1/√.85 for rolling. Analyticity at positive a precludes equal b throughout .54<z<.69. Fix a redshift there with unequal b. Put L_i(u)=1+fu w_i(u)/3 for the true and transferred maps i=1,2, so the observed parallel position is multiplied by L_i. Fix u₀ sufficiently small and positive that l₁=L₁(u₀) differs from l₂=L₂(u₀), both below 1.01, and 0<L₁′(u₀)/l₁<.35. Here the derivative is in deficit. No lower bound on the difference is used.

## Smooth profiles with many narrow shells

Set R=1. In real radius r start with deficit u₀ out to .9 then decrease smoothly to zero before one. Add

    (1.2/n) χ(r) sin(n ln r)

where χ is a smooth cutoff equal to one on [.2,.85], supported in (.1,.89), between zero and one. At all sufficiently large finite integers n the deficit stays between zero and .8. The normalized mass element is

    3r² dr (dμ/2) [1−u−(1/3) du/d ln r].

This follows by differentiating q³=r³(1−u). It is strictly positive since the oscillatory derivative is bounded by 1.2+O(1/n), and the outer taper decreases. Thus inversion to the seed is smooth as in [695](695-clock-void-wall.md). At every label with a negative seed slope the real logarithmic slope is smallest at evaluation. At a positive seed slope it is always at least one. These profiles are regular before evaluation. No radial ordering is required in observed space.

## A bounded observable of the observed position alone

Use transverse length P and parallel coordinate Z to form s=√(P²+Z²/l₁²). Test with cos(n ln s) on .3<s<.8 and zero elsewhere. Only the region with χ=1 contributes for large n, since s/r≥1/l₁ everywhere and near the core s/r≤1.02. There

    ln s=ln r+B_i(μ)+n⁻¹ c_i(μ) sin(n ln r)+O(n⁻²),
    B_i=(1/2)ln[1+μ²(l_i²/l₁²−1)],
    c_i=1.2 μ² l_i L_i′(u₀)/[l₁²+μ²(l_i²−l₁²)].

The uniform expansion permits replacing the indicator by .3<r exp(B_i)<.8 with O(1/n) integrated error. For fixed μ, average in the fast phase t=n ln r over this interval. For the complex exponential the integrand after extracting exp(i n B_i) has periodic factor

    [1−u₀−.4 cos t] exp(i[t+c_i sin t]).

Replacing it by its period mean costs O(1/n) uniformly by integration by parts against 3r³ in ln r, since the zero-mean remainder has a uniformly bounded primitive. For map 2 the remaining angular integral tends to zero. On 0<μ<1, B₂ is strictly monotone with nonzero derivative, so substitution gives a Fourier integral of an integrable weight, including the integrable endpoint at zero. The negative half gives the same contribution.

For map 1, B₁=0 and 0≤c₁≤.42. The real period mean at zero modulation is −.2, and its derivative there is −(1−u₀)/2. Taylor's remainder is at most 1.4 c₁²/4 by averaging sin² t. Thus the mean is below −.138. The limiting absolute expectation gap exceeds .138(.8³−.3³)>.066. Since the test lies in [−1,1], the unsmoothed total variation exceeds .032 for sufficiently large finite n.

## Keeping the specified variance

Fix such an n. Mix a centered Gaussian of weight .999 with two equal Gaussian satellites of total weight .001 centered at ±√[(.05²−ε²)/.001], all with standard deviation ε. The error has the required rms. As ε tends to zero the central component recovers each unsmoothed expectation by bounded convergence. The test boundary has zero mass since at every core radius with L_i(u) unequal to l₁ only finitely many angles hit it, and if equal only r=.3 or .8 matters. The satellites can reduce the expectation difference by at most .002 in addition to the central weight factor. For sufficiently small positive ε the full variation therefore exceeds .01.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-void-rms.md). The witness exploits unrestricted spatial resolution and a very narrow central component, with no estimate of physically attainable scales. It challenges the rms-only inference for full mass distributions, leaving the Gaussian comparison intact. A lower instrumental smoothing width, a gradient budget or a fixed finite set of survey windows can remove this construction. Both backgrounds share the dust approximation and the arbitrary seed choice. No empirical exclusion, predictive preference or explanatory saving follows.
