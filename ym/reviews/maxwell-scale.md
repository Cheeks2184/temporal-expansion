# How large can the Maxwell comparison box be?

Independent analytic challenge, GPT-6.3 Astra, 16 December 2026. Reviewed the [local comparison](../proofs/maxwell-local.md) at SHA-256 `631a088d593afda5a78a807c87f83c268cec9af53ac0feb9a4b8af9277c6ab8e`, with the proposed reflection, entropy and curl changes. The file was uncommitted at checkout `4839410a8d085fbf0baa4af1b2ef6c7e4e5412ca`. No numerical or formal certification.

**Verdict.** The proposed $M\le(\beta/\log\beta)^{1/10}$ works for **every parity**. Sections 1–3 give a short repair with exactly the requested tree and rate. A larger range follows from a further argument in §§4–6, offered for independent scrutiny. I obtain
\[
  d_{\rm TV}(\mathcal L(X_D),\Gamma_D)
     \le \min\{1,C_G\sqrt{k^4\log\beta/M}\},
  \qquad 2\le M\le\beta^{1/4},\quad 2\le k\le M/4.                  \tag{A}
\]
The additional steps are a change of edge coordinates in a collar and a separate Gaussian estimate for a change of tree on the patch. Neither step should be inferred just from small errors in probability. The short proof needs neither step.

I use the draft's probability Haar, all periodic sectors, faithful fixed compact $G\subset U(d)$, $h=\dim G>0$, normalized real Hilbert–Schmidt norm and lattice units. Each side $N_j\ge M$ can be arbitrarily large. Write $t=\beta^{-1/2}$, $L=\sqrt{\log\beta}$ and $d$ for the linear edge curl when applied to cochains. All scaled logs $a$ mean $U=\exp(ta)$. The unit is one lattice spacing, with no limit in time singled out. The comparison $\Gamma_D$ uses the infinite exact projection and one common rooted frame. We may assume $k^4 L^2\le M$ throughout. Otherwise (A) follows from $d_{\rm TV}\le1$. Thus the shortest side exceeds $\log\beta$ and $k/M\to0$ uniformly in the case needing a proof. Constants below depend only on the fixed group, representation and dimension, with a fixed choice of tail power.

## 1. Reflections on odd periods and the scale of a plaquette

For each specified face $p$,
\[
             \mathbb E_\beta e^{\beta s_p/2}\le C .                    \tag{B}
\]
This is a one-face statement. An event about all $V$ sites with polynomially small exceptional probability independent of $V$ would be false.

Here is the seam justification. Reflect in a coordinate with period $N$. A site seam fixes its tangent links, and a bond seam cuts the normal links between two consecutive slices. The other seam is $N/2$ away and has the opposite type if $N$ is odd. Test functions use only one closed half, allowing tangent links on site seams and excluding cut normal links. Fix the site-seam tangent links and integrate the cut normal links. At a bond seam with tangent fields $X,Y$ the joining kernel is
\[
      K(X,Y)=\int\prod_{e=(x,y)} w(X_e(g_x Y_e g_y^{-1})^{-1})\,dg,
 \qquad w(U)=e^{-\beta s(U)}.
\]
The kernel without the gauge average is positive semidefinite. Indeed $w(AB^{-1})=e^{-\beta}e^{\beta(A,B)}$ is positive definite by its real tensor powers. The gauge action is by isometries on the tangent configurations and hence on the kernel's feature vectors. Averaging one argument inserts the orthogonal projection onto invariant vectors. The product over seams is positive semidefinite, the weights within each half are reflected copies, and any weight supported on a site seam is common and positive. Integration gives reflection Cauchy–Schwarz, including
\[
            |\mathbb E F|^2\le \mathbb E[(\Theta F)F].
\]
This derivation also works entrywise for open paths. It does not require the test to be gauge invariant.

Apply the inequality to $e^{\beta s_p/2}$, then to its reflected product, successively in each coordinate. In a spanning direction reflect a block of $r$ consecutive unit intervals about its end site. In a transverse direction reflect $r$ consecutive site layers about the next bond midpoint. In either case double while $2r\le N$. All tests fit the half just described, including the last doubling, and the new face centers are distinct. Real trace is unchanged by orientation reversal. We get $J=\prod_j 2^{\lfloor\log_2 N_j\rfloor}>V/16$ copies, so
\[
     (\mathbb E e^{\beta s_p/2})^J
      \le \mathbb E e^{(\beta/2)\sum_{\rm copies}s_q}
      \le Z(\beta/2)/Z(\beta).
\]
Thus a fully tiled unit chessboard is unnecessary. On a transverse bond seam the tests use no crossing links, a detail that would fail for a spanning face reflected there.

