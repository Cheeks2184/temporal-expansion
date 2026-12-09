## Independent referee report on note 286 at `fedbde5`

**Verdict.** Accept the two degenerate transverse waves and the stated ratio to the mobile compensator for the specified action. Record the result under **LV2/D42 as conditional, proved-math, supporting, and a model-specific corollary**. I recommend one qualification before promotion. The transition infimum \(3h_m/(2\rho)\) assumes positive kinetic coefficients. Requiring positive quadratic energy across all transverse material-momentum sectors gives a stronger bound. **LV1/D49 receives no explanatory upgrade.** [Reviewed note](../../research/286-gauged-clock-inertia.md)

### Independent transverse derivation

Take a nonzero physical wavevector along direction 3 in the frozen orthonormal frame. For either polarization \(a=1,2\), let \(v_a=\dot\xi_a\) and \(v_{ma}=\dot\xi_{ma}\). A displacement in direction \(a\) depending only on coordinate 3 has unit spatial Jacobian. The dual winding current therefore has components \(J^0=s\) and \(J^a=sv_a\) to the required order. With \(u_0=z\) and \(u_a=-qA_a\), the projected clock covector has transverse component \(zv_a-qA_a\). Its squared norm and first variation vanish on the aligned background, so the added operator preserves the background stress and Gauss relation.

For one polarization, suppress \(a\). The winding term \(-\lambda u_\mu J^\mu\) contributes \(+\lambda qsAv=-dAv\), with \(d=-q\lambda s=-qj_0w\). The term \(\lambda P(X)\) contributes \(+\lambda P_Xq^2 A^2=-BA^2/2\), with \(B=q^2\rho\ell^2\). The signed compensator coupling is \(-\sigma_m A v_m\), consistent with its background source \(-\sigma_m A_0\). Writing \(h=\gamma z^2\) and \(t=q/z\), the two cyclic momenta and the gauge equation are
\[
p=hv-(ht+d)A,\qquad p_m=h_m v_m-\sigma_m A,
\]
\[
\frac{\ddot A+k^2 A}{e^2}+(B-ht^2)A+(ht+d)v+\sigma_m v_m=0.
\]
The momenta are constant. Eliminating the velocities gives the same oscillator in each polarization, with constant forcing when the momenta are nonzero. Its frequency is
\[
\omega_1^2=\omega_2^2=k^2+
 e^2\left[B-ht^2+\frac{(ht+d)^2}{h}+\frac{\sigma_m^2}{h_m}\right].
\]
Each polarization thus has one propagating oscillator and two conserved material momenta. The latter supply independent initial data and can support steady velocities. They supply no additional nonzero-frequency branch in this shear-free action. The result concerns the frozen, gravity-decoupled equations. Interpreting a frequency as a cosmological measurement requires a physical window within the EFT and a coupling to a specified detector. [Parent covariant action](../../research/285-gauged-clock-neutrality.md)

### Ratio, reference medium and energy qualification

Using \(zj_0=\rho\), \(\ell^2z^2=1+w\), and minimal neutrality \(\sigma_m=-qj_0\), I obtain
\[
\omega_m^2=\frac{e^2\sigma_m^2}{h_m},\qquad
\frac{\omega_a^2-k^2-\omega_m^2}{\omega_m^2}
=\frac{h_m}{\rho}(1-w)+\frac{h_m}{h}w^2.
\]
The sign of the interference term \(2td\) matters. On the negative-pressure rolling branch it is positive. At \(w=-1/2\), finite \(h>0\) gives a strict excess above \(3h_m/(2\rho)\), approached as \(h\to\infty\). The reference is a mobile cold fluid with the specified \(h_m,\sigma_m\) and an inert neutralizer. A second mobile neutralizing species supplies its own current response. An observed plasma comparison would require the actual species and their mobilities.

