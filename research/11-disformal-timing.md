# Can changing the material clock rate drive acceleration and preserve the observed signal speeds?

## Decision and scope

Specify one generally covariant action, its clocks and both signal paths. First derive the signed time-delay kernel and the conditions under which it can be distinguished from source lags. Then specialize to the flat, potential-free scalar as the sole Einstein source. The baseline is the same background with a common metric. A branch in which material acceleration forces an order-unity speed split must pass the observed GW170817 arrival ordering at an independently calibrated host distance. Use the exact path integrals for that test. The branch selection and use of an already published event are retrospective. An exact timing inequality consistent with the source distance, or an independent physical reason for a substantially different lag or calibration, would change the decision.

The negative-disformal scalar-driven accelerated era has direct prior art in Kaloper's disformal inflation model. The present test concerns acceleration **today** in its test-matter, scalar-only limit. Relative photon and gravitational characteristics and source-lag population fits also have prior literature. [Kaloper](https://arxiv.org/abs/hep-ph/0312002v2) · [Domènech, Naruko & Sasaki](https://arxiv.org/abs/1505.00174) · [Nishizawa](https://arxiv.org/abs/1601.01072v2)

## Action, clocks and boundaries

Use signature $(-+++)$, units $c=\hbar=1$, and the reduced Planck mass $M$. The action is Einstein–Hilbert with optional $\Lambda$, a shift-symmetric canonical scalar $-\tfrac12(\nabla\phi)^2$ in the Einstein metric $g$, and test matter $S_m[\tilde g,\Psi]$ universally coupled to $\tilde g_{\mu\nu}=g_{\mu\nu}+D\partial_\mu\phi\partial_\nu\phi$, with constant $D$ of mass dimension −4. Neglect test stress in both background equations. In Einstein-frame proper time $t$ take a homogeneous scalar and flat expanding FLRW with $a_o=1$. Fix the initial scalar velocity, spatial normalization and expanding sign of $H_E$. Scalar charge conservation and the Einstein constraint give
$$
P=a^3\dot\phi,\qquad \rho_\phi=p_\phi=P^2/(2a^6),\qquad H_E^2=P^2/(6M^2a^6)+\Lambda/3 .
$$
Let $s=D\dot\phi^2$, $s_o=D\dot\phi_o^2$, $b=\sqrt{1-s}$. Material clocks read $d\tau=b\,dt$, $H_m=H_E/b$, and the limiting tensor/photon speed ratio in a local material frame is $r=1/b$. For $D>0$ require $s<1$ throughout the path. At $b=0$ the matter metric is singular. For $D<0$ it stays Lorentzian for finite scalar velocity. The canonical vacuum scalar and tensor have positive kinetic signs and Einstein characteristics. Minimally coupled Maxwell probes have the matter null cone. Both admit the same homogeneous time function. These statements about the vacuum and probes leave dense-matter stability and compact-source physics open. Treat the specified disformal metric as exact; a derivative expansion truncated at small $|s|$ cannot justify the accelerating regime.

Uniform changes of time coordinate preserve the cone ratio and elapsed material time between fixed physical endpoints. A matter photon has measured proper frequency proportional to $1/a$, so stable comoving atomic standards give $1+z=1/a_e$ and $r(z)=[1-s_o(1+z)^6]^{-1/2}$. All local matter-clock ratios with constant microscopic couplings retain their ordinary values. For $D=0$ the two metrics agree while the scalar can still gravitate. For $P=0$ its kinetic density also vanishes. This theory borrows a Lorentzian metric and supplies no origin for causality.

## What the arrival times identify

For common radial endpoints label the emission and observation times of the tensor packet $E_T,O_T$ in material cosmic time. Let the source photon lag be $\ell=E_\gamma-E_T$ and the measured lag be $\Delta=O_\gamma-O_T$. Their common comoving distance satisfies
$$
\chi=\int_{E_T}^{O_T}\frac{r\,d\tau}{a}
=\int_{E_T+\ell}^{O_T+\Delta}\frac{d\tau}{a}.
$$
Expanding the short endpoint shifts, $\Delta=(1+z)\ell+\int_0^z(r-1)dz'/H_m(z')$ to first order in those offsets (scale factor normalized at the observer). The integrand equals $(1-b)/H_E$. With $|s_o|(1+z)^6\ll1$ the joint leading model is $\Delta_i=(1+z_i)\ell_i+s_o K_i$ with
$$
K(z)=\frac12\int_0^z\frac{(1+z')^6}{H_E(z')}dz'.
$$
Here $H_E$ is fixed at the reference background, and products of the split and short endpoint corrections are discarded. Positive $D$ makes simultaneously emitted photons arrive later. In the pure stiff background $K=[(1+z)^4-1]/(8H_{E,o})$. Each free event lag absorbs the full propagation shift. One shared unknown source-frame lag is separable at known expansion history if two $K_i/(1+z_i)$ differ. With an unknown expansion normalization, timing measures a combination with $H_{E,o}$. Neither linear rank nor the exact cone alone separates $D$ from $\dot\phi_o^2$. A population mean lag evolving as $K/(1+z)$ restores the degeneracy.