A maximal torus tree leaves $3V+1$ Haar variables. Restricting them to distance $t$ of identity gives $Z(\beta)\ge e^{-CV}(c t^h)^{3V+1}$. For $Z(\beta/2)$ retain only mixed plaquettes in a chosen direction of length $N$, omitting the closing step. Fix the normal links and integrate the tangent links backwards from slice $N-1$ to slice 1. Each integral is $\int w^{1/2}\le C t^h$ by the identity chart and compactness. This gives $Z(\beta/2)\le (Ct^h)^{3V(1-1/N)}$. The log ratio per site is $O(1+\log\beta/N)$, proving (B). A bound $O(\log\beta)$ on this log ratio would already suffice for the shorter proof.

In every open box $B$ of the draft's partition let $E_B$ require $\|1-U_p\|\le C_0 tL$ throughout $B$. By (B), for fixed sufficiently large $C_0$,
\[
          q_B=\mu(E_B^c)\le C M^4 e^{-C_0^2 L^2/4}\le \beta^{-10}.       \tag{C}
\]
This union bound is local to **one** box. To see the obstruction to a whole-torus version, select arbitrarily many plaquettes with well-separated private links. Conditional on all other links these links are independent, each with density bounded below by $e^{-12\beta}$ relative to Haar. At fixed large $\beta$ the probability of violating the cutoff on each such face is bounded below by a positive number, uniformly in the conditioning. The probability that every face passes tends to zero as the volume grows.

## 2. A one-sided partition estimate and a marginal entropy identity

Use the draft's boxes $B$, $v_B=|B|$, chord count $m_B$, Hessian $H_B$, Gaussian $\gamma_B$ and integral
\[
  J_B=(j_0 t^h)^{m_B}\int e^{-\|da\|^2/2}\,da .
\]
A change of tree on linear cochains preserves Lebesgue volume in chord coordinates. Both maps between tree slices are integral matrices inverse to one another, obtained by integrating around fundamental cycles. Thus $J_B$ is independent of the tree. We only need
\[
             -\log Z\le-\sum_B\log J_B+C V L^2/M .                    \tag{D}
\]

**Lower bound for the integral.** Use an axial tree in each $B$, reaching vertices from the lowest corner in coordinate order $1,2,3,4$. Each chord requires moving a single step through at most three later runs. Its filling consists of at most three unit-width strips with $O(M)$ squares in total, with bounded multiplicities. Its scaled Gaussian variance per color is at most $CM$, by projecting the filling onto exact forms. Setting boundary chords to zero can only decrease the variance, and the conditional curl covariance is also bounded by one.

Constrain the cut links and boundary chords as in the draft, in scaled unit balls. In the remaining zero-boundary Gaussian impose simultaneously $\max |a_e|\le C\sqrt M L$ and $\max |(da)_p|\le CL$. The Gaussian union bound over $O(M^4)$ terms leaves probability at least $1/2$ in each box. Adding the bounded boundary coordinates preserves both bounds with enlarged constants. The scaled matrix error satisfies
\[
   \left\|t^{-1}(U_p-I)-(da)_p\right\|\le Ct\max_{e\subset p}|a_e|^2 .\tag{E}
\]
This follows by multiplying four exponentials in a fixed small chart, identifying a Lie element with its matrix. Consequently $\big|\beta s_p-\tfrac12\|(da)_p\|^2\big|\le C(tML^3+t^2 M^2 L^4)$, and the log Haar density error per chord is $O(t\sqrt M L)$. In the whole range $M\le\beta^{1/4}$ these errors are $O(L^2/M)$ **in expectation** on the restricted product of the zero-boundary Gaussian and uniform boundary balls. To see this without any logarithmic loss at the endpoint, use fourth moments $\mathbb E |a_e|^4\le CM^2$, second moments $\mathbb E |(da)_p|^2\le C$ and Cauchy–Schwarz in (E), giving $C(tM+t^2 M^2+t\sqrt M)$. The conditioning costs at most a factor two in moments.

