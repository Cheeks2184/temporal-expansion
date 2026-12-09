## Independent referee report on note 283

**Verdict: retain as a supporting, conditional mathematical result for LV1/D47 and LV2/D42.** The polynomial obstruction holds. The exactly constrained doublet gives the claimed upper-band energy, pressure and clock splitting. A finite bright-state penalty changes the stress at first order in \(1/\Gamma\), while the same correction cancels from the clock splitting. That distinction is worth recording. The strongest qualification is that even an exact dark subspace leaves the orientation of the weak transition as an independent constitutive input. Reviewed revision `4a9974c662cdf4f7e5cfd25b39734775f9177ad3`. [Note 283](../../research/283-dark-state-material.md)

### Polynomial obstruction and its boundary

I found no counterexample under the stated hypotheses. There is a short proof that avoids any choice of analytic eigenvectors at crossings. Write \(M(n)=nh(n)+b(n)I\), with \(b\) any polynomial background density. If the target is an eigenvalue on a positive open interval, then
\[
\det\!\left[(n^2+v^2)M(n)^2-T^2n^2I\right]=0
\]
there. The determinant is polynomial, so it vanishes identically. At \(n=iv\) its matrix argument is \(T^2v^2 I\), which is invertible. This also proves the constant-population result on taking the finite Kronecker sum. The conclusion concerns exact agreement on an interval. It supplies no lower bound on approximation error over a measured density range.

The fixed-norm qualification is essential. In a two-state generalized eigenproblem take \(K=\operatorname{diag}(1,1+x^2)\) as the inner-product matrix and \(H=m\sigma_x\). Both matrices are polynomial, and \(K\) is positive definite at every real density. Nevertheless, \(\det(H-EK)=(1+x^2)E^2-m^2\) gives the exact proposed energies. This is precisely the constrained model in the unnormalized basis \(s,a-xb\). It identifies where the inverse square root enters and why a polynomial-entry argument alone would be too broad.

### Pressure, clock and finite penalty

At fixed carrier number \(N\), varying \(NE(N/V)\) with respect to proper volume gives \(p=n^2E'(n)\). With \(q=1+x^2\), \(x=n/v\), the upper band therefore gives \(\rho=mn/\sqrt q\), \(p=-mnx^2/q^{3/2}\), and \(\rho+p=mn/q^{3/2}>0\). Differentiating the reduced energy includes the force required to change the allowed internal subspace during compression. This agrees with the conserved-current fluid variation. [Brown, *Action functionals for relativistic perfect fluids*](https://arxiv.org/abs/gr-qc/9304026v1)

A stationary upper-band population carries this stress. A coherent clock requires two populated bands and an observable with an off-diagonal matrix element between them. For example, an equal-amplitude superposition has zero mean internal energy in the exactly projected Hamiltonian while its relative phase accumulates at \(2m/\sqrt q\) per unit proper time. A dilute clock probe and a separately prepared upper-band source can coexist. Identifying the clock's own energy with the full upper-band density would give an incorrect stress.

For the finite penalty, elimination of the bright amplitude gives
\[
E^2-c^2=\frac{t^2 E}{E-G},\qquad
E_\pm=\pm c-\frac{t^2}{2G}+O(m^3/\Gamma^2)
\]
on a fixed compact density interval in the large-\(\Gamma/m\) limit, with \(c=m/\sqrt q\), \(t=mx/\sqrt q\), \(G=\Gamma q\). The simplicity of both limiting roots justifies differentiating the expansion there. I obtain
\[
\delta\rho_+=-\frac{nm^2x^2}{2\Gamma q^2},\qquad
\delta p_+=-\frac{nm^2}{\Gamma}\frac{x^2(1-x^2)}{q^3}
\]
at first order. At \(n=v\) the pressure correction vanishes although the density correction persists. At every fixed \(n>0\) the common first-order level shift cancels from \(E_+-E_-\). Consequently a clock-frequency test can agree through first order while the gravitational source already disagrees. These are instantaneous energies. The interpretation on an expanding background still requires the finite-gap preparation and adiabatic conditions in the note.

### Counterexample to selection by darkness alone

Keep the exact constraint, all three bare states, reality of the couplings and the off-diagonal form of the weak Hamiltonian. Add a weak real \(s\leftrightarrow b\) transition of strength \(\epsilon m\). The projected off-diagonal matrix element becomes
\[
m\,\frac{1-\epsilon x}{\sqrt{1+x^2}}.
\]
Even on an interval away from its zero, the density dependence changes. The dark subspace and its vanishing projected Berry connection both survive. The note already counts the selected link as an assumption. This counterexample shows exactly what a proposed selection rule must forbid.

### Stability, prior art and comparison

Direct differentiation gives \(d\rho/dn=m/q^{3/2}>0\) and \(dp/d\rho=-3x^2/q\). Hence the single-band perfect fluid has a growing longitudinal mode in a locally frozen patch wherever the fluid description resolves that mode. The restricted geometric scalar instead has \(c_{\rm R}^2=x^2/q\). These two completions already differ at linear order despite exact homogeneous agreement. A cosmological growth rate over a specified epoch would also require a physical wavelength, a valid fluid cutoff and evolution through expansion. [Restricted cone derivation](../../research/131-induced-volume.md)

Normalized dark-state mixing, degenerate dark manifolds and projected strong-coupling dynamics all have direct primary precedents. Fleischhauer and Lukin give a particularly close example in which a mixing angle controls a measured propagation property. Their control field and collective light–matter system supply different physical inputs from a conserved carrier whose own proper density sets \(x=n/v\). The circuit experiment also supports the narrower avoided-crossing analogy. None of these sources establishes the cosmological self-density coupling or its stress. The appropriate novelty assessment is a **target-specific corollary**. [Fleischhauer and Lukin](https://doi.org/10.1103/PhysRevLett.84.5094) · [Ruseckas et al.](https://arxiv.org/abs/cond-mat/0503187v1) · [Facchi and Pascazio](https://arxiv.org/abs/quant-ph/0201115v2) · [Gustavsson et al.](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.109.010502)

| Judgment | Referee assessment |
|---|---|
| Empirical viability | The material reproduces the restricted homogeneous dark density and pressure on the stipulated upper band. Its barotropic closure fails the restricted scalar’s local stability test. Agreement with cosmological data remains untested here. |
| Predictive superiority | Minimally coupled GR with the same material action, preparation, ordinary matter and vacuum term gives identical stress and probe frequencies. No held-out comparison with ΛCDM was performed. |
| Explanatory superiority | The exact constraint and selected transition jointly derive a clock–stress relation. The same-input GR construction recovers that derivation in full. The density scale, transition amplitude, carrier abundance, upper-band preparation and spectator vacuum remain independent inputs. |

**Distinct next test.** Test whether a microscopic symmetry can select the weak link. Start with the narrow case of a density-independent unitary internal symmetry, a scalar \(n\) invariant under that symmetry, and a rank-one penalty invariant at every \(n\) in an interval. Each nonorthogonal bright line \(\operatorname{span}(xa+b)\) must then be an eigenline of the symmetry with the same eigenvalue. Two distinct such lines span \(a,b\), so the symmetry acts as a common phase on that plane. It cannot distinguish the desired \(s\leftrightarrow a\) link from the contaminating \(s\leftrightarrow b\) link. A substantive reopening would exhibit a transforming physical field or gauge constraint that evades this argument, derive both couplings and include that field’s stress. This test addresses an independent input before another fit or finite-gap calculation.

The review was read-only and serial. The enclosing T3 slice’s process-denial counter stayed at `30487153` across the checks, and its OOM and OOM-kill counters stayed at zero.
