# Interior Wilson curvature without a global gauge choice

**Interior estimate, analytically reviewed.** On the four-dimensional unit lattice, let $B_R(y)$ be the integer max-norm cube. Use the plaquette action $s$, energies $E(Q)$ and maximum drops $\mathfrak d(Q)$ of [the filling theorem](wilson-filling.md). The analytic part below only needs a compact matrix Lie group. Let
\[
  M(y)=\max_{i<j}\|I-U_{ij}(y)\|_{\rm HS}/\sqrt d
\]
for positively based unit squares. For dyadic $R\ge1$ there are constants $C,\varepsilon>0$ depending only on the group and representation such that if $E(B_{8R}(y))\le\varepsilon$, then
\[
 M(y)\le C R^{-2}\sqrt{E(B_{8R}(y))}
   + C\sum_{\substack{r\le R\\r\ {\rm dyadic}}}
     r^{-2}\left(E(B_{8r}(y))+\sqrt{\mathfrak d(B_{8r}(y))}\right).   \tag{1}
\]
The dyadic sum starts at one. A bound $\mathfrak d(B_{8r})\le a^2r^4$ contributes $O(a)$ **per scale**. This can accumulate logarithmically. We obtain the estimate by testing on an annular decomposition of a covariant Green function. One can take all intermediate adjoints on the full lattice after extending the links arbitrarily. All uses of curvature and action drops will be interior to the named cubes.

## 1. Curvature and the first variation

Set $y=0$. On the real Lie algebra with the normalized matrix inner product define
\[
 T_i v(x)=\operatorname{Ad}_{U_i(x)}v(x+\hat i),\quad
 D_i=T_i-I,\quad D_i^*=T_i^{-1}-I,\quad L=\sum_i D_i^* D_i.
\]
Use counting measure, sum over increasing form indices, and put
$d_U=\sum_i \epsilon_i D_i$ with $\epsilon_i$ exterior multiplication by the $i$th coordinate covector. Write $\delta_U=d_U^*$ and $D$ for the tuple of all four $D_i$. Every component of a form is based at its initial site, including those of positive degree.

Let $F_{ij}(x)$ be the orthogonal projection of the matrix $U_{ij}(x)$ to the Lie algebra, for $i<j$, extended by antisymmetry. At small energy $|F_{ij}|$ is comparable to the plaquette chord by the logarithm chart. For finitely supported one-forms $a$, vary $U_i(x)$ on the left by $\exp(a_i(x))$. The plaquette becomes
\[
             e^{a_i}e^{T_i a_j}U_{ij} e^{-T_j a_i}e^{-a_j}.
\]
The real trace derivative of the price is exactly $\langle F_{ij},(d_U a)_{ij}\rangle$. In particular no gauge condition on $a$ is needed.

The remainder after this linear term is bounded on each face by
\[
       C\big(|(d_Ua)_{ij}|^2 + |U_{ij}-I|\, b_p^2+b_p^4\big),
       \qquad b_p=\sum_{e\subset p}|a_e|.                             \tag{2}
\]
At $U_{ij}=I$ the chord change is the linear sum plus $O(b_p^2)$ and the price is half its square. The part proportional to $U_{ij}-I$ in the real trace has Taylor remainder bounded by $C|U_{ij}-I| b_p^2$ by differentiating products of unitary exponentials. These bounds extend to large increments with enlarged constants.

The scalar lattice Sobolev inequality gives $\|a\|_4\le C\|Da\|_2$, since the ordinary edge difference of the point norm is bounded by the transported difference. For the scalar inequality, telescope $|a|^3$ along each coordinate to bound it by its directional total variation on that line. Multiply the four bounds to power $1/3$, sum over sites by the discrete Loomis–Whitney inequality, and bound each total variation of the cube by $C\|a\|_4^2\|\nabla |a|\|_2$ by Cauchy–Schwarz. This gives the asserted power four by cancellation. The same argument works for any number of components.

If $E(Q)\le\varepsilon\le1$ and the variations use only free links there, summing (2) shows that
\[
          |\langle F,d_U a\rangle|
                      \le C\sqrt{\mathfrak d(Q)}\,\|Da\|_2.          \tag{3}
\]
Indeed normalize $\|Da\|_2=1$, use both signs with size $\sqrt{\mathfrak d(Q)}$ and compare the possible decrease with $\mathfrak d(Q)$. The remainder at that size is at most $C\mathfrak d(Q)$ by Hölder and Sobolev. At zero drop use the derivative. This is a bound against the covariant gradient norm rather than the unweighted norm of $a$.

## 2. A covariant elliptic estimate