More explicitly, take the zero-boundary Gaussian density as the reference integrand for the unrestricted chords. Its mixed quadratic term with the boundary variables averages to zero by symmetry of the balls. The expected boundary quadratic term is $O(v_B/M)$. Jensen's inequality bounds the integral below by the exponential of the expected log weight relative to this reference. The principal minor Gaussian determinant, unit-ball volumes and cutoff cost at most $C v_B(1+\log M)/M$ in negative log against $J_B$, by the draft's Schur complement estimate (3). Crossing faces cost $O(1)$ each and the cut-link Haar factors cost $O(VL^2/M)$ in negative log. This proves (D). The pointwise $tML^3$ need not be $O(L^2/M)$ at the endpoint.

**Marginal identity.** Write $H$ for the relevant probability Haar product. The full Gibbs law satisfies
\[
 -\log Z=D(\mu\Vert H)+\beta\mathbb E_\mu S
 \ge\sum_B\left[D(\mu_B\Vert H_B^{\rm Haar})+\beta\mathbb E_{\mu_B} S_B\right].
\]
Here the internal links are disjoint and all crossing actions are nonnegative. Put $p_B=1-q_B$, $\eta_B=\mu_B(\cdot\mid E_B)$. The bracket is bounded below by
\[
        p_B[D(\eta_B\Vert H_B^{\rm Haar})+\beta\mathbb E_{\eta_B}S_B]
          -H_2(q_B) ,                                                   \tag{F}
\]
where $H_2$ is binary entropy. This is the disjoint-mixture entropy identity, dropping a nonnegative bad conditional cost. In particular one must keep the binary entropy and the multiplier on the Gaussian normalizer.

Gauge fix the chosen tree, forget its original values, and use scaled logs $a$ on the chords. Suppose $b=b(a)$ is a smooth injective change on the good set into the same tree slice, with nonsingular Jacobian. The identity is allowed. Let $\rho_B$ denote the law of $db$ under $\eta_B$, and $\gamma$ the standard Gaussian on exact forms. By data processing and change of variables the bracket inside $p_B$ in (F) is at least
\[
 \begin{aligned}
 &D(\rho_B\Vert\gamma)-\log J_B \\
 &\quad +\mathbb E_{\eta_B}\bigg[
    \beta S_B-\tfrac12\|db\|^2+\log|\det Db(a)|
          -\sum_e\log\frac{j(ta_e)}{j_0}\bigg].
 \end{aligned}                                                        \tag{G}
\]
The Jacobian has a **plus** sign here. It comes from writing the original Lebesgue density as the new density times $|\det Db|$. The linear curl on the tree slice sends the Gaussian exactly to $\gamma$.

If the expectation in (G) is at least $-Cv_B L^2/M$, then (C), (D), (F), $|\log J_B|\le C v_B L^2$ from (3), and $p_B\ge1/2$ show that some box satisfies
\[
                D(\rho_B\Vert\gamma)\le C v_B L^2/M .                   \tag{H}
\]
There is no use of an open Wilson integral on a bad set, or of a bound on the probability that all boxes pass.

## 3. Short proof for the proposed range

Choose the draft's corridor tree containing the desired patch trees. Each chord has a filling of size $O(M^2)$, so $|a_e|\le CM^2 L$ on $E_B$. Put $b=a$. By (E) the **scaled curl error** is $O(t M^4 L^2)$. Comparing squared norms requires one further factor $L$, plus the square of the error. The action and log Haar errors per site are bounded by
\[
          C(t M^4 L^3+t^2 M^8 L^4+t M^2 L)\le C L^2/M
          \quad\text{if } M^5 L\le\sqrt\beta .
\]
This is exactly $M\le(\beta/\log\beta)^{1/10}$. Hence (H) holds. The draft's restrictions, whitening, Gaussian entropy sum, boundary trace and common conjugation argument now apply unchanged. The good event costs at most (C) to remove from the selected patch. This proves the proposed improvement including odd sides.

One can already take $M^5\le\sqrt\beta L^2$ with this same tree. By (B), telescoping and Minkowski, $\mathbb E_{\eta_B}|a_e|^4\le CM^8$ and $\mathbb E_{\eta_B}t^{-2}\|1-U_p\|^2\le C$. Apply Cauchy–Schwarz to (E) with the actual plaquette as the reference. The expected error per site is at most $C(t M^4+t^2 M^8+t M^2)$. This observation needs no cancellation between colors.

