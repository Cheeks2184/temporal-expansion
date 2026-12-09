## Independent referee report on note 288

**Verdict. Accept the longitudinal instability for LV2/D42 on the stated frozen, gravity-decoupled domain.** Every finite positive relative-flow inertia gives a physical growing mode at sufficiently large finite proper wavenumber. There is a stronger result for the range \(\gamma\le K\) required by nonnegative transverse energy down to arbitrarily small \(k\). In that range, **every finite \(k>0\)** has a growing longitudinal solution of the frozen equations. At the note’s \(k=10\) witness, the proper growth rate is **14.46843**.

**Tested revision.** `05d96198eae3c13d71b3c141063feaf9705c2cf5`. I read notes 285, 286 and 288 from the pinned Git objects because the worktree had concurrent edits. The referee calculation used serial execution and one numerical thread. The enclosing `app-t3code.slice` began at 947/2769 PIDs with 9,218,772 kB of host memory available. Its PID-denial counter stayed at 30,487,153 and its OOM and OOM-kill counters stayed at zero. I made no edits.

### 1. Action, signs and constraint elimination

Use the note’s amplitudes, \(u=k\tau\), primes \(d/du\), \(V=qA_0/k\), and \(f=P_h'(z)-s=-1/(b^2sz^2)\). Here \(a=-w\), \(K=R(1-a)\), \(H_m=h_m/z^2\) and \(J=k^2/(e^2q^2)\). With the common spatial average and \(k^2\) divided out, I obtain the unreduced quadratic Lagrangian
\[
\begin{aligned}
L_2={}&\frac{K}{2a}(P'-V)^2-\frac K2P^2
+\frac{\gamma}{2}(X'-P)^2+\frac{H_m}{2}M'^2\\
&+\frac J2V^2+(aRX-RM)V
+\frac{\delta\lambda}{k}f(P'-V-aX).
\end{aligned}
\]

The temporal coefficient follows from \(\lambda P_h''=K/a\); the spatial coefficient follows from \(\lambda P_X=-K/2\). The projected clock covector has spatial amplitude \(k(X'-P)\). At constant background \(\lambda\), \(d\theta\wedge W\) contributes a boundary term. The remaining gauge coupling has sign \(+aRXV\) because the label density varies by minus its displacement divergence and \(\lambda s=-aj_0\). The compensator gives \(-RMV\) by the same displacement convention and \(\sigma_m=-qj_0\). Maxwell’s electric term gives \(+JV^2/2\).

The multiplier equation fixes \(V=P'-aX\). The \(V\) equation fixes \(\delta\lambda\) because \(f\ne0\). The algebraic Hessian in \((V,\delta\lambda)\) has determinant \(-f^2/k^2\), including when the other diagonal entry varies. Both auxiliary equations are therefore accounted for. Substitution reproduces the note’s reduced Lagrangian and its velocity Hessian \(\operatorname{diag}(J,\gamma,H_m)\). At \(k\ne0\), gauge invariance relates the longitudinal spatial Maxwell equation to Gauss’s law and the clock equation, so spatial Coulomb gauge loses no independent field equation.

### 2. Exact finite-\(k\) spectrum and cold initial data

Set \(t=a(J-R)-\gamma\), \(C=aK+a^2(J-2R)\), and use \(\exp(ru)\). Direct variation of the reduced action gives
\[
\begin{pmatrix}
\gamma-K-Jr^2 & tr & Rr\\
-tr & C-\gamma r^2 & aR\\
-Rr & aR & -H_mr^2
\end{pmatrix}
\begin{pmatrix}P\\X\\M\end{pmatrix}=0 .
\]
In \(y=\omega^2/k^2=-r^2\), its determinant \(F(y)\) gives the complete longitudinal spectrum, with both frequency signs for each root. A compact cubic valid also at \(r=0\) is
\[
F(y)=(\gamma-K+Jy)\big[H_my(C+\gamma y)-a^2R^2\big]
-y\big[t^2H_my-2taR^2+(C+\gamma y)R^2\big].
\]
Its leading coefficient is \(H_mJ\gamma>0\). The determinant of the note’s four equations, in its stated ordering, is \(-F(-r^2)/J\).

Cold charge conservation gives \(\partial_\tau(\delta\sigma_m+\sigma_m\nabla\cdot\xi_m)=0\). For a uniform single-species reference, the initial density perturbation at \(k\ne0\) can be represented in the initial displacement. The cold equation is
\[
H_mM''=-R(P'-aX)=-RV .
\]
Thus cold density and velocity initial data both survive. An electric perturbation accelerates the cold component. Imposing \(M=0\) or constant longitudinal momentum at finite \(J\) would discard physical solutions. At \(1/J=0\) in the limiting characteristic equations, \(M=M_0+M_1u\) supplies the zero-speed data. At finite \(J\), \(F(0)=(K-\gamma)a^2R^2\), so this principal zero speed generally gives no exact zero-frequency mode.

### 3. High-frequency result and counterexample search

At fixed couplings,
\[
\lim_{J\to\infty}\frac{F(y)}{H_mJ}
=y\big[\gamma y^2+a(K+2\gamma)y+a^2(\gamma-K)\big].
\]
The discriminant of the bracket is \(a^2(K^2+8K\gamma)>0\). Its lower root is strictly negative, simple and separated from zero for all the note’s regular parameters. Continuity gives a real growing root for all sufficiently large finite \(k\). One wording correction is warranted. Call the quadratic roots **the two material branches**. At \(\gamma=K\) the upper branch has zero limiting speed and the lower root is \(-3a\).

The exact cubic sharpens the decision.

- **\(0<\gamma<K\).** \(F(0)>0\) while \(F(y)\to-\infty\) as \(y\to-\infty\). Every finite \(k>0\) has a negative root.
- **\(\gamma=K\).** \(F(0)=0\) and \(F'(0)=-3aKR^2<0\). The quadratic \(F(y)/y\) has positive leading coefficient and negative value at zero, again giving a negative root at every finite \(k>0\).
- **\(\gamma>K\).** The sufficiently-large-\(k\) qualification matters. For \(a=1/4,\ R=1,\ K=3/4,\ \gamma=1,\ H_m=100,\ J=1\), I obtain \(F(y)=100y^3-(127/2)y^2+(39/16)y-1/64\). Its signs at \(0,\,1/100,\,1/10,\,1\) are respectively \(-,+,-,+\). All three squared frequencies are positive at that wavenumber. This is a counterexample to extending the all-\(k\) conclusion to arbitrary inertia. It respects the note’s high-\(k\) theorem and lies outside its all-wavenumber transverse-energy range.

### 4. Numerical witness and gauge check

For the pinned example the exact cubic is
\[
16F(y)=400y^3+786y^2-107y+1.
\]
The four-equation determinants at \(r=1,2\) are exactly \(-247/800\) and \(2519/320\). Independent root bracketing gives the entire spectrum.

| \(y=\omega^2/k^2\) | Proper mode at \(k=10\) |
|---:|---|
| \(-2.0933557533\) | Growing and decaying pair, rate \(14.46843376\) |
| \(0.0100988130\) | Oscillatory pair, frequency \(1.00492850\) |
| \(0.1182569403\) | Oscillatory pair, frequency \(3.43885069\) |

On the growing solution, setting \(P=1\) gives \(X=2.94103186\), \(M=0.01130842\), and \(V=-0.02367255\). It carries both a nonzero longitudinal electric field and a cold charge-density perturbation. Either distinguishes it from pure gauge. A Coulomb-gauge residual obeys \(\nabla^2\alpha=0\) and has no Fourier component at this \(k\). The transverse energy margin is independently positive, \(B-ht^2=1/4\) in note 286’s notation.

### 5. Scope, prior art and ledger disposition

This is a frozen proper-frame result. The all-\(k\) statement extends over the mathematical frozen system. Application to a cosmological mode requires its physical momentum and rate to lie inside the material theory’s validity window. An integrated amplification also requires evolving the constrained initial data with redshifting momentum, varying material coefficients, and the relevant metric and matter perturbations. The example establishes neither a cosmological cutoff nor an observed structure amplitude.

Barvinsky, Kolganov and Vikman supply the ungauged constrained action. Dubovsky and collaborators give the charged-fluid effective-action construction. Son gives the topological supersolid interaction. Nicolis’s equation (24) is a particularly close precedent for the mixed phase–longitudinal-displacement determinant. I found no derivation in these sources of this cubic or its forced negative branch with the specified multiplier, Maxwell field and mobile cold compensator. The novelty claim can be restricted to this material completion. [Constrained gravity](https://arxiv.org/abs/2011.06521v1) · [Charged hydrodynamics](https://arxiv.org/abs/1107.0731) · [Topological supersolid interaction](https://arxiv.org/abs/cond-mat/0501658v2) · [Coupled longitudinal modes, Eq. 24](https://arxiv.org/pdf/1108.2513)

**Ledger recommendation.** Record *conditional, proved-math* for the analytic frozen obstruction and *computed* for the finite numerical witness. It is decisive for short-wave stability of this particular repair and supporting for the broader cosmology program. Empirical viability on a measured band remains open. Equal-input GR ties the material spectrum. The repair derives neither a physical cutoff nor a vacuum or density normalization, so relative explanatory superiority remains unsupported. The next result that could change the physical assessment would be an independently justified validity window with controlled evolution through it, or an independently motivated material operator whose complete constrained spectrum passes the test.
