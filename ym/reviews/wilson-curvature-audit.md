# Audit of the interior Wilson curvature estimate

**Disposition.** I found no counterexample or missing estimate in (1) or in the deduction of (8) from the filling hypothesis. The dyadic sum matters. Section 5 below gives a defining $\mathrm{SU}(2)$ field that defeats replacing this sum by the largest normalized drop, even with uniform control over the centers. This qualifies the prose after (1).

I reviewed [the integrated proof](../proofs/wilson-curvature.md) at SHA-256
`2e8d68b3caeb6a5d1cf82a9a82957d330f59e9fb48a13d6e4c2e8b9b51ddaf34`.
I used the definitions and took (1)–(3) of [the filling argument](../proofs/wilson-filling.md) at SHA-256
`9e01c864d4acef250a445e38bd8bce292d830baa99f54bac05466359abeb6134`
as hypotheses. Only its (3) enters the deduction in §4. I rechecked the same definitions and hypotheses in the concurrent filling revision at SHA-256
`59017b98d7a688d146ea1615a27a0ccdbed3aee1c50b31cb65568459160136b9`.
This is an independent analytic check on the unit four-dimensional lattice. There is no probabilistic, physical gap, continuum or formal verification claim.

## 1. First variation and the meaning of a drop

Keep the fixed unitary realization $G\subset U(d)$ from the definitions. Compactness in arbitrary matrix coordinates would not make the given Hilbert–Schmidt norm invariant. Set $(A,B)=\operatorname{ReTr}(A^* B)/d$, $|A|^2=(A,A)$, and use unweighted sums over positive faces. Then $s(P)=|P-I|^2/2$ and $0\le\mathfrak d(Q)\le E(Q)$. Constants including the smallness thresholds can depend on the realization.

With paths multiplied in traversal order, $P_{ij}=U_i(x)U_j(x+i)U_i(x+j)^{-1}U_j(x)^{-1}$. Under $U_i(x)\mapsto g_xU_i(x)g_{x+i}^{-1}$ both a left increment and all based form components transform by $\operatorname{Ad}_{g_x}$. The shifts intertwine these transformations. Orthogonal projection $\pi$ to the real Lie algebra does too. Since $\pi I=0$, $\pi(P^{-1})=-\pi P$ and $\pi(e^X)=X+O(|X|^2)$ near zero, the antisymmetric convention and two-sided small-chord comparison hold. Choose $\sqrt{2\varepsilon}$ inside the comparison neighborhood. Even for a disconnected compact subgroup this neighborhood meets only the identity component. If the algebra is zero, sufficiently small energy forces all the relevant faces to be identity and no unit source is needed.

Write $A=a_i$, $B=T_i a_j$, $C=T_j a_i$, $H=a_j$ at the base. Varying the four links gives $e^{tA}e^{tB}P e^{-tC}e^{-tH}$ exactly, including the order on the inverse edges. Cyclicity gives
\[
 s'(0)=-d^{-1}\operatorname{ReTr}\big(P(A+B-C-H)\big)
       =(\pi P,D_i a_j-D_j a_i).
\]
The last sign uses skew adjointness of the increment. The matrix derivative of the plaquette itself need not be the projected curl.

Split the trace at $P=I+(P-I)$. For the identity part the product minus identity is $t(A+B-C-H)+O(t^2 b_p^2)$, so half its squared norm is at most $C_0(t^2 |(d_Ua)_{ij}|^2+t^4 b_p^4)$. The other part has second derivative bounded by $C_0|P-I| b_p^2$ at all real $t$ by unitarity. This proves (2) even for large increments.

For a finitely supported form $u$ let $f=|u|$. Directional telescoping of $f^3$, followed by the four-coordinate Loomis–Whitney inequality, gives
\[
 \|f\|_4^4\le\prod_i\|\nabla_i(f^3)\|_1^{1/3}
 \le C\|f\|_4^{8/3}\|\nabla f\|_2^{4/3}.
\]
The ordinary edge differences of $f$ are bounded by $|D_i u|$. Thus $\|u\|_4\le C\|Du\|_2$, also ruling out a nonzero finitely supported parallel form. For $\|Da\|_2=1$, bounded face incidence gives $\sum b_p^4\le C$, $\sum |P-I|b_p^2\le C\sqrt E$, and $\|d_U a\|_2\le C$. Every face affected by a free link is in $Q$. The two signs therefore give
\[
 |t|\,|\langle F,d_Ua\rangle|
 \le \mathfrak d(Q)+C\big((1+\sqrt E)t^2+t^4\big).
\]
Take $|t|=\sqrt{\mathfrak d(Q)}\le1$, or pass to the derivative at zero drop. Homogeneity gives (3). There is no constraint on the variation from a chosen gauge.

