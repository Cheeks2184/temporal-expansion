# 749 · A finite interval for forgetting dark initial data

**LV2/P1.** [Protocol 4d13ace](../predictions/clock-pair-restart.md). Use the full linear nonzero modes of [745](745-clock-pair-gravity.md) with [744's matter](744-clock-pair-matter.md), including the entire massless hierarchy. Compare solutions of the same equations at equal a and comoving k, per unit curvature seed. Large-scale eigenmode analysis has precedent in [Malquarti and Liddle](https://arxiv.org/abs/astro-ph/0208562). Here the two dark modes must pass a finite-time absolute test in the presence of compensating matter.

## Boundary data and ordinary leakage

Write all perturbations below as differences in [743's variables](743-clock-pair-band.md). At the matching slice change v_d by B and I by A with |A|,|B|≤D=.001. Set

    v_γ=−q_d B/q_γ,      d_γ=−q_d(A−3B)/q_γ

in the tightly coupled component. Leave every other ordinary variable, h and the full angular tail unchanged. Then M=0 and the density sum is zero. Both Einstein constraints hold and propagate. There is no change in homogeneous charges at linear order. Two boundary functions and their correlations remain inputs unless a rule selects them.

For 10⁻⁸≤a≤10⁻⁶, put δ=2−q and ε=1−s. Then ε≤10⁻³⁶, q_d≤7.5·10⁻⁵⁶ by 745. In eV units the matter normalization of 744 with ω_b+ω_c<.141 gives ρ_m<1.15·10⁷(10⁻⁶/a)³, below .011 times the neutrino density alone. Photon entropy gives T_γ≤T₀/a and y=m_e/T_γ>21. The pair trace divided by T_γ⁴ is at most

    (2/π²)y² ∫_y^∞ E exp(−E)dE = (2/π²)y²(y+1)exp(−y)

by changing from momentum to energy in temperature units and bounding momentum by energy. This is below .000003 times the photon density in the same units. Thus 0≤δ=(ρ−3p)/(2ρ)<.006 including the dark trace. Also q_γ>.3 as in 745 since T_γ≥T_ν and the coupled component includes the pairs.

At N=ln(a/a_m)≤ln 100 the homogeneous difference obeys 745's maximum norm estimate D exp(1.5N)≤1000D. Removing the dark rows and columns retains the ordinary logarithmic norm bound 1.5. The only dark forcing there is q_d v_d in M. The initial ordinary norm is at most 10⁻⁵⁴ D. Variation of constants gives an ordinary norm below

    exp(1.5N)(10⁻⁵⁴ + 7.5·10⁻⁵⁶ N) D < 2·10⁻⁵¹ D.

Consequently |M|<5·10⁻⁵¹ D. Both potentials and the ordinary enthalpy velocity cost less than 6·10⁻⁵¹ D.

## A slow mode survives a later restart

With v=v_d the radiation block has rows (−2,1) and (−6,−9). Its residual forcing is

    b=δv−εI+M,      c=(3δ−x²)v+9εI+3M+x²h.

Take P=(6v+I)/5, Q=−(v+I)/2. Then v=P+.4Q, I=−P−2.4Q, and

    P′=−3P+(6b+c)/5,      Q′=−8Q−(b+c)/2.

In the maximum norm the residual matrix costs at most
1.4(2δ+x²/2)+14ε<.021 for x≤.07. The ordinary forcing costs less than 2·10⁻⁵⁰ D. Rescale both components by exp(3N). The free propagator now contracts weakly and the integrated rescaled ordinary forcing is below 10⁻⁴² D. Thus the rescaled norm stays below (1.4+10⁻⁴²)exp(.021N) D<1.55D.

At a_m=10⁻⁸ the final |I| is below 3.4·1.55·10⁻⁶ D=5.27·10⁻⁹ and the relative velocity below 2.18·10⁻⁹. All five readings pass. At a_m=10⁻⁷ take B=D and A=−D. The rescaled P starts at D and changes by less than (.021·1.55 ln 10+10⁻⁴²)D. Hence |P_final|>.92·10⁻⁶. If both I and relative velocity passed, the ordinary velocity bound and the definition of P would give |P_final|<1.41·10⁻⁸. This admissible slow mode therefore fails throughout the band. It does not force an observable metric discrepancy.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-pair-restart.md). The earlier boundary box is sufficient for this linear transfer comparison. Its physical preparation, any matching across a change of action, quantum control and extension to a likelihood remain open. Flat ΛCDM shares the ordinary history test but has no rolling pair to initialize. No empirical exclusion or predictive or explanatory advantage follows.
