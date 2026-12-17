# A Wilson pressure bound from four time slices, and a failure of local tests

Independent research note, 16 December 2026. This concerns obligations I and R on the Yang–Mills branch, with the earlier reviews and stress reduction read through local revision c3a4ebedc3ff5d6259bd3c7b6b75ddbb35685de8. **No positive Wilson threshold is established.** The estimates and counterexample below are original calculations for review. I have neither independently verified the continuum construction nor formalized the arguments.

## Result and scope

Consider **two disjoint sources** in the actual Wilson integral. Use a difference of two translates of a local energy density for the first source. The following gives a sufficient estimate on *unmarked* conditional laws. All distances and all couplings in the tests are specified before measuring the response.

* On a time interval of three spacings \(\ell\), condition on both spatial end slices. Measure the covariance of arbitrary bounded functions on the two interior slices relative to their standard deviations. The target coefficient is \(0<c<1/2\). Permit an additive error averaged over the **actual thermal endpoint pair**, including the complementary arc.
* An additional condition prevents a local signal from being frozen under these conditional updates. A sufficient test uses successively longer bridges, with any fixed coefficient \(c_*<1\), even \(0.99\). A polynomially small additive error suffices. Only this second test involves a growing sequence of widths. A version only on the evolved source is given below.
* The result is a pressure response bound with physical exponent
  \[
        m_\ell=\ell^{-1}\operatorname{arcosh}(1/(2c)).
  \]
  This constant is sharp for the underlying one-dimensional bridge estimate. An exact finite-volume inequality including defects is (8). It has no volume-dependent prefactor on the propagating term. The spatial section of each slab is the full spatial torus. The test still needs growing transverse size.
* With the bounded grid approximation of the stress on the same witnesses, this gives the threshold \(m_\ell\) in that channel in every character, hence \(m_\ell/2\) for the full physical generator under the [local charge result](../proofs/stress.md). The argument admits multiple phases. It uses no estimate on the number of low thermal levels.
* There is a genuine obstruction to dropping the extra condition. In §6 a sequence with strictly positive kernels and positive semidefinite transfer passes the additive-error test at **every fixed bridge length**, with errors smaller than every inverse power of the period. A fixed bounded observable nevertheless has a gapless limiting two-point measure. Small errors can mean that a typical bridge is almost determined by its endpoints. This is quite different from a high-temperature product law.

### Source hypotheses and prior art

Use one faithful unitary matrix representation of dimension \(d\) of one of the admitted compact groups with nonabelian simple Lie algebra. Fix one run and one extracted hierarchy, with its matching data if required. Take the physical time coordinate last. Its unit is fixed by the run independently of the desired gap. Use product probability Haar on the isotropic \(n^4\) torus, plaquette price \(s(U)=1-\operatorname{ReTr}(U)/d\) counted once for each unoriented plaquette, weight \(\exp(-\beta_{N,p}\sum s)\), \(a=1/D_N\), \(L=L_p\), \(n=LD_N\), \(\beta_{N,p}/\log(1/a)\to 2b_0>0\) uniformly in \(p\). First remove the mesh at each fixed sufficiently large period, then take the specified period subsequence to infinity. Small errors mean that the outer limit of the inner absolute limsup is zero, also for scaled errors. All final fixed-distance moments refer to these ordered limits.