For a scalar nonnegative local majorant write $K(x)$ for the sum of the chords of faces based within max distance two of $x$. In estimates with shifts of the arguments we use only a bounded number of translates by at most two steps. Equivalently each estimate below is restricted to the actual faces involved in its differences. The identity and bounds needed are
\[
 \begin{split}
 d_U\delta_U+\delta_Ud_U&=L+\mathcal B,\\
 |\mathcal B v(x)|+|d_U^2v(x)|+|\delta_U^2v(x)|
           &\le C K(x)\sum_{|z-x|_\infty\le2}|v(z)|,\\
 |d_U F(x)|&\le C K(x)^2.                                             \tag{4}
 \end{split}
\]
The first two follow by the exterior and contraction anticommutator. Every leftover term contains the commutator of two shifts, possibly inverses. The two transports differ by the adjoint action of a transported unit plaquette. For the third, compare the two sequences of three adjacent exchanges sorting $ijk$ to $kji$ on a unit cube. With $P_{ij}=U_{ij}$ their exact product identity is
\[
       P_{ij}(T_j P_{ik})P_{jk}
            =(T_i P_{jk})P_{ik}(T_k P_{ij}),\quad i<j<k,
\]
where $T$ also acts on matrices. Both products compare the same initial and final directed paths. Subtract their linear parts about identity and project to the algebra. The linear difference is $-d_U F$ and all omitted terms have at least two chord factors.

For any compactly supported two-form $v$ in such a small-energy region, allowing a four-step collar for all shifts and incident faces, we claim
\[
       \|D\delta_Uv\|_2+\|D d_Uv\|_2
               \le C\big(\|Lv\|_2+\sqrt{E}\,\|v\|_\infty\big).        \tag{5}
\]
Here $E$ bounds the energy including that collar. First, on forms $a$ in the computation,
\[
 \big|\|d_Ua\|_2^2+\|\delta_Ua\|_2^2-\|Da\|_2^2\big|
                 \le C\sqrt E\,\|a\|_4^2
                 \le C'\sqrt E\,\|Da\|_2^2.
\]
Use (4) with Hölder and the finite shifts. Now set $a=\delta_Uv$, $b=d_Uv$. The sum $\|d_Ua\|_2^2+\|\delta_U b\|_2^2$ is bounded by
\[
      \|(L+\mathcal B)v\|_2^2+2|\langle d_U^2a,b\rangle|
       \le C(\|Lv\|_2^2+E\|v\|_\infty^2)
                     +C\sqrt E\,\|Da\|_2\|Db\|_2 .
\]
The other two squares $\|\delta_Ua\|_2^2+\|d_U b\|_2^2$ are at most $C E\|v\|_\infty^2$ by (4). Absorb the terms with $\sqrt E$ by choosing $\varepsilon$ small. This proves (5) without differentiating the curvature.

## 3. Green functions and the center

Let $G$ be the Dirichlet Green two-form for $L$ in $B_{4R}$ with source a unit two-form $\zeta$ at zero, extended by zero outside. One has
\[
                       |G(x)|\le C(1+|x|_\infty)^{-2}.              \tag{6}
\]
Indeed $L$ is eight times identity minus the sum of the eight transported shifts. Its killed walk series is dominated termwise in norm by the scalar killed series since each path transport is an isometry. The latter is bounded by the infinite-volume scalar Green function. For an elementary decay check, the scalar symbol to invert is $4\sum_i\sin^2(\theta_i/2)$. Its inverse is integrable and gives the walk Green kernel by taking the Abel limit. On dyadic frequency annuli of radius $h\le1$ a smooth partition gives Fourier coefficient bounds $C h^2(1+h|x|_\infty)^{-4}$, by rescaling and integrating four times along a maximal coordinate. Derivatives to order four of the rescaled multiplier times $h^2$ are bounded by the quadratic zero and smoothness. The remaining smooth periodic part decays at least as fast. Summing gives (6).