## 2. Cube order, commutators, absorption and support

For a word $w$ of three distinct directions let $W_w$ be its path product. Successive ratios $W_w W_{w'}^{-1}$ telescope along either sequence
\[
 ijk\to jik\to jki\to kji,\qquad
 ijk\to ikj\to kij\to kji.
\]
Cancelling the unchanged suffix and conjugating by the unchanged prefix gives respectively $P_{ij},T_jP_{ik},P_{jk}$ and $T_iP_{jk},P_{ik},T_kP_{ij}$. Thus the ordered identity is exact. In the difference of products, projecting the linear terms gives
\[
 F_{ij}+T_jF_{ik}+F_{jk}-T_iF_{jk}-F_{ik}-T_kF_{ij}
 =-(d_U F)_{ijk}.
\]
All remaining terms contain at least two chord factors. A third factor is uniformly bounded. Consequently the $K^2$ error in (4) holds without assuming a cocycle identity for the projected field.

Let $\iota_j=\epsilon_j^*$. The anticommutator gives
\[
 \mathcal B=\sum_{i,j}\epsilon_i\iota_j[T_i,T_j^{-1}],\qquad
 d_U^2=\sum_{i<j}\epsilon_i\epsilon_j[T_i,T_j],\qquad
 \delta_U^2=(d_U^2)^*.
\]
Each nonzero commutator uses distinct axes. The two paths to a common endpoint differ by one possibly inverted and conjugated face. The estimate $\|\operatorname{Ad}_P-I\|_{\rm op}\le C|P-I|$ follows by expanding $PX-XP$. This verifies both the signs and the finite shifts in (4).

More precisely, if $S=\operatorname{supp}v$ and $S_j$ denotes its max-norm $j$-neighborhood, then $a=\delta_Uv$, $b=d_Uv$, $Lv$, $\mathcal Bv$, $d_U^2v$ and $\delta_U^2v$ are supported in $S_1$. The two-step commutators shift by at most one in each coordinate. For the quadratic forms on $a,b$ and $\langle d_U^2a,b\rangle$ only $x\in S_1$ need be summed. There $K(x)$ uses bases in $S_3$ with vertices in $S_4$, and $\|K\|_{2,S_1}\le C\sqrt E$ by finite overlap. Other second differences require at most $S_2$. When $S\subset B_r$, $r+4<8r$ even at $r=1$. In particular all links used for (3) are free. Full-lattice adjoints introduce no surface term.

For $u=a,b$, the error $|\langle u,\mathcal Bu\rangle|$ is bounded by $C\sqrt E\,\|u\|_4^2$ using Hölder with exponents $2,4,4$ and translates. Put $X=\|Da\|_2^2+\|Db\|_2^2$. The exact cross term in $\|d_Ua+\delta_U b\|_2^2$ is $2\langle d_U^2a,b\rangle$, bounded in magnitude by $C\sqrt E\,X$. Also
\[
 \|\mathcal Bv\|_2^2+\|\delta_U a\|_2^2+\|d_U b\|_2^2
 \le C E\|v\|_\infty^2 .
\]
Combining gives $X\le C(\|Lv\|_2^2+E\|v\|_\infty^2)+C'\sqrt E\,X$. Require $C'\sqrt\varepsilon\le1/2$. This recovers (5) without commuting a derivative through curvature.

## 3. Green function and integration

On $B_{4R}$ with zero exterior write $L=8(I-P_U)$ for the transported killed walk. The scalar walk has a strict loss of mass in a bounded number of steps for each finite box, including for a bipartite grid. Termwise norm domination by the scalar walk proves convergence of $\frac18\sum_{n\ge0}P_U^n$ and bounds the result by the free scalar kernel. No uniform exit time is used.

For the free walk $\widehat P=\frac14\sum_i\cos\theta_i$. The Abel inverses $[8(1-\rho\widehat P)]^{-1}$ for $1/2\le\rho<1$ are dominated by $C|\theta|^{-2}$ on the fundamental cube. Their limit is the stated inverse symbol. On a smooth dyadic shell at $h$, the rescaled multiplier after multiplication by $h^2$ is bounded in $C^4$. The volume factor is $h^4$. Four integrations by parts along a largest coordinate give a coefficient at most $C h^2(1+h|x|_\infty)^{-4}$. Summing above and below $h=(1+|x|_\infty)^{-1}$ proves (6), including finiteness at the source.

For large $r$, cutoff differences and their endpoints are in $r/8\le |x|_\infty\le 2r$. Choose $\psi=1$ there, supported in $r/16\le |x|_\infty\le3r$, with first differences $O(r^{-1})$. The support misses the source and the Dirichlet boundary. On a transported edge with endpoint data $u,w$ in one fiber and cutoff values $p,q$,
\[
 (w-u,q^2w-p^2u)=|qw-pu|^2-(q-p)^2(u,w).
\]
Summing against $LG=0$ on this support controls $\|D(\psi G)\|_2^2$ by $Cr^{-2}$ since (6) gives a bounded $\ell^2$ norm on the enlarged annulus including its one-step neighbors. This bounds the required differences of $G$, in either orientation. For $\chi=\varphi_r$ or $\varphi_r-\varphi_{r/2}$, writing $\Delta_e$ for an ordinary first difference in a signed direction and $L_0$ for the positive scalar Laplacian gives
\[
 L(\chi G)=\chi LG+(L_0\chi)G
          -\sum_{e=\pm\hat i}(\Delta_e\chi)(T_eG-G).
\]
The last two terms cost $O(r^{-2})$ in $\ell^2$ by the scalar second difference bound and the edge estimate. Only a full cutoff retains the unit source. The annular cutoff vanishes inside the quarter cube, which gives the sup bound in (7). Bounded radii, including the single piece at one, use finite support and (6) with enlarged constants. A logarithm from $\|G\|_2$ on the entire ball would be spurious here.

With $Q=B_{8r}$, the three terms in the pairing with $Lv_r$ cost respectively $C\sqrt{\mathfrak d(Q)}\,\|D\delta_Uv_r\|_2$, $C\|K\|_{2,S_1}^2\|v_r\|_\infty$ and $C\|F\|_{2,S_1}\|\mathcal Bv_r\|_2$. Equations (5) and (7) give the claimed summand. The sum of the $v_r$ is $\varphi_R G$. The residual in (7) is supported in $B_{R+1}$ and costs $C R^{-2}\sqrt{E(B_{8R})}$ against $F$. Taking the supremum over unit sources at the center and applying the chart comparison proves (1).

## 4. Selector and order of constants

Here use the connected simply connected hypothesis of the filling theorem. Take an **even** integer $K\ge20$. The filling estimate (3) with radii $10L,KL/2$ gives
\[
 E(B_{10L})\le C_f(20/K)^\sigma(1+\delta)+C_f\delta.
\]
Thus after specifying $\eta$ one can take $K$ large and then $\delta\le1$ small for all $L$. The lower bound $16$ in the statement is existential. Using $K=16$ in this particular substitution would be invalid. Every cube in $Z_L$ lies in $B_{9L}$.

Maximality yields $L^2M(0)\le d_*^2m$. If $d_*^2m\le256\lambda$ this settles the assertion, including ties at zero and maximizers on the boundary. Otherwise $m>0$. Require $\sqrt{2\eta}\le\lambda$ so $m\le\lambda$. Rounding $\sqrt{\lambda/m}$ down to a power of two gives $1\le R\le d_*/16$ and $R^{-2}\le4m/\lambda$. All bases in $B_{8R}(z)$ then have distance at least $d_*/2$ from the boundary of $B_L$, so $M\le4m$ there. Counting faces gives the asserted $Cr^4m^2$ bound. In (1) the energy sum costs at most $Cm^2\sum_{r\le R}r^2\le(4C/3)\lambda m$, and the outer term costs at most $4C\sqrt\eta\,m/\lambda$. First choose $\lambda$, then $\eta\le\varepsilon$, to bring both coefficients below $1/4$, then choose $K,\delta$ as above. The remaining sum is bounded by $C Z_L$. Since $d_*\le L$, the result transfers to the origin. Ties can be settled lexicographically. No probability estimate at a fixed site follows at the selected site without controlling the selection.

## 5. Objection to a stronger reading of the error tolerance

**Additional adversarial example, for separate review.** A budget $\mathfrak d(B_{8r}(z))\le t^2 r^4$ gives a contribution at most $t$ **per scale**. An interpretation that gives $O(t)$ over all scales is false. In fact even replacing $Z_L$ in (8) by $\sup_{z,r}r^{-2}\sqrt{\mathfrak d(B_{8r}(z))}$ fails in the defining representation of $\mathrm{SU}(2)$.

Fix any large integer $K$, let $N=L$ tend to infinity through powers of two and take $t=c/N^2$ for a sufficiently small fixed $c>0$. Write $\rho(x)=1+|x|_\infty$ and take all links to be identity except
\[
 U_2(x)=\operatorname{diag}(e^{iA(x)},e^{-iA(x)}),\qquad
 A(x)=t x_1\log(N/\rho(x)).
\]
For the signed plaquette angles given by ordinary curls,
\[
 \theta_{ij}(x)=t\,1_{(i,j)=(1,2)}\log(N/\rho(x))+O(t).
\]
Indeed $|x_1|$ times any nearest-neighbor log difference is bounded. Exactly $\theta_{12}(0)=t\log(N/2)$, so $M(0)\asymp t\log N$. Summing the squared bound by shells of $O(s^3)$ sites at $\rho=s$ gives $E(B_{KN})\le C_K t^2 N^4=C_Kc^2$. It can be made smaller than both the prescribed drop threshold and $1/2$. In any coordinate two-plane the sum of absolute angles inside this box is at most $C_K t N^2$. For the positive log part bound $\rho$ below by one plus the max norm in the two varying coordinates and sum with shell counts $O(s)$. The negative part is bounded by $\log(K+1)$. Choose $c$ so every such sum is less than $\pi/2$.

For any subcube $Q$ consider each full coordinate square slice $\Pi$ separately, with $n$ plaquettes in its orientation. Its perimeter links are tangential boundary links of $Q$. Its original boundary holonomy has angle $|\sum_{\Pi}\theta_p|$ with no wrap. In an arbitrary competing $\mathrm{SU}(2)$ field of no greater total action, all individual principal angles $\alpha_p$ are below $\pi/2$, since the price is $1-\cos\alpha_p$. On the unit three-sphere model of $\mathrm{SU}(2)$ this angle is bi-invariant distance to identity. Tiling the perimeter by transported plaquettes and using the triangle inequality gives $\sum_\Pi\alpha_p\ge|\sum_\Pi\theta_p|$. Convexity and monotonicity on $[0,\pi/2]$ imply a competing slice cost at least $n(1-\cos\bar\theta_\Pi)$, with $\bar\theta_\Pi$ the original signed mean. Taylor expansion at that mean, with second derivative bounded by one, gives
\[
 \mathfrak d(Q)\le \tfrac12\sum_\Pi\sum_{p\in\Pi}
                      (\theta_p-\bar\theta_\Pi)^2.
\]
Each face appears once. This comparison includes noncommuting competitors.

On $Q=B_{8r}(z)$, $|z|_\infty\le N$, $1\le r\le N$, replace the means in the upper bound by $t\,1_{(i,j)=(1,2)}\log(N/(\rho(z)+r))$. For $|z|_\infty>16r$ the log difference is bounded. Otherwise $\rho(z)+r\asymp r$ and
$\sum_{s\le 25r}s^3(1+|\log(r/s)|)^2\le C r^4$
by dyadic summation. Hence $\mathfrak d(Q)\le C t^2r^4$ uniformly. The proposed maximum plus $L^{-2}$ is $O_c(N^{-2})$, whereas $N^2 M(0)$ diverges. The actual sum allows $O(t\log N)$, consistent with the estimate. A fixed rescaling of the budget parameter absorbs the constant.

Even retaining the energy terms of (1) does not repair this proposed replacement. At the origin the same shell bound gives $E(B_{8r})\le C t^2r^4(1+\log(N/r))^2$. For $R=N$ its weighted dyadic sum is $O(t^2N^2)=O(ct)$ and the outer square-root term is $O(t)$. This example concerns accumulation across scales and gives no counterexample to either displayed conclusion under review.

## 6. Prior analogues and scope

* [Batrouni, 1982, §§III–IV, especially (III.3)](https://escholarship.org/content/qt1wg7n33v/qt1wg7n33v.pdf#page=7) treats the nonabelian cube relation with parallel transports. The precise single-link ordering used here also appears, solved for $T_k P_{ij}$, in [Mengara, manuscript dated 24 November 2026, Lemma 58](https://www.alphaxiv.org/abs/2610.yang-mills-mass-gap-problem.pdf#page=42). I used the statement for comparison only. The path cancellation above verifies it directly. That manuscript's Theorem 43 concerns a flow inequality on small logarithmic plaquettes.
* [Güneysu, Milatovic and Truc, arXiv:1306.6062v1, Theorem 2.14(i)–(ii)](https://arxiv.org/pdf/1306.6062v1#page=13) give vector-bundle semigroup and form domination on weighted graphs. The relevant case after complexification has unitary transport and zero potential. The finite killed-walk proof above also supplies the boundary convention and the specific decay in four dimensions.
* [Bałaban, 1985, abstract](https://link.springer.com/article/10.1007/BF01229381) considers regular lattice fields with prescribed averages. [Tao and Tian, arXiv:math/0209352v2, Theorem 1.1](https://arxiv.org/pdf/math/0209352v2#page=2) treat small-energy stationary admissible continuum Yang–Mills connections and a smoothing gauge. Neither cited statement gives the multiscale Wilson action-drop estimate here. I found no equivalent result in the sources checked and make no claim of priority.
