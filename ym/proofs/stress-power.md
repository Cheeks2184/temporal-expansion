# Infrared information forced by conservation and positivity

Work in one four-dimensional Wightman phase of the [stress reduction](stress.md), with its symmetric conserved Hermitian Poincaré tensor, simple vacuum, joint forward spectrum and tempered boundaries. All times are physical in one fixed unit. Work only with separated Euclidean points. We derive a bound uniform in the character without assuming a mass gap. A nontrivial theory has a strict monotonicity property, but no universal improvement in the exponent is possible in this class.

## A positive measure down to the null orbit

Use \(p=(E,\mathbf k),\ \eta=\operatorname{diag}(1,-1,-1,-1)\), \(s=p^2\),
\(\Pi_{ab}=p_a p_b-s\eta_{ab}\), and \(d\lambda_s=d^3\mathbf k/(2\sqrt{s+|\mathbf k|^2})\) on the positive shell. Absorb all constant Fourier normalizations in the following scalar measures. The connected stress spectral matrix, with the reflected insertion paired by adjoint, takes the form
\[
 dM_{ab,cd}(p)=\int_{[0,\infty)} d\lambda_s(p)
 \left\{\Pi_{ab}\Pi_{cd}\,\alpha(ds)
 +\left[\tfrac12(\Pi_{ac}\Pi_{bd}+\Pi_{ad}\Pi_{bc})
             -\tfrac13\Pi_{ab}\Pi_{cd}\right]\beta(ds)\right\}.            \tag{1}
\]
Both measures are nonnegative, locally finite and of polynomial growth. Assign the whole null contribution to \(\alpha\), so \(\beta(\{0\})=0\). This is the usual scalar and spin-two representation with factors of invariant mass moved out of the projectors. See [Cappelli, Friedan and Latorre, §3](https://andrea-cappelli.github.io/papers/papers_old/cfl.pdf#page=12) and [Karateev, §3.1](https://arxiv.org/pdf/2012.08538v3#page=22). The zero-mass qualification in the latter is important. Here are details that avoid assuming an invariant density in \(s\).

* For each component \(A\), let \(v_A(f)=(1-P_\Omega)T_A(f)\Omega\). Form the local positive matrix measure by dividing \(\langle v_A(h),P(dp)v_B(h)\rangle\) by \(|\widehat h(p)|^2\), with \(h\) a Gaussian. Translation covariance integrated on Schwartz tests gives \(\widehat f(P)v_A(h)=\widehat h(P)v_A(f)\), so it represents every test by polarization and compact exhaustion. Scaling a compact frequency cutoff equal to one on the unit ball gives at most polynomial growth by Schwartz continuity. There is no origin atom. The tensor transformation and conservation laws pass to this matrix measure by the same testing.
* To justify the orbit argument, weight its ordinary positive matrix trace by a strictly positive radial polynomially decreasing function making it finite, and disintegrate this finite measure over \(p^2\). Multiply each conditional measure by the matrix density relative to the trace and undo the weight. This gives locally finite positive matrix measures on each shell for almost every \(s\), with the same conservation identity. Covariance descends by testing also against arbitrary bounded functions of \(s\). Use a countable dense Lorentz subgroup and countable dense compactly supported tests on compact exhaustions. Continuity on compact tests then gives covariance for the whole group on one common full-measure set.
* Each covariant positive matrix measure on a nonzero orbit has a smooth equivariant density against \(\lambda_s\). In detail, average its translates with the compensating matrix action against a smooth compactly supported group density of mass one. Every compensated translate equals the original measure. For a fixed starting point \(y\), the averaging kernel is smooth in the target variable \(x\) and locally jointly smooth in \(x,y\). In local sections mapping a fixed reference momentum to \(x,y\), integrate the smooth group density and matrix factors over the stabilizer, at the elements \(g_x h g_y^{-1}\). The quotient density is the invariant shell measure up to a constant. The stabilizers \(SO(3)\) and the orientation-preserving Euclidean motion group of the plane are unimodular. Locally only compact sets of \(h\) occur. For compact target support only a compact set of starting points contributes, by compact group support. This justifies all differentiations. The resulting smooth density is equivariant everywhere. For measurability in the shell parameter one can use rest frames scaled by \(\sqrt s\) for \(s>0\), or extract the scalar coefficients by integration against fixed compact spatial tests on each shell.
* At timelike rest, conservation leaves a spatial symmetric tensor. The trace and traceless symmetric tensors are inequivalent irreducible rotation representations of dimensions one and five. Thus a positive invariant matrix is scalar on each part. Transporting it gives (1), with the positive rest coefficients rescaled by \(s^{-2}\) and the displayed projector conventions. At a nonzero null momentum \(p\), conservation puts the range in \(\operatorname{Sym}^2 p^\perp\) after raising indices. The little group acts unitarily for some positive inner product on the range, since it preserves a positive matrix by congruence (factor it as \(L L^*\) with \(L\) injective from its rank space). Each null translation is unipotent on this finite-dimensional representation, so acts trivially there. In a transverse basis \(p,e_1,e_2\), these translations replace \(e_i\) by \(e_i+u_i p\) for arbitrary real \(u_i\). Comparing coefficients leaves only \(p\otimes p\). This gives exactly the stated null term, without dividing by \(s^2\) at zero.
* Finally \(M_{00,00}\) is \(|\mathbf k|^4\) times the shell mixture with \(\rho=\alpha+\tfrac23\beta\). Integrating on \(1\le|\mathbf k|\le2,\ 0\le s\le L\) bounds \(\rho([0,L])\) by a constant times \(\sqrt{4+L}\) times a polynomially growing mass of \(M_{00,00}\). This also controls an atom or a singular continuous measure accumulating at zero.

The [independent calculation](../reviews/stress-power.md) obtains the time-time formula by differentiating boosts on momentum tests, without orbit projectors. It checks the correspondence to the November fields. Equation (1) uses the extra spin resolution, which will matter for a spatially averaged observable.

## Positivity in energy and in squared separation

For the point energy-density pair \(C(t)\) at zero spatial displacement with the vacuum term subtracted, angular integration and \(r\,dr=E\,dE\) yield
\[
 C(t)=2\pi\int_0^\infty e^{-tE} B(E)\,dE,\qquad
 B(E)=\int_{[0,E^2]}(E^2-s)^{5/2}\,\rho(ds).
\]
Ordered continuation agrees by testing the spectral boundary and damping by \(e^{-tE}\) as in the [point-vector argument](window.md). Positivity permits exchanging these integrals. There is also the exact representation
\[
 t^6 C(t)=120\pi\int\rho(ds)\int_0^\infty
                      a^2 e^{-a-st^2/(4a)}\,da.                         \tag{2}
\]
Indeed with \(z=t\sqrt s\), the integral of \(e^{-y}(y^2-z^2)^{5/2}\) over \(y\ge z\) is \(15z^3 K_3(z)\). Equivalently insert
\(e^{-y}=\pi^{-1/2}\int_0^\infty a^{-1/2}e^{-a-y^2/(4a)}\, da\)
after differentiating the exponential in \(y\) to obtain
\(e^{-y}=y(2\sqrt\pi)^{-1}\int_0^\infty a^{-3/2}e^{-a-y^2/(4a)}da\).
Integration in \(y^2-z^2\) gives (2) including \(s=0\).

Consequently \(x^3 C(\sqrt x)\) is completely monotone for \(x>0\), with limit \(240\pi\,\rho(\{0\})\) at infinity. All differentiations are dominated at half the chosen positive \(x\). In particular for \(t\ge t_*>0\),
\[
 C(t)\le C(t_*) (t_*/t)^6 .
\]
This constant is uniform over characters after replacing \(C(t_*)\) by the maximum of the uncentered separated correlation, finite by continuity on the compact phase space. For \(0<u\le1/t_*\), the mass of the positive spectral interval \((0,u]\) is at most \(e\, C(t_*) (t_*u)^6\) since the damping at \(1/u\) is at least \(e^{-1}\) there. For \(t\ge 2t_*\), \(\tau>0\),
\[
 0\le C(t)-C(t+\tau)\le \frac{2\tau}{et} C(t/2)
 \le \frac{128\tau}{e} C(t_*)t_*^6 t^{-7}.
\]
The first inequality on the right uses \(1-e^{-\tau E}\le\tau E\). This gives a physical power bound on precisely the time difference in [the Wilson target](stress.md#the-actual-wilson-target), after both limits. It supplies no uniform estimate on the finite regulators.

**Sharpness.** Add \(c(\partial_a\partial_b-\eta_{ab}\Box)\phi\), \(c\ne0\), to the canonical stress of a free massless scalar. The linear improvement is conserved identically. Its time-row spatial integrals are boundary terms, so by locality it contributes zero to compactly tested translation commutators. The linear and quadratic vacuum vectors are orthogonal. The linear contribution to \(C(t)\) is a positive multiple of \(t^{-6}\) from the null shell and the quadratic one is \(3/(2\pi^4t^8)\) by [Wick contraction](finite-stress.md#an-explicit-five-species-certificate). A fixed improvement coefficient can carry dimension. We use this example for the general axioms, without attributing a dimension-one field to pure Yang–Mills. Even setting that coefficient to zero leaves a gapless theory.

**Strictness.** A nontrivial covered phase with the local generators cannot have only null weight. In that case each spatial curl \(\partial_i T_{0j}-\partial_j T_{0i}\) kills the vacuum by the null tensor structure. It is zero as a local field by the vacuum separation argument in the [review](../reviews/stress-power.md). Smearing it against \(x^i f(t)c(\mathbf x)\), \(i\ne j\), recovers the \(j\)-th momentum charge up to sign and spatial boundary terms, which commute with every fixed local word for sufficiently large cutoff. Thus spatial translations would act trivially on the cyclic algebra, hence everywhere. Covariance under boosts makes time translations trivial too. Uniqueness of the vacuum would force a one-dimensional Hilbert space. Equation (2) therefore decreases strictly in any nontrivial covered phase. This qualitative statement is consistent with the sharp asymptotic power above.