Let $\varphi$ be a smooth scalar cutoff equal to one on the unit half cube and zero off the unit cube. Put $\varphi_r(x)=\varphi(x/r)$, and $v_1=\varphi_1G$, $v_r=(\varphi_r-\varphi_{r/2})G$ for dyadic $r\ge2$. Then
\[
  \|v_r\|_\infty\le C r^{-2},\quad
  \|Lv_r\|_2\le C r^{-2},\quad
  \|L(\varphi_R G)-\zeta 1_{\{0\}}\|_2\le C R^{-2}.                  \tag{7}
\]
For large $r$, in the annulus supporting cutoff differences, $\|G\|_2\le C$ by (6) on its fixed-factor enlargement away from zero. A second cutoff $\psi$ supported there, identically one on the needed sites and neighbors, gives $\|DG\|_{2,\rm ann}\le C/r$. Indeed pair $LG=0$ there with $\psi^2 G$. On each transported edge the real product equals $|D(\psi G)|^2$ minus $(\Delta\psi)^2$ times the scalar product of the two endpoint values after transport, where $\Delta\psi$ here denotes a first difference. Use $|\Delta\psi|\le C/r$. One can choose the enlargement within $B_{3r}$ with inner radius $r/16$. The product rule for $L$ costs the scalar second difference $O(r^{-2})$ times $G$ and the first difference $O(r^{-1})$ times $DG$. This proves (7), with the source retained for the full cutoff. The finitely many small radii use (6) directly.

For each $r$, set $Q=B_{8r}$ and $E=E(Q)$. All supports of $v_r$ and its needed differences have room in this cube. Equations (3)–(5) give
\[
 \begin{split}
 |\langle F,Lv_r\rangle|
 &\le |\langle F,d_U\delta_U v_r\rangle|
       +|\langle d_UF,d_Uv_r\rangle|+|\langle F,\mathcal Bv_r\rangle|\\
 &\le C\sqrt{\mathfrak d(Q)}\,\|D\delta_Uv_r\|_2 + C E\|v_r\|_\infty\\
 &\le C r^{-2}(\sqrt{\mathfrak d(Q)}+E).
 \end{split}
\]
For the second term in the first line the pointwise bound $\|d_Uv_r\|_\infty\le C\|v_r\|_\infty$ suffices. Sum and use the last inequality of (7) against $F$. Take $\zeta$ arbitrary of norm one and compare chord with projected curvature. This proves (1).

## 4. A deterministic estimate for large central curvature

Return to the simply connected group of the filling theorem. For an integer $L\ge1$ write
\[
 Z_L=\sup_{z\in B_L(0)}
       \sum_{\substack{r\le L\\ r\ {\rm dyadic}}}
               r^{-2}\sqrt{\mathfrak d(B_{8r}(z))}.
\]
For constants $K\ge16$ and $\delta>0$ depending only on the group, the following holds using only the input in $B_{KL}(0)$:
\[
 \mathfrak d(B_{KL}(0))\le\delta
               \quad\Longrightarrow\quad M(0)\le C(L^{-2}+Z_L).    \tag{8}
\]
First choose a small $\eta>0$. By (3) of the [filling theorem](wilson-filling.md#3-averaging-the-skeleton-and-iterating), increasing the integer $K$ and then decreasing $\delta$ gives $E(B_{10L}(0))\le\eta$ for every $L$. We specify the required smallness next.

Let $z$ maximize $(L-|z|_\infty)^2 M(z)$ in $B_L$. Set $d_*=L-|z|_\infty$ and $m=M(z)$. If $d_*^2m$ is bounded by a fixed constant the conclusion follows. Otherwise choose a dyadic $R$ with
\[
          \tfrac12\sqrt{\lambda/m}\le R\le \sqrt{\lambda/m}
\]
for a small fixed $\lambda>0$. This is possible by $m\le\sqrt{2\eta}$ for sufficiently small $\eta$. We can take the earlier trivial threshold to be $256\lambda$ so $8R\le d_*/2$. Maximality then gives $M(y)\le4m$ throughout $B_{8R}(z)$. Consequently $E(B_{8r}(z))\le C r^4 m^2$ for $r\le R$. Apply (1) centered at $z$ using also the total bound $\eta$. This yields
\[
               m\le C_1\sqrt\eta\,m/\lambda+C_2\lambda m+C_3 Z_L .
\]
Choose $\lambda$ small and then $\eta\le\varepsilon$ small enough that each of the first two terms costs at most $m/4$. Since $M(0)\le m$, (8) follows. The choice of the maximizing site is deterministic and does not permit using a probability estimate for a single predetermined center there.

**Background and limits.** The argument uses the small-energy absorption familiar from [continuum Yang–Mills interior regularity](https://arxiv.org/abs/math/0209352). The discrete proof treats the violation of the equation as the dual of a covariant first-derivative norm and keeps the nonzero $d_U^2$ terms. It is not an estimate for a nonlocal effective action after blocking. The constants need not be uniform in representation or rank. No formal or priority claim.

**Checks.** The [integrated audit](../reviews/wilson-curvature-audit.md) verifies (1) and (8). The [independent approach](../reviews/wilson-curvature-independent.md) uses an orthogonal projection for the full exterior operator. Both reports discuss the need to sum over scales.
