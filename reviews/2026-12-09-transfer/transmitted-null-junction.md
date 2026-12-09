# Independent review of the transmitting junction, notes 325–326

**Reviewed revision** `0a30795c40779d71c23a14a973c5676b910ebe1f`, GPT-6.2 Astra, high effort, 2026-12-09. **LV1/D47–D49.** I accept both notes on their stated domains. Two assumptions can be removed from the cosmological obstruction. The finite two-epoch contradiction holds at every pair of positive bulk curvatures on this branch, and arbitrary switches of a single transmitted stream preserve bounded masses. Under repeated switches the individual masses can oscillate forever.

## Geometry and transmission

Use one notation for the two charts, with cross term $2ε\,dw\,dr$, ε=−1 on the outgoing side and +1 on the ingoing side. Here and below $f=K r^2-μ(w)/r^2$, $A=\ddot R/R$, $J=kψ/3$. With future tangent $t=(\dot w,\dot R)$, the proper-time normalization gives $\dot w=1/[R(q-εH)]$. The increasing-radius unit normal covector is $n=(-\dot R,\dot w)$, with $n^r=Rq$ and $n^w=ε\dot w$. For the two retained decreasing-radius regions, a common normal from left to right is this normal on the left and its negative on the right. Thus the spatial mixed-curvature jump is $−(q_L+q_R)$. Israel's equation with surface density σ+ρ and pressure −σ gives $q_L+q_R=S=k(σ+ρ)/3$. Both individual roots are positive and exceed H in the exterior.

The Vaidya component is $kT_{ww}=3εμ_{,w}/(2r^3)$. In the shell frame $T_{tt}=T_{nn}=ψ$ and $T_{tn}=εψ$ with the increasing-radius normal. With the common normal the latter equals −ψ on both faces of a left-to-right stream. Its jump vanishes exactly when the incident and transmitted frame densities agree. Codazzi gives $\dot{ρ}=-3Hρ$. Reversal changes both common-normal flux signs. For a stream of either orientation, the emitter loses $2JR^4(q_e+H)$ per unit proper time and the receiver gains $2JR^4(q_r-H)$. Unequal changes in the coordinate mass parameters are compatible with equal transmitted energy in the proper frame.

I checked the pressure Israel equation separately. The shell acceleration has radial component $a^r=\ddot R+f_{,r}/2-ε f_{,w}\dot w^2/2$. Hence its increasing-normal projection is $b_i=a^r/(Rq_i)=(A+K_i+U_i+J)/q_i$. The temporal mixed-curvature jump is $−(b_L+b_R)$, and Israel gives $b_L+b_R=k(σ-2ρ)/3=S-kρ$. Subtract the spatial equation to obtain
$$
\sum_i(\dot H+2U_i+J)/q_i=-kρ .
$$
This directly verifies the pressure, flux coefficient and weighted mass terms in both notes, without assuming that differentiating a squared Friedmann equation preserves its branch. Positive ρ, masses and luminosity imply $\dot H≤0$.

## Finite reconstruction and calibration

In the equal-curvature case $H^2=S^2/4-K+\bar U+d^2$, with $d=(U_R-U_L)/(2S)$. Substitution in the pressure equation gives the acceleration coefficient $−3σ/(σ+ρ)$ on $d^2$ and $−J$ on luminosity. The constant $L=k^2σ^2/36-K$ therefore lies between any included acceleration and any included squared Hubble rate. For the flat restricted example let $y=[1+(1/0.85-1)a^6]^{-1}$, $D=0.69\sqrt{y/0.85}$. Then $H^2/H_0^2=0.31/a^3+D$ and $A/H_0^2=-[0.31/a^3+(1-3y)D]/2$. I get 0.379750 at the first acceleration slice and 0.252197437587 at the second Hubble slice.

At the local witness, in $H_0=R_0=1$ units, $S_0^2/4=15.5$, $K=14.85$, $μ_L=μ_R=0.03845$, $q_i-H=2.9763739764$, and $J=0.07370$. As an independent construction prescribe the smooth target and integrate **both** mass rates, solving the pressure sum algebraically for J. For the residual $F=q_L+q_R-S$, the mass rates imply $\dot F=H[\sum_i(\dot H+2U_i+J)/q_i+kρ]$. Using the unsimplified pressure sum gives $\dot F=-HF$, so initial matching persists. The positive square roots and nonzero exterior margins give local existence and strict positivity. Both clocks increase, yielding local single-valued Vaidya masses in their own null coordinates. As a numerical check I used scalar fourth-order Runge–Kutta with steps $10^{-5}$ in a. At a=0.999 the mass pair was $(0.03917553, 0.03801612)$ with J=0.07234966. At a=1.001 it was $(0.03770845, 0.03889358)$ with J=0.07505408. Absolute unsquared endpoint residuals were below $2×10^{-15}$. The existence claim follows from the differential equations.

