# D42 independent derivation and Newtonian-gauge transfer

Astra 6.2 high. Examined revision `a456e39d24485449cdfc1ff50a55cd6d02e6ef20` (note 108, D42 and the roadmap). The question was whether the regular growing mode of the fitted scalar produces a well-defined finite-wavelength matter and Weyl transfer. Failure of constraint propagation or dependence on the numerical start at fixed physical boundary data would challenge that prediction. I derived the equations and ran an independent Newtonian-gauge integration with a matched-density vacuum control. No measured growth data entered.

## Equations and initial conditions

Use conformal Newtonian gauge with temporal metric perturbation \(2\Psi\), spatial perturbation \(-2\Phi\), and \(\Psi=\Phi\) for the perfect fluids. Set \(x=\ln a\), \(h_{\mathcal H}=d\ln\mathcal H/dx=-(1+3w_{\rm tot})/2\), \(Q=k/\mathcal H\), and use inverse Mpc for both \(k\) and \(\mathcal H=aH/c\). Let \(u_i=1+w_i\), \(S_i=\delta_i/u_i\), \(V_i=\mathcal H\theta_i/k^2\) and \(b_i=c_{s,i}^2-c_{a,i}^2\). The closure is \(\delta p_i/\rho_i=u_i[c_{s,i}^2 S_i+3b_iV_i]\). Conservation and the Einstein constraints give

\[
\begin{split}
S_{i,x}&=-Q^2V_i+3\Phi_x-3b_i(S_i+3V_i),\\
V_{i,x}&=(h_{\mathcal H}-1+3c_{s,i}^2)V_i+c_{s,i}^2 S_i+\Phi,\\
\Phi_x&=-\Phi+\tfrac32\sum_i\Omega_i u_iV_i,\\
0&=Q^2\Phi+\tfrac32\sum_i\Omega_i u_i(S_i+3V_i).
\end{split}
\]

