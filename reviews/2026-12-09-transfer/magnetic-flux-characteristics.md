# Independent review of the magnetic realizations of the restricted rolling branch

Reviewed revision `84c410d22d39060ea9240e8e9ca576b037230d56`, notes 239 and 240, on 2026-12-09. Reviewer model gpt-6.2-astra, high reasoning effort. The question for LV1/D47–D49 and LV2 is whether flux dilution, supplemented by a local magnetic constitutive law, can produce the restricted stress and its density-carrying characteristic during acceleration.

**Verdict.** Both obstructions and the accelerating control survive independent derivation. Record these as supporting, conditional proved-math results and target-specific corollaries. For publication, state explicitly that the second obstruction requires the scalar to carry the linear dark density perturbation. A regular counterexample below gives the other scalar precisely the target speed. The local control establishes positive kinetic terms and real subluminal short waves on the specified background. Nonlinear stability, a cutoff above the Hubble scale in a microscopic completion, and an observed propagation speed remain open.

## Independent magnetic fields

In the local orthonormal frame, dilation of a comoving face gives $B\propto a^{-2}$. The sum of the stresses of the equal orthogonal fields gives energy $3f$ and pressure $2Bf'-3f$. Matching the entire energy history fixes $f\propto B^{3/2}(1+x)^{-1/2}$, with $x=(B/B_t)^3$. Then $f'=3f/[2B(1+x)]>0$ and $d\ln f'/d\ln B=(1+9w)/2$.

Take the first background field along $z$, a wave along $x$ and a potential along $y$. To linear order the electric displacement is transverse, with $D_y=-L_s E_y$. The magnetic response is $\delta H_z=(-L_s-B^2L_{ss})\delta B_z$. The parity-even action kills the mixed derivative on the magnetic axis and this perturbation has $\delta p=0$. Faraday and Ampère evolution give $c^2=Bf''/f'$. This is an admissible nonzero-wave-number solution of the principal equations and Gauss constraint, also for a periodic perturbation at fixed net flux. Minimal gravity contributes lower derivative mixing. The speed passes through zero at $x=1/8$, $a=\sqrt{2}a_t$, and becomes imaginary for $w<-1/9$. The argument requires an interval of background agreement and a wavelength range for the local action. It does not require the other polarization to fail. A Maxwell limit at zero field has excess energy proportional to $B^2$ and cannot match the target all the way to the empty state.

## Interacting magnetic triad

With spatial rows and internal columns write $B=bI+\beta$, $E=e$. At zero electric field the energy is $-L$ and its magnetic gradient is $gI$, $g=\rho'/3$. The residual diagonal rotations give one copy each of spin 0, 2 and 1 in a matrix. Parity about this axial background excludes the electric–magnetic cross term. Thus each Hessian is diagonal on trace, symmetric traceless and antisymmetric components in Frobenius norm. Varying along $bI$ fixes the magnetic trace eigenvalue $\rho''/3$. For $B=b\exp(t\Omega)$, constancy gives $H_B[b\Omega,b\Omega]=-gb\,\mathrm{tr}(\Omega^2)$. Hence the antisymmetric magnetic eigenvalue is $h=g/b$.

Boost along $z$. The transformed magnetic field is $b\,\mathrm{diag}(\gamma,\gamma,1)$, and the electric perturbation is antisymmetric with norm squared $2b^2v^2+O(v^4)$. Lorentz invariance requires the $O(v^2)$ change in $L$ to vanish. Its two terms are $-gbv^2$ from the magnetic gradient and $H_{E,1}b^2v^2$ from the electric Hessian. Thus $H_{E,1}=h$, with no assumption that the other kinetic coefficients are equal. In units of $h>0$ the Hessians are $(R,M,1)$ and $(K_0,K,1)$, where $R=b\rho''/\rho'$.

At wave number $k\ne0$ along $z$, the magnetic curl rotates the two transverse rows and the electric longitudinal row is fixed by Gauss. The following entries are per unit transverse potential norm. The four rows span the six physical polarizations.

| Transverse potential | Multiplicity | Electric coefficient after Gauss | Magnetic coefficient |
| --- | ---: | ---: | ---: |
| Antisymmetric transverse block | 1 | $1$ | $(2R+M)/3$ |
| Transverse spatial row, internal $z$ | 2 | $2K/(K+1)$ | $(1+M)/2$ |
| Symmetric traceless transverse block | 2 | $K$ | $M$ |
| Transverse identity block | 1 | $3K_0K/(K_0+2K)$ | $1$ |

In the vector block the transposed longitudinal component is $u=(1-K)v/(1+K)$. In the final scalar block let the electric diagonal be $(a,a,u)$. Its norm-weighted quadratic form is $[K_0(2a+u)^2+2K(a-u)^2]/3$. Stationarity gives $u=2(K-K_0)a/(K_0+2K)$, yielding the last entry after division by $2a^2$. These eliminations assume regular longitudinal blocks. Only the first row has a magnetic curl with nonzero trace and hence linear rest-density response $g\,\mathrm{tr}\,\beta$. There is no linear electric contribution to the energy on this background.

The squared speeds are the ratios of the magnetic and electric entries. For a general flux history, $p=2b\rho'/3-\rho$ gives $dp/d\rho=(2R-1)/3$. Eliminating $M$ gives the exact physical-speed relation

