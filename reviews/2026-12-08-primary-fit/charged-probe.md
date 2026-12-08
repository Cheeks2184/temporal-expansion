# B26 independent review · Charged clock on a Born–Infeld background

**Revision examined:** `b8da4fcd481e22aaf47f228c97f496550fd022b8` (notes 140–142 and ledger B26). Independent adversarial derivation by GPT-6.2 Astra, high effort, 8 December 2026. This reviews the open implication at that revision.

**Decision.** Fix the photon and bending cones, the complete spinless probe kinetic operator, the electric charge and the zero-field level energies. Can the ratio of two measured frequencies still change? Yes. One gauge-invariant interaction changes a transition between internal levels while an orbital transition of the lower level supplies a reference at the *same* magnetic field. This settles a conditional non-implication for B26. It leaves the explanatory restriction on the electromagnetic constitutive law intact.

### Magnetic spectrum and readout

Use natural units, Minkowski embedding metric of signature −+++, $F_{xy}=B\ne0$, and the open-string representative $G=h-T^{-1}Fh^{-1}F=\mathrm{diag}(-1,d,d,1)$, $d=1+B^2/T$. The field is uniform on the plane, the time and longitudinal directions are translation invariant, and $T>0$ has dimensions of energy density in Maxwell normalization. Specify two complex scalar internal levels with identical charge $q\ne0$, $D_a=\partial_a-iqA_a$, and the common quadratic kinetic density $-\sqrt{-G}\,G^{ab}(D_a\phi_i)^*D_b\phi_i$. For the mass density take $-\sqrt{-G}\,M_i^2|\phi_i|^2$, with

$$
 X=F_{ab}F^{ab}_{(h)}/(2T)=B^2/T,\qquad
 M_g^2=m_g^2,\qquad M_e^2=m_e^2(1+\lambda X),\qquad m_e>m_g>0.
$$

Compare two theories with identical inputs except for $\lambda=0$ or $\lambda>0$. Both have positive masses here, standard time kinetic sign and the same hyperbolic principal symbol. Both recover the calibrated Klein–Gordon levels at zero field. Expand at zero probe amplitude and neglect backreaction. The added operator is quadratic in the massive field and does not change the linearized source-free photon or embedding equations there. A different constant kinetic density normalization at fixed background can be absorbed by canonically normalizing both levels with the corresponding mass coefficient.

Write $\Pi_j=-iD_j$. The commutator $[\Pi_x,\Pi_y]=iqB$ makes $\Pi_x^2+\Pi_y^2$ a harmonic oscillator with eigenvalues $(2n+1)|qB|$. On the positive frequency branch in a static gauge with $A_0=0$,

$$
 E_{i,n}^2=M_i^2+p_z^2+(2n+1)|qB|/d.
$$