* I checked the local [November 4 Lean sources](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) at c1bb5a5566b2bad9d593980d470439f815895317 (Apache 2.0 with notices). In that tree see YangMills/CutoffTrajectory.lean, lines 30–39, LatticeFields.lean, lines 49–84, CorrelationHierarchy.lean, lines 12–22 and 117–134, FiniteVolume.lean, the stress laws and VacuumReconstruction.lean, lines 35–65. The time-time Minkowski coefficient is \( -(-i)^2=+1\). Reflection conjugates and inverts reversed time links. Work in the field-generated gauge-invariant vacuum representation in each character.
* I checked the [November 15 manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf) at 6ca21d98b4022263fd7f2a3de5b5913b8495ee02, SHA-256 1b010c933d7fa42ac693b6f3fba27ff1a7b9e32564d811ba5f66e10c814fac24. No separate redistribution license found. In particular see §§22.2, 31–33. I use the reported grid approximation with its precise needed form stated below.
* Close prior art is [Bhattacharjee et al., 12 November 2026, v1, Theorem D, §11, Appendices G–H](https://doi.org/10.20944/preprints202611.1282.v1) ([text](https://www.preprints.org/frontend/manuscript/f5ec9c0398989d6c25ecffc9a0840fa0/download_pub)), a CC BY 4.0 preprint. Their conditional maximal-correlation threshold \(1/2\), obstruction from a massless Gaussian, uniform-boundary question and connection to overlapping updates substantially predate this calculation. See also [the local variance test](lattice-frontier.md#3-a-local-block-variance-criterion-with-a-quadratic-cutoff-allowance), [the cyclic transfer calculation](internal-infrared.md) and [the bounded approximation and chord argument](construction-frontier.md). I use a path of full spatial sections, a weak covariance inequality with endpoint-averaged error, a separate test for the nearly invariant part, and the explicit Green function of that path. I know no derivation of the required inequalities in the isotropic weak-coupling limit. No priority claim is intended.

## 1. Which pressure and what the RG localizes

For two real bounded cylinders \(F,G\), define the dimensionless integrated pressure response
\[
 \mathcal P(F,G)=\left.\partial_u\partial_v
   \log\int \exp[-\beta\textstyle\sum s+uF+vG]\,dU\right|_{u=v=0}
   =\operatorname{Cov}(F,G).
 \tag{1}
\]
There is no division by the four-volume. If using pressure per unit volume, restore that factor. Ordinary local metric variations with disjoint dependence regions have no mixed variation of the microscopic action. For a linear source (1) this is automatic. A difference \(F=B-\tau_b B\) of identical translated cylinders has mean zero. The other source can be its reflected translate. Multiplication by constant powers of a fixed length simply fixes the source units. In particular the field of engineering weight four is in physical units, including the normalization of its microscopic representatives. I do **not** identify a bare time-minus-space plaquette score with the translation-normalized tensor. Corollary 31.1 identifies a conserved line with a possible scalar and the flux argument fixes normalization. A bare anisotropy substitution would need its own matching and trace analysis.

For clarity consider a positive normalized blocking kernel and its output \(V\) under the unperturbed law. The exact blocked log-density relative to its vacuum law has source part \(K_V(u,v)=\log E[e^{uF+vG}\mid V]\). If \(f_V,g_V,k_V\) are its two first derivatives and mixed derivative at zero, then
\[
             \mathcal P(F,G)=E k_V+\operatorname{Cov}(f_V,g_V).
 \tag{2}
\]
The same identity iterates by the tower rule. The actual representation in (22.7), pp. 250–253, retains a masked exponential **and** a sum over compatible forced components. Its mixed norm (22.8) charges supports joining anchors, with output separation and radius hypotheses (22.9)–(22.13). In the Lean tree [WilsonPhysicalHistoryKioskRough.separated](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Integration/WilsonPhysicalHistoryKioskRough.lean#L54-L71) gives exponential decay of the paid occupied coefficient of a specified logarithm. Dividing a forced-component sum by the vacuum density and then taking the logarithm needs justification. I do not assume a bound on \(k_V\) from the regular part alone. Even a perfect bound \(k_V=0\) on every eliminated level leaves the covariance of the last two singleton scores.

A direct control is to retain a lattice Gaussian field \(\phi\) on a four-dimensional torus with a small positive mass tending to zero after infinite volume, and attach independent centered Gaussian noise at each site. Use two disjoint scores equal to the local quadratic energy of \(\phi\) plus independent noise. Quadratic scores have exponential moments near zero at every fixed finite Gaussian regulator. Integrating out the noise makes \(k_V=0\) exactly at every such step. In the infinite-volume massless free scalar the canonical normal-ordered \(T_{00}\) has two-particle weight at arbitrarily small nonzero total energy, as is clear from its creation coefficient \(-|p||q|-p\cdot q\) for parallel nonzero small momenta. This tests the proposed inference from eliminated coefficients, without claiming that a Gaussian model meets the nonabelian construction hypotheses. The following argument keeps the entire vacuum measure in the pressure calculation.

## 2. Four-slice quantities

Denote the unnormalized spatial transfer by \(T\) and the kernel of \(T^r\) by \(K_r(x,y)\) on \(X=G^{3n^3}\) with product Haar \(dx\). For one step use the spatial potential \(V_s(x)\) and temporal plaquette sum \(S(x,y;u)\) with temporal threads \(u\). Thus
\[
 K_1(x,y)=e^{-\beta(V_s(x)+V_s(y))/2}\int e^{-\beta S(x,y;u)}du,\qquad Z=\operatorname{Tr}T^n.
\]
See YM/Slice/Hamilton.lean, lines 97–137, Positive.lean, lines 54–91, and Sequence.lean, lines 155–160. These give the calendar factorization, positivity and reflection. The real kernel is continuous, symmetric and strictly positive. Positive semidefiniteness as an operator follows from Gram positivity by approximation. Compactness gives Hilbert–Schmidt kernels and the trace formula follows by splitting the cycle into two kernel chains. The bridge law is the ordinary Wilson conditional law. There is no row-normalization assumption on \(T\).

Choose the half-period interval \(I=[-n/4,n/4]\) in lattice steps. The divisibility by four is part of the trajectory. Partition it by seams \(s_0<\cdots<s_M\) with \(M\sim L/(2\ell)\), \(\max_i |a(s_{i+1}-s_i)-\ell|\to0\) in ordered error. For example round \(L/(2\ell)\) to an even integer, then round equal subdivisions to mesh sites. A seam variable is the **entire spatial configuration** there. The open interval between two seams contains all intermediate spatial slices and all temporal links joining the endpoints, leaving both spatial endpoints fixed. Disjoint open intervals touching only at a fixed seam have conditionally independent interiors given the other variables.

For any four ordered seams \(s_u<s_i<s_j<s_v\), write \(r=s_i-s_u,\ t=s_j-s_i,\ w=s_v-s_j,\ H=r+t+w\). The outer pair law \(\lambda\) and conditional inner pair \(\pi_{xy}\) are
\[
 \lambda(dx\,dy)=Z^{-1}K_H(x,y)K_{n-H}(y,x)\,dx\,dy,\qquad
 \pi_{xy}(dz\,dz')=\frac{K_r(x,z)K_t(z,z')K_w(z',y)}
                             {K_H(x,y)}\,dz\,dz' .
 \tag{3}
\]
Only powers of the **same** transfer enter. For \(0\le q<1\) let
\[
 d_q(x,y)=\sup_{|h|,|k|\le1}
 \big\{|\operatorname{Cov}_{\pi_{xy}}(h(z),k(z'))|
       -q\,\sigma_{\pi_{xy}}(h)\sigma_{\pi_{xy}}(k)\big\},\qquad
 \delta_q(u,i,j,v)=\int d_q\,d\lambda .
 \tag{4}
\]
Use real tests and ordinary standard deviations. The supremum is nonnegative and at most one. Countably many continuous tests suffice by bounded approximation in the two marginal \(L^2\) spaces and uniform separability, so there is no measurable-selection issue. Gauge averaging at each intermediate slice keeps the covariance and can only lower the variances, by the independent end repaints of \(K_r\). Thus gauge-invariant tests suffice. In particular these suprema do not ask about charged open strings in a fixed gauge.

Both terms in (4) are pressure derivatives on a pinned bridge. At a fixed regulator one can upper bound them rigorously by a finite table plus a uniform error. If a joint law is replaced within total variation \(\epsilon=\sup_A|\mu(A)-\nu(A)|\), covariance and variances for unit-bounded tests change by at most \(6\epsilon\). Hence \(d_q\) changes by at most \(6\epsilon+2q\sqrt{6\epsilon}\). For product cells carrying a constant density against product Haar, replace each test by its cell mean, preserving the covariance and lowering the variances. This leaves a maximization over two finite cubes, amenable to upper bounds by interval subdivision. Uniform continuity and strict positivity at fixed \(n,\beta\) permit step approximations to (3), including the outer integration. These statements give a finite check in principle. They give no useful complexity bound or control of the continuum tail.

Two observations make (4) useful. First, a conditional maximal correlation at most \(q\) except for outer pairs of probability \(\epsilon\) gives \(\delta_q\le\epsilon\). Inside a bridge, exceptional events of small probability can also be discounted. Essential suprema over all boundaries do not have this feature. Second, the same defect bounds functions of the **full left and right end segments** \([s_u,s_i]\) and \([s_j,s_v]\) with arbitrary fixed exterior data. Conditional on the two inner seam variables their random parts are independent, each depending in law only on its own inner seam and fixed outer endpoint. Replacing by their respective conditional means preserves covariance and lowers variance. This observation is used twice below.

### A positive integral test with no optimization over functions

Here is a stronger but scalar alternative to (4). It can help distinguish a volume cost from a genuine failure of the correlation bound. Let \(p_x(z),p'_y(z')\) denote the two marginal densities in (3), suppressing the other endpoint, and let \(\pi_{xy}(z,z')\) denote the joint density. Define the operator on Haar \(L^2\) with kernel
\[
 M_{xy}(z,z')=\frac{\pi_{xy}(z,z')}{\sqrt{p_x(z)p'_y(z')}}
 =K_t(z,z')\sqrt{\frac{K_r(x,z)K_w(z',y)}
                      {K_{t+w}(z,y)K_{r+t}(x,z')}} .
\]
It maps \(\sqrt{p'_y}\) to \(\sqrt{p_x}\), its adjoint reverses this, and the norm on the orthogonal complements is the maximal correlation \(\rho_{xy}\) by conjugating conditional expectation with the two square-root densities. Compactness and strictly positive continuous finite-regulator kernels make it Hilbert–Schmidt. For a positive integer \(h\), form the conditional cycle integral
\[
 \begin{split}
 R_h(x,y)&=\int\prod_{\nu=1}^{h}
      M_{xy}(z_\nu,z'_\nu)M_{xy}(z_{\nu+1},z'_\nu)\,
            \prod_{\nu=1}^{h} dz_\nu dz'_\nu,\qquad z_{h+1}=z_1 ,\\
 R_h-1&=\operatorname{Tr}[(M_{xy}M_{xy}^*)^h]-1
       =\sum_{\alpha\ge2}\sigma_\alpha^{2h}\ge \rho_{xy}^{2h}.
 \end{split}
\]
Here \(\sigma_\alpha\) are descending singular values starting with the unit singular value. All factors in the integral are positive. The horizontal bridge normalization \(K_H(x,y)\) cancels in each factor. For \(0<q<1\),
\[
 \delta_q\le\int\!\min\{1,\ q^{-2h}[R_h(x,y)-1]\}\,\lambda(dx\,dy).
 \tag{4a}
\]
Indeed \(d_q=0\) when \(\rho_{xy}\le q\), and the integrand is one otherwise. One may tighten the integrand to \(\min\{1,[(R_h-1)^{1/(2h)}-q]_+\}\). Keeping the clipping **inside** the endpoint integral is important for rare, strongly pinned boundaries. Each test in the tree can choose its own \(h\). The cost is a relative precision near the constant one. A bound on the extensive part of \(\log R_h\) does not suffice.

An explicit product check explains the role of \(h\). For \(D\) independent identical binary pairs with one nonconstant singular value \(0<\rho<q\), the exact conditional maximal correlation remains \(\rho\) by the tensor-product singular basis. Yet \(R_h=(1+\rho^{2h})^D\). A fixed replica number therefore loses the test as \(D\) grows. If \(D\le M^b\) and \(h=\lceil C\log M\rceil\), then \(D\rho^{2h}\le1\) eventually for sufficiently large \(C\) and
\(q^{-2h}(R_h-1)\le2M^{b-2C\log(q/\rho)}\).
Thus logarithmic growth in the number of replicas can pay for any prescribed polynomial loss in this example. This is a diagnostic for possible proofs of (4a), with no assertion that Wilson conditional spectra factor or that their effective multiplicity stays finite under mesh removal.

## 3. A finite inequality for the pressure response

For an interval of seam indices \(J=[u,v]\), let \(P_J\) average its open interior conditional on the exterior, and put \(D_J(f)=\|(1-P_J)f\|_2^2\) in the actual Euclidean torus law. Let \(P_i=P_{[i-1,i+1]}\), \(Q_i=1-P_i\) for \(1\le i<M\). The \(P_i\) are orthogonal projections, commuting for \(|i-j|\ge2\). This includes distance two because the shared spatial seam is held fixed. All statements here are for real \(|f|,|g|\le1\). Write \(S_f\) for any set of indices outside which \(Q_i f=0\), and similarly for \(S_g\).

Let \(\delta\) be the maximum of (4) for every consecutive quadruple with \(q=c<1/2\) and the extra quadruples described below with \(q=c_*<1\). Take \(c>0\). Individual defects can be retained in the proof. The one number simplifies the display.

### 3.1. One update

On adjacent sites the following estimate holds.
\[
            \|Q_i P_j f\|_2\le\|Q_i f\|_2+c\|Q_j f\|_2+\sqrt{\delta}/c,
             \qquad |i-j|=1 .
 \tag{5}
\]
Condition on the exterior of the union of the two updates. In this bridge \(P=P_i,R=P_j\) keep opposite end segments. Set \(h=Rf\), \(A=RPR\) on the range of \(R\), a positive contraction. In each fibre \(h\) and \(Ph\) are bounded by one. Their covariance is \(\operatorname{Var}(Ph)\). By (4) and the segment observation, \(x^2\le cxy+d_c\) where \(x=\sigma(Ph)\), \(y=\sigma(h)\). Consequently \(x^2\le c^2 y^2+2d_c\). On constants \(A=1\), and on the centered vector this last estimate bounds the quadratic form of \(A-c^2\). Since
\[
 (1-A)(A-c^2)=(1-c^2)(A-c^2)-(A-c^2)^2 ,
\]
integration over the exterior yields
\[
       \|(1-R)Ph\|_2^2\le c^2\|(1-P)h\|_2^2+2\delta .
\]
Indeed the two squares are the quadratic forms of \(A-A^2\) and \(1-A\) on \(h\). For \(z=(1-P)h\), write
\(\|z\|^2=\langle z,(1-P)f\rangle-\langle(1-R)z,(1-R)f\rangle\).
Putting \(X=\|z\|,\ U=\|(1-P)f\|,\ V=\|(1-R)f\|\) gives \(X^2\le X(U+cV)+\sqrt{2\delta}V\). This last bound **alone** loses accuracy at small \(X\). To retain an additive error of order \(\sqrt\delta\), use the following refinement.

If \(X\le cV\), (5) already holds. Otherwise use the unexpanded square root. For \(X>cV\),
\[
 X^2\le XU+\sqrt{c^2 X^2+2\delta}\,V
       \le X(U+cV)+\delta V/(cX)\le X(U+cV)+\delta/c^2 .
\]
Taking the positive quadratic root proves (5). No division by a vanishing conditional variance occurs.

### 3.2. A test against freezing

Start with the whole interval \([0,M]\). At each node \([u,v]\) of length \(m=v-u\ge3\), put \(i=u+\lfloor m/3\rfloor,\ j=v-\lfloor m/3\rfloor\). Test (4) on this quadruple with \(q=c_*\). Use children \([u,j]\) and \([i,v]\), stopping at length two. If \(d_M\) is the maximum depth, then \(d_M=O(\log M)\) since child lengths are \(\lceil2m/3\rceil\). Put \(K=2/(1-c_*)\), \(A_M=K^{d_M}\). For every unit-bounded \(h\),
\[
 D_{[0,M]}(h)\le A_M \left(\max_{1\le i<M}\|Q_i h\|_2^2+2\delta\right).
 \tag{6}
\]
To see this, fix the exterior of a parent. Center \(h\) there, with conditional variance \(V\). Its two conditional expectations onto the end segments kept by the child projections have squared norms summing to \(E\). Apply (4) to the uncentered conditional expectations, which are bounded by one. Cauchy–Schwarz with their centered sum gives \(E^2\le V[(1+c_*)E+2d_{c_*}]\), so \(E\le(1+c_*)V+2d_{c_*}/(1+c_*)\) by the quadratic formula, also if \(V=0\). The sum of child conditional variances averaged in this bridge is \(2V-E\). Integrating over the exterior gives
\[
  (1-c_*)D_{[u,v]}(h)\le D_{[u,j]}(h)+D_{[i,v]}(h)+2\delta .
\]
The maximum recurrence \(b_{r+1}\le K(b_r+\delta)\) proves (6) as \(K\ge2\). The estimate can have a large polynomial loss. There is no uniform Poincaré hypothesis here.

### 3.3. Propagating the response

Start with \(f_0=f\). In each layer apply simultaneously all \(P_i\) of one parity to obtain \(f_t\), alternating the parities. End slices of the whole half remain fixed. Let \(d_t(i)=\|Q_i f_{t-1}\|_2\) on the parity updated at layer \(t\), zero elsewhere, \(d_0=0\). For \(B\) the adjacency matrix of the path \(1,\ldots,M-1\), put \(r_0=2c<1,\ e=2\sqrt\delta/c\). Then
\[
 d_t\le b_t+c B d_{t-1}+e\mathbf1,\qquad
 \sum_{t\ge1} b_t\le \mathbf1_{S_f},\quad b_t=0\quad(t>2).
 \tag{7}
\]
At its first update a site may have its original gradient, at most one. At later updates it had zero gradient just after its preceding update. In the intervening layer only its two neighbors can increase its gradient. Order these last in that layer, using commutation, and apply (5) consecutively. Each neighbor's own gradient just before it acts is bounded by its pre-layer gradient since the other projections in its layer commute with it. All iterates remain bounded by one. This proves (7), including the endpoints.

For \(J\ge2\) layers the final maximum gradient is at most \(r_0^{J-2}+e/(1-r_0)\). Indeed \(d_2\le1\), and after layer \(J\) only the next parity can have nonzero gradients, bounded by \(d_{J+1}\). The sum up to layer \(J\) is entrywise bounded by
\[
        (1-cB)^{-1}\mathbf1_{S_f}+Je(1-r_0)^{-1}\mathbf1 .
\]
The inverse is bounded entrywise by the corresponding infinite-line walk sum
\[
 \mathcal G_c(i,j)=\frac{\exp(-\alpha |i-j|)}{\sqrt{1-4c^2}},\qquad
                 \alpha=\operatorname{arcosh}(1/(2c)).
\]
The Neumann expansion counts walks with nonnegative weights. The displayed formula solves the line recurrence away from the pole and has the unit jump at the pole. Its row sum is \(1/(1-2c)\).

At an individual update the decrease of the pairing with \(g\) is \(\langle Q_i f_{\rm before},Q_i g\rangle\). Sum these pairings, bounding in absolute value before summation. The same within-layer commutation gives the bound \(d_t(i)\|Q_i g\|\) per update. For the residual term note \(P_{[0,M]} f_J=P_{[0,M]}f\) by the tower rule. Equations (6)–(7) prove the promised finite-volume inequality
\[
\begin{split}
 \left|E[fg]-E[(P_{[0,M]} f)g]\right|
 &\le \sum_{i\in S_g,\ j\in S_f}\mathcal G_c(i,j)
       +\frac{|S_g|Je}{1-r_0}\\
 &\quad+\sqrt{A_M\left[\left(r_0^{J-2}+\frac{e}{1-r_0}\right)^2+2\delta\right]} .
\end{split}
 \tag{8}
\]
The subtracted term is the only one in which information fixed by the outside of the whole half can survive. The propagation part involved no transfer eigenvalue, global stochastic gap, infinite-volume boundary condition or time-continuum approximation. The walk variable counts successive conditional updates. Its conversion to physical distance uses the seam positions.

**Sufficient ordered estimates.** It suffices that \(A_M\delta\to0\) for the short and tree tests. Indeed take \(J=\lceil C\log M\rceil\) with \(C\) large enough that \(\sqrt{A_M}r_0^{J-2}\to0\). Then \(J\sqrt\delta\to0\) as well, since the depth grows at least logarithmically. For example \(c_*=3/4\) gives \(A_M=O(M^{\log 8/\log(3/2)})\), using \(\lceil 2m/3\rceil-2\le(2/3)(m-2)\), so \(\delta=o(M^{-6})\) is ample. This decay of a *defect* is required in the outer limit. Conditional covariances on the long bridges may remain order one.

**Source-only replacement.** Without the tree, replace the last term of (8) by \(\sqrt{D_{[0,M]}(f_J)}\), and use only the short-bridge defect in \(e\). It suffices that for some \(J\to\infty\), \(J\sqrt{\delta_{\rm short}}\to0\) and \(D_{[0,M]}(f_J)\to0\) on each fixed bounded approximation. This is a qualitative resampling test on one source. No exponential rate is required in it. The variance is half the mean squared difference between two independent interiors at shared outer seams. If the short defect is identically zero at finite cutoff, one can take \(J\to\infty\) there without a further hypothesis. In that case the fixed-volume bridge density is bounded above and below by positive multiples of product Haar. Product-measure variance tensorization on the disjoint groups of links assigned to covering updates, followed by comparison of densities, bounds \(D_{[0,M]}\) by a finite regulator-dependent multiple of \(\sum_i\|Q_i h\|^2\). For this comparison assign each interior link to any update containing it. The product inequality follows by revealing the groups successively and Jensen's inequality. Conditional variance integrated over the outside of each update is the squared distance to functions of that outside, so the density comparison applies also after minimizing. Only in the exact case can the uncontrolled comparison constant be absorbed by taking arbitrarily many layers. With additive defects this argument would be invalid.

## 4. Removing the outside term in physical time

This step is special to the antipodal choice of seams and a time difference of sources. Let \(F=B_0-\tau_b B_0\), where \(b>0\) is a fixed integer in physical units, \(k=bD_N\) in steps. The support of \(B_0\) stays within a fixed time distance of zero, \(\|B_0\|_\infty\le C_B\), and the translated slab is a copy in the same Wilson law. Denote its insertion kernel on a slab of width \(w\) by \(D\), including the endpoint half weights. The empty left and right gaps of the original placement in \(I\) are \(l,r\) in steps, so \(l+w+r=n/2\), with \(l,r=n/4+O(D_N)\). By the complementary bridge in (3),
\[
 \|P_{[0,M]}F\|_2^2
 =\frac{\|T^l D T^r-T^{l+k}D T^{r-k}\|_{\rm HS}^2}{Z}.
 \tag{9}
\]
Indeed the conditional mean divides the numerator kernel by \(K_{n/2}\), and the outer joint density is exactly \(K_{n/2}^2/Z\). Both factors of the denominator cancel. No minimum of \(K_{n/2}\) needs to be estimated.

For \(R=\lfloor n/8\rfloor\), eventually \(l-R,r-R>0\), \(k<R\). In an eigenpair with positive eigenvalues let \(z=\lambda_i/\lambda_j\). The absolute difference multiplier on the original \(ij\) coefficient is \(|1-z^k|\le(k/R)(z^R+z^{-R})\), by convexity of \(v\mapsto z^v\) for \(z\ge1\) and inversion for \(z<1\). Null eigenvalues drop out. The two kernels shifted by \(\pm R\) have Hilbert–Schmidt norms at most \(C_B\sqrt Z\), since each is bounded pointwise by \(C_B K_{n/2}\). Thus
\[
              \|P_{[0,M]}F\|_2\le 2C_B k/R=O(C_B b/L).
 \tag{10}
\]
This is a cutoff-uniform bound on the conditional response against **every** unit \(L^2\) observable outside the half. It requires no dynamical mixing estimate. It alone gives only polynomial control. The two-disjoint-source bound follows by applying (8) to \(F/(2C_B)\) and a similarly bounded \(G\), using \(EF=0\). At any fixed large physical separation \(s\), the sets of update indices meeting the two fixed-size supports have bounded cardinality and their distance is at least \(s/\ell-O(1)\) in the ordered limit. Therefore under the bridge tests,
\[
     \limsup_{\rm ordered}|\mathcal P(F,G)|\le C_{B,G,\ell,c}\exp(-m_\ell s),
 \qquad m_\ell=\alpha/\ell .
 \tag{11}
\]
The constant works for all translates of a fixed \(G\). There is no limit in \(s\) until the ordered estimate at each fixed \(s\) has been obtained. Equation (10) is unaffected by a mixture of different vacuum expectations.


## 5. Passing through the bounded-field approximation

The strong-coupling or fixed-lattice form of (11) is insufficient. The uniformity in \(N,p\) at each fixed approximation level is important.

**Precise approximation input.** Use a token \(O\) for the *uncentered* grade-four Euclidean time-time stress. Translation-invariant scalar terms drop out of the difference. On a fixed sufficiently fine physical grid dividing the unit, require bounded, gauge-invariant, translation-covariant approximants \(B_k\) on the real fine Wilson variables, with sup bound \(C_k\) independent of \(N,p\) on the appropriate tails and support radius tending to zero as \(k\to\infty\). Require vanishing error in the ordered limsup as \(k\to\infty\) on each pair of distinct grid positions used below, including the reflected slot with its true OS action. \(B_k\) may depend on \(N,p\). The regularity of the literal token alone does not imply this statement.

The source is manuscript Lemma 33.1, pp. 336–340, especially the **single-slot replicated-root estimate** on p. 340 preceding the last telescoping argument. For a real reference direction it bounds the root of \(B_k-O\) by \(\epsilon_k\to0\) and of \(O\) by a fixed constant \(C\). The same estimates hold for the actual reflected insertions. Indeed the replicated tiling about the center is preserved by a signed coordinate reflection, and the joint replica integral is unchanged under this reindexing and change of variables, up to conjugation. Expanding two slots and applying the chessboard estimate on their distinct grid cells gives an error at most \(2C\epsilon_k+\epsilon_k^2\). A finite linear combination costs the sum of the absolute coefficients in each slot. In particular real and imaginary reference coordinates can be treated separately, and (11) then extends by bilinearity. A statement comparing two ordinary unreflected copies only in a final scalar inequality would require further justification.

For the corresponding Lean interfaces see YM/Push/GRID_APPROXIMATION/ in the [pinned tree](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Push/GRID_APPROXIMATION). Picture.lean defines PictureAt and Figures.Gives. Candidates.lean, lines 99–180, gives a construction from Supplies. Produce.lean, lines 30–50, gives the common basis interface MixAt and the resulting figures for a real label. Translate.lean, lines 59–72 and 104–109, and Telescope.lean, lines 34–42 and 87–112, implement the root reorientation and product estimate. I have not checked a derivation of every needed MixAt on the specific final matching witness. I therefore list the stated approximation as an input, independently of the new dynamical test. A further extraction that preserves every fixed limiting moment and the estimates suffices.

**Getting rid of \(C_k\).** Write \(W_k\) for the approximant at time \(t_0>0\) on the grid, spatial origin, \(F_k=W_k-\tau_b W_k\), and
\[
 D_{k,j}=E[(\Theta F_k)\,\tau_{2j} F_k],\qquad j=0,1,\ldots .
\]
Here \(\Theta\) includes time reversal and conjugation. The support lies strictly in the positive half relative to the zero-time seam for sufficiently large \(k\). Vacuum and phase constants are removed by the difference. At each fixed \(k,j\), (11) gives an ordered limsup bound \(C'_k e^{-2m_\ell j}\), enlarging \(C'_k\) for bounded separations. Use the true reflection Gram of the translates at finite cutoff, with the other seam at the antipode. Positivity holds by YM/Cells/Certificate.lean, lines 14–24, or by the two independent reflected interiors argument leading to (9). For each fixed integer \(J>j\) the translates fit for all sufficiently large periods, so Cauchy–Schwarz and translation invariance give log convexity and
\[
           D_{k,j}\le D_{k,0}^{1-j/J}D_{k,J}^{j/J}.
\]
Zero endpoints cause no problem by the intermediate inequalities. Let \(D_j\) be the ordered limit for the **literal** token. If the ordered absolute error at each fixed \(j\) is at most \(\epsilon_{k,j}\to0\), take ordered limsups and then \(J\to\infty\) with \(k,j\) fixed to obtain
\[
     D_j\le \epsilon_{k,j}+(D_0+\epsilon_{k,0})e^{-2m_\ell j}.
\]
Finally \(k\to\infty\). No uniform bound on \(C'_k\) is required. In particular one must not send \(k\) to infinity first in (11).

The [cyclic-trace and OS correspondence](internal-infrared.md) and [point-vector argument](../proofs/window.md) give
\[
 D_j=\int d\mu(\chi)\int e^{-2jE}(1-e^{-bE})^2\,d\nu_{\chi,O}(E)
        \le D_0 e^{-2m_\ell j}.
\]
Here \(\nu_{\chi,O}\) is for the physical point vector at height \(t_0\), in the vacuum sector of character \(\chi\). The projection at zero is the full vacuum projection of that sector. A compact interval in \((0,m_\ell)\) with positive averaged mass contradicts the inequality at large \(j\). For an assertion in **all** characters, continuous bumps in \(e^{-E}\) supported in that open band give continuous nonnegative functions of \(\chi\) by polynomial approximation and continuity of fixed separated moments including the zeroth. Full support of \(\mu\) makes every such integral zero everywhere. The stress point-vector to smeared-field and charge deductions in [stress](../proofs/stress.md), with the [independent correspondence checks](stress-integrated.md), then give the threshold and full lower edge claimed above. Nontriviality and a finite upper edge are separate inputs as in [the source review](construction-frontier.md#excited-state-nonvacuity). A decoupled gapless factor omitted from a proposed stress would violate the charge hypothesis on its fields. The bridge tests themselves range over the whole slice.

The same argument with bounded approximations to a total family of grid words would give \(m_\ell\) directly for the full space. It requires approximating every position and its reflected copy with separated cells, using sufficiently fine grids for each finite demand, as well as density in that family. The single-channel implication above needs only the indicated one-field approximation.

## 6. Two checks on the proposed dynamics

### Sharp coefficient in the Gaussian test

For an oscillator of frequency \(\omega>0\) sampled every \(\ell\), the Euclidean kernel is proportional to
\[
 \exp\{-\tfrac{\omega}{2\sinh u}[(x^2+y^2)\cosh u-2xy]\},\qquad u=\omega\ell.
\]
Multiplying three kernels gives the two interior variables, at fixed endpoints, precision proportional to the matrix with diagonal \(2\cosh u\) and off-diagonal \(-1\). Their correlation is \(\rho=(2\cosh u)^{-1}\), independent of the boundary. For a centered normalized Gaussian pair with correlation \(\rho\), the normalized Hermite polynomials of orders \(j,k\) have cross expectation \(\mathbf1_{j=k}\rho^j\), by the joint exponential generating function. Completeness in Gaussian \(L^2\) gives maximal correlation \(|\rho|\), and truncated linear functions approach it. This is the classical [Gaussian maximal-correlation identity](https://www.sciencedirect.com/science/article/pii/S0167715207003689). Thus the exact short test yields \(m_\ell=\omega\). A bounded odd increasing test, for example the sign, has nonzero first Hermite coefficient, and its stationary pairing decays at that exponent. A time difference retains this component. This demonstrates sharpness for the bridge bound.

For a massless Gaussian bridge the coefficient is \(1/2\). For any fixed \(c<1/2\) choose a finite clipping of the linear tests with positive covariance surplus, then divide by the clip height to obtain an allowed test with strictly positive defect. The same lower bound up to a fixed factor holds as \(\omega\downarrow0\), by Gaussian continuity, after recentering and rescaling for each outer pair. This check also works on one soft independent normal mode of a larger Gaussian product. The power bounds from locality, very small mixed UV remainders and good conditional Gaussian kernels on **eliminated** modes do not produce a strict margin for retained soft modes.

### A gapless example passing every fixed-width weak test

This example addresses a different concern. Does the *short averaged test with additive error* already exclude a gapless signal by positivity and the Markov property? No, even if all fixed widths are tested, all entries are strictly positive and the errors decay faster than every inverse power. The example uses a growing spatial state space and one time direction. Its role is to isolate the inference from the special structure of Yang–Mills theory.

Let the periodic time length be \(P\to\infty\) through multiples of four, and set \(r=\lfloor\sqrt P\rfloor\), \(d=2^{r+1}\). We need \(d\) generators on a finite group with no short reduced relation, such that the logarithm of the group order is \(o(P)\). Here is an explicit choice. In \(\mathrm{SL}_2(\mathbb Z)\) put
\[
 A=\begin{pmatrix}1&3\\0&1\end{pmatrix},\quad
 B=\begin{pmatrix}1&0\\3&1\end{pmatrix},\quad
 g_i=A^i B A^{-i}\quad(1\le i\le d).
\]
Powers \(A^k\), \(k\ne0\), send \(|x|\le |y|\) to \(|x|>|y|\) on nonzero column vectors, and \(B^k\) reverse the roles. In a nonempty reduced word in \(g_i^{\pm1}\), group equal successive indices into nonzero powers. Expansion now alternates nonzero \(A\) and \(B\) powers starting and ending with \(A\). Applying the word to \((0,1)\) proves nonidentity. The maximum row-sum norm of all \(g_i^{\pm1}\) is bounded by \(C d^2\) for an absolute \(C\). Choose integer \(q>2(Cd^2)^{\lceil\sqrt r\rceil}\) of this order. Reduction modulo \(q\) preserves nonidentity of every reduced word of length at most \(\lceil\sqrt r\rceil\) because a nonzero entry of its difference from the identity has modulus less than \(q\).

Take the finite state group
\[
 \mathcal X_P=\mathrm{SL}_2(\mathbb Z/q\mathbb Z)\times(\mathbb Z/2)^r .
\]
Its log cardinality is at most \(4\log q+r\log2=O(P^{3/4})\). Attach to \(d/2^{j+1}\) of the generators the flip of bit \(j\), \(1\le j\le r\), with disjoint assignments. The rest have no flip. Use the inverse flip on inverse generators, which is the same flip. Let \(W\) be the symmetric random walk multiplying on the right by any of the \(2d\) signed augmented generators with equal probabilities. Define the transfer
\[
               T=(1-\eta)W^2+\eta U,\qquad \eta=e^{-P^2},
\]
where \(U\) averages uniformly on the whole state group. It is symmetric, positive semidefinite and entrywise positive. Use the loop law normalized by \(\operatorname{Tr}T^P\). Each slot can be drawn as two generator steps or a uniform reset. Every product of powers of \(W\) containing a reset has trace one, while \(\operatorname{Tr}T^P\ge1\). Consequently the probability of any reset is at most \(P\eta\). Conditional on no reset, the starting point is uniform, independent of the \(2P\) iid signed steps conditioned to multiply to identity. This follows by summing the unrestricted path weights with the closing constraint.

Fix any bridge of \(h\) transfer steps, with \(h\) independent of \(P\). With no reset the chance of an adjacent inverse pair at a specified position in the \(2h\)-step word is
\[
 \frac1{2d}\frac{\operatorname{Tr}W^{2P-2}}{\operatorname{Tr}W^{2P}}
 \le \frac{|\mathcal X_P|^{1/P}}{2d}.
\]
The equality deletes the inverse pair. Hölder on the even eigenvalue powers and \(\operatorname{Tr}W^{2P}\ge1\) give the inequality. Outside an event of probability at most \(p_h=P\eta+(2h-1)|\mathcal X_P|^{1/P}/(2d)\), the word in that bridge is reduced. For \(4h\le\lceil\sqrt r\rceil\) there is at most one reduced word of length \(2h\) compatible with the endpoints, by the no-relation property. Thus each interior variable has a prediction from the two endpoints with error probability at most \(p_h\). For every test bounded by one the conditional variance is at most four times the conditional failure probability, by subtracting the value at the prediction. Cauchy–Schwarz gives
\[
                 \delta_0\le 4p_h=o(P^{-A_0})
                     \quad\text{for every fixed } A_0>0 .
\]
The estimate is uniform over the location and choice of inner slices. In particular even the strict three-step target with any \(c>0\) passes. The local conditional variances become tiny because changing the interior is nearly impossible.

To see what survives, take the single bounded signal \(b_P(x)=\sum_{j=1}^r2^{-j}(-1)^{x_j}\) on the bits. This is the truncation of the same absolutely convergent function on infinitely many bits. For every fixed \(k\ge1\) the law of the first \(2k\) signed steps on the no-reset loop approaches the corresponding product law in total variation. In fact the relative entropy of the conditioned full word against iid steps is \(-\log\Pr(\text{product}=1)\le\log|\mathcal X_P|\), using the even trace. It is at least \(\lfloor P/k\rfloor\) times the relative entropy of the first block of \(2k\) steps, by the product reference, entropy subadditivity and cyclic invariance of the identity constraint. Thus the block divergence tends to zero and Pinsker's inequality applies. The reset error also vanishes. The independent uniform starting bits kill cross terms, and each single generator multiplies the \(j\)-th sign on average by \(1-2^{-j}\). Consequently
\[
 \lim_{P\to\infty} E[b_P(X_0)b_P(X_k)]
       =\sum_{j=1}^\infty 4^{-j}(1-2^{-j})^{2k}.
 \tag{12}
\]
All energies \(-2\log(1-2^{-j})\) are positive and tend to zero. Taking a reflected first time difference simply multiplies each mass by \([1-(1-2^{-j})^2]^2>0\), with an additional positive factor for a positive initial height. There is no static phase covariance accounting for (12). The short test, even on every fixed width, has missed a moving signal. Thus the large-interval or evolved-source term in (8) cannot be discarded on the basis of positivity, Markov structure and those weak local estimates. The example makes no such claim against exact uniform conditional maximal-correlation bounds.

## 7. What remains to be estimated in the Wilson theory

For a concrete first target, choose a physical \(\ell\) and compute or bound the short-bridge surplus (4) with the genuine temporal threads integrated over and the outer law (3). One option is to bound the clipped excess of the conditional cycle integrals (4a), retaining both endpoint weights and allowing the replica number to grow. A rigorous upper bound would have to control gauge-invariant fluctuations of the two intermediate spatial layers after conditioning, **including the two remaining singleton responses in (2)**. Arbitrary boundary twists may be weighed by their actual probability. To exploit this relaxation one must also control the unresampled signal, for example by (6) or the source-only test after (8). For the latter, a small sum of local update variances is explicitly insufficient by (12). A bridge estimate confined to finitely many shrinking weak RG levels supplies neither input. The positive result here is the finite inequality and its conditional physical implication. The negative result concerns a proposed shortcut to one of its hypotheses. Both require independent checking before use in the ledger.