## Exact material acceleration test

Now impose $\Lambda=0$ and $P\ne0$. Write $q_m=-a(d^2a/d\tau^2)/(da/d\tau)^2$. In Einstein time $q_E=2$, while $d\ln b/d\ln a=3s/(1-s)$. The conversion of the second time derivative gives
$$
q_m=q_E+\frac{d\ln b}{d\ln a}
=\frac{2+s}{1-s}=3r^2-1.
$$
Thus material acceleration at photon reception requires $D<0$, $s_o<-2$ and $r_o<1/\sqrt3$. On the entire past expanding branch $s=s_o a^{-6}$ is more negative and $r\le r_o$. Moreover $d\ln(r/a)/d\ln a=(-1-2s)/(1-s)>0$ there. This last inequality lets us use the scale factor at **photon emission**, even if expansion during the source lag is appreciable.

Suppose $0\le\ell\le\ell_{\max}$ and $\Delta\ge0$. Decompose the tensor integral into the early emitter interval, the entire photon interval and the negative of the late receiver interval. On the first interval $r/a\le r(E_\gamma)/a(E_\gamma)$, on the second $r\le r_o$, and the last subtraction can only reduce the result. Hence the photon's material angular-diameter distance in flat FLRW obeys, restoring photon speed $c$,
$$
(1-r_o)D_A=(1-r_o)a(E_\gamma)\chi
\le c\,r(E_\gamma)\ell
\le c\,r_o\ell_{\max}.
$$
Comoving distance $\chi$ here has length units when $c$ is restored. At 10 source seconds this gives $D_A<13.661$ light-seconds. There is no expansion in the speed split, delay or redshift in this inequality. Extra differential paths, strong lensing, or separation of the emission sites comparable to the travel distance require a new inequality.

### Distance from host photons

Abbott et al. report geocentric photon onset **1.74 ± 0.05 s after** the coalescence marker. Use just the positive ordering and adopt their illustrative upper emission lag as 10 source proper seconds. The lag is a source assumption. Cantiello et al.'s preferred HST near-infrared surface-brightness-fluctuation (SBF) calibration gives host luminosity distance $40.7\pm1.4$ (random) $\pm1.9$ (systematic) Mpc. With transparent metric photon transport, $D_A=D_L/(1+z)^2$. Hjorth et al.'s heliocentric spectroscopic $z=0.009783\pm0.000023$ places this conversion near unity under ordinary peculiar-motion corrections. A comparison at that redshift gives about 39.9 Mpc. It uses no GW-amplitude distance or Hubble-law conversion. [Timing, §§2, 4.1](https://arxiv.org/abs/1710.05834v2) · [SBF, Tables 1–2](https://arxiv.org/abs/1801.06080v2) · [Host redshift](https://arxiv.org/abs/1710.05856v1)

The SBF exposures were follow-up images. For photons from the same comoving host, varying reception time gives $dE_\gamma/dO_\gamma=a(E_\gamma)/a(O_\gamma)\le1$. A host photon observed within a year after the burst therefore has source lag relative to the tensor emission bounded by one year plus 10 s. Applying the exact inequality at that photon's endpoints gives **less than 1.37 light-years**, still far below the approximately 130 million light-years inferred for the host. The use of its low redshift at the imaging epochs and negligible fractional depth is an explicit transfer assumption. A source at a different comoving position would need its own path.

The distance-to-upper-bound ratio for the follow-up exceeds $9\times10^7$ at the central calibrated distance. This deterministic inconsistency conditionally excludes ongoing material acceleration in the flat, constant-$D$, scalar-only branch. It has no assigned Gaussian significance. It requires the counterpart association, comparable source locations, valid waveform timing, transferable stellar-population calibration and lag ceiling, ordinary peculiar motions, and negligible differential gravitational delay. A test-matter universe supplies neither a host galaxy nor a model of the binary. The SBF photometry, its two passbands and later recalibrations cannot be combined as independent distances. A potential, gravitating matter, nonconstant $D$ or an accelerated phase ending earlier changes the test. [Inputs and calibration](../data/ngc4993.json) · [Replay](../experiments/disformal.py)
