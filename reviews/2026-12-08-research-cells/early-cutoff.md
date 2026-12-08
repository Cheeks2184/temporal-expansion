# Early scalar interaction scale on the fitted lapse branch

**Assignment.** Astra 6.2 high, independent derivation and falsification, 2026-12-08.

**Question and disposition.** D42. Could on-shell cancellations allow the positive sound speed of note 108 to describe a weakly coupled scalar arbitrarily far into the past? A nonzero partial wave whose perturbative limit falls below the background evolution rate would qualify the primordial transfer. A free scalar with a regular kinetic term and unit sound speed is the control for that test. I used the fitted branch on base `a401a3584d849a64dcdb7e2a44f7775176564d85`, the note 108 local action, and the inputs registered at `39c7334301b58627c0ed705ca4be6a8590167ec9`. This theory audit uses no growth observations. It is retrospective with respect to the classical transfer. [Scalar action](../../research/108-mixed-modes.md) · [Registration](../../predictions/primordial-growth.md)

**Verdict.** The scalar self-interactions give an on-shell energy scale proportional to the fourth root of the *scalar* enthalpy density. For the fitted branch this scale falls as $a^{9/2}$ going into the past. At $a\simeq1.10\times10^{-5}$ the quadrupole tree-unitarity estimate equals $H$. Earlier evolution of the classical transfer has no demonstrated weakly coupled local scalar description through this action. The three requested modes enter the metric Hubble radius later. Computing a cold-matter power spectrum with specified classical adiabatic data remains meaningful as a conditional calculation. This result supplies neither a measurement bound nor a prediction of the matching data supplied by a completion.

## Local derivation

Use matter proper time, local physical Cartesian coordinates, and $\hbar=c_{\rm light}=1$. Set $v=\sqrt{Y}$ at a fixed epoch, write $\delta\phi=v\pi$, let $F=2Y L_Y=\rho_x+p_x$, and denote the scalar sound speed by $c$. Derivatives of $L=K(\phi)P(Y)$ here hold $\phi$ fixed. The frozen-background derivative terms have $\delta Y/Y=2\dot\pi+\dot\pi^2-(\nabla\pi)^2$. With $T=\dot\pi$ and $B=T^2-(\nabla\pi)^2$, expansion gives

$$
L_2=\frac{F}{2c^2}\,[T^2-c^2(\nabla\pi)^2],\qquad
L_3=2Y^2L_{YY}TB+\tfrac43Y^3 L_{YYY}T^3,
$$

$$
L_4=\tfrac12Y^2 L_{YY}B^2+2Y^3 L_{YYY}T^2B+\tfrac23Y^4 L_{YYYY}T^4.
$$

For $\kappa=6$ the first background-dependent derivative term in the early local Lagrangian is $A(\phi)Y^3$, with $A>0$ and $A Y^3=F/6$ to leading order in $a^{18}$. The limiting cubic polynomial in units of $F/6$ is $20T^3-12T(\nabla\pi)^2$, and the quartic is $15T^4-18T^2(\nabla\pi)^2+3(\nabla\pi)^4$. These follow also by expanding $[(1+T)^2-(\nabla\pi)^2]^3$. In physical coordinates the canonical field is $\sqrt F\pi/c$. For the scattering calculation put $\tilde x=x/c$ and $\chi=\sqrt{Fc}\,\pi$. The quadratic action in $d\tau\,d^3\tilde x$ is canonical with propagation speed one. In these coordinates the cubic couplings scale as $F^{-1/2}$ and the quartic couplings as $F^{-1}$ at the finite limiting $c=1/\sqrt5$.

In particular the coefficient of $[(\tilde\nabla\chi)^2]^2$ is **exactly** $C=(1-c^2)/(8Fc^5)$ in the frozen derivative action. This follows from $2Y L_{YY}/L_Y=c^{-2}-1$ and includes the spatial measure and the changed wave vector. For two equal-energy quanta in their center-of-momentum frame the spatial contact contributes $8C\omega^4(1+2\cos^2\theta)$. No other tree diagram of this derivative order contributes to its quadrupole. Quartics with time derivatives and the time-like exchange give an angle-independent part. For the crossed exchanges the transferred energy vanishes and the cubic vertex with a time derivative on an external leg cancels between the two equal-magnitude wave vectors. In the convention $\mathcal M=16\pi\sum_\ell(2\ell+1)a_\ell P_\ell$ this gives

$$
a_2=\frac{(1-c^2)\omega^4}{60\pi F c^5},\qquad
E_2^4=\frac{30\pi F c^5}{1-c^2}\quad (|\operatorname{Re}a_2(E_2)|=1/2).
$$

Here $\omega$ is each incoming quantum's proper frequency. An on-shell partial wave survives regular local field redefinitions, including those moving strength between contact and exchange terms. An individual off-shell cubic operator would provide a weaker diagnostic. The free luminal control has zero quadrupole. This is the same derivative-amplitude result derived for a rolling scalar by Baumann et al., applied directly to a spectator with its own enthalpy. Replacing $F$ with $-2M_{\rm Pl}^2\dot H$ would falsely count radiation and dust as scalar inertia. The conventional loop estimate has the same parametric dependence with a different numerical coefficient. Additional operators, lower thresholds or new degrees of freedom can modify the dispersion relation and invalidate extrapolation well before $E_2$. [Baumann et al., Eqs. 3.14–3.22](https://arxiv.org/pdf/1502.07304) · [Cheung et al., §4.2.1](https://arxiv.org/pdf/0709.0293v2)

