# A quantitative centered Maxwell limit at a prescribed lattice site

**Analytic comparison, independently reviewed.** Take a fixed compact simply connected simple matrix group in a faithful unitary representation. Work in the four-dimensional Wilson box $B_n$ with all tangential boundary links fixed arbitrarily, as in the [moment theorem](wilson-moments.md). Use the [entropy estimate](wilson-interior-entropy.md), including its notation
\[
 a=\beta^{1/4},\qquad m=\lfloor\beta^{1/1000}\rfloor,\qquad
 T=\lfloor\min(n/16,a m^{1/16})\rfloor,\qquad
 u=(a/T)^{\sigma/4}.
\]
Here $\sigma\in(0,1)$ is the exponent in that estimate. Assume $n\ge 32a$ and $\beta$ sufficiently large.

Read an arbitrary fixed rooted spanning tree in $B_j$, $1\le j<n$, rooted at zero. For each nontree link take its loop starting at the root, following the tree to the base, crossing that link and returning along the tree. Read $\sqrt\beta$ times the Lie logarithm of its holonomy in one fixed identity chart and record a common failure mark if a reading leaves the chart. Denote the joint law by $\mathcal L$. With $P$ the orthogonal projection on the closure of the image of the ordinary coboundary $d_1$ on infinite-lattice square-summable edges, let $\Gamma$ be the Gaussian obtained by reading the same loops by linear Stokes from **centered** Gaussian curvature with covariance $P$ per orthonormal color and independent colors. This prescription uses a common frame. We claim
\[
              d_{\rm TV}(\mathcal L,\Gamma)\le C j^{24} u^{1/3}.        \tag{1}
\]
The constant is independent of the tree, $\beta,n,j$ and boundary values. In particular, $n/\beta^{1/4}\to\infty$ at any speed suffices for every fixed patch. One can also allow growing patches in (1). No assertion is made at nonvanishing physical diameter on an asymptotically free trajectory.

Averaged entropy alone would miss an exceptional location. We use the lattice inverse Laplacian to test **individual** face variables. The cutoff error of this test pairs only with an average of the field at a larger distance. It is this average that the entropy controls. This is needed because the source-free linear equations with bounded variances permit adding a random constant curvature.

## 1. Frames and the test at a specified face

Let $R=\lfloor a(a/T)^{\sigma/8}\rfloor$. The right side in (1) can be enlarged to be trivial unless $j^{24}u^{1/3}\le1$. We may suppose $j\le R/16$, since $T/a\le m^{1/16}$, $R\ge \beta^{1/5}$ and $j\le u^{-1/72}$ in this case. We also have $2R\le T$ for large $\beta$ when $T\ge 2a$. If rounding gives $T<2a$, use the trivial bound. All constants below are uniform. Take the frame $g_y$ given by the ordered coordinate path from zero to $y$, using signed coordinate increments. Put
\[
           V_i(y)=g_y U_i(y)g_{y+\hat i}^{-1},\qquad
           F_{ij}(y)=\pi(V_{ij}(y)),\quad X_{ij}(y)=\sqrt\beta F_{ij}(y),
\]
where $\pi$ is the real orthogonal projection to the Lie algebra and $V_{ij}$ denotes a plaquette. Write $\|\cdot\|_p$ for the probability norm. For every fixed $p\ge2$ in $B_{3R}$,
\[
        \|X_{ij}(y)\|_p\le C_p,\qquad
        \|r(V_i(y))\|_p\le C_p(1+|y|_\infty)/\sqrt\beta .             \tag{2}
\]
The first bound follows from the moment theorem in a translated interior box. For the second, move the extra step through the later coordinate segments of the ordered path, cancelling inverse steps. This costs at most $C(1+|y|_\infty)$ unit squares.

