# Independent referee report for notes 280–281

GPT-6.2 Astra, high effort. Reviewed revision 17e0b93.

**I would accept both notes at `17e0b93528fab247a90961ae2e69f85cc588e639` with their stated scope.** I reproduced the regular action, the leading averaged pressure, and the circular instability, including the quoted growth rate. The main qualification concerns the proposed escape through eccentric motion. A separate long-wavelength calculation gives a growing mode on **every fixed regular eccentric orbit** of the same trace action. That extension merits independent replay before ledger promotion. [Note 280](../../research/280-coulomb-action-stress.md) · [Note 281](../../research/281-circular-coulomb-stability.md)

### Note 280 — regular action, Maxwell premise and pressure

In the gauge fixed at transverse infinity, take \(qA_t=qA_z=v/r\), \(P_t=-E\) and \(P_z=0\). The massive five-dimensional mass shell gives
\[
p_r^2=-(T^2-E^2)+2Ev/r-\ell^2/r^2.
\]
The cancellation follows from the equal-magnitude time and cyclic components in this background. The invariant physical premise is the null field and its source with the specified boundary and momentum data. The potential’s norm alone is gauge dependent. Section 4 of the cited paper supplies the field and uses a **null** five-dimensional mass shell in Eq. 4.5. The massive probe used here is a legitimate extension. The paper does not supply the cosmological material action. [Published construction, Eqs. 4.4–4.10](https://research.rug.nl/files/1105760533/JHEP08_2024_216.pdf#page=8)

Writing \(D=T^2-E^2\), the turning roots have sum \(2Ev/D\) and product \(\ell^2/D\). Direct integration gives \(J=Ev/\sqrt D-\ell\), hence \(E=TI/\sqrt{I^2+v^2}\) for \(I=J+\ell\). Both roots are positive for \(0<\ell<I\). For ordinary relativistic Coulomb attraction the same integration gives \(\sqrt{\ell^2-v^2}\) in place of \(\ell\). Its branch point at cell volume \(L_0/v\) survives composition with the energy map, whose derivative is finite and positive there. This verifies the open-interval obstruction, including a constant vacuum shift. [Boyer’s relativistic Coulomb analysis](https://arxiv.org/abs/physics/0405090)

For physical cell volume \(V=a^3\), \(V\ell\) is exact. At fixed comoving angular momentum the remaining periodic radial system has one degree of freedom, so conservation of \(VJ\) to leading adiabatic order requires no nonresonance between two independently perturbed angles. Differentiating \(VE(I_0/V)\) gives \(\langle p\rangle=IE'(I)-E=-E^3/T^2\). This argument applies on compact regular families under slow expansion. It provides no uniform estimate at collision or where \(\Omega/H\) becomes small. [Massó, Rota and Zsembinszki on cosmological action averaging](https://arxiv.org/abs/astro-ph/0501381)

**The material promotion carries explanatory cost.** A dilute collection of independently bound copies of the probe, with cold centers of mass and conserved particle number, would dilute its energy density as \(a^{-3}\) at fixed energy per copy. The rolling pressure follows here because the four-dimensional field action assigns the orbital action *per physical volume*. This gives a concrete equal-input check. Ordinary GR with that field action reproduces the entire averaged result, while the single-particle Maxwell construction leaves the material prescription, vacuum offset and transition scale to be supplied.

### Note 281 — independent circular check

At \(T=v=s=1\), direct differentiation of \(L_0(R,\omega)\) gives \(R=\sqrt2\), \(\omega^2=1/8\), and
\[
(A,B,D,C,U)=\left(\sqrt2,\frac{8\sqrt2}{3},2\sqrt2,\sqrt2,\frac{\sqrt2}{4}\right).
\]
Thus \((C^2/B-U)/A=\omega^2\) and \(U/A=2\omega^2\). The plane-wave determinant is
\[
[A(k^2-z)-U]\,[Dk^2-Bz]-C^2z=0 .
\]
It reproduces the stated polynomial, the unstable band \(0<k<K\), the small-\(k\) slope \(-3s^2/(1+s^2)\), and the high-frequency squared speeds \(1,h^2\). At \(k=\omega/2\) I obtain **\(\gamma=0.44759365\,\omega\)**. Reflection symmetry makes the plane an invariant subsystem, so the third field component cannot remove this eigenmode. Its cosmological relevance requires a resolved wave number and growth rate above \(H\). The canonical spinning-field literature already establishes the general instability mechanism. The dispersion and coefficient here are specific to this material. [Boyle, Caldwell and Kamionkowski](https://arxiv.org/abs/astro-ph/0105318) · [Kasuya](https://arxiv.org/abs/astro-ph/0105408)

### New consequence — eccentricity retains the growing mode

Fix a regular planar ellipse with \(0<e<1\). Use canonical actions \(I=J+\ell,\ell\), with conjugate angles \(\theta,g\). The frozen Hamiltonian is \(E(I)\). Over one period \(P=2\pi/\Omega\), its unperturbed linear return map has just one shear,
\[
\delta\theta(P)-\delta\theta(0)=P\Omega'(I)\,\delta I(0).
\]
All other canonical variations return to their initial values. For the trace action the Fourier gradient energy is \(k^2 S(t)|\delta\phi|^2/2\), with \(S=E+v/r\) and \(p=S\dot\phi\). A unit phase displacement gives \(\delta\phi=\dot\phi/\Omega\). Its leading return into the action is therefore
\[
\delta I(P)=-k^2P G+O(k^4),\qquad
G=\frac{\langle S|\dot\phi|^2\rangle}{\Omega^2}
  =\frac{I}{\Omega}.
\]
The last equality uses \(\oint p\cdot d\phi=2\pi I\). The return map is analytic in \(k^2\) on each regular orbit. Scaling the non-phase components of its eigenvector by \(k\) leaves only the phase–action shear and the return column at leading order. The two nonzero first-order multiplier shifts are consequently \(\pm kP\sqrt{-\Omega'G}\). The growing Floquet exponent satisfies
\[
\lim_{k\downarrow0}\frac{\gamma}{k}
=\sqrt{-\frac{I\Omega'}{\Omega}}
=\sqrt{\frac{3s^2}{1+s^2}} .
\]

I checked this independently by integrating the four Cartesian Hamiltonian variational equations around an exact ellipse. At \(s=1,\ e=0.85,\ k/\Omega=0.0125\), I obtained \(\gamma/k=1.224113\), against the limiting \(1.224745\). Doubling the integration steps from 3,500 to 7,000 changed the ratio by \(2.5\times10^{-7}\). The analytic conclusion is pointwise in eccentricity. A cosmological application still needs a resolved interval \(H\ll k\ll\Omega\) inside the growing band. Prior work connects long-wave growth to oscillation frequency and averaged pressure in canonical scalar systems. The calculation above handles the additional neutral orbital variations of this noncanonical ellipse explicitly. [Johnson and Kamionkowski](https://arxiv.org/abs/0805.1748) · [Hertzberg et al.](https://arxiv.org/abs/1408.1396) · [Jones et al. on Floquet and modulation criteria](https://arxiv.org/abs/1312.1132)

### Disposition and next test

- **Empirical viability remains open.** The local instability obstructs this rapidly orbiting material as a smooth component wherever the growing band is resolved. It supplies no observational exclusion of the geometrically constrained κ=2 theory.
- **Predictive performance ties on the shared averaged background.** No withheld observation entered either derivation. **Explanatory value is conditional** for the shape of the material stress. Relative explanatory superiority remains unsupported at equal inputs.
- **Relevance and novelty.** Note 280 is supporting for LV1/D47. The regular-orbit mechanics and adiabatic method have prior art. Their combination yields the restricted stress under a named additional assumption. Note 281 is decisive for the resolved circular preparation and supporting for LV2/D42. Its model-specific finite band is worth recording.
- **Strongest next test.** Independently replay the eccentric return-map argument, then test whether a Lorentz-invariant first-derivative completion with the same homogeneous mechanics can change \(G\). A spatial gradient parallel to the orbital tangent is the direction generated by an infinitesimal boost. That gives a concrete reason its stiffness may already be fixed by the homogeneous action. Establishing that identity, or exhibiting a counterexample, would decide whether changing the spatial completion can rescue this construction.

The review was read-only and single-threaded. The cgroup process-denial counter stayed at its initial value, and both OOM counters stayed at zero.