## 4. Thin rectangles and an axial tree

For the larger range, first take the axial tree on $B$. The only global tree edges inside boxes strictly away from the coordinate boundary planes are those in direction 4. Every axial chord is a product of conjugates of at most three thin rectangles, since the step commuted through a later coordinate run sweeps out one such rectangle.

For a width-one rectangle of length $r<N$ along a period $N$, set $W_r=\mathbb E\operatorname{ReTr} U_{1\times r}/d$. Reflect along the site plane containing one short side. If $2r\le N$, take the long three-sided path as one matrix test and the short side as the other, both running between the same endpoints. Reflection Cauchy–Schwarz on the sum of the matrix entries gives
\[
                  W_r^2\le W_{2r} .
\]
Indeed the reflected norm of the short side is one, and the reflected norm squared of the long path is the real normalized trace expectation of the doubled rectangle. For a dyadic length $r$ this gives $1-W_r\le r(1-W_1)$ by iteration. By (B), $1-W_1\le C/\beta$. For general $r$ split its binary expansion into consecutive rectangles, cancel the common segments in the loop product, and use the $L^2$ triangle inequality for the distance to identity. The sum of the square roots of distinct dyadic lengths is at most $C\sqrt r$. Thus
\[
       \mathbb E\|1-U_{1\times r}\|^2\le Ct^2 r .                       \tag{I}
\]
These reflections are applied **before** conditioning. The same bound with another constant holds after conditioning on $E_B$ by $p_B\ge1/2$. There is no independence assertion about consecutive strips.

In axial gauge this proves, for every edge, with expectation now under $\eta_B$,
\[
             |a_e|\le C M L,\qquad \mathbb E|a_e|^2\le CM .             \tag{J}
\]
The first bound is deterministic on the good set by the $O(M)$ filling. The second uses (I) and the Lipschitz logarithm near identity. These facts also hold for an axial tree on a box of side $O(k)$ with $M$ replaced by $k$, including a root in its interior. A path to a vertex runs in coordinate order, with signs chosen according to its displacement from the root. Adjacent vertices still differ by commuting a single step through at most three later runs.

## 5. A collar that preserves the exact local readings

The global axial tree usually has a disconnected restriction to a translated patch. Directly applying linear Stokes to its scaled logs would give the wrong nonabelian reading. The following construction modifies the coordinates on the same global tree slice.

Pack $B$ away from its boundary with disjoint boxes $Q_i$ of side $5k$, with at least $c v_B/k^4$ such boxes, for instance on a $6k$ grid with a margin. This is possible since $k/M\to0$. In each take a central $k$-cube $D_i$, and the axial tree on $Q_i$ rooted at the **lowest corner of $D_i$**. Its restriction to $D_i$ is a spanning axial tree and it contains all global tree edges in $Q_i$. Let $T_x$ be the path product on this $Q_i$ tree in the global gauge. Write
\[
 z_x=t^{-1}\log T_x,\qquad
 c_e=t^{-1}\log(T_x e^{t a_e} T_y^{-1}),\qquad e=(x,y).
\]
Here $c$ is the actual local tree gauge, zero on its tree. All logs exist on $E_B$. In fact
\[
 \begin{array}{ll}
 |z_x|\le C k M L, & \mathbb E|z_x|^2\le C k^2 M,\\
 |c_e|\le C k L, & \mathbb E|c_e|^2\le C k.
 \end{array}                                                         \tag{K}
\]
For $z$ use (J) along a path of length $O(k)$ and Minkowski. For $c$ apply the local version of (J), since the frame only conjugates the intrinsic tree readings. In particular $tkML=o(1)$.

Choose $0\le\chi\le1$ equal to one throughout $D_i$, zero near the boundary of $Q_i$, with Lipschitz constant $C/k$. Sample it at edge midpoints and face centers. Inside each $Q_i$ set
\[
        \Delta_e=c_e-a_e-z_x+z_y,\qquad b_e=a_e+\chi_e\Delta_e.         \tag{L}
\]
Elsewhere set $b=a$. All global tree edges remain zero, because then $a_e=c_e=0$ and $T_x=T_y$. On the inner patch $db=dc$ exactly, since the $z$ terms are a gradient. This exact identity is the purpose of (L).

