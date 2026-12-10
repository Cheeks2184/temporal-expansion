# Independent review of note 437 — calibrated Hessian interaction at a radiation-density event

Examined revision `184316f20592f7cb1bccb82581e0f87c3b968979` and registration `8a9bd7bddfdf6f2dcf20b8d21f4a58d1f0c60f4a`. Original scientific review by GPT-6.2 Astra, high effort. LV2/P4 would lose its computed separation if the physical pole or the event response vanished after matching the measured densities and momenta. I challenged both, with an independent stress derivation, a local launch test and a separate integration.

**Disposition.** Accept the six signed derivatives for this interaction and the specified two-fluid preparation. The velocity column already sources the fourth conformal-time derivative of the radiation event at launch. The calculation establishes a conditional sensitivity and leaves the physical error budget open.

## ADM variation and choice of rest frame

On a uniform-clock slice the proper clock rate is $m=\mu(t)/N$. With positive expanding $K$, $L_{nn}=n\cdot\partial m$, the spatial trace of the Hessian is $-mK$, and its mixed projection is $D_i m=-\mu\partial_i\alpha$ at first order. Directly expanding $n\cdot\partial m$ gives $-2\dot\mu\alpha-\mu\dot\alpha$ as its perturbation. Also $\delta(1-Am^2)=2(1-s)\alpha$. Inserting these variations into $L_{nn}-smK$ gives $-\mu[\dot\alpha+s\delta K+3H(2-s)\alpha]$. Terms from the determinant and from varying the outer $Y$ vanish in the quadratic action because the two background squares vanish. This establishes the density with $W=\lambda Y^2$ and $V=(1+s)^2$.

Holding the other ADM fields fixed, the matter action has lapse derivative $-\sqrt\gamma\rho_n$, shift derivative $+\sqrt\gamma j_i$ at background lapse one, and conformal spatial metric derivative $3a^3p$ at linear order for this insertion. The shift variation of $U$ is $-s\partial_i\delta N^i$. One spatial integration by parts gives $+\partial_i(WsU)$. A compactly supported lapse variation gives
```
ρ₁ = a⁻³ d(a³WU)/dt − W(B−3Hs)U + WVq²α.
```
The spatial metric variation contributes $3s\delta\dot\zeta$, giving $p_1=-a^{-3}d(a^3WsU)/dt$. Inclusion of a scalar spatial shear gauge variable would put its trace in $\delta K$ and gives the same isotropic stress. There is zero linear traceless stress on this background.

In the sign convention $j_i=-ah\partial_i u_c$, the clock-slice dark energy-frame velocity is $u_c=-WsU/(ah)$. A temporal gauge displacement $T$ in conformal time gives $u\to u-T$ and $\delta f\to\delta f-f'T$. Taking $T=u_c$ adds $3aHh(c_a^2-s)u_c$ to $p_1-s\rho_1$, since the base pressure excess itself vanishes on the clock slice. Here $c_a^2=-3s$, so the correction is **positive** $12HWs^2U$. The normal-frame coefficient of $U$ alone is $6HWs(1-6s)$ using $\dot W/W=12Hs$. Combining gives $6HWs(1-4s)$ as in the note, with the remaining terms $-2Ws\dot U-WsVq^2\alpha$. The normal energy is a projection on a slicing, whereas the rest density is evaluated on a hypersurface of zero total dark momentum. The temporal displacement matters already at first order in the coupling.

## Perturbative branch and static check

The bare clock conservation equation on its normal slicing gives
```
0 = d(−hα/s)/dt − αρ̇ + 3H(−hα/s−hα) + hδK.
```
This implies $\dot\alpha=s\delta K-3H(2+s)\alpha$. It supplies the alternative bare insertion $U=2s\delta K-6Hs\alpha$. The stress multiplying $\lambda$ may be evaluated with this identity *after* taking the unconstrained metric variation. Evolving the tangent of the conserved **total** dark variables then requires two dark initial data. On the branch analytic to first order there is no freely specified extra frequency. Nothing in this argument establishes a nonperturbative degeneracy of the kinetic matrix.

