# A separated Ward identity and a one-scale test for a physical gap

**Independent review, 16 December 2026.** I find the proposed implication valid, conditional on the stated three-point bound. The first moment exists absolutely at **every** positive separation under the covered stress and Wightman hypotheses alone. The finite-cutoff commutator by itself would give only a difference of orderings. Below I eliminate the second ordering by a compactly supported time split and a spectral estimate for the differentiated stress. This is a paper argument, without a Lean replay or a claim of the required Wilson bound.

## Result and scope

Use one nontrivial continuum vacuum phase, one group, trajectory, refinement and fixed length unit \(\ell_0\) as in [the window argument](../proofs/window.md). Use \(U(x)=\exp(iHx^0-i\mathbf P\cdot\mathbf x)\), \(\eta=(+---)\), \(P_\Omega=P_H(\{0\})\), lower tensor indices and the Hermitian continued stress. Set
\[
 \Theta=T_{00}-\sum_i T_{ii},\qquad A_{il}=\delta_{il}(T_{00}-\Theta/3)-T_{il},
 \qquad D_i=\sum_l\partial_l A_{il}.
\]
Spatial derivatives are ordinary coordinate derivatives. Take adjoint pairing at reflection, with the earlier imaginary time on the left in the Wightman product. Write
\[
 C(u)=\sum_j\langle D_j(0,0)D_j(u,0)\rangle_E,\qquad
 G_i(t,x)=\sum_j\langle D_j(0,0)D_i(t,x)D_j(2t,0)\rangle_E .
\]
Here \(x\) is spatial. Listing the later point first in the Euclidean table gives the same result by permutation. The one-point functions of the \(D_i\) vanish. Then
\[
 \boxed{\displaystyle \int_{\mathbb R^3} x\cdot G(t,x)\,d^3x=2C'(2t)} .       \tag{1}
\]
The prime differentiates the single argument. In particular the signed moment is negative.

Suppose that for all \(t\ge T>0\), all \(x\) and each \(i\), with the same \(K>0,k\ge0\),
\[
 |G_i(t,x)|\le K t^k\sqrt{C(2t)}\,C(\sqrt{t^2+|x|^2}).
                                                                    \tag{2}
\]
A sufficient test at **one** \(t_0\ge T\) and the resulting physical lower bound are
\[
 \boxed{\displaystyle
 q=\frac{\pi}{6}\,2^{5+k}K t_0^{5+k}\sqrt{C(t_0)}<1,
 \qquad \Delta_{\rm phys}\ge\frac{-\log q}{t_0\ell_0}.}              \tag{3}
\]
Only the doubling sequence starting at that scale needs (2). The dimensionless quantity is \(K^2t_0^{10+2k}C(t_0)\) when the stress has mass dimension four and \(K\) carries length dimension \(-k\). In fixed units the test on \(t_0^{10+2k}C(t_0)\) has threshold \(36/(\pi^2 2^{10+2k} K^2)\). Smallness without specifying the bound's constant and onset does not give this test.

**Source audit.** I examined [stress](../proofs/stress.md), [shear](../proofs/shear.md) and [stress-power](../proofs/stress-power.md) in the research worktree at HEAD `9bd1ed1` including the working copies. The question supplied the prospective statement, without a proof. The following inputs refer to the same [November archive](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills) (Apache 2.0).

* [W0–W3](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L213-L277), the [common domain and adjoints](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Wightman.lean#L63-L115), [coverage, injectivity, permutation and smoothness](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L135) and [ContinuedStress, PhaseSource and Phases](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L35-L149) give the assumptions used below. The time-time coefficient in the continued label is \(+1\), the space-space coefficient is \(-1\), and the continued trace is the Euclidean contraction.
* The separate [Euclidean Ward law](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/StressTensor.lean#L28-L87) tests compact windows around an insertion. It permits the spatial derivatives here as grade-five insertions by permutation and its derivative law. It does **not** state the whole-plane integral (1). I use the finite local Minkowski implementation instead. The argument does not require Euclidean rotation of a coincident-time composite or convergence of partial charges as operators.

## The two spectral estimates

Use the [positive stress representation, (1)](../proofs/stress-power.md#a-positive-measure-down-to-the-null-orbit), with \(s=E^2-|\mathbf p|^2\), \(\Pi_{ab}=p_ap_b-s\eta_{ab}\), shell measure \(d^3\mathbf p/(2E)\), and spin-two coefficient \(\beta(ds)\). See also [Karateev, (3.47)–(3.52)](https://arxiv.org/pdf/2012.08538v3#page=22) for the timelike projectors. The extension to locally finite measures at zero matters here. Conservation at a nonzero null momentum puts the positive tensor range in \({\rm Sym}^2 p^\perp\). Null translations act unipotently there and unitarily for the positive range metric, hence trivially. Shifting the two transverse basis vectors by independent multiples of \(p\) leaves only \(p\otimes p\) invariant. This weight contributes to the scalar part. The time-time pair on \(1\le|\mathbf p|\le2\) bounds the mass of \(\beta\) down to zero by local finiteness, since its spin-two multiplier is \(2|\mathbf p|^4/3\). The origin vacuum term differentiates to zero.

On \(\Pi\), the tensor \(A\) is \(|\mathbf p|^2 I-\mathbf p\mathbf p^T\), killed by the spatial divergence also on the light cone. On the traceless part choose \(\mathbf p=(0,0,r)\). The variances of \(T_{13},T_{23},T_{00}-T_{33}\) in the spin-two projector are respectively \(sE^2/2,sE^2/2,2s^2/3\). For the last one use \(\Pi_{00}=r^2,\Pi_{33}=E^2,\Pi_{03}^2=E^2r^2\). Multiply their sum by \(r^2\). Angular integration and \(r\,dr=E\,dE\) give
\[
 C(u)=\int_0^\infty e^{-uE}\,d\mu(E),\quad
 d\mu(E)=2\pi B(E)\,dE,\quad
 B(E)=\int_{(0,E^2]} (E^2-s)^{3/2}s(E^2+2s/3)\,\beta(ds).          \tag{4}
\]
This is a positive measure with the very same lower edge \(m\) as the shear measure in [shear, (2)](../proofs/shear.md#spatial-integration). Each shell contributes strictly above its rest energy. The [shear reduction](../proofs/shear.md#a-local-derivative-retrieves-the-generator) or the [direct first-moment commutator argument](shear-channel.md#from-the-hole-to-a-charge-on-every-local-word) gives \(d\le m\le 2d\) for \(d=\inf\operatorname{spec}(H|_{\Omega^\perp})\). This imports the asymmetric hole result of [stress](../proofs/stress.md#the-asymmetric-hole-lemma), also proved by the [direct alternative](stress-integrated.md#independent-proof-with-a-flat-upper-boundary). In a nontrivial covered phase \(d\) is finite and \(\beta\ne0\), so \(C(u)>0\).

Two consequences with distinct uses follow directly.

1. The weighted low-energy mass is finite, even for very slow accumulation of timelike shells at zero,
   \[
    \int_{(0,1]}E^{-8}\,d\mu(E)
    \le \frac{10\pi}{3}\int_{(0,1]}s\,\beta(ds)\int_{\sqrt{s}}^1 E^{-3}\,dE
    \le \frac{5\pi}{3}\beta((0,1]).                                  \tag{5}
   \]
   This uses the factor \(s\) in (4). A plain \(O(E^8)\) cumulative bound would leave a logarithmic endpoint issue.
2. \(B(E)/E^5\) increases weakly since \((1-z)^{3/2}(1+2z/3)\) decreases on \(0\le z\le1\), with \(z=s/E^2\). Substitute \(y=uE\) in (4). Then \(u^6 C(u)\) decreases weakly and
   \[
    -C'(u)\ge 6 C(u)/u,\qquad C(v)\le(u/v)^6 C(u)\quad(v\ge u>0).   \tag{6}
   \]
   Differentiation is justified by exponential damping and polynomial growth.

## Real tests for the separated points

Fix \(t>0\), one outer pair \(X=Y=D_j\) and the middle label \(D_i\). The following reduction allows the **same** compact-support Ward identity as in real time. Use \(h^+(p)=\int e^{ip\cdot z}h(z)\,dz\) for tests. The real three-point distribution in variables \((a,z,b)\) for \(X,D_i,Y\) is the pairing of a tempered distribution on \(V\times V\) (meaning support in the closed forward cones) with modes
\[
                    e^{-ip\cdot(a-z)+iq\cdot(b-z)} .                  \tag{7}
\]
Indeed translation invariance removes the common coordinate exactly. Smear the fields by compact approximate identities and translate the two outer tests independently. The spectral theorem on the outer vacuum vectors gives the two support statements, using the adjoint of the smeared middle field on the fixed domain vector when needed. Tensor-test density and passage to the distributional limit give joint support. No field is applied to a spectral projection.

At ordered heights \((-t,0,t)\) the multiplier in (7) is \(e^{-t(E_p+E_q)}\). To identify this with the actual wave, first use smooth tests with compact frequency support. Differentiate along the straight height segment with the compensating exponential on the test, integrate by parts in real times and take the joint tempered boundary, as in [the point-vector proof](../proofs/window.md#2-why-the-point-words-see-the-physical-space). The slice bound justifies differentiation away from the endpoint and uniform boundedness justifies the varying test at the endpoint. Spatial differentiation commutes distributionally. On the support in (7), both spatial frequencies are bounded by their respective energies. Thus on a fixed positive slice the multiplier times any polynomial is rapidly decreasing after smooth cutoff to a bounded enlargement of the cones. The resulting smooth function agrees with the continuous original undifferentiated wave by test density, and its spatial derivatives give the separated derivatives. This also justifies (4) for the actual point pair.

Take a real even Schwartz time test \(f\) with
\[
 f^+(\omega)=\exp[-\epsilon(\sqrt{1+\omega^2}-1)],\qquad 0<\epsilon<t .
\]
In particular \(\int f=1\). Choose a smooth function \(\chi=1\) near \(V\), supported in its fixed-width enlargement with all derivatives bounded (smooth an enlarged indicator). Use the joint outer Schwartz test \(F=F_t\) given by
\[
 F^+(-p,q)=\chi(p)\chi(q)\frac{e^{-t(E_p+E_q)}}{f^+(E_p-E_q)} .      \tag{8}
\]
The strict inequality \(\epsilon<t\) leaves exponential decay in both variables on that enlargement. The formula agrees on a neighborhood of the support, so derivatives of the spectral distribution cause no error. With outer real positions tested by \(F\) and middle time by \(f\), leaving middle space at \(x\), (7) now gives exactly the desired three-point function. Denote this pairing by \(W_{X D_i Y}(F,f;x)\). Likewise \(\langle X H Y\rangle(F)\) means the two-point boundary with \(H\) acting on the right vacuum vector, tested jointly. It equals the \(j\)-th contribution to \(-C'(2t)\) since \(p=q\) there and \(f^+(0)=1\).

Two continuity details will be used below.

* For arbitrary Schwartz \(F,f\), (7) makes \(W_{X D_i Y}(F,f;x)\) smooth in \(x\), bounded by a polynomial in \(|x|\) times finitely many seminorms of the tests. This follows by differentiating the translation phase in the frequency test. In particular, cutting off both outer spacetime variables and the middle time at a fixed small fraction of \(R\) costs \(O_N(R^{-N})\) for every \(N\) on \(|x|\le 2R\). Use smooth scaled cutoffs equal to one near zero.
* Joint tests on the outer pair in either order give Hilbert vectors \(XY(F)\Omega\) and their reversed, conjugated adjoint versions by completion from finite tensor sums. Their squared norms are four-point boundaries evaluated on the test tensored with its reversed conjugate. This gives continuity and the extension by density. All identities for joint compact tests with separated support restrictions follow by tensor approximation inside slightly enlarged product boxes (multiply the approximants by fixed product cutoffs). Only matrix elements and vector limits are extended. No common-domain assertion about such new vectors is needed.

## Removing the vacuum ordering with compact time tests

For a time test \(h\), the vector \(V_i(h,x)=D_i(h\otimes\delta_x)\Omega\) is defined by spatial approximate identities in norm. This use of a spatial point is only on the vacuum. The positive measure (4), with a component measure dominated by it, and rapid decay of \(h^+(E)\) give convergence by dominated convergence. In particular
\[
 V_i(f,x)=U(0,x)H^4\psi_i,\qquad
 \psi_i=H^{-4}V_i(f,0)\in\Omega^\perp .                             \tag{9}
\]
The inverse is on the positive spectrum and (5) proves its domain condition. For any \(h\), these vector maps, also after \(H^{-4}\), are continuous in the time test, uniformly in \(x\). For a leftmost insertion use the adjoint with conjugated time test.

Let \(F_R,f_R\) be the cutoffs just described, supported where each spatial norm and absolute time is \(<R/16\), with \(f_R\) real even. Pick an even nonnegative Schwartz \(\varphi\) of integral one with inverse transform supported in \([-1/16,1/16]\), for example the normalized squared modulus of the transform of a smaller real even smooth bump. Put
\[
 M(v)=\int_{-\infty}^v\varphi(w)\,dw,\qquad
 h_{\pm,R}^+(\omega)=M(\pm R\omega) f_R^+(\omega).
\]
These tests sum to \(f_R\). Both are smooth and supported in \([-R/8,R/8]\). Indeed the inverse transform of \(M\) is supported in \([-1/16,1/16]\) as a distribution, since multiplying it by the time coordinate gives a constant times the inverse transform of \(\varphi\). Scaling and convolution give the assertion. The key is to leave \(h_{-,R}\) on the **right** vacuum and \(h_{+,R}\) on the **left** vacuum. In both cases the vector on the vacuum carries \(M(-RH)\), since \((\overline{h_{+,R}})^+(E)=\overline{h_{+,R}^+(-E)}\).

Define the smeared moment with \(c\) real smooth, one on the unit ball, zero outside radius two,
\[
 Q_R(h)=\sum_i D_i\big(h\otimes x_i c(x/R)\big).
\]
On the supports above, for a compact outer letter or the product of both letters \(B\), the local identity gives
\[
 [Q_R(h),B]\Omega=-2\left(\int h\right)H B\Omega ,
 \qquad {\rm supp}\,h\subset[-R/8,R/8].                               \tag{10}
\]
Spatial integration by parts gives \(-\sum_i A_{ii}=-2T_{00}\) in the bulk, with the remaining terms supported where the differentiated cutoff is spacelike to the outer tests. Take the constant Lorentz path and unit time translation in the finite implementation law. Grade injectivity makes the label derivative zero. The translated-test derivative on the covered fields is \(-\partial_0\), so the generator sign is that of \(i[Q_{\rm energy},B]\). The product rule on the common domain and norm differentiation of the translated tests give (10). The \(D_j\) are finite sums of these fields on differentiated tests with support preserved. Extend from real normalized \(h\) to complex tests by linearity using one normalized bump in the same interval. These steps use exactly the finite local implementation in [stress, (8)](../proofs/stress.md#input-correspondence).

Use (10) first on \(Y\), then in vacuum expectation on \(XY\). The latter has zero right side by \(H\Omega=0\). With the outer tests \(F_R\) understood, this gives
\[
\begin{aligned}
 \langle X Q_R(f_R)Y\rangle
  &=-2\left(\int f_R\right)\langle X H Y\rangle(F_R)
       +\langle XY Q_R(f_R)\rangle,\\
 \langle XY Q_R(f_R)\rangle
  &=\langle XY Q_R(h_{-,R})\rangle+\langle Q_R(h_{+,R})XY\rangle .   \tag{11}
\end{aligned}
\]
In particular the second line does not commute an individual letter through a charge at zero cost.

Set \(a(v)=v^4 M(-v)\) for \(v\ge0\). It is bounded, vanishes at zero and decreases rapidly at infinity. For the rightmost term in (11) in the ordering \(XYQ_R\), (9) gives the bound
\[
 \|Q_R(h_{-,R})\Omega\|
 \le \sum_i \|x_i c(x/R)\|_{L^1}\,R^{-4}
                 \|a(RH)H^{-4}V_i(f_R,0)\|=o(1).
\]
Indeed the spatial \(L^1\) norms are \(O(R^4)\), the inverse-power vectors converge by (5), and \(a(RH)\to0\) strongly by dominated convergence. The adjoint vector for \(Q_R(h_{+,R})\) satisfies the same estimate. Both outer vectors stay bounded. This proves the required vanishing for these specially filtered orderings. No estimate for \(Q_R(f_R)\Omega\) itself has been postulated.

By the preceding Schwartz cutoff estimate the left side of (11) differs from the desired spatially cut off moment by \(o(1)\), even after the \(O(R^4)\) spatial cost. On the right \(\int f_R\to1\) and the tested generator converges by two-point continuity. Summing over \(j\) proves (1) with a smooth cutoff limit. This version already suffices under (2), since (6) then dominates the absolute integral.

## Absolute convergence without (2)

Here is a separate justification if the Ward identity is used at smaller \(t\) or before any dynamical estimate. Fix a dyadic \(R=2^n\ge1\) and \(R\le |x|\le2R\). The middle point is spacelike to both compact outer supports for the full time support of both \(h_{\pm,R}\). By locality, after the same rapidly small cutoff error, the middle insertion can be moved to the right for \(h_{-,R}\) and to the left for \(h_{+,R}\). This is first an identity on spatial tests in the annulus, then a point identity by continuity, using (7) and (9). The two outer orderings are matrix elements of vacuum vectors. The truncated outer vectors and the time factor \(f_R\) in each filtered vacuum vector may now be replaced by their fixed untruncated limits at \(O_N(R^{-N})\) cost, by Schwartz convergence with that rate and \(\|M(-RH)\|\le1\).

Consequently each of the two terms multiplied by \(R^4\) has absolute value bounded, up to a summable error, by an expression of the form
\[
 |\langle v,U(0,x)a(RH)\psi_i\rangle|
 \le \|a(RH)^{1/2}v\|\,\|a(RH)^{1/2}\psi_i\| ,
\]
where \(v\) is a fixed outer word vector or its adjoint version. This bound is uniform on the annulus. Since \(a(v)=O(v^4)\) near zero and \(O(v^{-1})\) at infinity,
\(\sup_{E\ge0}\sum_{n\ge0}a(2^n E)<\infty\) by two geometric sums. The spectral theorem and Cauchy–Schwarz in \(n\) sum the displayed bound. Each annulus costs only \(O(R^4)\) for the integral with weight \(|x|\), already included on the left. Local smoothness handles the unit ball. Thus each unsummed three-point function is absolutely integrable with this weight. This argument uses the extra \(s\) in (4) through (5), and avoids turning a borderline little-oh point estimate into an integral.

## The doubling estimate and failure tests

By spatial rotation covariance the contracted vector \(G(t,x)\) is parallel to \(x\) for \(x\ne0\). Rotate \(x\) onto a coordinate axis in (2). This bounds its Euclidean norm by the same right side with no loss from counting components. From (1), (2) and (6),
\[
 \frac6t C(2t)\le -2 C'(2t)
 \le 4\pi Kt^k\sqrt{C(2t)}\,C(t)
             \int_0^\infty r^3(1+r^2/t^2)^{-3}\,dr
 =\pi K t^{4+k}\sqrt{C(2t)}\, C(t).
\]
The radial integral is \(t^4/4\), by \(w=r^2/t^2\). Thus
\[
 \sqrt{C(2t)}\le \frac{\pi K}{6}t^{5+k} C(t).
\]
For \(q(t)\) defined as in (3), \(q(2t)\le q(t)^2\) and \(q(2^nt_0)\le q^{2^n}\). Any positive spectral weight at energies \(\le b<-2\log q/t_0\) would give \(C(2^nt_0)\ge \mu([0,b])e^{-b2^nt_0}\), contradicting this iteration. Therefore \(m\ge-2\log q/t_0\). The covered shear reduction gives (3), including its factor two. Finiteness of the physical edge uses nontriviality separately, as in [the unit and trace argument](../proofs/window.md#2-why-the-point-words-see-the-physical-space).

* In a gapless phase satisfying (2), the contrapositive requires \(q(t)\ge1\) at **every** eligible scale. A free massless scalar with canonical stress has \(C(t)=c\,t^{-10}\), \(c>0\), by homogeneity and its nonzero spin-two pair amplitude. That power alone is consistent with the obstruction for \(k=0\). A scalar improvement drops out of \(D_i\) exactly. A decoupled gapless spectator with only the other factor's stress fails coverage of the translation law.
* The bound (2) is substantial even in a gapped theory. For example, suppose \(C(t)\sim c\,e^{-mt}t^{-\gamma}\) with \(m,c>0\). Then (1)–(2) require \(\gamma\le4+2k\). Indeed \(-C'(2t)\ge m C(2t)\), and the radial integral with the actual \(C\) is at most \(C(t)\int_t^\infty (v^2-t^2)v e^{-m(v-t)}dv=O(t^2 C(t))\) by spectral support. Comparing powers gives the claim. For the canonical massive free scalar, the shear amplitude at zero total momentum is proportional to \(p_1p_2\) on a two-particle state with relative momentum \(\mathbf p\). Its squared amplitude supplies \(|\mathbf p|^4\) after angular integration, and the radial two-body measure contributes one more power of \(|\mathbf p|\) per unit total energy at threshold. Thus \(\beta(ds)\) has density of order \((s-4M^2)^{5/2}\) there, with nonzero leading coefficient, by [shear, (2)](../proofs/shear.md#spatial-integration). Formula (4) contributes another \(3/2\) powers and one integration, giving \(B(E)\) of order \((E-2M)^5\), hence \(\gamma=6\) by Laplace scaling. This refutes automatic validity of (2) for \(k=0\) even with a gap. It does not assert sufficiency of \(k=1\) for that example.

## If only unselected Wilson data are available

Under the **full** November phase assumptions, (2) and (3) on the mixture functions themselves suffice for the same lower bound in every character. One need not infer (2) separately in any character. The additional inputs are the [continuous joint boundaries](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/VacuumReconstruction.lean#L138-L149) and [compact full-support phase law with continuous separated tables](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CorrelationHierarchy.lean#L117-L134). The grade-five derivative identity above permits direct use of these tables for the \(D_i\).

At fixed \(t\), the truncated left side of (1) is bounded uniformly in character and \(R\ge1\). To see this, character continuity and compactness bound the joint boundaries on each Schwartz test. Uniform boundedness on Schwartz space gives common seminorm bounds, including after differentiation and the translation reduction (7), where one inserts a fixed integral-one test in the common coordinate. This makes the cutoff errors before (11) uniform and bounds the outer vectors by the four-point functions. The time-time measure on the fixed annulus with \(0\le s\le1\) is bounded uniformly by an uncentered stress pair on a fixed test with Fourier transform one there. Thus (5) is uniform. At \(E\ge1\) the uniform Schwartz bounds for \(f_R\) suffice since \(\mu_\chi([0,L])\) has uniform polynomial growth. Indeed use a fixed smooth frequency cutoff scaled to equal one on the spacetime momentum ball of radius \(2L\), \(L\ge1\), and apply the common two-point seminorm bounds to its inverse transform. Hence the norm estimate following (11) is uniformly bounded, with no need for uniform convergence to zero. The same bounds justify differentiating the averaged \(C\) at positive times.

At finite radius use Fubini, justified also by (7)–(8) with the common seminorm bounds. Then use dominated convergence **in character** on the truncated moments. On the mixture side (2) and the averaged (6) give absolute spatial integrability at each required scale. This proves the needed mixture (1). Apply the scalar iteration to the mixture. For clarity about transfer, tilt the measures at any fixed \(u_*>0\) by \(e^{-u_* E}\) and push them to \([0,1]\) by \(y=e^{-E}\). Their masses are uniformly bounded and their moments \(C_\chi(u_*+n)\) are continuous in character. Polynomial approximation gives weak continuity, and their average represents the tilted mixture by the same test argument. Every nonnegative continuous function supported inside the forbidden energy interval in this coordinate has average integral zero, hence integral zero in every character by full support. Exhaust the interval and apply the covered shear reduction in each character.

Take the mesh limit at fixed period and then the given period refinement for each fixed separated configuration before spatial integration and doubling. No finite-volume sum or cutoff-time diagonal limit is implicit. The compact time split, the summable spatial estimate and the one-scale implication above are independent arguments for scrutiny. The missing dynamical inputs are (2) for the actual Wilson limit and a scale passing (3). Neither the Yang–Mills identification nor those two inputs has been established here.
