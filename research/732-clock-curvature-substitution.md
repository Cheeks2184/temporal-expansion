# 732 · The same reset does not justify replacing the collision law

**LV2/P1 and P2.** Complete the changed-history test of [db6be8e](../predictions/clock-curvature-opacity.md). Use [731](731-clock-curvature-opacity.md)'s f=1 and K=−g times the identity for g=0 and 2. Keeping the monopole and dipole unchanged conserves energy and momentum. This is angular relaxation with a rate proportional to expansion, a prescribed control. For the limitations of a momentum-averaged relaxation approximation see [Oldengott et al.](https://arxiv.org/abs/1706.02123).

## A finite counterexample

Use the normalized absolute variables of 731. Set the streaming coefficient x to zero in the scaled tail equation, Z=−1 and Z′=0. The stationary values satisfy

    (2+g) S_g=−8h_g/5,    3h_g=1+S_g,
    h_g=1/[3+8/(5(2+g))],    Φ_g=−1+h_g.

The normalized quadrupole is S_g/3 and higher moments vanish. The difference h₂−h₀=5/17−5/19=10/323 exceeds .0309. Here the leading values refer to the regular solutions. At a common finite reset the potentials agree initially.

To bound the remainder take the norm L in 731 on the difference from the stationary pair. The homogeneous block has damping at least two. The source has norm at most |Z+1|+|Z′|+x L_g, where L_g is the stationary norm. The streaming operator without its x has norm at most one by the Legendre representation. Also L_g≤1/√8 by the stationary energy inequality, or by substitution. Thus for x≤.001 the source is below .355x. Boundedness at zero gives L_difference≤.355x/3, so |Φ−Φ_g|<.12x including Z+1. This is an estimate on the full angular solution.

## Extension to the entire growth shell

The small-x example at u=10⁻⁸ and x=.0001 gives a potential difference above .0308. That u lies below the discrete growth band. For the actual endpoint x≤.07, extend the absolute bootstrap of 731 to L≤.36, |Z+1|≤.2x² for f=1. There are no relative fluid variables. The Z row now gives |Z′|≤(1+.2·.07²+√2.6·.36)x²/6<.264x². At the L face the outward half-square derivative is bounded by

    −2·.36²+(1+.464·.07²)²/4 < 0.

Consequently the forcing in the stationary comparison is below (.464·.07+1/√8)x<.387x and |Φ−Φ_g|≤.387x/3+.2x²≤.143x. At every x=10000u≤.07 the two finite resets differ from their respective regular solutions by less than 10⁻⁸ by 731. Their potentials differ by at least 10/323−2·.143·.07−2·10⁻⁸>.0108 per unit seed. This also bounds the opaque reset versus the collisionless regular reference. The registered transfer criterion fails on every wavelength at that endpoint.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-curvature-opacity.md). The approximation of changing the collision law fails on the stated continuum. The reset approximation for a fixed law survives. This is a radiation effect in Einstein gravity shared by ΛCDM and the passive restricted clock limit. No empirical exclusion, predictive advantage or explanatory saving follows. The g=2 example is a stress test. It supplies no estimate of a physical weak interaction rate.