**Injectivity and Jacobian.** Work on the product of balls $|a_e|<C' ML$ containing the good set, with $C'$ fixed sufficiently large. On it $T_x$ is uniformly in the chart by the path length. Order the free local tree edges starting at the root, oriented outwards, then the remaining local chords. Orientations reversed from the original convention only change signs in both input and output. On an outward tree edge $c_e=0$ and $z_y=t^{-1}\log(e^{t z_x} e^{t a_e})$ with $z_x$ already determined. On a chord both endpoint transports are already determined. Thus the derivative is block triangular and each diagonal block differs from identity in operator norm by at most
\[
                Ct(|a_e|+|z_x|+|z_y|)=o(1).
\]
This follows by differentiating the fixed local product-log maps in the variable $a_e$, whose derivative is identity at the origin. For the tree edge differentiate $z_y$, keeping $z_x$ fixed. Integration on a straight segment in the current ball proves one-to-one dependence for each fixed set of earlier variables. Recursive inversion proves injectivity. The sum of expected absolute log determinants of the blocks is at most $C v_B t k\sqrt M$ by (J)–(K), which is $O(v_B L^2/M)$. The old Haar term in (G) costs at most $C v_B t\sqrt M$. This argument uses an actual change of coordinates, without differentiating any good-event boundary.

**Action estimate.** There is a useful cancellation in $\Delta$. From $e^{t z_y}=e^{t z_x}e^{t a_e}e^{-t c_e}$, Taylor expansion in the last two arguments gives
\[
       |\Delta_e|\le Ct(|z_x|+|a_e|+|c_e|)(|a_e|+|c_e|).               \tag{M}
\]
Indeed the error after subtracting the linear sum vanishes identically when the last two arguments are zero, and its first derivatives vanish at the common origin. A bound with $|z_x|^2$ alone would lose a factor of $k$ after taking a cutoff difference. In particular
\[
 \mathbb E(|\Delta_e|/k)\le Ct M,\qquad
 \mathbb E(|\Delta_e|/k)^2\le Ct^2 M^3 L^2 .                            \tag{N}
\]
For the first use Cauchy–Schwarz and (J)–(K). For the second bound the first factor in (M) deterministically by $C k M L$ and average the square of the second.

Put $u_p=t^{-1}\|1-U_p\|\le CL$. By (E) in each of the two gauges, $|(da)_p|\le u_p+Ct\max_{e\subset p}|a_e|^2$ and likewise for $c$. The norm of the actual plaquette is unchanged by the local gauge. On a face in $Q_i$,
\[
       (db)_p=(1-\chi_p)(da)_p+\chi_p(dc)_p
                +\sum_{e\subset p}\epsilon_{pe}(\chi_e-\chi_p)\Delta_e
\]
with oriented incidence signs $\epsilon_{pe}$. All other faces are unmodified. Convexity of the norm therefore gives $|(db)_p|\le u_p+R_p$ with
\[
 R_p=C\sum_{e\subset p}\left[t(|a_e|^2+|c_e|^2)+|\Delta_e|/k\right],\qquad
 \mathbb E R_p\le CtM,\quad \mathbb E R_p^2\le Ct^2 M^3 L^2 .
\]
Omit absent local terms outside the boxes. For the fourth moments simply multiply the deterministic squared bounds by the expected squares in (J)–(K). Since only a lower bound in (G) is needed, the cost per face is at most
\[
    \mathbb E[u_p R_p+R_p^2/2]\le C(tML+t^2 M^3 L^2)\le C L^2/M
             \quad(M^4\le\beta).
\]
In particular the frames of $da$ and $dc$ need not agree in the transition region.

This proves (H). The bounded extension, Gaussian entropy subadditivity and trace comparison in §§3–4 of the draft yield a patch with the desired TV error for the **local axial tree**. Indeed the whitening step only uses the law of the exact form $db$, and restrictions from the chosen $D_i$ are on disjoint face sets. On $D_i$ the tree-zero primitive of $db$ is $c$. Its law equals the intrinsic rooted law by simultaneous conjugation as in the draft, including after conditioning. Removing $E_B$ and translating costs at most (C).

## 6. From the axial patch to any prescribed tree

