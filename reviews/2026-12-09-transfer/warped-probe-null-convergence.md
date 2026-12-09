# Independent review of the static warped probe

Reviewed [note 321](../../research/321-warped-probe-null-convergence.md) at `ebb679979fa02689a1b63c3d4a3a14930e83e94f` against the test registered at `7356880`. Assignment and actual routing were independent adversarial review through T3 Code, Codex harness, GPT-6.2 Astra, high effort.

**Verdict.** Accept the conditional obstruction for LV1/D47 and LV2/D42. A direct calculation gives positive radial null curvature along the entire moving probe in the specified dust history, even while the curvature is negative at a regular event elsewhere in the same bulk. This closes the proposed completion on domains containing the violating event. Relevance is supporting and novelty is a corollary. The symbolic result qualifies as proved-math under the stated assumptions. The illustrative decimal check is computed.

## Independent derivation

Give the ordinary four-metric a lapse $N$ before variation. The induced homogeneous action per unit coordinate three-volume is $L=-a^3 T\sqrt{N^2-e^{-2A}\dot y^2}$, with $T=\sigma e^{4A}$. At $N=1$, lapse variation gives $\rho=-a^{-3}\partial_N L=T/\sqrt{1-v^2}$, and spatial variation gives $p=(3a^2)^{-1}\partial_a L=-T\sqrt{1-v^2}$. The restricted stress fixes $v^2=1+p/\rho=u$ and $T=\sqrt{-p\rho}=\rho_\star(1-u)$. On the rolling branch, stress conservation implies the homogeneous embedding equation by the worldvolume variational identity, since its Euler derivative is multiplied by a nonzero velocity.

Let a prime denote a derivative in $n=\ln a$ in this paragraph. Then $u'=6u(1-u)$, $A'=-3u/2$, and $y'=\epsilon e^A\sqrt u/H$, where $\epsilon=\pm1$ is constant. Division gives $A_y=-3\epsilon e^{-A}H\sqrt u/2$. Its logarithmic magnitude has derivative $s+3-3u/2$. Dividing its ordinary derivative by $y'$ gives $F=-e^{2A}A_{yy}=(3/2)H^2(s+3-3u/2)$. Both orientations give this result. An arbitrary shift in the radial origin or change in the proper tension leaves $F$ at the visited radius fixed for a given ordinary clock and history.

With $G_{\mu\nu}=e^{2A}g_{\mu\nu}$, the mixed Christoffel symbols are $\Gamma^y_{\mu\nu}=-A_y G_{\mu\nu}$ and $\Gamma^\mu_{y\nu}=A_y\delta^\mu_\nu$. They give $R_{yy}=-4(A_{yy}+A_y^2)$, $R_{ty}=0$, and $R_{tt}=-3\ddot a/a+e^{2A}(A_{yy}+4A_y^2)$. For $k=e^{-A}\partial_t+\partial_y$, the result is $R(k,k)=3e^{-2A}(F-\ddot a/a)$. No geodesic or causal connection between the epochs is required. The late probe event determines a radial derivative of the time-independent metric function. The null vector and both curvature terms are then evaluated at **one event**, on the earlier time slice at that radius.

## Finite witness and attempts to evade it

Measure frequencies in units of $H_0$. Write $d,e$ for the dust and rolling contributions to $H^2/H_0^2$, respectively. Their logarithmic scale-factor derivatives are $-3d,-3ue$. Substitution gives

    F/H₀² = (9/4)(1−u)(d+2e),
    (ä/a)/H₀² = −d/2 + (1−3u/2)e.

The first expression decays to zero as $a^{-9}$ for the stipulated future branch. The same-epoch difference is $[(11-9u)d+(14-12u)e]/4>0$. Continuity consequently allows sufficiently short product patches about any one rolling event to pass this radial test. This supplies a concrete scope check on the word “throughout.”

Independent decimal arithmetic using note 172's rounded inputs gives the following dimensionless values.

| Scale factor | $F/H_0^2$ at the visited radius | $\ddot a/(aH_0^2)$ on the time slice |
| --- | ---: | ---: |
| 1 | 3.232125 | 0.379750 |
| 2 | 0.08521969605 | −0.10005608885 |

The mixed-event deficit is $0.29453030395H_0^2$. Its strict sign persists under small displacements of either interior point. Off-orbit modifications of the warp cannot change this derivative inside the open interval of radii swept by the probe. A radial reparametrization changes the radial metric coefficient as well as the warp derivatives. The scalar contraction at the same event retains its sign. A time-dependent coordinate change can keep the brane at a constant coordinate, but maps the violating event and null direction with it. Excision of that event by a moving boundary changes the physical domain. Changing the matter clock to induced brane proper time changes the stress and acceleration being matched. I found no counterexample preserving the hypotheses. A sufficiently short history remains open to further bulk equations and source tests. The finite witness requires neither an asymptotic endpoint nor validity of the four-dimensional effective theory at arbitrarily late times.

## Prior art, baseline and disposition

Das, Haque and Underwood already give the pointwise curvature identity for general FLRW expansion in Eq. (20). Set $D=5$, $dy=e^A d\chi$, and $\Omega=e^A$. Their combination $(\partial_\chi A)^2-\partial_\chi^2 A$ equals $-e^{2A}A_{yy}$ exactly. Tachyon stress reconstruction and warped probe kinetics also have direct precedents. The specific application here fixes the warp curvature from the entire restricted stress and checks it against acceleration at an independently chosen epoch. The prior-art search located the component results without establishing priority for this application. [Das, Haque and Underwood, Eq. (20)](https://arxiv.org/pdf/1905.05864v2) · [Padmanabhan](https://arxiv.org/abs/hep-th/0204150v1) · [Silverstein and Tong](https://arxiv.org/abs/hep-th/0310221v3)

- **Empirical viability.** The five-dimensional completion fails an exact consistency requirement for the prescribed history. The numerical example uses illustrative inputs. The empirical standing of the four-dimensional restricted law versus ΛCDM receives no update.
- **Predictive superiority.** Conventional Einstein gravity with the same metric, clock and neutral probe yields the same sign at the specified event. The predictions tie on this test. There is no withheld measurement.
- **Explanatory superiority.** Both descriptions spend the rolling law and its two calibrations, dust abundance, four-dimensional Einstein coupling and zero vacuum choice, five-dimensional Einstein dynamics with positive gravitational coupling and NEC matter, factorized geometry and domain, ordinary matter metric, and the neutral probe action with tension and branch data. Even granting the warp function for free and reconstructing it from one orbit fails the consistency test on the stated domain. Neither normalization nor vacuum choice follows. The static-probe explanation is unsupported there. A different physical domain, coupling or bulk dynamics needs independent motivation, a stress match, and its own sources and boundary data.
