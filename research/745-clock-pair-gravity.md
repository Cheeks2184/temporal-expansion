# 745 · Finite rolling gravity in the thermal transfer interval

**LV2/P1.** [Protocol 0aac06b](../predictions/clock-pair-gravity.md). Hold fixed the comoving harmonic, ordinary plasma and matter of [744](744-clock-pair-matter.md), and the curvature seed. Compare the linear reset with and without the dark stress in Einstein gravity on 10⁻¹⁰≤a≤10⁻⁶. Use the nonzero-mode closure of [409](409-finite-abundance-matching.md), with the fluid conventions of [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072). This treats the linear constitutive law as given even where its microscopic preparation is uncertain.

## Regular variables

Write s=1/(1+Ra⁶), 0<R≤1, β=ρ_d/ρ_total with ρ_d=ρ⋆√s and 0<ρ⋆≤5·10⁻¹¹ eV⁴. This includes the rolling point of [165](165-restricted-early-interactions.md). In [743](743-clock-pair-band.md) give every ordinary q_i and f a factor 1−β, add q_d=3β(1−s)/2 to q and q_d v_d to M. Then r=q−1, and x=x_passive√(1−β). Use Gℓ=Fℓ/x² separately in each history. Within the dark velocity row replace I by sI and in its rest density row replace −9I by −9sI. Indeed for w_d=v_d−h, D=I−3w_d the Euler and energy equations give

    w_d′=−q w_d+sI+Ψ,    D′=−12sI−x²w_d+3Φ′.

These follow from δp_d/(ρ_d+p_d)=s(D+12w_d). The ordinary rows and scaled hierarchy keep their form. In the energy constraint add q_d(I−3v_d) to the density sum because D−3h=I−3v_d. At the compensated launch all entries except d_γ=x²/q_γ vanish. The factor 1−β cancels exactly there. Both constraints hold initially and the separate conservation equations propagate them. The velocity observable here uses only the ordinary q_i, renormalized by their own sum. Those relative weights coincide.

## Uniform coefficient bounds

Write z=a/10⁻⁶. The three neutrino pairs alone have energy density (7π²/40)Tν⁴ with Tν>160 eV/z from [622](622-clock-thermal-rate.md). Hence β≤B=5·10⁻²⁰ z⁴ and 1−s≤B. The ordinary pressure lies between zero and one third of its density, so 1.49<q≤2, r>.49. Also x≤.07 by monotonicity. At launch d_γ<1. For example Tγ≥Tν, so the neutrinos have at most 21/8 times the photon density, and the two rest components together are below the photon density there by 744's normalization. This gives q_γ>.3 including the pairs in the coupled component.

Use the maximum norm on h, the ordinary d_i, all v_i including v_d, I/1.5 and 2Gℓ for every ℓ≥2. Take the angular sequence tending to zero, preserved by bounded nearest-neighbor streaming from zero tail. The usual maximum row estimate for the logarithmic norm follows at each nonzero norm by attainment or directly by the norm of identity plus a small multiple of the generator. The derivative is in ln a. For the linear part the bounds on diagonal plus absolute off-diagonal row sums are

- h at most −q+q+1.5f≤1.5, and d_i at most 2x².
- Ordinary velocities at most 4c_i²+x²/4<1.34 by the signed −q diagonal and the absolute M sum. The dark velocity costs at most 1.5.
- I/1.5 at most −9s+(6q+2x²)/1.5<0.
- The scaled quadrupole at most −2r+32/15+.6x<1.2. Higher moments cost at most −2r+x.

The only affine source is one in h. Thus the passive state norm at N=ln(a/10⁻¹⁰) is below 2 exp(1.5N). The difference of the linear matrices in this norm is at most 50B. Explicitly the q_i vector changes in sum of absolute values by at most 3.5B, and |Δq|, |Δr|≤3.5B, |Δf|≤B, |Δx|≤.07B, |Δx²|≤.0049B. The largest loose cost is the I row, at most [9+(3·7+.0098)/1.5]B. Changes in the angular rows are below 8B and all others below 10B. The thermal sound speed is held at equal scale factor.

Variation of constants gives a difference below

    100 exp(1.5N) ∫₀ᴺ B dN ≤ 1.25·10⁻¹².

The velocity difference and relative velocity cost at most twice this, and I costs 1.5 times it. Ψ costs at most 2.5 times the bound plus 1.5B times the passive norm from f. All five errors are below 3.4·10⁻¹² uniformly, within the registered budget. No angular truncation or floating-point subtraction of tiny background differences is required.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-pair-gravity.md). The passive approximation is controlled for this reset and linear ideal bath. Extending this statement to incoming data or to the entire numerical template comparison needs their own initial error and integration control. The bound neither validates the plasma law nor addresses nonlinear interactions, state production or a direct observation. Einstein gravity with identical stress gives identical feedback. Flat ΛCDM lacks the rolling field. No predictive or explanatory preference follows.