A free charged scalar has transverse zero-point energy even in its lowest orbital state. Thus inserting $M_e-M_g$ directly as the spectrometer gap misses a field-dependent effect even for minimal coupling. Equal charge makes the transverse *squared-energy* contribution common at fixed $n$. The term remains inside the square roots. The use of lowest-Landau-state projection to separate orbital motion and spinless hadron response has a direct primary precedent. [Tiburzi and Vayl, 2013](https://arxiv.org/abs/1210.4464v2)

Choose $p_z=0$. At the same nonzero $B$, drive the $g,0\leftrightarrow e,0$ internal transition and the $g,0\leftrightarrow g,1$ orbital transition. A weak, spatially uniform neutral internal drive proportional to $\phi_e^*\phi_g+\mathrm{h.c.}$ connects matched orbital wavefunctions. A separate weak transverse electric drive couples adjacent orbital levels. Choose matching guiding centers and extrapolate the drive strengths to zero. With $L=|qB|/d>0$, their ideal resonance-frequency ratio is

$$
 R(\lambda)=\frac{\sqrt{m_e^2(1+\lambda X)+L}-\sqrt{m_g^2+L}}
 {\sqrt{m_g^2+3L}-\sqrt{m_g^2+L}}.
$$

The denominator is positive and independent of $\lambda$. The numerator increases strictly with $\lambda$ at $B\ne0$. The ratio refers to the same laboratory time for both frequencies, needs no field-insensitive reference species and distinguishes the actions with identical zero-field masses. The orbital reference vanishes at $B=0$, where this particular ratio is undefined. Independent zero-field mass calibration and known field and orbital state matter if fitting a coefficient to data. Under $A\mapsto A+d\chi$ both levels acquire the same phase $e^{iq\chi}$. The internal bilinear and the resonance ratios are gauge invariant. A change of time units or a common conformal change of description cannot change a ratio between these two resonances.

### Strongest counterarguments and scope

* If the proposed clock law concerns only the moving/rest rate of one specified transition, a field-dependent rest gap does not by itself defeat it. For example, boosts along the uniform magnetic field preserve this background. Each fixed orbital level has longitudinal dispersion $E^2-p_z^2=E_{i,n}^2(0)$. Comparing phases on the same longitudinal velocity worldline gives the usual $1/\gamma$ moving/rest rate for each gap at that field. The counterexample concerns whether the cone determines *material transition ratios across allowed couplings*. A point-particle phase evaluated on a prescribed worldline also needs a preparation and readout to constitute a clock.
* Continuous electromagnetic duality acts on the empty Born–Infeld equations, rotating the Bianchi identity into the field equation. An electric current alone gives a source to just one member of this pair. Extending a rotation to a charged system requires transforming the currents and specifying magnetic partners and their interactions. The displayed $X$ is a gauge invariant and need not be invariant under that larger rotation. The hypotheses only require source-free duality. Neither the zero-probe calculation nor the source-free symmetry classifies a self-dual charged completion. [Gibbons and Rasheed, 1995](https://arxiv.org/abs/hep-th/9506035v2)
* A specified microscopic brane model could fix the spectrum, eliminate an operator, or relate its coefficient between levels. Universal minimal coupling with constant masses also fixes this example by assumption. The established Boillat/open-string result constrains the characteristics of the participating fluctuations. Its conformal relation already makes the distinction between the cone and the massive action explicit. Any stronger derivation must identify the charged states and show why the independent response is forbidden or fixed. [Gibbons and Herdeiro, 2001](https://arxiv.org/abs/hep-th/0008052v2)

### Judgments and disposition

**Empirical viability.** Untested for these clock actions. The magnetic spectrum is an analytic result in an ideal uniform background with dilute spinless probes. Finite magnets or traps, radiative corrections, coherent access to the internal transition and calibrated initial orbital populations would enter an experiment. Published hadron polarizability calculations establish the conventional precedent for structure-dependent response. They do not measure this Born–Infeld coupling. [Charged-pion magnetic polarizability calculation](https://doi.org/10.1103/PhysRevD.108.054510)

**Predictive superiority.** None established. Fixing the two candidate values of the coefficient before measurement gives distinct predictions for the displayed ratio. No observation, uncertainty threshold or fit was used. Conventional Born–Infeld plus the same charged-scalar action yields exactly the same two resonances on this background.

**Explanatory superiority.** Unsupported for deriving charged-clock universality from B26 alone. Both accounts use the brane geometry, tension and Maxwell normalization, imposed flux, two complex scalar fields, their common kinetic coupling and charge, their vacuum masses and an interrogation protocol. Both admit the additional independent dimensionless coefficient. Its removal by an input specifying minimal matter coupling costs the same in both accounts. The conventional baseline recovers the complete counterexample. Relevance is supporting for the wider mission and decisive only for this scoped implication. Novelty is a corollary of the distinction between characteristics and lower-order couplings. Worth recording once as a boundary on B26. Reopen for an independently specified charged-sector symmetry or microscopic theory that fixes the response and permits an operational comparison.