## Comparison with the registered modes

Let $D=y_0+(1-y_0)a^{18}$. Then $F=\rho_{x0}D^{-1/6}(1-y_0)a^{18}/D$ and $c^2=y_0/(5D)$. I used $y_0=0.61795352$, $h=0.66824149$, $\omega_b+\omega_c=0.1399715783$, and the registered one massive and remaining massless neutrinos. For numerical replay, use $H_{100}=2.13312\times10^{-33}$ eV, $M_{\rm Pl}=2.435\times10^{27}$ eV and $1\,{\rm Mpc}^{-1}=6.39493\times10^{-30}$ eV. Flatness gives $\omega_x=0.305895$ to six decimal places and $\rho_{x0}=3M_{\rm Pl}^2 H_{100}^2\omega_x$. I integrated the Fermi–Dirac energy kernel $q^2\sqrt{q^2+(a m/T_{\nu0})^2}/(1+e^q)$ for the massive species, with $T_{\nu0}/T_{\gamma0}=0.71611$, alongside $\omega_\gamma=2.47298\times10^{-5}$. Thus $E_2\simeq2.4315\times10^{-3}a^{9/2}$ eV early. During radiation domination $E_2/H\propto a^{13/2}$ and $E_2/(ck/a)\propto a^{11/2}$ at fixed $k$.

Metric Hubble entry solves $k/a=H$. Sound entry solves $ck/a=H$. Both use the full expansion rate. Wavenumbers refer to physical Mpc today. The first row enters during matter domination. The last row is the registered fine integral's upper endpoint and provides a counterexample to extending the first three rows to the full rms integral.

| $k$ (Mpc⁻¹) | $a$ at Hubble entry | $H=k/a$ then (eV) | $E_2$ then (eV) | $H/E_2$ then | $(ck/a)/E_2$ then | $a$ at sound entry | $H/E_2$ at sound entry |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.003 | 1.9914e−3 | 9.63e−30 | 1.71e−15 | 5.65e−15 | 2.53e−15 | 8.9594e−3 | 6.46e−19 |
| 0.03 | 8.1089e−5 | 2.37e−27 | 9.47e−22 | 2.50e−6 | 1.12e−6 | 2.0980e−4 | 5.99e−9 |
| 0.1 | 2.2368e−5 | 2.86e−26 | 2.88e−24 | 9.93e−3 | 4.44e−3 | 5.2295e−5 | 4.16e−5 |
| 6.6824 | 3.2304e−7 | 1.32e−22 | 1.51e−32 | 8.79e9 | 3.93e9 | 7.2283e−7 | 4.69e7 |

At $E_2=H$ the comoving Hubble wavenumber is $0.2002\,{\rm Mpc}^{-1}$. At earlier epochs the absence of $H\ll E_2$ leaves no demonstrated frequency interval in which local scattering is both fast relative to expansion and perturbative in the displayed scalar derivative action. The equality is an extrapolated hierarchy diagnostic. Defining a scattering experiment at horizon scale would violate the frozen-patch approximation. The varying normalization has $d\ln F/d\tau\simeq18H$, so a margin over $H$ matters even just after equality. For orientation $E_2=18H$ at $a=1.7141\times10^{-5}$. This choice of margin is illustrative. Terms involving derivatives of $K(\phi)$, metric mixing and higher-derivative interactions are outside the frozen principal-amplitude calculation.

## Relevance and objections

**Keep as a conditional qualification of D42, a corollary of established scattering theory.** The early vanishing of the quadratic coefficient in a specific field variable raised a question. The nonzero on-shell quadrupole answers it for the specified leading action. A primary-literature search for generalized unimodular gravity, k-essence, sound speed and partial-wave unitarity found the classical lapse/scalar map and the general quadrupole bound. The application to this fitted mixed history and the entry scales above are project calculations. [Barvinsky, Kolganov and Vikman, §§5–6](https://arxiv.org/pdf/2011.06521) · [Baumann et al., §3.3](https://arxiv.org/pdf/1502.07304)

**The surviving objection concerns what the quantum result changes in the measured sector.** The Boltzmann transfer evolves a prescribed adiabatic classical curvature perturbation through gravity. It does not scatter dark-energy quanta or assume that the primordial curvature was generated by this scalar. At $a=10^{-5}$ the ratio $F/(3M_{\rm Pl}^2 H^2)$ is only $4.74\times10^{-107}$. Small finite normalized dark perturbations at that epoch source extremely small metric changes. Their assumed amplitude and subsequent evolution matter. Arbitrary matching data, extra stress or a changed background from a completion have no bound from the calculation above. The absolute cb transfer remains conditional on the assumed stress and initial mode. Reopen its sensitivity to the early scalar prescription with finite matching data, an explicit invariant bound on the scalar stress and momentum injected, or a completion with a controlled early perturbation action. No change to the background distance fits or to D3-J follows.