**The transition infimum has a stability qualification.** Let \(\Pi_A=\dot A/e^2\). The transverse quadratic Hamiltonian is
\[
H_T=\frac{e^2\Pi_A^2}{2}
+\frac{[p+(ht+d)A]^2}{2h}
+\frac{(p_m+\sigma_m A)^2}{2h_m}
+\frac12\left(\frac{k^2}{e^2}+B-ht^2\right)A^2 .
\]
At fixed \(p,p_m\), the oscillator curvature is positive as claimed. Across arbitrary initial momenta, both squares can vanish at a prescribed \(A\). The full transverse energy is therefore indefinite whenever \(k^2/e^2+B-ht^2<0\). If nonnegative energy is required for all momenta down to arbitrarily small nonzero \(k\) in the frozen problem, the additional condition is \(h\le B/t^2=\rho(1+w)\). It implies
\[
\frac{\Delta^2}{\omega_m^2}\ge\frac{h_m}{\rho(1+w)},
\]
which gives \(2h_m/\rho\) at the transition. For a finite physical band the energy condition should instead be evaluated at its lowest admitted \(k\). This finding leaves the published frequency intact and limits which inertias can realize its infimum under a stronger stability requirement.

### Gauge convention and off-diagonal response

A scalar gauge transformation cancels from \(u\), and its spatial gradient has zero transverse projection at \(k\ne0\). Reversing the gauge-potential convention together with all signed charges leaves the frequency invariant. Reassigning winding charge at fixed calibrated compensator changes the action. For nonzero \(\eta\), the winding coefficient becomes \(d=q(\eta-\lambda)s\) and neutrality becomes \(\sigma_m=-q(j_0+\eta s)\). The minimal ratio relies on both original assignments.

An explicit allowed material interaction shows why the exclusion of entrainment matters. Add \(C(-U\cdot U_m-1)\), with \(U_m\) the unit compensator velocity and \(C>0\). This covariant term and its first variation vanish on alignment. It adds \(C(v-v_m)^2/2\) at quadratic order. With \(g=(ht+d,\sigma_m)^T\), the total offset divided by \(e^2\) becomes
\[
 B-ht^2+g^T
 \begin{pmatrix} h+C&-C\\-C&h_m+C\end{pmatrix}^{-1}g .
\]
At the transition choose units with \(z=\rho=h_m=q=e=1\), and take \(h=1/4,\ C=1\). Then \(B=d=1/2,\ \sigma_m=-1\). The kinetic determinant is \(3/2\), the static energy coefficient \(B-ht^2\) is \(1/4\), and the **total** offset is \(5/6\), below the isolated-fluid value \(1\). I verified these three numbers with exact rational arithmetic. The example respects positive transverse energy and unchanged homogeneous calibration. It establishes that the lower bound depends on independent current response. The note explicitly makes that assumption.

### Relevance, prior art and next decision

Son’s supersolid EFT supplies primary precedent for relative material motion and a topological contribution to particle number. Dubovsky, Hui, Nicolis and Son supply precedent for gauging the material phase. Chamel explicitly derives off-diagonal relations between constituent currents and momenta in a two-fluid material. These works support the choice of invariants and the entrainment objection. The ratio above follows from the particular constrained equation of state and charge assignment. The result merits recording because it resolves the specific transverse obstruction in note 285. [Son](https://arxiv.org/abs/cond-mat/0501658v2) · [Dubovsky et al.](https://arxiv.org/abs/1107.0731) · [Chamel](https://arxiv.org/abs/nucl-th/0603018)

**Empirical viability** remains open for the hidden connection. **Predictive superiority** is unestablished against ΛCDM and ties GR supplied with this action on the derived domain. **Explanatory superiority** is unsupported. GR with the same winding, clock action, neutralizing preparation, conversion scale and inertia derives the same stress and spectrum.

**Next decisive test.** At \(w=-1/2,\ k\ne0\), retain \(\delta\theta,A_0,\delta\lambda\) and both longitudinal material displacements until the constraints have been varied. An independent sign check for the multiplier equation is
\[
 (P_h'(z)-s)(\delta\dot\theta-q\delta A_0)+zs\,\nabla\cdot\xi=0,\qquad P_h(z)=P(-z^2).
\]
Use this equation with Gauss’s law, retain the cold-fluid zero-speed sector, and compute the reduced kinetic signature and characteristic roots. The decision is whether an open interval of positive \(h\) admits positive physical kinetic energy and real, causal characteristics within a common physical band, including the transverse energy condition on that band. Any singular constraint rank needs its own mode count. A failure already at the transition would close this repair for that stability criterion.

Serial review completed without edits or subagents. The enclosing slice began at 929 of 2,769 PIDs with about 9 GiB of host memory available. Its PID-denial counter stayed unchanged and its OOM counters were zero at the resource recheck.