The first equation uses \(u_{i,x}/u_i=3(w_i-c_{a,i}^2)\). For dust \(b_m=c_{s,m}^2=0\). For the scalar \(c_s^2=-w/(\kappa-1)\), \(c_a^2=(1+\kappa)w\). Compute the scalar enthalpy fraction \(u_{\rm sc}\) directly as \((1-y_0)a^{3\kappa}/[y_0+(1-y_0)a^{3\kappa}]\) to retain small positive enthalpy. Omit vacuum perturbations for the vacuum control. The comoving density \(\Delta_i=u_i(S_i+3V_i)\) is invariant under an infinitesimal time-slicing change, which shifts \(S_i\) and \(-3V_i\) equally. Perturbing a rest-frame density and then treating it as a Newtonian density breaks the pressure transformation and the constraint. [Ma and Bertschinger, equations 23 and 30](https://arxiv.org/pdf/astro-ph/9506072v1) · [Ballesteros and Lesgourgues, nonadiabatic pressure and initial conditions](https://arxiv.org/pdf/1004.5509v3)

At leading superhorizon order the adiabatic solution has common \(S_i=-3V_i\), with \(\Phi+V_i\) conserved. Deep in matter domination, \(V_i=2\Phi/3\) and \(S_i=-2\Phi\). In a separate radiation-dominated perfect-fluid limit these become \(V_i=\Phi/2\) and \(S_i=-3\Phi/2\). For an exact dust growing mode \(S_m=-2\Phi-(2/3)Q^2\Phi\). In early matter domination take \(S_{\rm sc}/\Phi=-2+\alpha Q^2\), \(V_{\rm sc}/\Phi=2/3+\beta Q^2\) at the start, with

\[
(1+3b)\alpha+9b\beta=-2/3,\qquad (5/2-3c_s^2)\beta=c_s^2\alpha .
\]

Here \(Q^2\) grows as \(a\) and \(b,c_s^2\) take their early limiting values. These initial conditions fix the regular growing solution up to higher powers in \(Q^2\) and the vanishing initial scalar background fraction.

## Entropy and the limiting boundary

Differences between two scalar solutions at fixed dominant-fluid growing mode satisfy an early superhorizon homogeneous system with diagonal elements \(-3b,h_{\mathcal H}-1+3c_s^2\) and off-diagonal elements \(-9b,c_s^2\). For a mode proportional to \(a^r\) the trace and determinant are \(h_{\mathcal H}-1+3c_a^2\) and \(3b(1-h_{\mathcal H})\). With \(\kappa=6\), the roots are \(-1.54626,-20.95374\) in matter domination and \(-2.06337,-20.93663\) in radiation domination. Both solutions decay forward from finite initial relative entropy within the superhorizon approximation. Requiring bounded \(S_{\rm sc},V_{\rm sc}\) in the past excludes both homogeneous solutions. This is an explicit prior on the fluid variables. Regularity of the *metric alone* gives a weaker restriction because the scalar enters the constraints multiplied by \(\Omega_{\rm sc}(1+w)\).

A second admissible set of finite-time Cauchy data adds an infinitesimal scalar density perturbation \(\epsilon\) to \(S_{\rm sc}\) and changes \(S_m\) by \(-\epsilon\Omega_{\rm sc}u_{\rm sc}/\Omega_m\) on the same reference slice, with the velocities and metric held fixed. This preserves both constraints and changes the relative entropy. Moving the reference slice while reassigning the same \(\epsilon\) changes the physical boundary condition. A start-time convergence test must transport the same finite-time data or keep this slice fixed. An assumed spectrum or bound on primordial entropy requires additional physics. The degenerating quadratic clock normalization at the past endpoint still leaves the nonlinear regime unresolved.

## Numerical replay

I integrated the first three equations in \(\ln a\) with classical fourth-order Runge–Kutta, terminating steps exactly at the requested redshifts, and monitored the last constraint independently. The model is spatially flat with only dust and the scalar, or dust and a cosmological constant. The input is \(\Omega_{m0}=0.31489759, h_0=0.66824149, y_0=0.61795352,\kappa=6\), with \(c=299792.458\) km/s and \(H_0=100 h_0\) km/s/Mpc. I evolved a unit early potential and multiplied the output density and its derivative by \(\Phi_i=-3\Omega_{m0}(H_0/c)^2/(2k^2)\) so that \(\Delta_m/a\to1\). The Weyl column is \((\Phi+\Psi)/(2\Phi_i)\) for this normalization. It gives a potential transfer before line-of-sight projection.

| Component accompanying dust | \(k\) (Mpc⁻¹) | \(z\) | \(\Delta_m\) | \(d\Delta_m/d\ln a\) | Weyl / initial |
|---|---:|---:|---:|---:|---:|
| Scalar | 0.003 | 0.5 | 0.601776370 | 0.449823786 | 0.902668310 |
| Scalar | 0.003 | 0 | 0.778525073 | 0.410884864 | 0.786225350 |
| Scalar | 0.03 | 0.5 | 0.601776320 | 0.449822772 | 0.902664531 |
| Scalar | 0.03 | 0 | 0.778404639 | 0.409028310 | 0.778535042 |
| Λ | both | 0.5 | 0.605743886 | 0.460924074 | 0.908615829 |
| Λ | both | 0 | 0.787753653 | 0.415151385 | 0.787753653 |

The runs with \((a_i,\max\Delta x)=(10^{-8},0.002)\) and \((10^{-9},0.001)\) agreed to all displayed digits. At the four scalar endpoints the magnitude of the fine-run Hamiltonian residual divided by \(|Q^2\Phi|\) stayed below \(8\times10^{-13}\). The vacuum solution also obeys \(\Phi/\Phi_i=\Delta_m/a\). The result is conditional on the mathematical dust-era normalization. Extending this background to tiny \(a\) tests the solver and the asymptotic mode. A primordial transfer for the observed Universe would need radiation, baryon–photon dynamics, free-streaming stress and the primordial perturbation normalization.

After receiving the synchronous boundary prescription, I also transformed its separate entropy solution to Newtonian gauge. At \(a_*=1/2\) hold both species' Newtonian velocities and the matter density fixed, add \(\Delta_m(a_*)\) to \(S_{\rm sc}\), and change \(\Phi\) by \(-3\Omega_{\rm sc}u_{\rm sc}\Delta_m/(2Q^2)\) to preserve the constraint. This keeps the synchronous \(D,D_x,V_{\rm sc}\) fixed. At \(z=0\) the resulting \((D,D_x,\Phi/\Phi_i)\) is \((0.778570506,0.411426605,0.778918029)\) at \(k=0.003\) and \((0.778404568,0.409029160,0.778825588)\) at \(k=0.03\) Mpc⁻¹. The finite-epoch scalar-relative-density prescription therefore changes the larger-scale Weyl transfer by −0.93%. The numerical step was at most 0.0004 in \(\ln a\).

**Relevance and prior art.** This supports a computed, conditional extension of D42. The percent-level difference from matched-density ΛCDM in these normalized transfer functions is a potential target. It does not identify a lapse origin. A scalar with identical action, couplings and perturbation data has the same stress, equations and transfer. Survey significance needs a windowed statistic and error model. Ma and Bertschinger give the Newtonian constraints and fluid evolution, Ballesteros and Lesgourgues study nonadiabatic sound-speed transfers for constant \(w\), and Barvinsky, Kolganov and Vikman establish the matched k-essence description. The project-specific logistic evaluation and its entropy exponents are corollaries. The original acceleration mechanism and D3-J remain open. [Fluid perturbations](https://arxiv.org/abs/astro-ph/9506072v1) · [Dark-energy transfers](https://arxiv.org/abs/1004.5509v3) · [Generalized unimodular gravity and k-essence](https://arxiv.org/abs/2011.06521v1)

**Native constraint and recent prior art.** Fabris and Kamenshchik §II.B impose vanishing shift in comoving coordinates and obtain a constant-\(w\) restriction for a spatially varying determinant with constant spatial integration function. Their §II.C also examines a modified shift prescription. Their perturbation examples treat constant \(w\). For comparison, consider a regular timelike patch of the reconstructed scalar in note 108, with positive kinetic function \(P(Y)\) and \(t=\phi\). Let the lapse in spatial coordinates \(y^i\) be \(n\) and the spatial determinant be \(\gamma_y\). Choose new spatial labels \(X^i(t,y)\) with Jacobian \(J=\det(\partial X^i/\partial y^j)=n\sqrt{\gamma_y}P(1/n^2)>0\). Locally one can integrate this function along \(y^1\) for \(X^1\) and keep \(X^2=y^2,X^3=y^3\). Then \(Z=J/(n\sqrt{\gamma_y})=P(Y)\) as required in the covariant theory. In the resulting native labels the shift generally survives. This establishes local availability of the spatial labels under the hypotheses of Barvinsky, Kolganov and Vikman. Global coordinate or boundary compatibility would require specifying the spatial manifold and boundary data. [Fabris and Kamenshchik, equations 41–50](https://arxiv.org/pdf/2606.16378v1) · [Barvinsky, Kolganov and Vikman, equations 3.11–4.11](https://arxiv.org/pdf/2011.06521v1)