At a fixed radius and prepared masses, including unequal K, $H^2=S^2/4-\bar K+\bar U+B/S^2$, $B=(K_L-K_R-U_L+U_R)^2/4≥0$. Its second derivative with respect to ρ is $(k/3)^2(1/2+6B/S^4)>0$. The restricted law with fixed dark scales and fixed four-dimensional Newton coefficient has zero second derivative. This is a family-level failure even where a single history can be reconstructed. The cosmological dust coefficient $g_4=k^2σ/6$ in the symmetric zero-mass expansion supplies a background calibration. A local gravity test requires the perturbations and a measured force. The witness supplies a positive vacuum detuning and a fitted incoming luminosity. It gives neither a regular global emitter nor an autonomous bulk theory selecting the restricted history.

## Unequal curvature and a stronger finite-domain test

I recover $\bar U≥S|d-c|$ from nonnegative masses. On $|C|≤S_0^2$, $2|c|≤S$ proves $H^2≥h(S)≥h(S_0)$ with the note's h. Writing $z=S_0/S$, the tangent of the concave quadratic $Q=-3zd^2+2Cd/S$ at c has $|Q'(c)|/S≤z^2|2-3z|≤1$. Thus the mass penalty absorbs its possible increase and $A≤h(S)-3(S-S_0)h'(S)/2≤h(S_0)$ by convexity and $h'≥0$. At equality of the curvature-domain cut a formal vacuum root can vanish. A real expanding flat vacuum requires $h(S_0)>0$ and both positive roots. Static flat vacuum permits $h=0$.

A comparison of **unsquared** roots eliminates the curvature cut from the two-epoch contradiction itself. Put $V(x)=\sum_i\sqrt{K_i+x}$, strictly increasing for $x≥0$. At every epoch, $V(H^2)≥\sum q_i=S≥S_0$. At an accelerating epoch, apply the tangent bound for the square root about $q_i^2$. The pressure equation then gives
$$
V(A)≤ S+\tfrac12\sum_i(\dot H+U_i)/q_i
     = S_0-kρ/6-\tfrac12\sum_i(U_i+J)/q_i ≤ S_0 .
$$
Consequently $A(τ_1)≤H(τ_2)^2$ for any two included epochs, for all $K_L,K_R>0$. The conclusion is automatic if $A(τ_1)≤0$. If $S_0≤V(0)$, even a single positive acceleration is impossible. Otherwise the unique positive inverse $V^{-1}(S_0)$ is the physical vacuum separator. This avoids assigning a physical meaning to extraneous roots of a squared vacuum equation. In particular $|C|>S_0^2$ implies $S_0<V(0)$. That remaining finite-patch case cannot restore acceleration.

## Fixed source, switching source and the mass budget

For a fixed emitter, $0≤μ_e≤μ_e(τ_0)$. On a tail with $R→∞$ and $H→0$, $q_e→\sqrt{K_e}>0$, while $0<q_r-H≤S$. The ratio of mass gain to loss is bounded there, proving finite total variation and finite limits for both masses. The unsquared limiting junction gives $S_0=\sqrt{K_L}+\sqrt{K_R}$.

For arbitrary direction changes define $b_i^*=\sqrt{K_i-μ_i/R^4}>0$ and
$$
E_i=2μ_i/(\sqrt{K_i}+b_i^*)=
       2R^4(\sqrt{K_i}-b_i^*) .
$$
At fixed R, $\partial_{μ_i}E_i=1/b_i^*$. At fixed mass, $E_i$ decreases weakly with R, by its first expression. Since $q_i^2=H^2+(b_i^*)^2$, $(q_e+H)/b_e^*≥1≥(q_r-H)/b_r^*$. Therefore
$$
\dot E_L+\dot E_R≤2JR^4[(q_r-H)/b_r^*-(q_e+H)/b_e^*]≤0.
$$
It follows that $0≤μ_i≤\sqrt{K_i}(E_L+E_R)_{\rm initial}$ throughout an expanding exterior patch with finite starting masses. The differential inequality holds almost everywhere for locally absolutely continuous mass histories with measurable choices of a single direction. It survives smooth non-overlapping pulses and vacuum gaps. Accordingly $U_i→0$ whenever $R→∞$, and imposing $H→0$ gives the same tuning and the same acceleration obstruction. This is a local-shell result. Global emission, propagation and reheating of either reservoir require a bulk solution. Simultaneous crossing beams change the single-Vaidya ansatz.