Let $\Delta_0$ be the **positive** free lattice Laplacian, acting componentwise. Let $G$ be its scalar infinite Green function. Write $d$ for the ordinary forward exterior difference and $\delta=d^*$. For a unit coordinate two-form and color $\zeta$ at $x\in B_j$ put
\[
       v(y)=\zeta\,\varphi((y-x)/R)G(y-x),\quad b=\delta v,\quad
       W=\Delta_0 v-\zeta 1_{\{x\}} .
\]
Use a smooth cutoff one on the half cube and zero outside the unit cube. The free Green estimates give
\[
 \begin{split}
      |b(y)|+|dv(y)|&\le C(1+|y-x|_\infty)^{-3},\\
      |W(y)|&\le C R^{-4},\qquad |W(y+\hat i)-W(y)|\le C R^{-5}.
 \end{split}                                                        \tag{3}
\]
Indeed the order-$s$ differences of $G$ decay as $(1+|y|)^{-2-s}$ for $0\le s\le3$. In the [dyadic Fourier proof](wilson-curvature.md#3-green-functions-and-the-center) each first difference supplies a factor of the frequency radius, and one may integrate by parts six times. For $W$ use the discrete product rule in the cutoff annulus, away from the source. These estimates apply componentwise for signs or translates of first differences.

Use the variation $\dot U_e=g_y^{-1} b_e g_y U_e$ for a positive edge based at $y$ and denote its derivative by $\mathcal A$. Its divergence in product Haar is zero. If the path to $y$ omits this edge the component is a fixed invariant field as $U_e$ varies. Otherwise its traversal is the last step and is backward, so $g_y=h U_e^{-1}$ with $h$ independent of this edge. The velocity is then $U_e h^{-1}b_e h$, invariant on the other side. Both have zero divergence. All varied links are free. For derivatives of $E$ or of loops based at zero, freeze the frames at their current values and vary $V_e$ by $b_e V_e$. This is exact by gauge invariance of those functions under transformations fixing the root.

Let $\langle\cdot,\cdot\rangle$ denote the lattice sum and real color pairing, and $Y_{x,\zeta}=\langle X(x),\zeta\rangle$. We obtain
\[
         \|\sqrt\beta\,\mathcal A E -Y_{x,\zeta}
                                 -\langle X,W\rangle\|_1
                              \le C R^2/\sqrt\beta .                 \tag{4}
\]
In fact the exact derivative is $\langle X,d_V b\rangle$ after scaling. Replacing the transported difference by the ordinary one costs at most $C R/\sqrt\beta$ per unit of $|b|$ by (2), Cauchy–Schwarz and the adjoint action bound. The total $\ell^1$ norm of $b$ is $O(R)$ by (3). With ordinary differences $d\delta+\delta d=\Delta_0$. The last term $\langle dX,dv\rangle$ has the same bound. To see this, the cube product identity in [the covariant argument](wilson-curvature.md#2-a-covariant-elliptic-estimate) bounds $\mathbb E|d_V X|$ by $C/\sqrt\beta$, while switching to $d$ costs $O(R/\sqrt\beta)$ at a site. The $\ell^1$ norm of $dv$ is $O(R)$.

## 2. The residual average

The term in (4) that could carry a coherent field satisfies
\[
      \|\langle X,W\rangle\|_1
        \le C\left[\frac1m+\frac mR+\frac{m^4R}{\sqrt\beta}
                                    +\frac{\sqrt\beta}{R^2}\sqrt{D_*(2R)}
              \right]\le C' u .                                      \tag{5}
\]
Tile by disjoint $m$-vertex blocks as in the entropy proof. Choose the offset minimizing the sum of the block relative entropies over the blocks meeting the support of $W$. The origins lie in $B_{2R}$, so this sum is at most $\beta D_*(2R)$ by averaging over all $m^4$ offsets. The number of blocks is at most $C(R/m)^4$.

Omit bases of plaquettes crossing block boundaries, at cost $C/m$ in expectation by (2)–(3). Replace $W$ in each remaining block by one constant value at cost $C m/R$. For internal faces use the tree frame of that block. The change relative to the global frame is a common rotation at the block root followed by transports along paths of at most $m^4$ edges in the global frame. Dropping these latter transports costs $C m^4 R/\sqrt\beta$ in expectation after summation, by the product inequality, (2) and Cauchy–Schwarz. The common rotation, even though random, leaves norms unchanged.

By (4) of the [entropy comparison](wilson-interior-entropy.md#1-one-free-block) and the entropy variational inequality, the squared norm of the sum of the scaled face variables in a block, measured in that block's tree frame, has expectation at most $C m^4(1+D_{\rm block})$ where $D_{\rm block}$ denotes its relative entropy against the free reference. Sum the block norms with coefficients bounded by $C R^{-4}$ and use Cauchy–Schwarz over blocks. The cost is at most
\[
 C R^{-4}(R/m)^2 m^2\left((R/m)^4+\beta D_*(2R)\right)^{1/2}.
\]
This proves the first inequality of (5). For the second, $\sqrt\beta/R^2\le C(a/T)^{-\sigma/4}$ and $\sqrt{D_*(2R)}\le C(a/T)^{\sigma/2}$. The first three errors are smaller by $T/a\le m^{1/16}$. Also $R^2/\sqrt\beta\le u$. The average is controlled at the actual prescribed location even if the boundary data vary with the cutoffs.

## 3. A matrix identity for the chord vector

Write $\chi$ for a smooth algebra-valued extension of the identity logarithm near $1$, meaning $\chi(e^A)=A$ for $|A|$ small. Let $Y_i$ run through the real components of the scaled $\chi$ readings of the tree loops. There are $d'\le C j^4$ such coordinates. Each loop has a signed filling $f_i$ in the patch with the corresponding color, $\|f_i\|_1\le C j^5$, by coordinate contraction. The Gaussian covariance is
\[
                   \Sigma_{ih}=\langle f_i,P f_h\rangle .
\]
In particular $\Sigma\ge c I$. For $f=\sum_i t_i f_i$, the boundary $d_1^* f$ agrees with $d_1^* P f$ and on the nontree edges records exactly the coefficients $t_i$ in orthonormal colors. Use boundedness of $d_1^*$ on $\ell^2$. This also explains independence of the chosen fillings in the covariance formula.

For every smooth bounded $h$ with bounded first derivatives, for each coordinate $i$,
\[
 \left|\mathbb E[Y_i h(Y)]-\sum_l\Sigma_{il}\mathbb E[\partial_l h(Y)]\right|
   \le C j^{20} u\left(\|h\|_\infty+\max_l\|\partial_l h\|_\infty\right).
                                                                        \tag{6}
\]
Here are details of the uniformity in the tree. All links in the global frame in this patch have $L^p$ chord at most $C_p j/\sqrt\beta$. Expanding each loop and the face products to first order gives
\[
               \|Y_i-\langle f_i,X\rangle\|_1\le C j^{10}/\sqrt\beta .
\]
For the loop use that the remainder is bounded by $C$ times the square of the sum of its link chords, even for the extended logarithm. This follows by expansion when the sum is small and boundedness plus the linear term otherwise. The linearized loop is the signed sum of matrix projections on the edges, since projection of the inverse changes sign. These terms agree exactly with the signed sum of the linearized faces. The $O(j^5)$ faces with multiplicity each cost $O(j^2/\sqrt\beta)$ in the scaled remainder.

For the variation associated to $x,\zeta$ we likewise have
\[
    \left\|\beta^{-1/2}\mathcal A Y_l-
            \langle f_l,P(\zeta 1_{\{x\}})\rangle\right\|_1
                                            \le C j^9/\sqrt\beta .
\]
Indeed at identity the derivative is the sum of $b$ around the loop. Its change is bounded by $C$ times the sum of link chords times the sum of $|b|$ along the loop, by the product rule and smoothness of $\chi$. Use (3) and the length bound. The identity derivative is $\langle f_l,db\rangle$. Throughout the patch the cutoff has no effect on this difference. The free Fourier symbol gives $d\delta \Delta_0^{-1}=P$ on two-forms, since $d\delta+\delta d=\Delta_0$, $d^2=0$ and the zero frequency is null for Lebesgue measure.

Now integrate by parts,
\[
       \mathbb E[h(Y)\sqrt\beta\,\mathcal A E]
          =\sum_l\mathbb E[\partial_l h(Y)\,\mathcal A Y_l/\sqrt\beta].
\]
Use (4)–(5) and sum these identities with weights from $f_i$. The derivative errors cost $Cj^{5+4+9}/\sqrt\beta$ and the leading errors cost $Cj^5u$. This proves (6).

## 4. From (6) to total variation

Take $Z$ an independent centered Gaussian of covariance $\Sigma$ and interpolate $Y_s=\sqrt s\,Y+\sqrt{1-s}\, Z$. For any smooth bounded $f$ with bounded first and second derivatives, differentiate $\mathbb E f(Y_s)$, integrate the $Z$ term by parts and use (6) on $h(y)=\partial_i f(\sqrt s\,y+\sqrt{1-s}\,Z)$ for fixed $Z$. The two covariance terms cancel. Summing and integrating the remaining factor $1/(2\sqrt{s})$ gives
\[
       |\mathbb E f(Y)-\mathbb E f(Z)|
          \le Cj^{24}u\big(\max_i\|\partial_i f\|_\infty+
                                       \max_{i,l}\|\partial_{il}f\|_\infty\big).
\]

For the endpoint smoothing check, cut off each unscaled chord smoothly inside the chart where $\chi$ is the true log, with factor one on a smaller neighborhood. The lost mass, including any chart failures, is at most $C j^{14}/\beta$ by the path length bound, (2) at order two and a union bound. With these cutoffs the scaled log density has first derivative of $L^1$ norm at most $C$ in **each coordinate**. Indeed condition on all links except the corresponding nontree link. Varying this one link does not change the other loops. Left and right translations turn its Haar integral into the chord integral. Chart, cutoff and Haar density derivatives cost $C/\sqrt\beta$. The derivative of the Gibbs weight costs in integrated absolute value at most
\[
                  C\sqrt\beta \sum_{f\ni e}\mathbb E r(U_f)\le C
\]
by (2). This calculation integrates the conditional derivative bound against the original law of the remaining links. No uniform conditional moment given all those links was used. The Gaussian has the same derivative bound by $\Sigma\ge cI$.

Smooth any bounded test of absolute value at most one by a product probability mollifier of coordinate radius $t\le1$. The density derivative bounds cost $Cj^4t$ by translation, plus $Cj^{14}/\beta$ for the discarded mass. The smoothed test has individual derivative bounds $C/t$ and $C/t^2$, uniformly in dimension. Taking $t=u^{1/3}$ gives (1), allowing arbitrary values for the test on the failure mark.

**What it proves.** The use of the free lattice projection, the common frame and the beta-dependent cutoff distance is essential. The [earlier periodic estimate](maxwell-scale.md) covers a larger explicit patch range under translation invariance. Here we retain arbitrary boundary data. In an infinite bare Gibbs state conditioning on an exterior leaves exactly the box law, so the same estimate holds uniformly among states by averaging. A vanishing preferred boundary effect as $\beta$ grows at microscopic observation sizes gives no positive decay exponent in distance at fixed $\beta$. It also does not bound the law under unbounded repetitions of renormalization.

**Sharpness and review.** A [separate derivation and adverse-boundary construction](../reviews/wilson-centered-independent.md#6-sharpness-at-every-finite-positive-ratio) gives a strict worst-case separation for every finite positive limiting ratio $n/a$, already on one fundamental square. This is [independently audited](../reviews/wilson-centered-audit.md). The [quantitative review](../reviews/wilson-centered-quantitative-audit.md) checks (1) and explains why one cannot replace the chord vector by the full redundant array of projected plaquettes.

## 5. Stronger estimate and information about the boundary

A [corrected set of variations](../reviews/wilson-centered-quantitative-audit.md#61-put-the-leading-error-in-the-face-norm) and an [independent audit](../reviews/wilson-score-audit.md) improve the TV bound to $Cj^2 w$, where $w=(a/T)^{2\sigma/(8-\sigma)}$. For $1\le j\le\beta^{1/32}$, write $Q_j$ for the probability law obtained by taking the Gaussian chords above, exponentiating after division by $\sqrt\beta$, adjoining independent Haar tree links and undoing the tree gauge. Use the same fixed tree for all exteriors. For the actual internal links $A$ of $B_j$ and any random exterior $\mathcal E$ off the free links of $B_n$ followed by the specified Wilson conditional kernel,
\[
      I(A;\mathcal E)+D(\mathcal L(A)\Vert Q_j)
      =\mathbb E D(\mathcal L(A\mid\mathcal E)\Vert Q_j)
      \le Cj^4 w^2 .
\]
Use the **full group-valued links** in relative entropy. The Gaussian assigns zero probability to a log-chart failure mark. The law being estimated includes that part of the group through a separate integration bound. This controls the bare specification only. Even as $n\to\infty$ at fixed $\beta$, the chosen $T$ stays bounded. An exponential bound in physical separation would require further input.