On a prescribed Minkowski metric put $x=\omega^2$, $Q=q^2$. Direct expansion in the material perturbation gives a useful factorization of the inverse-propagator correction,
```
K₀(x−sQ) + λY(x−Q)(x−s²Q),       K₀=h/(Ys).
```
Implicit differentiation of its acoustic root gives $dx/d\lambda=Y^2s^2(1-s)^2 Q^2/h$. This agrees with the static pressure response. A boundary term or redundant quadratic equation-of-motion insertion would vanish on the bare periodic acoustic solution. The test works for $h,Y,q>0$ and $0<s<1$ with a fixed external metric. It singles out the simple root continuous from $\lambda=0$. Establishing a stable finite-coupling completion would require additional information.

## Fixed launch and analytic event-onset test

For $k>0$ the bare velocity is the clock time displacement. With the insertion, $u_d=u_{\rm clock}+u_c$ to this order, so a matched $u_d$ permits a shift of the clock displacement by $-u_c$. On the clock slice the total dark rest density is $-h\alpha/s+\rho_1+3aHhu_c$. Consequently a target $D$ fixes $\alpha=-sD+(s/h)(\rho_1+3aHhu_c)$, with the correction evaluated on the bare trajectory. The two adjustments are regular at the finite launch. A periodic nonzero harmonic has zero integrated first-order winding and charge; the unchanged label constraint allows its longitudinal divergence. The two species' common rest densities and velocities then fix the initial Newtonian densities, with $\Phi=\Phi'=0$ by both constraints. The pressure and the second metric derivative may differ at launch.

Under a time displacement $T$, $\Phi_{\rm spatial}\to\Phi_{\rm spatial}+\mathcal H T$ and $\delta_\gamma\to\delta_\gamma+4\mathcal H T$. The constant radiation-density spatial curvature is therefore $Z=-\Phi+\delta_\gamma/4$, with intrinsic curvature $4q^2 Z$ in these Fourier conventions. Perfect radiation conservation gives $Z''=-k^2(Z+2\Phi)/3$ at all wavelengths in the specified model. There is no large-scale conservation assumption.

An independent local test is available before integrating. In the note's synthetic units, at $a=1$ we have $h=1/4$, $s=1/2$, $H=1$, $\dot H=-11/8$, $\dot s=-3/2$, $u_\gamma=-3u_d/8$. The bare quantities give $F=-(k^2+33/8)u_d$ and $\dot F=(2k^2+33/2)u_d-(k^2/2+15/8)D$. Substitution in the two raw stress derivatives and the rest boost yields the launch excess per unit dimensionless coupling
```
Sᵢ = (1/h)∂λΠ = [(183+k²)/16] D + [(7/2)k²+363/16] u_d .
```
Differentiating the momentum constraint with the matched data gives $\partial_\lambda\Phi''=a^2h S_i/(2M^2)$. The first nonzero event derivative in conformal time is therefore $\partial_\lambda Z^{(4)}=-k^2 S_i/4$ at launch for either registered column. The lower derivatives vanish. For $k=8$ the density and counterflow give $S_i=15.4375$ and $30.8359375$. This independently predicts negative onset for both. It also distinguishes this invariant from a correction proportional solely to $D$, which has a vanishing fourth derivative for pure counterflow.

## Independent finite-event calculation

