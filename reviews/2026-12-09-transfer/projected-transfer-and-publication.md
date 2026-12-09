## Independent review of note 284 and the publication case after notes 277–284

**Accept the finite-transfer result at `fa44357a9e6b899c05fcc38a52fda3a74089d00a`.** For the exactly projected, upper-band material as the sole source in flat Einstein gravity, a regular scalar perturbation grows by a factor greater than 512 between \(w=-1/2\) and the end of acceleration. The result includes expansion, self-gravity and the drift of the proper wavelength. I found no counterexample under the stated hypotheses. For LV2/D42, my classification is **proved-math, conditional**. Its relevance is **supporting** and its novelty is a **corollary**. The finite estimate is worth retaining because it identifies a mode, preparation, interval and required bandwidth. [Reviewed note](../../research/284-projected-material-transfer.md)

### Material closure and constrained initial data

In the local basis \(s,d=(a-xb)/\sqrt{1+x^2}\), all projected connection elements vanish. In particular \(\partial_x d\) lies in the bright direction. The projected Hamiltonian is \(m\sigma_x/\sqrt{1+x^2}\), so convective evolution preserves a pure upper eigenstate on each worldline even when its density varies. With carrier number conserved, the upper-band energy density is \(\rho=mn/\sqrt{1+x^2}\). Varying proper volume at fixed number gives \(p=n\,d\rho/dn-\rho=-\rho^3/T^2\), where \(T=mv\). Since \(d\rho/dn=m(1+x^2)^{-3/2}>0\), the pressure perturbation on this sector is uniquely \(\delta p=3w\,\delta\rho\). The state phase supplies no independent pressure perturbation. The physical inputs include exact projection, the prescribed density coupling, uniform upper-band preparation and an action with only convective internal derivatives. Atomic dark states and strong-coupling projection supply precedents for the mechanism. They do not establish those material inputs for cosmology. [Material construction](../../research/283-dark-state-material.md) · [Brown’s fluid action](https://arxiv.org/abs/gr-qc/9304026) · [Ruseckas et al.](https://arxiv.org/abs/cond-mat/0503187) · [Facchi and Pascazio](https://arxiv.org/abs/quant-ph/0201115)

The zero initial slope is admissible. With the longitudinal metric convention \(g_{00}=-a^2(1+2\Phi)\), the energy constraint reads
\[
4\pi G a^2\delta\rho=-k^2\Phi-3\mathcal H(\Phi'+\mathcal H\Phi).
\]
At \(\Phi_i'=0\) this fixes a finite density perturbation. The momentum constraint fixes a generally nonzero velocity because \(\rho+p>0\) everywhere on the interval. The nonzero Fourier mode can have zero spatial mean, preserving the total carrier number at linear order. Scaling its amplitude makes the density, velocity and potential perturbations simultaneously small. No primordial spectrum or separate velocity prescription is needed for this existence result.

### Transfer, bandwidth and counterexample search

Eliminating \(\delta\rho\) between the energy constraint and spatial trace gives
\[
\Phi''+3\mathcal H(1+c_a^2)\Phi'
 +[c_a^2k^2+3(c_a^2-w)\mathcal H^2]\Phi=0.
\]
With \(y=\ln(a/a_i)\), \(c_a^2=3w\) and \(d\ln\mathcal H/dy=-(1+3w)/2\), I recover \(B=(5+15w)/2\) and \(C=-3w(k/\mathcal H)^2-6w\) in \(\Phi_{yy}+B\Phi_y-C\Phi=0\). Here \(\mathcal H\) increases to its final value, \(k=60\mathcal H_f\), \(B\le0\) and \(C\ge3600\). For \(\Phi_i>0,\ \Phi_{y,i}=0\), the positive acceleration at any zero of the slope keeps \(\Phi_y\ge0\). The positive retarded kernel for \(d^2/dy^2-3600\) then gives
\[
\frac{\Phi_f}{\Phi_i}\ge\cosh(60L)=512.00048828125,
\qquad L=\frac{\ln2}{6}.
\]
The comoving density contrast has a slightly smaller guaranteed gain, **497.706** to the displayed precision, because its exact constraint includes \(\mathcal H^{-2}\).

I independently integrated the equation with scalar fourth-order Runge–Kutta steps. Refining from 256 to 512 steps changed the potential gain from 1332.55327 to 1332.55334. The corresponding comoving-density gain was 1295.34931. The numerical check verifies the signs and endpoint conventions independently of the inequality.

**A regular counterexample rules out any claim of inevitable amplification for every initial state.** Specifying \(\Phi_f=1,\ \Phi_{y,f}=0\) and integrating backward gives \(\Phi_{y,i}/\Phi_i\simeq-73.08057\). Rescaled to unit initial potential, that solution ends at \(0.0009643541\). It obeys the same Einstein constraints. The forward zero-slope witness establishes a large transfer in one direction of the allowed initial-data space. Predicting measured power requires the physical initial covariance in that space.

I recover \(\mathcal H_f/\mathcal H_i=1.014259\), so the maximum \(k/a\) is \(60.856H_i\). For the growing witness, \(Y=\Phi_y/\Phi\) obeys \(Y_y=C-BY-Y^2\). At \(Y=80\) its derivative is strictly negative even using the note’s conservative coefficient bounds. Since \(H\) decreases, the proper logarithmic growth rate stays below \(80H_i\). **The \(100H_i\) figure is a requirement on the range where the assumed closure must work.** It does not supply an error estimate for a finite gap, gradient correction or memory term. The distance between a nominal cutoff and the tested rates alone gives no quantitative bound on those corrections.

Sen and Scherrer already identified the transient generalized Chaplygin branch. Sandvik et al. demonstrated the power-spectrum pathology of adiabatic unified fluids. Their observational exclusions depend on their matter model and perturbation preparation. Reis et al. give a genuine alternative in which entropy perturbations change the pressure response and can eliminate the instability. The calibrated κ=2 scalar also gives a concrete same-background alternative, with \(c_s^2=-w>0\). Thus the present result has value as a test of a particular material realization. [Sen and Scherrer](https://arxiv.org/abs/astro-ph/0507717v2) · [Sandvik et al.](https://arxiv.org/abs/astro-ph/0212114v2) · [Reis et al.](https://arxiv.org/abs/astro-ph/0306004) · [Calibrated scalar derivation](../../research/131-induced-volume.md)

### Publication judgment for the eight-note block

**The conditional theory paper has a defensible central claim.** A calibrated induced-volume premise selects a homogeneous stress law and a characteristic cone together. Notes 277–284 strengthen the paper by showing where candidate microscopic explanations succeed and where they cease to reproduce that pair.

- **Notes 277–279.** A one-loop cancellation at one spectrum can fail under an independently variable threshold. The supersymmetric construction gives a genuine positive result: a flat hidden vacuum and a conditional relation between two probe gap-closing settings across a specified supersymmetric mass change. Taking that relation to finite charge leaves allowed two- and three-body interactions free. Equal-input supergravity recovers the protected result. Neither ordinary-sector vacuum protection nor the rolling stress follows.
- **Notes 280–282.** The Coulomb action derives the target mean stress on a rapidly orbiting preparation. Its circular material supports a growing wave, and the long-wave Floquet coefficient persists on each fixed regular eccentric orbit under the stated homogeneous-Lagrangian assumptions. This gives a physical reason to retain the construction and its obstruction together. A finite-time transfer in the expanding orbital material still requires the microscopic radial and phase equations and control of mode transport. Note 284 cannot supply that missing step.
- **Notes 283–284.** Exact projection yields a second route to the same background law and links it to a band splitting. A finite bright gap changes the energy, and the exact upper-band fluid admits the large transfer derived above. Matching the mean stress by two mechanisms makes the perturbation comparison especially informative. Neither mechanism independently selects the calibrated scalar cone.

**The strongest remaining objection is explanatory.** Ordinary Einstein gravity with the same matter action, metric coupling, calibration and state preparation reproduces each shared stress, frequency and transfer. The restricted account still spends an induced-volume premise, a physical density and transition calibration, a rolling state and a vacuum condition. ΛCDM supplies a vacuum density and has no rolling dark mode. Deriving the target curve in a chosen material is a partial success. To establish economy, a construction must identify which independently supplied input it removes and retain the claimed outputs when an ordinary matter history or threshold changes.

**The observational judgment remains open.** At this revision, both fixed histories passed the Pantheon+ event-disjoint absolute-scatter diagnostic. The corrected fixed κ=2 gain was **4.766** against its registered threshold of **6**. Event separation still leaves shared calibration systematics. The nearby-to-distant supernova calibration also materially changes the training gain. A registered eleven-lens comparison requires the joint lens likelihood and its shared nuisance calibration. The five-year DESI forecast retains its existing registration. None of these observations measures the single-fluid transfer in note 284. [Restricted Pantheon+ result](../../research/233-restricted-pantheon-transfer.md) · [Lens registration](../../predictions/restricted-time-delay-lenses.md) · [DESI registration](../../predictions/desi-five-year.md)

**Disposition.** Retain note 284 as a supporting analytic bound. A leading-alternative claim remains unresolved on empirical, predictive and explanatory grounds. This eight-note audit leaves specific questions capable of changing that judgment, including expansion of the orbital mode, a physically specified nonbarotropic response, independent selection of a calibrated scale, and differential supernova calibration. The scope of this review supports continuing the program.

I reviewed the named commit read-only and ran the numerical check serially. The enclosing T3 slice began at 919 of 2769 PIDs. Its denial counter did not increase and its OOM counters remained zero.