Apply the exact group change of tree to the axial readings, exponentiating the scaled logs first. Arbitrary definitions on failure marks cost at most (C) for the actual law, since the input is in the chart on the selected good event. Output failure marks are kept. A rooted tree change can use the same root for both trees. Indeed changing the root conjugates all chords simultaneously and both original group laws are invariant under that conjugation action, so Haar averaging gives equality of the laws. The linear readings do not depend on the root. Total variation contracts under the deterministic change. It remains to prove the required bound for the changed **Gaussian input**.

On the exact space of $D$ let $F\sim\Gamma=N(0,\Sigma^\infty)$ be the restricted Gaussian curvature including colors. By the draft's (8), $cI\preceq\Sigma^\infty\preceq I$. Let $A=A(F)$ be its axial tree-zero primitive and $B=B(F)$ the primitive zero on the prescribed tree. There is a centrally symmetric event $E$ of Gaussian probability at least $1-\beta^{-10}$ on which
\[
     \max|F_p|\le C L,\qquad \max|A_e|\le C\sqrt k L,\qquad
     \max|B_e|\le C k^3 L .                                            \tag{O}
\]
The first two variance estimates follow by contraction and the thin-strip filling. For the third, the minimum-norm primitive has operator norm $O(k)$ by the open Hodge estimate in §3 of the draft. Its pairing with a simple fundamental cycle of length at most $k^4$ has operator norm $O(k^3)$ by Cauchy–Schwarz. Apply Gaussian tails and a union bound to these linear forms. We do not assume a short diameter for this last tree.

Write $V_e$ for the scaled logs after changing the group links $e^{tA_e}$ to the prescribed tree, with tree coordinates zero. Let $\Psi(F)=dV$. On $E$ each path product, including a full chord word, has sum of unscaled input norms at most $tR$, $R=C k^{9/2}L$. Multiplying the power series gives an error $O((tR)^2)$ beyond first order, uniformly in the word length, by bounding degree $j$ by $(C t R)^j/j!$ in a submultiplicative matrix norm. The logarithm has the same second-order error. Consequently
\[
       V_e=B_e+O(t R^2),\qquad |V_e|\le C k^3 L ,
\]
since $t k^6 L=o(1)$ under $k^4 L^2\le M\le\beta^{1/4}$. All required logs exist.

**A cancellation in the expected density ratio.** With $P_2$ a fixed homogeneous quadratic polynomial of the four signed links, the scaled log plaquette in an input cochain $X$ has expansion
\[
  H_p(X)=(dX)_p+t P_2(X|_p)+O(t^2\max_{e\subset p}|X_e|^3).
\]
In the new gauge $H_p(V)=\operatorname{Ad}_{T_x}H_p(A)$, where $T_x$ is the path transport from the common root to the basepoint of $p$ in the prescribed tree using the original links. Write $Z_x$ for its linear path sum in $A$. Then $\operatorname{Ad}_{T_x}=I+t\operatorname{ad}_{Z_x}+O(t^2 R^2)$. Combining these identities yields
\[
 \begin{aligned}
   \Psi(F)_p&=F_p+t Q_p(F)+O(t^2 k^{12} L^3),\\
   Q_p(F)&=P_2(A|_p)+[Z_x,F_p]-P_2(B|_p),\qquad
                |Q_p(F)|\le C k^6 L^2 .
 \end{aligned}                                                        \tag{P}
\]
For instance the cost of replacing $tP_2(V|_p)$ by $tP_2(B|_p)$ is at most $C t^2 k^3 L R^2$. The adjoint remainder against $F_p$ costs $C t^2 R^2 L$, the new four-link cubic remainder at most $C t^2 k^9 L^3$, and the mixed product of the adjoint linear term with $t P_2(A)$ at most $C t^2 R k L^2$. All are covered by (P).

The map is injective on $E$ and has a nonsingular differential there. Indeed the two group tree slices with the same root are smoothly isomorphic, with inverse obtained by fixing the first tree again. Their map preserves product Haar by applying both rooted fixings to the same original Haar edge array. Linear changes of tree between chord coordinates have determinant $\pm1$, as in §2. Thus the two linear maps between tree coordinates and exact forms have equal absolute determinants in a common orthonormal basis. The full Jacobian of $\Psi$ has absolute value
\[
                    \prod_{e\notin T_{\rm ax}}j(tA_e)
                       \bigg/\prod_{e\notin T_{\rm new}}j(tV_e).
\]
Its absolute log is at most $C k^4 t k^3 L$. Here $T_{\rm ax},T_{\rm new}$ denote edge sets. This proof uses one root, avoiding a configuration-dependent conjugation in the Jacobian.