I used a separate standard-library scalar calculation, importing no project solver. It evolves $(Z_\gamma,u_\gamma,Z_d,u_d)$ with independent variable $a$, where $Z_d=-\Phi+d/3$, and obtains the potential algebraically at each stage. With $g=a^2/(2M^2)$ it is
```
Φ = −g[4ργ(Zγ+ℋuγ)+3h(Zd+ℋud)] / [k²+g(4ργ+3h)].
```
For replay, write $D=3(Z_d+\Phi+\mathcal H u_d)$. The four conformal rates are $-k^2u_\gamma/3$, $Z_\gamma+2\Phi$, $-k^2u_d/3-\mathcal H(4sD+S)$, and $-\mathcal H u_d+sD+\Phi+S$. Divide by $a\mathcal H$ to advance in $a$. Set $S=0$ for the bare state. For the tangent, evaluate $S$ from the bare state's two normal stresses and boost. I reconstructed the clock geometry via $\alpha=\Phi-\mathcal H u_d-u_d'$, $\zeta_c=-\Phi-\mathcal H u_d$, and $a\delta K=3(\zeta_c'-\mathcal H\alpha)+k^2u_d$. Evaluate $U=2s\delta K-6Hs\alpha$, using the bare momentum constraint for $\Phi'$ and the background Friedmann equation for $\mathcal H'$. Complex-step differentiation of the unexpanded products $a^3 W U$ and $a^3WsU$ along the bare proper-time vector field with imaginary step $10^{-20}$ supplies the two time derivatives. Initialize at the compensated columns and their zero tangents and use classical RK4 to $a=1.25$.

| $k/H_*$ | $\partial_\lambda Z$, density | $\partial_\lambda Z$, counterflow |
| ---: | ---: | ---: |
| 4 | −0.005565871436 | −0.009430503384 |
| 8 | −0.03224587814 | −0.05257695470 |
| 16 | −0.2219266752 | −0.2016859393 |

These are the 256-step values. The largest 128-to-256 change was $1.71\times10^{-9}$. All six reproduce the printed precision at the reviewed revision. Suppressing the frame correction at $k=8$ gives −0.02258355000 in the density column. Reversing it gives −0.01292122185. Either erroneous implementation would pass a test restricted to the sign and numerical convergence. The analytic variation and the separate stress reconstruction distinguish them.

## Scientific judgment and prior art

**Empirical viability** remains open against flat ΛCDM on observed cosmological data. The test uses ideal perfect radiation, synthetic background coefficients, a prescribed finite interval and finite-mode initial states. **Predictive superiority** is a conditional separation from the same rolling action at zero coupling. GR supplied the identical material, matter metric and preparation gives an exact tie. Even the two-column space contains a blind direction for a single final scalar event. A perturbation population requires a covariance or a preparation law. Flat ΛCDM provides no corresponding rolling-material entropy mode.

**Explanatory superiority** is unsupported in this comparison. Both descriptions supply Einstein gravity and $M$, a common minimally coupled radiation fluid, the clock and reference labels, the volume constraint, charge and winding sector, rolling calibration and normalizations, boundary and perturbation data, and the selected Hessian combination and its independent coefficient. The same stress response and readout follow with these inputs in GR. Neither framework fixes the coefficient, cutoff or covariance here.

**Relevance** is supporting for LV2/P4, corollary-level. Scalar Hessian operators and the conditions for degeneracy have a pre-existing classification. Reduction of order in scalar–tensor effective theories, the rest-frame pressure freedom at common background, and the perturbation and radiation-density gauge transformations also have primary precedents. The contribution at issue is the matched coefficient of this specified invariant for these prepared events. A physical transfer budget requires an independently justified frequency and curvature domain, bounds on the coefficients including correlated operators at this order, and transfer to a calibrated observable with specified initial statistics. [Langlois and Noui](https://arxiv.org/abs/1510.06930v2) · [Solomon and Trodden](https://arxiv.org/abs/1709.09695v2) · [Hu](https://arxiv.org/abs/astro-ph/9801234v2) · [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072v1) · [Wands et al.](https://arxiv.org/abs/astro-ph/0003278v2)

## Host checks

The enclosing group was `/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/app.slice/app-t3code.slice`. Start and post-review PID usage was 621 and 660 against a limit of 2769. Both readings of the cumulative PID denial counter were 30487153. Both readings of `memory.events` were low 0, high 65693685, max 0, oom 0, oom_kill 0, oom_group_kill 0 and sock_throttled 219852. Execution was serial with one numerical thread.