Bounded mass does not imply finite total variation under reversals. For a counterexample in the shell equations choose $K_L=K_R=1, S_0=2, S-2=D/R^3$ with fixed $D>0$, in curvature units. At large $R_*$ prescribe $μ_L=1+δ\sin N$, $N=\log(R/R_*)$, $0<δ<1/4$, starting with $μ_R=1$. Choose the receiving side from the sign of $dμ_L/dN$. The unsquared expanding Friedmann root and the mass ratio determine $H,μ_R$ and the positive luminosity on each half-cycle. On the provisional strip $1/2≤μ_R≤3/2$, the Friedmann equation gives $0<H=O(R^{-3/2})$ and $q_i=1+O(R^{-3})$ uniformly. Thus $dμ_R/dN=-(1+O(R^{-3/2}))dμ_L/dN$ in either direction. Integration yields $μ_R=2-μ_L+O(δR_*^{-3/2})$ uniformly on the whole strip since $R^{-3/2}$ is integrable in N. Taking $R_*$ sufficiently large excludes a first exit, gives exterior roots throughout and yields a future-global proper-time tail. At turning points the luminosity vanishes. The accumulated correction converges absolutely, while both masses keep oscillating and have infinite total variation. Smooth periodic pulses separated by vacuum gaps work with the same estimate. The tuning result uses boundedness only.

## Prior art, relevance and disposition

The two independent components of the junction, including the null-coordinate time derivative in the temporal curvature and the signed Codazzi balance, are established in Gergely, especially Eqs. (100)–(106). Gergely, Leeper and Maartens analyze independent cosmological constants and mass parameters for an emitting brane. Jennings et al. treat general asymmetric energy transport and bulk black holes. The closest check of the sign is Keresztes, Képíró and Gergely, Eqs. (9)–(11) and the discussion of full transmission establish brane-energy conservation and deceleration from the direct radiation term. Their numerical example has closed spatial slices. These papers establish substantial prior art for the mechanism. I did not locate the all-curvature two-epoch inequality or switching budget in the sources inspected. [Generalized Friedmann branes](https://arxiv.org/pdf/gr-qc/0308072) · [Asymmetric radiating brane-world](https://arxiv.org/pdf/gr-qc/0408084) · [Bulk black holes and energy transport](https://arxiv.org/pdf/hep-th/0412281) · [Semi-transparent brane-worlds](https://arxiv.org/pdf/hep-th/0603223)

| Judgment | Disposition |
| --- | --- |
| Empirical viability | A reconstructed accelerating segment exists. The specified completion fails the two-epoch target and the open dust-family requirement. The second epoch is illustrative future evolution. No new measured exclusion of the four-dimensional cosmology, stellar calibration or perturbation result follows. |
| Predictive superiority | Equal-input five-dimensional Einstein gravity gives identical histories and obstructions. The local witness fits the emission profile. There is no new held-out result against ΛCDM. |
| Explanatory superiority | Unsupported for this completion. Both accounts require the same Einstein dynamics, curvature constants, tension, branch, dust, prepared masses and transmission data. Neither independently derives the restricted pressure law, its density and transition scales, or protection from a spectator vacuum shift. |

**Relevance and disposition.** Supporting conditional mathematical corollaries for LV1/D47–D49, worth retaining as limits on this proposed origin. The full-transmission sign is established prior art. A different retained branch, independently motivated bulk stress or brane action, or energy exchange changing dust conservation could change the test. A change of source direction alone cannot. The stronger inequalities and oscillatory example above are review-originated extensions for a second reader to check before promotion.

**Host preflight.** The enclosing app-t3code.slice had 1,803 of 2,769 tasks, cumulative PID denials 30,487,153, and zero OOM and OOM-kill counts. Available RAM was 5.2 GiB and free disk 9.2 GiB. Other T3, browser and Unity jobs were active. The scalar check ran alone with numerical thread limits set to one. At completion the PID denial and OOM counters retained their preflight values.
