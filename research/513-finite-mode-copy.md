# 513 · Where exact linear growth equivalence fails

**LV2/P2 and LV3/O1.** [Protocol 952082e](../predictions/annular-growth-copy.md). Restore linear dark perturbations in [512](512-physical-ruler-growth.md). Compare physical fields on an open interval inside the common band. The two models have the same H and physical densities but different rest sound speeds squared s=−w and s=1. Assume the regular nonzero Fourier sector of [108](108-mixed-modes.md), no anisotropic stress, dust and one minimally coupled dark scalar. The background is flat, 0<−w<1 and u=1+w>0. The common homogeneous pressure slope is g=3w. Neither the homogeneous constraint nor a compact zero mode is being varied. Use the [109 equations](109-finite-growth.md), consistent with [linear Einstein conservation](https://arxiv.org/abs/astro-ph/9506072).

Set P=D′, C=S+3V, q=k/ℋ, W=qV, j=(ln ℋ)′, M=Ωm(a), X=1−M, T=1−j=3(M+Xu)/2. A prime denotes d/d ln a. In the dust frame,

    D′=P
    P′=−(1+j)P + 3[M D + Xu((1+3s)C−3(1+3g)V)]/2
    C′=P−(q+3T/q)W+3gC
    W′=−W+qsC.

## Retrospective exact check

If Newtonian-gauge potential, dust density and velocity histories coincide, the Einstein constraints fix identical dark density and momentum perturbations and the spatial trace fixes identical pressure. They therefore coincide also in the common dust frame. Rest pressure then requires C=0 since s differs. Now V′=−TV and P=(q²+3T)V. Differentiating gives P′+(1+j)P=3(T′+2jT)V. Background conservation gives T′=−(1+2j)T−9Xu g/2. Substitution in the dust equation forces D=−3V since M>0. Its derivative requires P=3TV, hence q²V=0. Only the trivial solution remains. This is a test of full histories, not a single equal-time statistic.

## Forced large-k response

On a compact interval let k increase at fixed background, with dust launch data fixed and bounded. Then 1/q=O(k⁻¹). Define a slow approximate solution by evolving the first two equations with

    A=3M D/(2s),    Cₐ=A/q²,    Wₐ=P/q+B/q³,
    B=−3TP+3gA−A′−2jA.

Here A′ uses D′=P. All slow coefficients and their first derivatives are bounded independently of large k since this reduced linear system has bounded smooth coefficients. Its dust solution differs from the smooth-dark one by O(k⁻²) by variation of constants. In the C equation the definition of B cancels order q⁻², leaving O(k⁻⁴). In the W equation the q⁻¹ term cancels because P′+(1+j)P=sA+O(k⁻²), leaving O(k⁻³).

Launch the exact dark data within O(k⁻³) of these values in (C,W). This specifies a prepared forced branch and does not derive it from primordial adiabaticity. For the error vector the norm squared δD²+δP²+sδC²+δW² has no order-q term in its derivative since the two cross terms cancel. The remaining coefficients and s′ are bounded, with s bounded away from zero. Gronwall with the residual therefore gives uniform O(k⁻³) error in this norm on the fixed interval. Arbitrary acoustic initial data need not share this result.

Relative to the matter term at the same event with D bounded away from zero, the direct extra Poisson source is

    Xu C/(M D) = 3Xu/(2s q²) + O(k⁻³).

The rolling minus canonical coefficient is 3Xu²/[2(−w)]>0. The actual potential also depends on the O(k⁻²) response of D. This normalized difference alone gives no total lensing residual or finite-k tolerance.

**Judgments.** Conditional proved-math supporting corollary. [Independent review](../reviews/2026-12-11-transfer/physical-ruler-growth.md). Rest pressure prevents full field equivalence even with a tuned distance history. The prepared short-scale source correction is nonzero and suppressed. No survey precision, early launch or predictive superiority is established. Both theories use Einstein gravity and the same dust. Their distinct kinetic laws supply the difference, with no demonstrated explanatory saving.
