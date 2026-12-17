# A sphere inequality that would upgrade one small value to a gap

**Conditional implication.** Fix a covered, nontrivial November phase with the [reconstructed stress](stress.md#input-correspondence), [tensor spectral measures](stress-power.md) and the [compact Euclidean translation Ward law](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/StressTensor.lean#L39-L96). We use a third-order bound at comparable distances. No exponential rate enters this bound. The two dynamical hypotheses below are **unproved in pure Yang–Mills**.

Write \(Q_{ab}\) for the centered Euclidean stress, with the construction's sign convention, and let \(e\) be the positive unit time vector. For an ordered pair \(a,b\) of Cartesian indices put \(\epsilon_{ab}=(-1)^{\mathbf1_{a=0}+\mathbf1_{b=0}}\), using 0 for time. Set
\[
 C(r)=\sum_{a,b}\epsilon_{ab}\,\langle Q_{ab}(0)Q_{ab}(re)\rangle_E ,
 \qquad
 J_\mu(t,u)=\sum_{a,b}\epsilon_{ab}
 \langle Q_{ab}(0)Q_{\mu0}(tu)Q_{ab}(2te)\rangle_E ,
 \qquad u\in S^3 .
\]
The two-point signs pair continued Hermitian fields. They include the mixed components even though the Euclidean correlators there can be negative. We sum over 16 entries. Write \(d\omega\) for **probability** area measure on the unit sphere. The dimensionless angular size of interest is
\[
 L(t)=\frac{\int_{S^3}|u\cdot J(t,u)|\,d\omega(u)}
                       {C(t)\sqrt{C(2t)}} .
\]
All separations in each triple lie in \([t,3t]\). This absolute-moment bound is weaker than bounding every individual triple. For example a componentwise bound \(K_0 C(t)\sqrt{C(2t)}\) gives \(L(t)\le32K_0\) since \(\sum|u_\mu|\le2\). The signed angular integral alone is determined by the two-point function.

**Test.** Fix \(t_0>0,\ K>0,\ k\ge0\) in fixed physical units. Suppose
\[
 L(2^n t_0)\le K 2^{kn}\quad(n=0,1,\ldots),\qquad
 q=2^{8+2k}(2\pi^2 K/3)^2 t_0^8 C(t_0)<1 .                         \tag{1}
\]
Then the physical Hamiltonian has no spectrum between zero and
\[
                        -\frac{\log q}{2t_0}.                         \tag{2}
\]
In units of [the Wilson trajectory](window.md#1-regulated-question-and-units) divide this number by \(\ell_0\). An application must obtain \(K,k\) for **all** these scales and the small value with the **same** \(K,k,t_0\). A fit of \(K\) on finitely many scales cannot supply the first hypothesis.

## 1. A lower bound for the radial derivative

The ordered spectral representation gives \(C\) as the positive Laplace transform of the sum of the 16 diagonal measures. It is strictly positive by the [charge argument](shear.md). At \((E,\mathbf p)\), \(v=|\mathbf p|^2=E^2-s\), the numerators of the scalar and spin-two terms, respectively, are
\[
 N=\sum_{ab}\Pi_{ab}^2=(s+2v)^2+2s^2,\qquad
 P=\tfrac12(3s+2v)^2+\tfrac16 N .
\]
The shell energy measure includes \(2\pi\sqrt{E^2-s}\,dE\). Dividing the full density for each fixed \(s\) by \(2\pi E^5\) gives, for \(z=s/E^2\in[0,1]\),
\[
 f_0(z)=\sqrt{1-z}(4-4z+3z^2),\qquad
 f_2(z)=\sqrt{1-z}(8/3+4z/3+z^2).
\]
Both vanish at 1 and are nonincreasing, since multiplying their derivatives by \(2\sqrt{1-z}\) gives \(-12+24z-15z^2\) and \(-5z^2\). Extend them by zero for \(z>1\). The substitution \(y=rE\) shows \(r^6 C(r)\) is nonincreasing, also in the presence of a null atom. Ordinary differentiability follows by positive time damping. In particular
\[
                       -C'(2t)\ \ge\ (3/t)C(2t).                     \tag{3}
\]

## 2. Flux through a compact sphere

Translate the insertion at zero in the time direction in each diagonal two-point function. Translation covariance gives \(-C'(2t)\) on summing with signs. Test the Ward law with a smooth cutoff equal to one near zero and vanishing outside the ball of radius \(t+\varepsilon<2t\), falling monotonically from one to zero on the shell \(t-\varepsilon<|y|<t+\varepsilon\). Replacing the raw three-point function by the centered one has no effect on this flux. Terms independent of \(y\) integrate to zero. Terms involving a pair with the distant insertion have no enclosed source by conservation. A pair with the insertion at zero has zero flux by the one-point Ward identity, since its expectation is constant. This also proves the statement directly without differentiating a contact term.

On the shell the correlations are smooth. The radial integral of the negative cutoff derivative is one. Letting \(\varepsilon\downarrow0\) and using uniform continuity on a compact annulus gives
\[
 -C'(2t)=2\pi^2 t^3\int_{S^3}u\cdot J(t,u)\,d\omega(u).
                                                                        \tag{4}
\]
Only separated Euclidean correlations in a bounded region enter. No spatial integral of a partial charge on a point state is required. With an opposite Euclidean stress convention both the Ward sign and the triple reverse.

## 3. The nonlinear step and its formal scope

Combining (3) and (4) and dividing by the positive \(\sqrt{C(2t)}\) gives
\[
       \sqrt{C(2t)}\le(2\pi^2/3)L(t)t^4 C(t).
\]
Thus \(c_n=C(2^n t_0)\) obeys \(c_{n+1}\le A B^n c_n^2\), with \(A=(2\pi^2 K/3)^2t_0^8,\ B=2^{8+2k}\). Normalize by \(w_n=A B^{n+1}c_n\). Then \(w_{n+1}\le w_n^2\) and \(A B c_n\le q^{2^n}\). A positive Laplace measure with any weight below \(-\log q/t_0\) contradicts these inequalities for sufficiently large \(n\). In particular this applies to the energy density, whose positive measure is a summand. The [single-channel theorem](stress.md) proves (2).

The [Lean theorem nonlinear_hole](../formal/MassGap/Dyadic.lean) proves the recurrence, normalization, strict rate and exclusion for a finite positive Borel measure with integrable dyadic Laplace samples bounded by \(c_n\). Use the stress spectral measure damped by \(e^{-t_0 E}\). This finite measure has samples \(C(t_0+2^n t_0)\le c_n\) by positive energy, and damping by a strictly positive function preserves its null sets. Integrability is an explicit assumption in Lean. The spectral representation, tensor algebra, Ward identity, dynamical input and passage from a stress hole to the full Hamiltonian are separate analytic steps. The formal proof does not assert existence of any Yang–Mills witness.

## 4. What the scale test actually requires

At one fixed phase this involves only two- and three-point values and their one-point subtractions. In the unselected Wilson limit one must **center within each phase** before averaging the correlations. Centering with the mixed expectation can leave the variance of phase-dependent constants. At each fixed separated tuple, products of the one-, two- and three-point phase values can be recovered under their common phase integral by [widely translated trains](window.md#4-proof-of-theorem-2-and-a-wilson-only-version). One can test the same inequalities for the mean of the centered functions and deduce a gap in every phase. To see this, average (3) and (4) before imposing the absolute angular bound. At each fixed positive time the derivative is dominated uniformly by a constant times the positive correlation at half that time. On the compact shell the required products are integrable in phase and angle. For example, the squared norm under the phase law of any fixed word value is bounded by a reflected doubled configuration obtained by moving that word a fixed distance to the positive side of a reflection plane and using Cauchy–Schwarz in each phase. On a compact set of separated positions use finitely many directions of time for which the slot times are distinct, rigid rotations by the common tensor law and continuity of the unselected doubled configurations. The one-point factors are uniformly bounded by character continuity and compactness. Thus Fubini is justified. The resulting exponential bound on the mean excludes weight in every character by positivity and full support as in [the shear transfer](shear.md#exact-target-on-the-wilson-witnesses). The ordered limits are fixed mesh removal, selected large periods, any necessary train separations, angular integration and then large scale.

A different way to use a bound on triples is to prove it for every phase separately. The two ways differ. In general the average of \(C_\chi(t)\sqrt{C_\chi(2t)}\) cannot be bounded by the product of the corresponding averages with unit constant.

The [independent check](../reviews/sphere-bootstrap.md) uses a componentwise assumption, improves the elementary angular constant by a spatial rotation and derives a version with varying costs. An [alternative moment argument](../reviews/shear-ward.md) uses only differentiated fields that see the spin-two measure. That variant has additional analytic steps and a different three-point hypothesis. Its proposed whole-plane Ward identity is a separate investigation. No assumption about an infinite partial charge is required here.

## 5. Positive control with the canonical free stress

The third-order hypothesis and the initial smallness can be tested separately. Take finitely many independent real scalar fields in four dimensions, masses \(M\ge0\), with their canonical quadratic stresses. Put \(X=(\partial_0\phi,\ldots,\partial_3\phi,M\phi)\) in Euclidean coordinates. Each component is a normal-ordered quadratic \(\tfrac12:X^T A X:\) with \(A\) symmetric, operator norm at most one, up to the common convention for the Ward sign. Let \(D_{xy}=\langle X(x)X(y)^T\rangle_E\). Along the time axis all entries are diagonal except possibly the two time–mass crossings. The diagonal matrix for \(T_{11}\) has signs \(+1\) on slot 1 and \(-1\) elsewhere, so every contributing pair has positive sign. Wick contraction therefore gives \(C_{11,11}(r)=\tfrac12\|D_{0,re}\|_F^2\). The extra mixed-component summands of \(C\) with their reflection signs are nonnegative. Orthogonal covariance gives \(\|D_{xy}\|_F\le\sqrt{2C(|x-y|)}\).

The centered three-point function is a single cyclic trace of the three covariance matrices interleaved with the three coefficient matrices. There are eight triangle pairings, canceling the \(1/8\), and reverse orientations agree by transpose. The trace is bounded by the product of the three Frobenius norms. Thus every component satisfies the hypothesis with \(K_0=2\sqrt2\), since the third side is at least \(t\) and \(C\) decreases. Summing over species preserves the constant by Cauchy–Schwarz and additivity of the centered pairs and triples. In (1) one may take \(k=0,\ K=64\sqrt2\), independent of the masses and count.

A purely massive collection eventually passes the smallness test by its explicit propagators. A massless field contributes a positive constant to \(t^8 C(t)\) at every scale, so the third-order control alone cannot prove a gap. The [finite-data counterexamples](finite-stress.md) are consistent with this result. Their matched values must lie above the smallness threshold whenever the stated constant covers both theories. The controls use the canonical quadratic stress and do not assume a Wick rule for a Yang–Mills curvature field.

See [Osborn and Petkou on stress Ward identities](https://arxiv.org/pdf/hep-th/9307010#page=21) and [Simon's separating-set criterion](https://math.caltech.edu/SimonPapers/127.pdf) for related principles with different hypotheses. Application to the Wilson theory needs a dynamical inequality for the retained modes. Neither the elementary tensor power bound nor the short-distance perturbative series supplies (1).
