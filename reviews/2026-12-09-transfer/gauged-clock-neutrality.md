## Independent review of note 285 at `eeb7a64`

**Verdict.** Accept the homogeneous charge–energy identity and the transverse propagation obstruction as **conditional mathematical corollaries**. The first gives a partial state-selection rule for LV1/D49. The second closes the identification of the minimal gauged clock with ordinary electromagnetism on a regular, homogeneous expanding rolling branch. Neither result changes the viability classification of a cosmology with a hidden connection. Before promotion, I recommend making the charge convention and the meaning of conserved magnetic flux explicit, and adding the direct primary precedent for the winding current. [Reviewed note](<../../research/285-gauged-clock-neutrality.md>)

### Metric, source and charge

Independent inverse-metric variation, with \(u_\mu,\lambda,W\) held fixed, gives
\[
T_{\mu\nu}^{\rm clock}
=\lambda P\,g_{\mu\nu}-2\lambda P_X u_\mu u_\nu .
\]
The four-form has zero direct metric variation. In the homogeneous rest frame this gives \(p=\lambda P\) and \(\rho=\lambda(2XP_X-P)\). Define \(P_h(z)=P(-z^2)\). The multiplier imposes \(P_h=zs\), and variation of the phase velocity gives \(j=\lambda(P_h'-s)+\eta s=j_0+\eta s\). These independent equations yield
\[
 z=(\ell^2+b^2s^2)^{-1/2},\qquad
 \rho=zj_0,\qquad
 V\rho=z(-Q_m/q-\eta W_0).
\]
Here \(b,\ell,s,z>0\), and the last equality uses the stated matter-source sign and integrated Gauss law. Isotropic zero-field evolution also requires local charge cancellation and zero total spatial current. An integrated neutrality condition on an inhomogeneous slice does not establish that background. A serial centered-difference check of all four cell derivatives with respect to \(N,V,\dot\theta,A_0\) agreed to a maximum absolute residual of \(1.9\times10^{-10}\) at one regular point. The analytic variation supplies the general result.

**The physical ambiguity is the charge assigned to winding.** Setting \(\lambda'=\lambda-\eta\) leaves \(\lambda'[P\,{\rm vol}_g-u\wedge W]+\eta P\,{\rm vol}_g\). The shift moves the coefficient into a metric-dependent interaction. Alternatively, changing the current convention by a multiple of \(W\) moves the compensating charge assigned to a winding sector. A calibrated matter source removes that bookkeeping freedom. At fixed \(Q_m,W_0,V,q,b,\ell\), changing \(\eta\) by \(\Delta\eta\) changes the gravitational energy by \(-zW_0\Delta\eta\). A concrete counterexample is \(Q_m=0,\ W_0>0\). The minimal coupling gives zero rolling energy, while \(\eta<0\) gives positive rolling energy at the same measured matter charge. Comparisons across these choices compare different gauged actions. Within each action the total canonical phase charge and \(Q_m\) obey one Gauss constraint and should be counted only once.

**Compactness requires separate treatment of three quantities.** The charge representation \(q\) is integral in a fixed unit, spatial label winding \(W_0\) is fixed in its chosen period convention, and the energy-bearing charge is \(Vj_0=Vj-\eta W_0\). A large gauge transformation shifts \(\oint d\theta\) and \(q\oint A\) together, leaving \(\oint u\) invariant. In particular the aligned background \(u_i=0\) restricts any flat holonomies by \(q\oint A=\oint d\theta\) on each cycle. Counting arbitrary flat connections as independent continuous data on this background would overcount. The complete interaction \(u\wedge W\) is strictly gauge invariant. Large-gauge invariance of an isolated \(A\wedge W\) term cannot quantize its coefficient in this action by itself. If one additionally quantizes an untwisted \(2\pi\)-periodic homogeneous rotor, its canonical momentum has integer eigenvalues and Gauss law requires a compatible matter-charge sector. This extra premise still leaves the energy-bearing momentum shifted by \(\eta W_0\).

### Label variation and transverse propagation

Let \(f=\eta-\lambda\). Independent variation of each label with compact support gives \(d(fu)\wedge d\phi^J\wedge d\phi^K=0\). On the aligned homogeneous solution \(d(\bar f\bar u)=0\), so perturbations of the complementary label gradients drop out. The transverse projection of the remaining time-space equation at \(k\ne0\) gives
\[
 \partial_t(\bar f\,\delta A_i^T)=0,\qquad
 \partial_t(\bar f\,\delta F_{ij})=0 .
\]
The second expression is the precise flux statement to file. The conserved quantity is the **weighted comoving magnetic two-form**. The ordinary magnetic flux can change as \(\bar f\) evolves. Neither a scalar gauge transformation nor a linear change of time slicing can generate a transverse perturbation of the background covector. Maxwell’s equation can determine a compensating label or matter current, but the independent label equation has already removed the freely specifiable transverse wave velocity. In particular a plane wave of nonzero frequency on a frozen background with \(\bar f\ne0\) fails the label equation even if it solves the vacuum Maxwell equation.

The exception set matters. Write \(C=Vj_0/W_0\). Then \(\lambda=Cw\), with \(w=-b^2s^2/(\ell^2+b^2s^2)\). For \(C\ne0\) and strictly changing volume, \(w\) varies, so a constant \(\eta\) cannot cancel \(\lambda\) throughout an open interval. A static volume permits constant \(\lambda\), and the zero-density branch with \(\eta=\lambda=0\) supplies a simple control on which the linear transverse Maxwell equation survives. Freezing the labels before variation also restores apparent transverse waves by deleting an equation of the proposed action. An isolated crossing of \(f=0\) supplies no open propagation interval. The calculation establishes a transverse obstruction and leaves the longitudinal constraint count, label initial data, and stability of the coupled system open. Gauging the phase also precludes simply importing the scalar cone of the ungauged theory.

### Precedent, relevance and next test

Barvinsky *et al.* give the covariant constrained material underlying the construction. Dubovsky *et al.*, section II, equations (20)–(23), explicitly gauge a material shift and relate its canonical comoving charge to a coupling linear in an external connection. **Son’s equations (24)–(25) are a closer precedent for the charge ambiguity**: the phase wedged with three spatial-label differentials is locally a total derivative and contributes an identically conserved particle-number current. These precedents establish the ingredients. The finite-\(k\) obstruction above follows from the independently varied labels in this particular action with dynamical Maxwell field. I found no basis for claiming priority for a general charged-fluid propagation theorem. [Barvinsky *et al.*](https://arxiv.org/abs/2011.06521) · [Dubovsky *et al.*](https://arxiv.org/pdf/1107.0731) · [Son](https://arxiv.org/pdf/cond-mat/0501658)

- **Empirical viability.** The ordinary electromagnetic interpretation fails its transverse propagation limit on the stated branch. Absolute cosmological adequacy with a hidden connection remains open.
- **Predictive superiority.** GR supplied the identical clock action, matter representations, winding, charge sector and boundary conditions derives both equations. The predictions tie on this domain. There is no held-out comparison with ΛCDM.
- **Explanatory superiority.** With \(\eta=0\), a calibrated compensating charge fixes one homogeneous integration constant. The charge preparation, conversion \(1/(|q|\ell)\), transition calibration, winding and vacuum coefficient remain inputs. Equal-input GR obtains the same saving. Relative explanatory superiority is unsupported. The result is **supporting** for the cosmology program and decisive for this particular electromagnetic identification.

**Next discriminating test.** Use a specific label-inertia operator that vanishes through first variation on the aligned background. For timelike dual winding current, let \(n^\mu\) be its future unit tangent and add \(\frac{\gamma}{2}(g^{\mu\nu}+n^\mu n^\nu)u_\mu u_\nu\) to the scalar Lagrangian. This gives a clean control because its homogeneous stress and source vanish there, while its transverse quadratic action contains \(\frac{\gamma}{2}|\delta u_i^T+z\,\delta v_i^T|^2\) in a local orthonormal frame. A nonzero \(\gamma\) therefore gives label velocity an independent quadratic term. Derive the constrained dispersion for both transverse polarizations, the kinetic signs, and the electromagnetic gap at fixed ordinary charge normalization. Recovering a short-wavelength wave would resolve only the propagation obstruction. A surviving gap or a freely fitted \(\gamma\) would have to enter the physical comparison. This is a proposed test, not a verified completion.

The review was read-only and serial. At preflight the enclosing T3 slice used 936 of 2,769 PIDs, and the host reported about 9 GiB available memory. The PID-denial counter stayed unchanged and the OOM counters stayed zero through the final calculation. No repository files were changed.
