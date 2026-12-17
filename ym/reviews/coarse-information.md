# Information in the original Wilson coarse links

16 December 2026. Independent research review of the proposed line test. I inspected the November construction, the [bounded approximation audit](pressure-audit.md#obtaining-bounded-probes-on-the-published-run), the [earlier information proof](log-period-independent.md) and the [point-word lemma](../proofs/window.md#2-why-the-point-words-see-the-physical-space). The starting ledger included LP and K. This is an analytic argument pending separate review. I did no kernel replay, full construction audit or measurement of Wilson information.

**Conclusion.** For the actual published matching witness, an unbounded set of fixed levels suffices. At any one of those levels the constant may be arbitrarily large. One spatial direction, one fixed open transverse box and one fixed positive time width suffice. With separation $c\log L+o(\log L)$ in reference length units and total information $O_k(L^\alpha)$, $\alpha<1$, the resulting lower bound in every reconstructed phase is
\[
                  \Delta_{\rm phys}\ \ge\ \frac{1-\alpha}{2c\,\ell_0}.       \tag{1}
\]
There is no thermal trace assumption. The information estimate is **open**. A single fixed level gives the estimate on its accessible probes. The published approximation error need not go to zero there. Section 6 gives an exact loss of information even for an actual finite Wilson step, a gapless control for the general implication, and what would repair the single-level argument.

## 1. Law and order of quantifiers

Fix one compact simple group in the admitted faithful unitary representation of dimension $d_{\rm rep}$, time last, $\hbar=c_{\rm light}=1$, and the run's reference length $\ell_0$ before the test. Use the four-torus with physical period $L=P_p$ in these units, $a_i=1/D_i$ and $M=LD_N$ sites per side at the top. Count each based plaquette for $i<j$ once with cost $s(U)=1-\operatorname{ReTr}(U)/d_{\rm rep}$, density proportional to $\exp[-\beta_{Np}\sum s]$ against probability Haar. Use the actual tuned coupling of this very cube. Keep the full positive Wilson transfer, including the gauge projection and all sectors in the ordinary periodic trace. The final Hamiltonian acts in the cyclic gauge-invariant vacuum representation of each character.

The [November Lean pin](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) is `c1bb5a5566b2bad9d593980d470439f815895317`, Apache 2.0 with notices. Paths below start in its `lean/` directory. Fix `E = construction.{0} g hg`, `R = E.paths`, `C = R.family`, $A=C.\mathrm{path}$ and the published matched refinement $p_j$. See `YangMills/WilsonProof/PublishedLattice.lean:11–31`, `Construction.lean:95–103` there, `YM/FullVolume/Cross.lean:30–75` and `YM/Source/Construction.lean:34–48`. In particular `R.makes.wilson` is the selected history and the **first** conjunct of `R.again` supplies the extra bounds on the same family. No newly selected table is used.

Write $\mu^k_{Np}$ for the probability law `YM.OPE.Therm.scene A N p k`. Its density is `(A.rep N p k).eval` divided by the original Wilson partition function, with the complete gas and scalar. Its step from $i+1$ to $i$ uses `A.levels.clock.op i p` and **the finer running** $A.\beta(N,p,i+1)$, starting at $A.\beta(N,p,N)=\beta_{Np}$. The selected history fixes all these numbers. There is no fresh Wilson start, new shooting, exterior conditioning, independent tag resampling per reading or phase projection. Write $P_{Nk}F(U)=\mathbb E[F(V_k)\mid U_N=U]$ for `backTo`, suppressing $p$. Then
\[
             \mu^k_{Np}(F)=\mu^N_{Np}(P_{Nk}F).
\]
This direction matters. `YM/RG/History.lean:155–241` gives `Selected.steps`, `starts`, `partition_eq`. `YM/OPE/Therm/Law.lean:30–69` gives `probability`, `onstage`, `retune`, `enact` and `retro`. The reverse conditional in `YM/Integration/QLocalPhysicalPathKernel.lean` answers a different question.

**Sufficient hypothesis.** In $\mu^k_{Np}$ take the links inside two tubes along the whole first spatial circle, with both endpoints included in the indicated region. Use a common transverse open rectangle and the time intervals $[-w,0]$ and $[T,T+w]$, with $w>0$ fixed. Use any fixed interior margins for the probes. Here $T=T_{kp}\in a_k\mathbb Z$, $T/\log L\to c>0$. Rounding to a coarse step works. For center-to-center separation subtract the fixed width, allowing bounded endpoint rounding. Translations of both tubes together are immaterial. A bound on larger slabs implies this one by restriction. In nats let $I_{Npk}$ be the KL divergence of the joint tube law from the product of its **actual** marginals. It suffices that for unboundedly many fixed $k$,
\[
             \liminf_{j\to\infty}\liminf_{N\to\infty}
                        L^{-\alpha} I_{N p_j k}<\infty .                       \tag{2}
\]
Choose one common good subsequence for the two tubes and all terms of a given test. Period subsequences may depend on $k$ because the literal limits are fixed already. Widths may depend on $k$ if they still contain the required probes. The proof also works with $\log(I_{Npk}/L)\le-2mT+o(T)$ on those ordered tails for a common $m>0$, with rate $m/\ell_0$.

**If information is given only after removing the mesh.** At fixed $k,p$, $N>k$, even one weak cluster law of the two tubes with the required bound suffices. The last kernel is a mixture of translates of products of
\[
      e^{-\beta\kappa s(vQ^{-1})}/Z_{\beta\kappa},\qquad
      \widehat\beta_{k+1}/2\le\beta\le2\widehat\beta_{k+1}.
\]
The band is `History.Conv.band`. The product runs over a fixed finite set of output links. The translates and couplings form a compact parameter set, with common positive lower bound, finite upper bound and uniform continuity in the output variables. Unused links integrate to one. Mixtures retain these bounds even with discontinuous selectors on the input. Arzelà–Ascoli and full Haar support give uniform density convergence along any weakly converging subsequence, also for its marginals. Thus KL converges there, which proves the required inner liminf comparison. No uniformity in $p,k$ or convergence of moving test functions is needed. Weak lower semicontinuity alone would give the wrong direction. A law obtained only after $p\to\infty$ on fixed windows gives no such estimate for these growing arrays.

## 2. What the conditional kernel factors

The [15 November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf) §§7.1, 33, 48 describes the tag law, grid comparison and common schedule. The local PDF has SHA-256 `1b010c933d7fa42ac693b6f3fba27ff1a7b9e32564d811ba5f66e10c814fac24`. I checked the extracted text at lines 1952–2000, 18444–18498, 18628–18687 and 22044–22051. The following more specific statements use `YM/RG/{Patch,Block}.lean` and `YM/Push/GRID_APPROXIMATION/` in the pinned Lean tree.

* Conditional on the input, draw one frame tag per **physical output site**. The small-loop branch uses the unique rooted minimizing frame and uniform unused tag. Else its mass is uniform on eligible axial tags. Each bond connector uses both endpoint frames. Conditional on those tags draw one predictor tag per positive physical bond. The minimizing branch has a uniform unused tag, the other branch uses the smoothing weights. Draw independent Haar-relative noises about the resulting predictors. A reverse traversal inverts the same outcome. Lifted occurrences share the torus variable. No additional independent tree choices enter this forward kernel. Tree gauges and logarithm charts used in calculating a density do not enlarge the observation.
* In `KernelLocal.lean:28–150`, `density_parts` sums the shared site tags outside the product of bond densities. Each unused bond integrates to one, each unused site sums to one. A function on a site set $X$ reads edges with **both** ends in $X$. After integrating its bond variables the only site tags still used are in $X$ (`state_reads`). Thus two disjoint site sets factor given the finer input (`back_factors`). A list of disjoint edge sets sharing sites would be insufficient. `back_local` includes dependence of the likelihoods, eligibility and branch decisions.
* For a native radius $r_i$ at level $i$, enclose the next support in radius $r_{i+1}=B_i r_i+10(J_{i+1}+3) B_i$, $B_i=D_{i+1}/D_i$. `Cone.lean` and `Geometry.lean:98–163` give
\[
 a_i r_i+\operatorname{tail}(i)\le a_k r_k+\operatorname{tail}(k),
 \qquad \operatorname{tail}(i)=30a_i(J_i+5)\longrightarrow0 \quad(i\ge k).
\]
Here the limit refers to the tail term. For a fixed placement grid $a_h$, require $2(a_k r_k+\operatorname{tail}(k))<a_h$. This holds eventually for each fixed $r_k=r$. Odd subdivisions and centered link seams give a separate ancestor cell around each distinct grid anchor throughout $k,\ldots,N$. This is `room_fits`, with no shift of blocking origin.
* [Many.lean:19–54](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Push/GRID_APPROXIMATION/Many.lean#L19-L54) proves `backTo_cells` for an arbitrary finite list of distinct anchors and possibly different interiors. More generally, group overlapping windows **within** one reading by union, expanding every constituent window at every step. If different groups' unions are disjoint at every intervening output level, then
\[
                   P_{Nk}\Big(\prod_i F_i\Big)=\prod_i P_{Nk}F_i .              \tag{3}
\]
Indeed `back_local` enlarges each union as stated and `back_factors` applies to one union against the remaining ones. Induct first over groups and then over steps. This applies to bounded Borel functions of each group's readings, including exponentials. It does not say that the readings are independent in $\mu^k_{Np}$.
* `Iterate.lean:44–73,105–143` gives boundedness, star and signed-affine covariance. Use `backTo_orient` with $h=k$ for **any** coarse-grid translation, embedded into all finer lattices. For signed axes the symmetry acts jointly on the two fields and all tag choices before summing. This proves equivariance of the integral, without requiring a pathwise identity for independently drawn labels. For a moving time shift off the $a_h$ grid use (3) on the two separated groups, keeping each group's internally translated grid. Only the two fixed endpoint tests below need a common $a_h$ grid.

## 3. Retaining the actual coarse functions in the approximation

The existential `Origin.honest` alone forgets their form. The following deduction retains witnesses **inside** its proof. Use `YM/MergeProof/South/` throughout this paragraph. Fix finitely many ordinary-real slots $v$ of grades $d$, choose $h$ above every reference index and fine enough for all disjoint placements, and put $m=$ `Stock.Tabs.chosen` at opening parameter one and grid level $h$. The `tabs` and `scrim` are those of `R.again`. Write $Q_k$ for the stage column bound. In `FinalG.inTime` (lines 48–74) take
\[
 b_k=\|\mathrm{alto}(A,m,d)\|\frac{4(1+Q_k)}{\mathrm{gainChart}(A,k,m)},
 \qquad w_k=\frac{\zeta(d,m)}{2 b_k}.
\]
Here $\mathrm{gainChart}=\exp[(\log D_k-\log D_m)/8]$ by `YM/Bid/Loan.lean:122`. Lines 53–68 give, for **all sufficiently large** $k$,
\[
  \epsilon_{k,v}=\mathrm{stockK}(C,k,d,v)\,
                 \mathrm{stakes}(C,h,m)/w_k\ \le\ \epsilon .
\]
The proof uses slow growth of columns and column logs, and the fixed $m$ cost. Thus intersect the finitely many eventual events, including `room` for the largest radius, with the unbounded set in (2) **before** taking the existential choice on line 69. Fix this common $k$ before $p,N$. Use `Order.full`, `YM/Extraction/Orders.lean:42–51` and `Stock.clear_interior` for eventual placement of the original fields.

For each $N>k,p$ in these tails, `Sand.lean:31–43`, `Lens.lean` and [Dine.lean:48–80](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/MergeProof/South/Dine.lean#L48-L80) supply basis lenses $Y_i$ on the very same $V_k$ and coefficients $v_i'$ such that
\[
  F_{k,v}=\operatorname{Re}\sum_i v_i'Y_i,\quad
  B_{k,v}=P_{Nk}F_{k,v},\quad
  \sum_i|v_i'|\le\mathrm{stockK}(C,k,d,v),\quad
  \|F_{k,v}\|_\infty\le\mathrm{stockK}(C,k,d,v) A_{k,d}.
\]
Indeed `dials` inverts the near-identity columns with coefficient error at most $1/4$ on each axis and uses the factor two in `stockK`. `lens_supply` bounds **the lenses themselves** by $A_{k,d}$ uniformly in $N,p$. The finite linear combination on line 63 of `Dine` is exactly the pullback by linearity. `realityC` takes its real part, which commutes with the kernel. The estimates on the signed difference in `Block.quakes` and `Dine` give the replicated Wilson root $z_h(B_{k,v}-O_v)\le\epsilon_{k,v}$.

Two chart issues matter here. The Lean lens uses the unmasked unit and a **masked** nonunit term on the inspected footprint (`Lens.scopes` and `visible`). Keep the full radius $r_d=\mathrm{stencilRadius}(C,d)+4$ in native $k$ sites, including the tests of the mask. I do not substitute the informal unmasked cylinder for this lens. The chosen columns, coefficient charts and transfer witnesses may depend on $N,p$ but are fixed data before the random configuration is sampled. Keep a single choice at the origin per slot, transport that choice for every occurrence, and reflect the function itself. No equivariance of an arbitrary coordinate selection or another independently fitted reflected lens is needed. Even for a fixed family there is no uniform cap asserted as $k\to\infty$.

Split general complex tokens by ordinary conjugation into two ordinary-real ones, using `YM/Source/Construction.lean:116–125`. Let $W$ be a strictly positive, time-ordered word in those grid slots and $W_k$ its product of coarse lenses, with the complex combinations restored. Then $B=P_{Nk}W_k$ is exactly the product of the individual fine substitutes by (3). This holds separately for every translated or reflected copy. Write $\Theta$ for time reflection at zero, with conjugation and inversion of reversed links. `YangMills/WilsonProof/NativeSupport/IssuedRuns/FinalWilsonData.lean:14–60` identifies the literal time reflection with `starToken`. `Translate.root_oriented` and `YM/Work/B15.lean` preserve the signed-error root under the required orientation and conjugation.

At every fixed reflected pairing, including zero shift, each expanded monomial has distinct cells because one word has strictly negative heights and the other strictly positive heights. Spatial translations leave this true. A preliminary tolerance-one approximation, `Picture.root_sup` and the root triangle inequality bound the literal roots by fixed $c_i$. Then `Telescope.tariff` (lines 34–42) bounds the error per monomial by
\[
                    \prod_i(c_i+\epsilon_i)-\prod_i c_i.                       \tag{4}
\]
Sum over the finite real/imaginary expansion and the four products from the difference pairing. Different summands may share cells. No ordinary one-site $L^2$ error, control of a growing product of singular words, or rate of convergence at a moving separation follows or is needed.

## 4. A line estimate in the latent law

Use a small spatial box containing the origin with $|x_1|<1/4$ and transverse closure inside the tube, translating the transverse origin if necessary. Use heights in a smaller open interval inside $(0,w)$, including room for every link endpoint. Choose a fixed nested-grid $0<b\le1/9$ and take $h$ sufficiently fine that $b\in a_h\mathbb Z$ and all cone margins above hold. Write $R_z$ for *linear* spatial reflection through $x_1=z$, with inverse transport on reversed edges. With $U_x$ the shift of support in direction one, set
\[
 G_k=(1-U_{2b})W_k=F^{(1)}+F^{(2)},\quad
 F^{(1)}=(1-R_0)W_k,\qquad F^{(2)}=(1-R_b)R_0W_k .
\]
Indeed $R_b R_0=U_{2b}$. Each summand is odd about its own center $0$ or $b$. These operations commute with $\Theta$ and with $P_{Nk}$ on the embedded lattices. Denote $G=P_{Nk}G_k$. The auxiliary reflected shapes need no new token interpretation.

Use $n=L/2$ consecutive cells of width **two reference units**, translating both sides by $2j$, $0\le j<n$. By `YM/Lattice/Scale.lean:20–84`, $4\mid L$ and the denominators are nested integers. Thus $n$ is even, with $2D_N$ steps per cell, and the centers and endpoints in either tiling are sites. The radius bound about the relevant center is at most $1/4+b+a_h/2<1$ for sufficiently fine $h$. The terms of one difference may overlap. For each of the two estimates separately the unions for **different** spatial cells are disjoint at every level and fit strictly inside the corresponding fine transfer cells. There is no divisibility premise on any larger fixed spatial support. The restriction to a small box loses no cyclic subspace, as verified below.

**Concentration.** For real $|f_i|\le1$ on the first tube, spatially odd in these cells and satisfying that union condition, put $g_i=P_{Nk}f_i$. Then, for arbitrary real $s_i$,
\[
 \mathbb E_{\mu^k}\exp\sum_i s_i f_i
 \le \mathbb E_{\mu^N}\prod_i(\cosh s_i+g_i\sinh s_i)
 \le \exp\left(\tfrac32\sum_i s_i^2\right).                                     \tag{5}
\]
The first inequality is the nonnegative chord majorant on $[-1,1]$ followed by (3). In particular replacing $e^{s f}$ by $e^{sP f}$ under conditional averaging without a correction would go in the wrong direction.

Here is an independent check of the second inequality. Use the ordinary Wilson transfer along axis one with symmetric slice weights, temporal or rotated threads integrated, normalized or unnormalized consistently. Let $S=T_{\rm axis}^{2D_N}\ge0$ and $A_i$ be its open kernel with insertion $g_i$. Real reversal gives $A_i^*=-A_i$ and $|A_i(x,y)|\le S(x,y)$. Positivity of the operator follows as in the [Wilson seam audit](thermal-wilson-audit.md#1-the-trace-and-the-seam). The even cyclic integral gives $\|A_i\|_n^n=\operatorname{Tr}(A_i^*A_i)^{n/2}\le\operatorname{Tr}S^n=Z$. These finite-volume kernels are Hilbert–Schmidt. For $A^*=-A$ one has
\[
                    \|S+tA\|_n^2\le\|S\|_n^2+2t^2\|A\|_n^2 .
\]
For completeness take $H(t)=\left(\begin{smallmatrix} S&-tA\\ tA&-S\end{smallmatrix}\right)$, unitarily equivalent to the off-diagonal Hermitian dilation of $S+tA$. For orthonormal positive-eigenvalue vectors $(u_i,v_i)$ at $\lambda_i>0$, $v_i=t(\lambda_i+S)^{-1}A u_i$. For $t\ge0$ differentiate the trace polynomial $B^n=\tfrac12\operatorname{Tr}H(t)^n$ with $B=\|S+tA\|_n$. The fixed symmetry interchanging the two coordinates anticommutes with $H,H'$, so the negative eigenvalues contribute the same amount. Consequently
\[
 B^{n-1}B'=\sum_i\lambda_i^{n-1}2\operatorname{Re}\langle v_i,Au_i\rangle
 \le 2t\sum_i\lambda_i^{n-2}\|Au_i\|^2
 \le 2t B^{n-2}\|A\|_n^2 .
\]
Use Hölder and $\sum_i\|Au_i\|^n\le\operatorname{Tr}|A|^n$ by scalar spectral Jensen for the subunit vectors and $\sum_i|u_i\rangle\langle u_i|\le1$. For $n=2$ just use the latter bound. Here $B>0$ since $S\ne0$. Integration and adjunction give the result. This also follows from the sharper [Bhatia–Zhan theorem, (1.8)](https://www.theta.ro/jot/archive/2003-050-001/2003-050-001-003.pdf#page=2). The [parallel odd-line calculation](odd-line.md) supplies another proof. Use $\log\cosh s\le s^2/2$ and $\tanh^2 s\le s^2$ to bound each factor's Schatten $n$ norm by $Z^{1/n} e^{3s^2/2}$. Trace Hölder cancels $Z$ in the periodic expectation, proving (5) with no spare trace.

**Information.** Condition under the product reference on the second tube, with arbitrary real readings $|v_i|\le1$ there. Apply (5) at $s_i=t v_i$. The entropy variational inequality, obtained by Jensen after changing measure, gives
\[
             t\sum_i\mathbb E_{\rm joint} f_i v_i
                     \le I_{Npk}+\tfrac32 nt^2 .
\]
For joint translates all pairings equal $\rho$ by `retune`. Taking $t=\rho/3$ yields $|\rho|\le\sqrt{6I_{Npk}/n}$. It would also suffice to know the information of the corresponding **reading arrays**, each a function of its own tube.

Let $\|W_k\|_\infty\le M_k$ with $M_k\ge1$ fixed at this accuracy. Use the real or imaginary components of $\Theta F^{(l)}$ and $\tau_T G_k$, each divided by $2M_k$, where $\tau$ shifts time. The components of each odd difference obey (5). The two time groups have disjoint cones at the moving separation, including around the complementary arc for large $L$. By (3),
\[
 \begin{split}
 0\le C_G(T)&=\mathbb E_{\mu^N}[(\Theta G)\tau_T G]
             =\mathbb E_{\mu^k}[(\Theta G_k)\tau_T G_k]\\
             &\le16M_k^2\sqrt{6 I_{Npk}/n}
               =16M_k^2\sqrt{12 I_{Npk}/L}.                                  \tag{6}
 \end{split}
\]
The factor counts two odd pieces times two real products in the real part, times $(2M_k)^2$. Reality and positivity come from the fine time transfer. The proof never assumes that the coarse action is reflection positive or that a fine reading is a deterministic function of the realized coarse links.

## 5. Physical passage and coverage

For the *same* fine insertion $G$ on every shift of this cube, pad the positive slab to $r$ steps with fixed bounded physical width. The symmetric time transfer $K$ and its open insertion $D$ give
\[
 C_G(u)=
 \frac{\operatorname{Tr}(D^*K^{uD_N}D K^{M-2r-uD_N})}
      {\operatorname{Tr}K^M},
 \qquad
 C_G(t)\le C_G(0)^{1-t/T}C_G(T)^{t/T}.
\]
Use integer reference times $0<t<T$, and the actual coarse-grid $T$ embedded in the fine lattice. Both arcs fit eventually. The trace expands in nonnegative squared entries times products of powers of nonnegative eigenvalues, so the chord is Hölder, with $K^0=1$ even on null modes. On a good sequence (6) is bounded by $C_k L^{-(1-\alpha)/2}$. Only this endpoint is moving. At $0,t$ choose (4) small enough for absolute pairing error $\delta$. The literal difference pairing has its original limits by `YangMills/FiniteVolume.lean:33–43` and `YangMills/Existence.lean:20–33`. Take arbitrarily fine good meshes at fixed $p$, then the good selected periods, then $\delta\downarrow0$ by choosing finer fixed $k$. With $m_*=(1-\alpha)/(2c)$ this gives
\[
 C_*(t)\le\delta+(C_*(0)+\delta)e^{-m_*t},
 \qquad C_*(t)\le C_*(0)e^{-m_*t}.
\]
The first inequality is for each tolerance and the second is its limit. In particular no uniform control of $\log M_k$ across levels is needed. The factor two in (1) is the square root in (6). The information is tested at $c\log L$ itself, unlike the earlier estimate deduced from a trace at twice the gap between slabs.

In every character $\chi$, the [sesquilinear point-word argument](log-period-audit.md#actual-substitutes-and-the-physical-hilbert-spaces) identifies the pairing with the heat form on $g_\chi=(1-U_{2b})v_{\chi,W}$. The literal $C_*$ averages these positive forms over the full-support phase law. Each nonnegative continuous bump in $x=e^{-E}$ supported inside $(e^{-m_*},1)$ has zero averaged integral by the exponential bound on the integer moments. Its phase integral is continuous by polynomial approximation, using the continuous zeroth moment and the separated correlations for all the others. Full support gives zero in **each** phase. Exhaustion yields $1_{(0,m_*)}(H_\chi)g_\chi=0$. This kills static phase means without a mixing assumption on the phase law. See `YangMills/CorrelationHierarchy.lean:117–144` and `VacuumReconstruction.lean:92–153`.

**Why a single small open box works.** This strengthens the spatial coverage in the [word lemma](../proofs/window.md#2-why-the-point-words-see-the-physical-space). Use all lengths, all labels and a dense union of nested grids inside that box and the time interval. Suppose $\xi$ is orthogonal to these point words. Norm continuity and holomorphic uniqueness in the ordered times, exactly as in the word lemma, imply orthogonality for arbitrary real times and strictly ordered positive imaginary heights at those spatial points. Integrate against tensor tests with compact smooth time-frequency support and spatial supports in the box. The invertible imaginary-time multiplier on those tests shows orthogonality to the corresponding Minkowski smeared words.

For clarity, the spatial extension here follows from W0–W2, without assuming complex spatial differentiability in the published wave. For the scalar word distribution with bra $\xi$ the suffix sums of the joint Fourier momenta belong to the forward cone up to overall Fourier sign. To verify this, translate precisely the suffix starting at slot $j$ by a common spacetime vector. For a bra in the common domain, move the adjoints of the prefix to that bra. The result is a matrix coefficient of the translation applied to the suffix vector, since labels are translation-invariant and the vacuum is invariant. Its Fourier support is in the cone. Smearing this translation by any Schwartz function whose transform misses the cone gives zero for every tensor test. The joint support assertion follows by tensor density and localization in the suffix sum variable. Arbitrary bras follow by norm approximation since the norm squared of a smeared word is controlled by the joined tempered distribution. Equivalently first extend the vector-valued tensor map by the bound from that joined distribution on finite sums, then take scalar matrix elements.

After compact time-frequency smearing all suffix energies are bounded, so all suffix spatial momenta, and hence all individual spatial momenta, are bounded. The resulting spatial Fourier distribution has compact support. Its inverse is real analytic, as is seen by pairing it with the exponential times a smooth cutoff equal to one near its support. Vanishing on the product of open spatial boxes therefore implies vanishing everywhere. Remove the time-frequency cutoffs by Schwartz approximation and apply cyclicity. This proves totality, including the vacuum by the unit. It suffices to apply this argument to a vector in the range of the adjoint of the bounded operator $1_{(0,m_*)}(H_\chi)(1-U_{2b})$.

The latter operator thus vanishes. The joint spectral measure in the interval could only be on the countable planes $p_1\in(\pi/b)\mathbb Z$. Each plane at positive energy has zero projection. A nonzero vector supported on $p_1=q$ there would be orthogonal to every nontrivial boost of itself in direction one, since $q\cosh s\pm E\sinh s\ne q$ for $s\ne0$, $E>0$, $E\ge|q|$. This contradicts strong continuity at zero, as in [the earlier boost check](log-period-independent.md#4-from-bounded-probes-to-all-phases). W0 and the cone leave only the one-dimensional vacuum at energy zero. The finite upper edge separately uses the nonzero designated trace test, common unit and labels, and faithfulness in each phase as in the word lemma. Without this input a trivial theory could pass the test.

**Narrower alternative.** If the width is required to stay bounded in *native coarse sites* even as $k$ increases, the full open-box argument need not apply. One fixed preimage token for the time-time stress suffices for a weaker bound. Center a single insertion at a fixed positive grid height and the reflected one at its negative, using time and transverse windows of radius $r_d=\mathrm{stencilRadius}(C,d)+4$ coarse sites, or the maximum over a finite linear representation of that token. The differences move only in direction one. Adjust $T$ by the fixed heights to place the two windows, still with $T/\log L\to c$. The fine cones need only fit the fine tiling and fixed time margins, not those narrow *output* windows. The same proof excludes $(0,m_*)$ for the stress vector, by the boost argument applied to its projected component. Its spatial translates and the imaginary-time continuations at positive heights give the condition for all stress smearings by the one-letter word argument. The time-time Wick multiplier is $-(-i)^2=+1$. Under the separate [local translation and stress theorem](../proofs/stress.md) this gives $\Delta_{\rm phys}\ge (1-\alpha)/(4c\ell_0)$. That theorem has its own analytic completion and Ward hypotheses. It is unnecessary for (1).

## 6. Why a single level needs more

**Quantifier obstruction.** At a fixed $k_0$, (5)–(6) and the chord work for bounded functions whose pullbacks fit the required cells. For a literal field the error bound in §3 is a fixed number after both limits. An additive floor at every time permits a spectral tail of that total weight down to zero, however small the floor. There are also grades with reference index beyond $k_0$, and no dense sequence of placements inside a fixed finite box on that one grid. Trying to go up the history by data processing reverses the inequality. In the reverse conditional one would have to control both
\[
 \mathbb E\operatorname{Cov}(X,Y\mid V_{k_0})
       \quad\text{and}\quad
 \operatorname{Cov}\big(\mathbb E[X\mid V_{k_0}],\mathbb E[Y\mid V_{k_0}]\big).
\]
The second term needs a localization estimate as well. The [forced-component objection](pressure-route.md#1-which-pressure-and-what-the-rg-localizes) applies. Manuscript (22.7) retains a constrained sum and `YM/Integration/WilsonPhysicalHistoryKioskRough.lean:58–67` bounds a specified occupied log term with a budget hypothesis. This does not give the logarithm of the full normalized conditional on all coarse fields.

**An actual loss at a Wilson step.** Here is a finite-regulator obstruction to an unqualified density or inverse-channel argument, independent of any thermodynamic estimate. Fix $N\ge k+1,p$ and consider the step $k+1\to k$ under the actual selected marginal. Let $n_f,n_c$ be the fine and coarse site counts **per direction** and $g=\dim G>0$. The gauge-invariant open event $D$ that all frames and predictors use the minimizing branches contains the identity. On $D$ the channel depends on the input only through the $4n_c^4$ group elements $Q(U)$ of its deterministic predictors. Ignored tags integrate to one. The cuts are positive and the tests gauge invariant. Uniqueness on those branches gives $Q(tU)=t_{\rm roots}Q(U)$ with the usual endpoint action.

Near identity $Q$ is smooth. At identity the rooted frame Hessian is a positive multiple of the average of $\|X_x-X_y\|^2$ over all patch pairs with $X_{\rm center}=0$. The predictor Hessian is a positive multiple of $\|X\|^2$ since the smoothing weights sum to one. This follows by expanding $s(e^X)=\|X\|_{\rm HS}^2/(2d_{\rm rep})+O(\|X\|^4)$ in skew-Hermitian coordinates. Compactness and uniqueness at identity keep global minimizers near these critical points, so the implicit function theorem applies. Restrict to a nonempty constant maximal-rank patch inside this neighborhood. Fibres there have dimension at least
\[
                   (4n_f^4-4n_c^4)g>n_f^4g ,
\]
since $n_f/n_c\ge3$. Every gauge orbit has dimension at most $n_f^4g$. Thus two points of one local fibre lie on different compact gauge orbits. Separate them by a continuous real invariant $0\le f\le1$, for example using distances in a gauge-invariant metric. In constant-rank product coordinates there are two fibre neighborhoods over the same open base with separated $f$ ranges. The positive Haar-relative input density gives both positive conditional mass on a positive-measure set of base values. More explicitly one may first restrict to that chart, where the base and fibre have a positive joint density, then use total conditional variance to remove the chart restriction.

Under the input law restricted to $D$, let $h(Q)=\mathbb E[f\mid Q,D]$, and put $Z=1_D(f-h(Q))$, zero off $D$. Average the version of $h$ over the root gauge group, which preserves the conditional-expectation identity by invariance of the input and equivariance on $D$. The resulting $Z$ is bounded, gauge invariant and nonzero in $L^2$, yet
\[
               \mathbb E[Z\,F(V_k)]=0
                 \quad\text{for every bounded measurable }F .
\]
The law on $D$ after conditioning on the input uses only $Q$. Thus even all output links fail to span the preceding ordinary $L^2$ by pullback. This calculation uses `Patch.lean:95–180` and `Block.lean:26–67`. It makes **no** claim that $Z$ is local, retains norm uniformly, or creates a soft physical state. Ordinary $L^2$ loss is compatible with completeness after the physical reflection quotient.


**Gapless control for the general inference.** Use a real free scalar with periodic lattice precision $-\Delta_a+L^{-2}$ in the $a^4$ inner product, $D_N=3^N$, $4\mid L$. This is a reflection-positive Gaussian regulator with positive transfer. At steps above a chosen $k_0$ average each centered disjoint $3^4$ block and add independent standard real Gaussian noise to each output. On the step **to** $k_0$ instead output independent standard noise and forget the input. These are strictly positive normalized local equivariant kernels with exact disjoint-cone factorization. At $k_0$ the two tubes have zero information at every positive separation. At $k>k_0$ the conditional mean given the top is its centered block average of side $a_k$. Noise variance is at most $\sum_{j\ge0}3^{-4j}$. The block-average variance is $O(a_k^{-2})$ uniformly for $N\ge k$ and $L\ge4$. Indeed the normalized averaging function has $\ell^1(a^4)$ norm one and squared $\ell^2(a^4)$ norm $a_k^{-4}$. Below $|p|=1/a_k$ sum $C L^{-4}/(L^{-2}+|p|^2)$ over four-dimensional Fourier modes, and above it use Parseval with multiplier at most $C a_k^2$. This proves uniform clipping at fixed $k$ for any finite word by Gaussian moments and Hölder.

For strict time separation $t$, the lattice covariance on spatial Fourier mode $p$ is
\[
 \frac{a}{2\sinh(aE_p)}
 \frac{e^{-E_pt}+e^{-E_p(L-t)}}{1-e^{-E_p L}}, \qquad
 E_p=\frac2a\operatorname{arsinh}\left(\frac a2
 \sqrt{L^{-2}+\sum_j4a^{-2}\sin^2(ap_j/2)}\right).
\]
This follows by solving the one-dimensional periodic difference equation, summing translates of its geometric Green function. On the Brillouin zone $E_p\asymp L^{-1}+|p|$ uniformly. Thus for times bounded away from the seam the $L^{-3}$ spatial sum is dominated by a constant times the sum with multiplier $e^{-c'|p|\min(t,L-t)}/(L^{-1}+|p|)$. The zero mode contributes $O(L^{-2})$ and the small nonzero momentum ball of radius $\eta$ costs $O(\eta^2)$ in the large-volume limit by shells. First remove the mesh, then take the spatial Riemann integral and let $L\to\infty$. Fixed block averages converge by the same argument with separated time margins, then shrinking the blocks recovers the point covariance. Wick pairing gives the fixed endpoint approximations for all ordered words of the scalar field, which generates its Fock space. The limiting one-field heat measure at height $u>0$ contains $e^{-2u|p|}d^3p/[2|p|(2\pi)^3]$ pushed forward by $|p|$, with weight arbitrarily close to zero, also after a nonzero spatial difference. Hence the general single-level assertion fails even with positive local kernels and finer-level endpoint recovery. This modified scalar step is **not** the Wilson predictor, and does not disprove a future one-level theorem using additional properties of that predictor.

**Reopening test.** One fixed $k_0$ would suffice if the accessible bounded pullbacks gave arbitrary endpoint accuracy on a cyclic set, or if their gapped subspace were independently shown to detect every nonzero low-energy projection. A quantitative sufficient variant for an individual literal difference vector is a *relative* comparison at an unbounded sequence of fixed target times $t$ with accessible pairings obeying the chord. For example require $C_*(t)\le e^{o(t)}\limsup C_{B_t}(t)+O(e^{-m_*t})$ and $\limsup C_{B_t}(0)\le e^{o(t)}$, with ordered upper limits along the information witnesses. The probes may vary with fixed $t$, but each must admit the moving-separation estimate with a cap fixed before $p,N$. Then the same exponent survives. I found no such estimate at a single $k_0$ in the inspected sources. The cofinal-level test avoids it.

## 7. Check against the strip formulation

After deriving the moving-separation argument I compared [the parallel strip draft](../proofs/coarse-line.md), SHA-256 `ccb981c66166c64980aadb4612df64aba2883077a12cb14739526f27eb34f7b4`. Its equations (1) and (2) both suffice. The source hypotheses in its §3 follow from §§2–3 above. For the stated spatial box, $b<1/20$ and radius $<1/40$, the distance from the relevant midpoint is at most $1/20+b+1/40<1/2$ for each odd summand. Even the full second difference is within $1/20+2b+1/40<1/2$ of the unshifted center. Both arrays fit the stated strips. The heights $(1/4,1/2)$ keep all expanded time windows disjoint from their reflected copies. Take the radius smaller still when necessary for the particular word.

The draft uses unit cells. For odd $D_N$ its fractional padding is legitimate because the two adjacent half gaps combine into a **whole number** of steps, also in the cyclic $A^*A$ comparison. The stated constant $5/2$ is valid. The two-unit tiling above avoids that padding altogether. For a strip of integer length $J$ take every second center, pad the rest of the $L/2$ entries by zero, and replace $n$ in the entropy optimization by $\lceil J/2\rceil$. One may use only these centers when $J<L$. The constant change leaves the rate unchanged.

At fixed $s>t>0$ the fine chord and endpoint approximation are independent of the length tested. Take the mesh, selected period and then strip-length lower limits on the information side in this order. The literal left side and the zero-shift literal bound have unique ordered limits, so the right side may be minimized along common good witnesses. This proves the draft's (8) using its unit tiling. Then let $s$ grow along its good sequence at fixed accuracy before improving the approximation. No rate in the thermodynamic limit is required for this version.

In particular for fixed $k,J,s$ the last-step density argument of §1 even has constants **independent of period** once the finite strip coordinates fit. The number of retained links is fixed and the last coupling band is uniform in $p$. An iterated weak accumulation law of those finite windows therefore suffices to upper-bound the corresponding iterated lower limit by its KL divergence. This allows an infinite-volume strip estimate with length sent to infinity *after* the two Wilson limits, as in the draft's (1). Merely knowing convergence of fixed windows would not justify inserting $J=L$ and $s=\lceil c\log L\rceil$ before the limits.

## 8. Verification and scope

I checked the selected-history definitions, the size and chart choices inside `dine` and `inTime`, the tag decomposition, exact support growth, grid equivariance and the endpoint limit order against the pins above. These checks are at source level. Reproduction needs no regeneration of the November tree. From its `lean/` directory use

```bash
git rev-parse HEAD
rg -n 'frameMass|predictorMass|usesMin|usesBest|likelihood|penaltyWeight' YM/RG/{Patch,Block}.lean
rg -n 'density_parts|back_factors|backTo_cells|backTo_orient|scales_budget|room_fits|tariff' YM/Push/GRID_APPROXIMATION
rg -n 'stockK|lensScope|dials|backTo|inTime|realityC|plenty' YM/MergeProof/South/{Lens,Dine,FinalG}.lean
rg -n 'def scene|lemma (onstage|retune|retro)' YM/OPE/Therm/Law.lean
```

The conditional estimate uses the November block calculation and prior spatial reflection, entropy, chord and spectral arguments. The added points are retaining a shared level and the actual lenses before taking existential witnesses, applying the exponential chord **before** pulling back, and proving the fixed-box and inner-limit reductions. The Schatten bound has established prior art cited in §4. I make no priority claim. A static phase label can cost only bounded information, and its contribution is killed by the difference. A hidden soft sector need not be killed, as the control shows. No Wilson infrared bound, phase uniqueness, finite-cutoff spectral gap uniformity, independent Yang–Mills identification or full solution follows from the checks alone.
