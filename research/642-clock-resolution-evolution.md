# 642 · Propagating one Gaussian preparation to all tested epochs

**LV2/P1 and P4.** [Registration a22ffc7](../predictions/clock-resolution-repair.md). Use [641](641-clock-resolution-speed.md)'s fixed homogeneous geometry and classical zero mode. For smoothing and timelike gradients in another context see [Creminelli et al., §1.4](https://arxiv.org/abs/0802.1067). Use the linear [Gaussian measurement convention](638-clock-resolution.md). The aim is to pass both [640](640-clock-resolution-global.md) criteria with one evolving state.

## Constant field chart and linear propagation

Write q=√V_i δY, u=q̇, using proper time and the same launch normalization throughout. This common positive factor also scales the mean and all three gradients. Put U=(ln V)_Y and F²=1−v². For each real mode of physical wave number k=k_i i/a the linear scalar equation is

    u̇ + [3H F²−2v(3Hv+U)]u + F²(k²+U_Y)q=0.

Indeed v̇=−F²(3Hv+U) gives the homogeneous variation, and the spatial stiffness V/F divided by velocity Hessian V/F³ gives F². Equivalently the friction is the log derivative of a³V/F³. This ensures the commutator evolves with the kinetic measure. From [590](590-clock-offset-interactions.md) and Y_t,

    U=−6√r Hᵣ t √g W,     U_Y=−6Hᵣ² t⁻⁴ W²(1−3h+tW′/W).

Hence |U_Y|≤7Hᵣ²/d⁴ and friction exceeds 2.99H since U<0. The lowest nonzero k throughout exceeds 1.79×10⁻²² eV on the [specified torus](596-clock-offset-timelike.md). For 0<k_i≤5H_ref, v²k/H<10⁻³⁷ and |U_Y|/(kH)<.085. Using 2k|qu|≤E=u²+k²q² and k̇=−Hk gives

    Ė ≤ [−2H+v²k+|U_Y|/k]E,     E(a)≤(i/a)^1.8 E(i).

This positive auxiliary norm does not require positive potential curvature.

## Finite count and tails

Take independent real modes in that launch band with symmetric covariance diagonal in (q,u), entries 1/(2k_i ℓ_i³ Z_i) and k_i/(2ℓ_i³ Z_i), Z_i=F_i⁻³. These saturate the uncertainty relation, including any momentum shear proportional to q. Under linear evolution the symmetric variances follow the classical Gaussian flow, so the mean launch E is k_i/(ℓ_i³ Z_i). The choice replaces the [637](637-clock-thermal-uncertainty.md) power law. It specifies no short-distance vacuum.

At each x=a/10⁻¹⁰ in [1.25,1.5], both filters use k_i≤4Ha/i≤4.04 H_ref i/a, inside the launch band. A sine-cosine pair contributes its two signed weights at every site by the sum of squares identity. Counting the enclosing ball as in 638 with its radius enlarged by the cell half-diagonal gives a common upper variance for each filtered u or gradient component,

    σ² = 1.001 (i/a)^1.8 (4.04 H_ref i/a)⁴/(6π²).

The factor 1.001 covers the cell enlargement since the physical half-diagonal is below 10⁻⁶ H. Using 641 gives μ/σ≥99(i/a)^.1 √(6π²/1.001)/4.04²>42. The grid side count is below 2.1×10⁸. By Gaussian tails and a union bound the log probability of any nonpositive rate is at most 3 ln(2.1×10⁸)−42²/2<−820. At each separate location require |u_W|<μ/2 and all |G_j|<μ/(2√3). Failure probability is at most

    2 exp(−42²/8)+6 exp(−42²/24)<10⁻³⁰.

Both clear .99. The coincident measurements commute as in 638. There is no joint probability across different epochs or across incompatible settings. Replay the [numerical margins](../experiments/clock_resolution_repair.py) with python3 -B -m experiments.clock_resolution_repair.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-resolution-repair.md). The earlier fixed-mean obstruction is sensitive to initial velocity. This alternative costs a large coherent momentum in natural rolling units and a specified fluctuation state. A GR scalar with identical action and inputs passes identically. No quantum preparation, metric feedback, nonlinear clock survival, comparative sky success or explanatory improvement has been established.