$$
c_d^2=\frac{dp}{d\rho}+\frac{4}{3}\frac{K}{1+K}c_v^2.
$$

For the target $dp/d\rho=3w$. A regular positive-energy tensor requires finite $K>0$. A causal vector therefore gives $c_d^2<3w+4/3$, including when the vector is luminal. This excludes a positive density speed at $w\le-4/9$ and excludes $c_d^2=-w$ at $w\le-1/3$. The strict endpoints follow from finite $K$. A separate vacuum can accelerate the total universe without placing the rolling component in that interval.

## Action and attempted counterexamples

On the background, $X=3b^2$, $\delta S_{\rm tf}=2b\,\mathrm{sym}_{\rm tf}\beta$ and $\delta T=b\,\mathrm{sym}\,e$. In the action of note 240 the background term gives $h=2P_X$, the shape term adds $8Cb^2$ to the magnetic shear Hessian, and the electric term adds $2Db^2$ to both symmetric electric Hessians. Both additions have zero first variation on the axis. Taking $P(X)=\rho(\sqrt{X/3})$ and the given $C,D$ therefore realizes the witness on $b>0$. At $w=-2/5$, $R=-13/10$, $M=14/5$, $K_0=K=30$, the six squared speeds are $1/15,589/600,589/600,7/75,7/75,1/30$. I checked the six generalized eigenvectors using exact rational arithmetic on the nine-entry Hessians after eliminating the longitudinal row. All kinetic coefficients are positive. At this epoch a universe with dust and radiation accelerates if $\rho_d>5(\rho_m+2\rho_r)$. Strict inequalities persist on a sufficiently small open interval. The Maxwell control has $R=M=K=K_0=1$ and all six cones are luminal.

For a sharper test of the scalar identification, keep $M,K,R$ fixed and set $K_0=12/7$. The final scalar now has $c^2=(K_0+2K)/(3K_0K)=2/5=-w$. Its linear density response vanishes. The first five eigenvalues are unchanged, including $c_d^2=1/15$. A term proportional to $(\mathrm{tr}\,T)^2$ shifts only the trace electric Hessian here, so this change is allowed by the action class. This example rules out extending the obstruction to all helicity-zero signals. Identifying a physical clock with this other mode would require an independent clock coupling and a demonstration of the target stress response.

## Prior art and judgments

The search covered magnetic nonlinear electrodynamics, magnetic gaugid characteristics and elastic dark energy. Magnetic acceleration as a background mechanism predates these notes. Single-field magnetic convexity and characteristic restrictions are established, as is the strong energy condition for causal nonlinear electrodynamics with the vacuum normalization of that result. Note 239 supplies the finite-interval, target-specific polarization and threshold. Its derivative test is insensitive to an additive constant. [Novello, Perez Bergliaffa and Salim](https://doi.org/10.1103/PhysRevD.69.127301) · [Shabad and Usov](https://arxiv.org/abs/1101.2343) · [Russo and Townsend](https://arxiv.org/abs/2404.09994)

Piazza, Pirtskhalava, Rattazzi and Simon already obtained six magnetic gaugid polarizations, eliminated the nondynamical fields, separated the opposite-parity scalars and exhibited stable subluminal waves during accelerated expansion. Their Appendix A explicitly uses their quasi-de Sitter relation (28) in obtaining (123). As a cross-check, taking $R\simeq-1$, $M=1+36M_1^4/(X P_X)$, $K_0=K=1+24M_2^4/(X P_X)$ in the table reproduces the ratios in their (126), using their normalization for $X,P$. Their accelerating example and note 240 occupy different background histories. Relativistic elasticity already gives $c_L^2=dp/d\rho+(4/3)c_T^2$, hence the numerical thresholds in note 184. The gauge vector coefficient $K/(1+K)$, the strict finite-$K$ endpoints and the additional polarizations identify the scope of this application. I found no basis for a priority claim for a new general theory of magnetic acceleration. [Gaugid inflation, §4 and Appendix A](https://arxiv.org/pdf/1706.03402) · [Battye and Moss](https://doi.org/10.1103/PhysRevD.76.023005) · [Project elastic comparison](../../research/184-conserved-mixture.md)

- **Empirical viability.** Both constructions can reproduce the specified homogeneous stress by reconstruction. The single-field instability and the interacting density-speed bound are internal viability tests on the rolling interval. The benchmark passes a local wave test. Absolute agreement with cosmological data and comparison against ΛCDM remain untested here.
- **Predictive superiority.** GR with the same constitutive action, flux preparation, minimal matter coupling and boundary data has identical stress and characteristics. The result is a tie on that domain. No held-out measurement distinguishes these constructions from ΛCDM or the restricted clock in this review.
- **Explanatory superiority.** Flux conservation derives $b\propto a^{-2}$. The action and equal orthogonal flux state supply the remaining background ingredients. Reconstructing the constitutive function imports the restricted energy law and its physical density and transition scales. Independent shape and electric coefficients control other waves, and an additive vacuum term is allowed. GR recovers each derivation with those same inputs. Superiority as an origin of the rolling clock, its calibration or its scales is unsupported for both proposals.

**Disposition.** Retain both notes as a bounded test of LV1/D47–D49 and LV2. No numerical correction is required. Include the general second scalar speed and the density qualification when citing the obstruction. Reopening requires a specified assumption change that affects the linear density response or the constrained principal equations, with the cutoff and matter coupling stated.