Let $K=(\Sigma^\infty)^{-1}$. Change of variables gives
\[
 D(\Psi_*\Gamma(\cdot\mid E)\Vert\Gamma)
   =-\log\Gamma(E)+\mathbb E_E\left[
       \tfrac12(\langle\Psi,K\Psi\rangle-\langle F,KF\rangle)
             -\log|\det D\Psi|\right].
\]
The expectation of $\langle F,KQ(F)\rangle$ vanishes by central symmetry, since $Q$ is homogeneous quadratic. Bounding the remaining terms in (P) by Euclidean norms, using $O(k^4)$ components and $\|K\|\le C$, gives
\[
          D\le C\beta^{-10}+C k^4(t^2 k^{12} L^4+t k^3 L)
               \le C k^4 L^2/M .                                       \tag{Q}
\]
Indeed $k^{12}\le M^3/L^6$ and $M^4\le\beta$. Taking absolute values **before** integrating the cubic cross term would lose the claimed endpoint. Pinsker, removal of the Gaussian conditioning and reading the prescribed tree-zero primitive prove (A) by the triangle inequality with §5. The proof also works with tagged off-chart values by defining the map arbitrarily on axial input failures. It makes no claim for a set of independent, unaligned root frames.

## Checks, limitations and prior art

* At $M=\lfloor\beta^{1/4}\rfloor$ with available sides, (A) gives joint convergence for $k^4\log\beta=o(\beta^{1/4})$. The bound can be vacuous for larger $k$. The periodic $U(1)$ zero-mode control in the [earlier review](maxwell-entropy.md) still applies in its stated regime. The argument includes all torus sectors and never imposes a vanishing period on the actual field. A mixture or a decoupled soft sector could be invisible on these patches. For logarithmic bare inverse coupling in inverse spacing, all these patches shrink to physical diameter zero. No statement about a physical Hamiltonian gap, a physical slice, purity, or a relative error on rare events is obtained.
* [Chatterjee, arXiv:1602.01222v6, §§2, 4, 9–10](https://arxiv.org/pdf/1602.01222v6) treats the free-box $U(N)$ pressure and axial Gaussian comparison. [Faria da Veiga and O’Carroll, arXiv:2205.07376v2, Theorem 4](https://arxiv.org/pdf/2205.07376v2#page=31) use multiple reflection and partition bounds on even periodic cubes for scaled traced plaquette sources. These versions carry the [arXiv nonexclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/).
* The closest prior argument for (B) is the section [A matched upper bound for a local plaquette, pinned source](https://github.com/arivero/navstokgap/blob/1e81e9a64ed7e3fc49258dde7aebcda0c19e4c79/notes/dobrushin-uniqueness-wilson.md#L330-L395). It uses the same half-action insertion, one-link integrations, and a site-seam side-two board on periodic four-cubes with $4\mid N$. Compare also the [local gauge audit](stress-triangle-gauge-audit.md) for a full-action insertion. Section 1 here uses dyadic partial doubling and the mixed site and bond seam to obtain the rectangular result without divisibility. I did not establish a redistribution license for the external note.
* Reflection positivity and rectangular Wilson loop bounds have a substantial history. See [Osterwalder and Seiler, Ann. Phys. 110 (1978)](https://doi.org/10.1016/0003-4916(78)90039-8) and the lower area bound recorded in [Bali, arXiv:hep-ph/0001312v2, (4.20)](https://arxiv.org/pdf/hep-ph/0001312v2#page=31) under the [older arXiv terms](https://arxiv.org/licenses/assumed-1991-2003/). I derive only the thin-rectangle estimate needed here, including odd-period seams, without relying on the secondary attribution or importing a finite-torus convention.
* This is a scoped literature check. I found no growing-patch, arbitrary-tree TV statement of the form (A) in these sources. No priority claim and no third-party text or code incorporated. The larger range merits a separate review of (L), (M) and (P)–(Q) before adoption.
