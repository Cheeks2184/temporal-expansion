# Capacity of a warm chain at one retained depth

Independent adversarial investigation, GPT-6.3 Astra, 16 December 2026 (Chicago). I tested the question against [diffusion §§1–5](../proofs/diffusion.md) at SHA-256 `4fbaf94d3ff30732e90adfdd05aa3476dabc403274354cdfe01b1dc68a9deac1` and [coarse shield §§1–4](../proofs/coarse-shield.md) at `8ce1f31de88d642a330d65914c5191965bd4d301822cfb5562ac6f3d8c296d29`, initial HEAD `c0760ab1daab2a58d1ef823ce8265c943002597d`. Original analytic arguments below are for review. No full kernel replay or priority claim.

**Verdict.** The requested estimate remains open on the genuine sequence. I get a sufficient **single-face** test whose required probability is only polynomially small in the neighborhood radius at fixed depth (§2). On the actual law I can charge the entire contribution of warm chains that were unlikely given the preceding field, including the random frame and bond choices. The remaining event is a chain of *locally high probabilities on that preceding field* (§3). It has an exponential ordinary price, but the required capacity estimate is missing. A compact smooth noisy spin field with the same array, derivative and deterministic sparse comparison properties violates the proposed estimate (§4). That obstruction concerns a deduction from those properties. It does not refute the estimate for Wilson or model the full signed history.

## 1. Question and counting convention

Use the same compact connected simply connected simple matrix group, faithful representation, probability Haar on positive links, product of the given bi-invariant metrics, and full periodic Wilson cube of side $P_p D_N$ at $\beta_{NpN}$ and spacing $\ell_0/D_N$. Stop the prescribed random blocking at level $k$. Write $\mu$ for this level's law and $\mathcal E_\mu(f)=\mu\sum_e|\nabla_e f|^2$. Constants at fixed sufficiently fine $k$ must be uniform on the admitted tails in cutoff $N$ and period $p$, with cutoff taken first if passing to limits. This is a static inequality before any vacuum projection or time reflection. No estimate of physical time evolution is claimed here.

Write $X=\widehat\beta_k$, $\ell=\log X$, $\epsilon=X^{-2}$, $t=X^{-1/2}\exp((\log\ell)^2)$. The mark $Y_a(V)$ means plaquette $a$ has chord $>c_*t/2$. Set $d=\epsilon/4$, $\gamma=1/5$. For any binary marks $Y$, let $E(d,\gamma;Y)$ denote the question's event for fixed tile $x$ and $r\ge1$. Use the simple chain of tripled balls starting at $x$ with untripled padded balls disjoint, scales $s_i$ in dyadic tile units, padding $c\ge5$, $L=\sum_i s_i\ge r/(6c)$. A subset of total size at least $\gamma L$ has in each ball a connected witness through a root in its center tile, on $n_i\ge bs_i/16$ bases and with $>d n_i$ distinct marks. Keep the geometric restrictions from diffusion §4 including the terminal convention. Only existence of the witnesses is tested, without a global maximality test. Write $E=E(d,\gamma;Y)$. The target is
\[
                 r\mu(f^2 1_E)\le C_k\{\mathcal E_\mu(f)+\mu f^2\}.       \tag{1}
\]
Smooth real vertex-gauge-invariant tests suffice. The following positive estimates also apply without that invariance. The case $r=0$ is automatic.

**One walk.** An occurrence supplies $m>\rho r$ distinct marked faces on a walk starting at a fixed base of $x$ of length $\le H m$, where one can take
\[
             \rho=\frac{d b\gamma}{96 c},\qquad
             H=\frac{2+3200(c+1)/\gamma}{d}.
\]
Indeed $\sum n_i\ge b\gamma L/16$ on the witnessing subset. Visit successive center tiles, using the specified witness roots there. The first center is within $3cs_1$ tiles and consecutive centers are within $3c(s_i+s_{i+1})$. A tile displacement $u$ in maximum distance costs at most $8b(u+1)$ base steps. Thus even $200(c+1)bL$ steps suffice apart from the witness tours of length $\le 2\sum n_i$. Disjointness gives distinct faces. Order any retained marks by their visits, allowing equal bases. In particular the sum of distances of successive entries, including the increment from the origin, has the same bound.

If every prescribed $m$-list of distinct marks costs $\le q^m$, the chance of any list of length $m$ with travel $\le Hm$ is at most
\[
                          (486 e H^4 q)^m,\qquad H\ge1.                 \tag{2}
\]
Weight increments by $\exp(-d_1/H)$ with $d_1$ the periodic graph distance. Their sum at one base, including the six orientations, is at most $6(1+2H)^4$. Pay $e^m$ to drop the weights. This counts all witnesses without a union over shapes or powers of the volume. The actual marginal has $q=e^{-K}$, $K=2\ell^3/3$, by the [array audit](diffusion-audit.md#1-wilson-inputs-and-deterministic-localization). In particular $K\gg\log H$.

## 2. A sufficient interior test and the cost of taking the union

For each face choose a link neighborhood $B_a$ containing its four links. Color the faces with $D$ colors so that neighborhoods in one color are disjoint. The following is an **extra assumption**, with $A<\infty$, $0<q<1$ uniform at this depth.
\[
      \mu(g^2 Y_a)\le q\,\mu g^2 + A \sum_{e\in B_a}\mu|\nabla_e g|^2,
      \qquad 486 e (D H)^4 q\le e^{-2}.                            \tag{3}
\]
It is enough to test $g=f\,1_{\{Y_{<a}=y\}}$, where the past in a fixed order of this color involves only the other members of the color. There are no derivatives of these indicators in $B_a$. Smooth approximations away from $B_a$ suffice, also by gauge averaging for invariant tests. A convenient sufficient test, stated with a little slack, is
\[
                 \mu(Y_a=1\mid V_{B_a^c})\le q_0<q\quad\text{a.s.}        \tag{4}
\]
Indeed take $q_0>0$. On that block conditionally, separate $g$ into its mean and fluctuation and use $(u+v)^2\le(1+\eta)u^2+(1+\eta^{-1})v^2$, $\eta=q/q_0-1$. The conditional Poincaré constant is at most $C_G\exp(CX|B_a|)$ by [coarse shield (2)](../proofs/coarse-shield.md#2-what-is-used-from-the-construction) and product Haar comparison, $C_G$ the Haar Poincaré constant. Thus $A=(1+\eta^{-1})C_G\exp(CX\max_a|B_a|)$ works. Conversely an unrestricted local-gradient test (3) implies the conditional bound with $q$ by exterior tests alone. For a cube of radius $R\ge1$ in bases, greedy coloring allows $D\le 6(4R+1)^4$. Even polynomial $R$ in $X$ would be affordable with $q_0=e^{-\ell^2}$ at sufficiently fine depth. Large $A$ is harmless here.

**Proof of sufficiency.** Normalize $\mu f^2=1$, write $\pi=f^2\mu$, and consider the law $P$ of the ordered marks of one color under $\pi$. Write $p_i$ for its conditional probability of a one given the previous bits. Construct an auxiliary law $Q$ on these bits with conditionals $\min(p_i,q)$ on the same histories, using zero on histories undefined under $P$. It charges any prescribed list by $q$ per entry. Convexity of binary relative entropy in its first argument between $q$ and one, followed by (3) on each history, gives
\[
 \begin{aligned}
 D_{\rm KL}(P\Vert Q)
 &\le \frac{\log(1/q)}{1-q}\sum_i \mathbb E_P(p_i-q)_+\\
 &\le \frac{A\log(1/q)}{1-q}
                  \sum_{i}\sum_{e\in B_i}\mu|\nabla_e f|^2 .
 \end{aligned}                                                       \tag{5}
\]
For each $i$ the histories partition the space. There is no entropy tensorization of $\mu$ here.

Let $M_j$ be the largest number of distinct marked faces of color $j$ on a list with travel at most $D H$ times its length, zero if none. Some color retains at least $m/D$ entries of the walk in §1 with this travel allowance. By (2)–(3), $Q(e^{M_j})\le1+\sum_{m\ge1}e^{-m}<2$. The entropy inequality with (5) now gives, simultaneously for all $r$ at this root,
\[
 \mu\!\left[f^2\sup_{r\ge1}r1_{E_{x,r}}\right]
 \le \frac{D^2}{\rho}
       \left[\frac{A\log(1/q)}{1-q}\mathcal E_\mu(f)+(\log 2)\mu f^2\right].
                                                                    \tag{6}
\]
We restored normalization and used disjointness within each color. The bound controls the maximum even when the contributing chain, scales and distances are selected from the field. Simply summing a form estimate for each list would multiply the gradient cost by the number of lists.

**An alternative with an additive density.** A weaker sufficient hypothesis need only charge a predictably chosen subset in each of $D$ ordered lists covering the faces. The lists can be disjoint without any requirement on neighborhoods. For all choices $0\le a_i(Y_{<i})\le1$ in a list, require
\[
 \mu\!\left[f^2\sum_i a_i(Y_{<i})(Y_i-q)\right]
          \le A_1\mathcal E_\mu(f)+A_0\mu f^2 .                        \tag{6a}
\]
Use the same $q$ threshold in (3). Choosing $a_i=1_{\{p_i>q\}}$ under the tilted mark law bounds precisely the first sum in (5). Thus (6) holds with $A=A_1$ and $\log 2$ replaced by $\log 2+A_0\log(1/q)/(1-q)$. This even permits one list and no coloring if that ordered test is available. A fixed deterministic subset test does not justify the choice of $a_i$ in this argument. In (6a) the additive density is per chosen face and the defect $A_0$ is paid once per list. No conditional Poincaré estimate for a whole color is required.

The unconditioned array estimate does not give (3) for these tests. In particular a rare or frustrated exterior can be strongly favored by $f^2$. Known one-link [frozen-boundary examples](lsi-claim.md#3-frozen-boundary-obstruction) are a warning about this quantifier. They do not exclude a large free neighborhood with a central test as in (4).

## 3. What can be charged for the actual Wilson law

For $N\ge k+1$ let $W$ have the actual law $\nu$ at $k+1$ on this very history, with $K_W$ the full one-step kernel to $V$. Set
\[
        h(W)=\sqrt{K_W f^2},\qquad p_a(W)=K_W Y_a,\qquad
        Z_a(W)=1_{\{p_a(W)>q\}},\qquad q=e^{-\ell^2}.
\]
These probabilities integrate all site and bond tags as well as the final independent noises. They depend only on the fine patches of the four corners and their connectors. Keep the *coarse* positions of the labels. Define
\[
       B=E(d/2,\gamma/2;Z),\qquad E'=E(qd/(4D_0),\gamma/4;Y),
       \qquad D_0=96 .
\]
Then at sufficiently fine $k$, choosing $b$ sufficiently large there, I get
\[
\begin{split}
 r\mu(f^2 1_E)&\le r\nu(h^2 1_B)+C_k(\mathcal E_\mu(f)+\mu f^2),\\
 r\nu(h^2 1_B)&\le r\mu(f^2 1_{E'})+C_k(\mathcal E_\mu(f)+\mu f^2).
\end{split}                                                         \tag{7}
\]
Both $B$ and $E'$ still have ordinary prices $C_k e^{-c_k r}$. The density slack in the second line matters. This is a pair of comparisons, not an equivalence for an unchanged event.

**Source and conditional entropy.** I inspected the [November source](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM) at `c1bb5a5566b2bad9d593980d470439f815895317` (Apache 2.0 with notices). See [History, lines 204–236](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean#L204-L236) for transfer and band, [Block, lines 26–74 and 109–131](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean#L26-L131) and [Patch, lines 38–198](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Patch.lean#L38-L198) for the kernel. The pricing uses [ReplicaChessboard.purchased](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/Integration/WilsonThermalReplicaChessboard.lean#L61-L86) at the [lower threshold](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/OPE/Therm/Rite.lean#L14-L16), using the matched selection and paid schedule identified in the [flag review](coarse-flags.md#1-witness-normalization-and-prior-results).

Given $W$, sample the independent site tags $T$. Conditional on $W,T$, integrate the independent bond tags separately. The output links are independent with densities of maximum/minimum ratio at most $R=\exp(4\kappa\widehat\beta_{k+1})$, using the fixed positive noise penalty $\kappa$ and price in $[0,2]$. This same ratio bound holds for any mixture on one link, and $R^m$ on $m$ links for mixtures of products. With $C_G$ enlarged to the Haar log-Sobolev constant in diffusion (1), one has
\[
        \operatorname{Ent}_{K_W} f^2
               \le 2C_G(R+2R^8)\,K_W\sum_e|\nabla_e f|^2 .            \tag{8}
\]
Indeed the conditional product entropy costs $2C_G R$. For the entropy over $T$ of the conditional mean of $f^2$, tensorize over site tags. With the other tags fixed, the output off the star of a tag is independent of that tag. Average over this outside output by convexity of entropy. At fixed outside value the entropy in the single tag of the star average is at most the entropy of $f^2$ in the mixture on that star, by the entropy chain rule. This costs $2C_G R^8$ on at most eight links. Each link is charged at two sites. This calculation allows discontinuous choices as functions of $W$.

**Which chains remain.** A face meets at most $4\cdot24=96$ faces counting itself by common vertices. Among any $m$ distinct faces choose at least $m/D_0$ with disjoint vertices. Their outputs are conditionally independent given $W$ by the preceding tag description.

* If $E$ occurs off $B$, balls of total size at least $\gamma L/2$ have witnesses with $>d n_i/2$ warm faces with $p_a(W)\le q$. For fixed $W$, each prescribed list of $m$ such faces costs $\le q^{m/D_0}$. Apply (2) with $d/2,\gamma/2$. Since $\ell^2/D_0\gg\log H$, this gives $K_W(E)\le C_k e^{-c_k r}$ off $B$.
* For $m$ specified $Z$ marks choose a fixed vertex-disjoint sublist of length $u\ge m/D_0$. The integral of the product of its $p_a$ is the probability all these faces are warm. Hence $\nu(\text{all specified }Z=1)\le(e^{-K}/q)^u$. Apply (2) again. For $E'$ use (2) directly with $K\gg\log(H/q)$.
* On $B$, fix a witnessing chain and witnesses measurably given $W$. In each designated ball choose $>d n_i/(2D_0)$ vertex-disjoint high-probability faces. They can be chosen jointly disjoint across balls by the padding including the corners. Under $K_W$ the chance to fail the $E'$ mark count on that witness is at most $\exp(-q d n_i/(16D_0))$ by the independent Bernoulli lower-tail bound. Thus failure of $E'$ costs at most $2^L\exp(-q d b\gamma L/(1024D_0))$, by losing balls of total size at least $\gamma L/4$. Increase $b$ once so this decays exponentially. There is no union over possible witnesses after conditioning.

For any event of conditional probability $\le C e^{-a r}$, the entropy inequality applied to $ar$ times its indicator gives
\[
            ar K_W(f^2 1_{\rm event})
                  \le \operatorname{Ent}_{K_W} f^2+\log(1+C) K_W f^2.
\]
Integrate on the appropriate side of $B$ and use (8) to obtain (7). This covers the joint price of the many possible false alarms, even under an arbitrary smooth tilt.

**A test entirely on $W$.** Use the sum of single-link heat-bath variances
\[
   \mathcal D_\nu(h)=\sum_u\nu[\operatorname{Var}(h\mid W_{-u})].
\]
For each fine link $u$, let $S_u$ consist of the output links whose patches or connectors can see $u$, let $m_*=\max|S_u|$, and let $l_*=\max_e\#\{u:e\in S_u\}$. Both are bounded at fixed $k$ by the finite patch sizes. Then
\[
           \mathcal D_\nu(h)\le 2 C_G l_* R^{2m_*}\mathcal E_\mu(f).
                                                                    \tag{9}
\]
Indeed, for $W,W'$ differing at $u$, $K_W,K_{W'}$ have identical marginal off $S_u$. The density on $S_u$ given the outside is between $R^{-m_*}$ and $R^{m_*}$ relative to Haar for either kernel, by mixing the final noises. Let $m$ be the Haar mean of $f$ over $S_u$ given the outside. Its $L^2$ norms under the two kernels agree. The reverse triangle inequality bounds $|h(W)-h(W')|^2$ by twice the sum of the two squared norms of the remainder. Both are at most $R^{m_*}$ times the common outside average of the Haar variance. Apply Haar Poincaré and compare back to $K_W$ at most another $R^{m_*}$ times. Average with the factor $1/2$ for conditionally independent replacements and sum. This proof needs no derivative of a minimizing frame or of the posterior.

Consequently it suffices in (7) to test $r\nu(h^2 1_B)\le C_k(\mathcal D_\nu(h)+\nu h^2)$ on nonnegative bounded invariant $h$. Invariance of the lift follows from the whole kernel gauge identity in [History, lines 110–134](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/History.lean#L110-L134). The proof of §2 also works for this test with block sums of single-link variances in (3), since multiplying by past indicators off the block commutes with those conditional expectations. Neither this test nor (4) has been proved. Equations (7)–(9) address the genuine blocking tail $N\ge k+1$. If including $N=k$, (3) still suffices there but there is no last step to use in (7). No iteration of the growing constants up to arbitrary $N$ is justified.

**Why the signed comparison stops short.** The [compulsory sum](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Activities.lean#L67-L139) controls absolute activity mass and requires exact coverage. It does not provide positive independent flags. The positive comparison in [coarse shield (5)–(8)](../proofs/coarse-shield.md#3-two-copies-with-a-common-exterior) pays for deletions from a sparse witness and compares changes of log densities. Chains here can be concentrated on the configurations failing that sparseness test. A one-sided upper bound on an unnormalized clipped action does not bound the conditional numerator divided by the partition function of the free patch at a prescribed exterior. The ordinary list price does not by itself control the tilt by $h^2$. I find no bound on that change from the cited receipts. This identifies a missing estimate in this method, without a logical independence claim about the full construction.

## 4. A noisy compact spin control violating (1)

This example separates the available **types of estimates** from the missing capacity estimate. It has even a product noise of the same trace-penalty form. Its marks are local spin tests and its symmetry is independent conjugation at sites. They are not Wilson squares and the symmetry is not the vertex gauge action on links. It has no claim to the specific path actions, gauge repair or RG identities of the November construction.

**Field.** On a four-torus of side $P$ (a multiple of $b$), take independent coordinate $(1,2)$ planes. In each plane sample zero-field Ising signs $\sigma_z$ with weight proportional to $\exp(J\sum_{z\sim w}\sigma_z\sigma_w)$ on the periodic square, each edge once. Given them take independent $U_z\in SU(2)$ of densities proportional to $\exp(\lambda\sigma_z a_z)$, $a_z=\frac12\operatorname{Tr}U_z\in[-1,1]$. Set $\lambda=X$ and $J=100(K+1)$, with $K=2\ell^3/3$ as before. Use the normalized representation metric and write $\xi$ for the observed spin law. The law is strictly positive smooth and invariant under sitewise conjugation. Its single-site log derivatives up to order three are uniformly bounded at fixed $k$ by differentiating the positive mixture. At each $z$ use two label slots $j=1,2$ with local reading
\[
    w_{zj}=\max\{r(U_z^2), r(U_{z+e_j}^2), |a_z-a_{z+e_j}|\},
       \qquad r(U)=\|U-I\|_{\rm HS}/\sqrt2.
\]
Use the same warm and hot thresholds on $w$. On $SU(2)$, $r(U^2)=2\sqrt{1-a^2}$. Thus every bond cut by the **observed** signs $\eta_z=\operatorname{sgn}(a_z)$ is warm for sufficiently fine $k$. Zero ties are null. If a site has $|a_z|\le1/2$, all its incident labels are hot.

**Array price.** Any $m$ prescribed latent cuts cost at most $e^{-2Jm}$. Reverse the signs of the couplings on the selected bonds. On the cut event this multiplies the unnormalized weight by $e^{2Jm}$. The reversed partition function is no larger than the original, since expansion of each factor as $\cosh J(1\pm\sigma_z\sigma_w\tanh J)$ leaves only even subgraphs after summing signs, and each term is bounded above by its positive counterpart. Given the signs, a site with $r(U_z\sigma_z)>c_*t/32$ has probability $\le e^{-2J}$ eventually. Indeed bounding the numerator by the maximum on that set and the denominator by a ball of radius $X^{-1/2}$ costs a polynomial in $X$ times $\exp(-cXt^2)$ with $Xt^2=\exp(2(\log\ell)^2)$. If the two noises are within that radius $c_*t/32$ and the signs agree, the reading is below the warm threshold by the triangle inequality. For each prescribed warm bond assign a latent cut or a bad noise at either endpoint. Each site is used at most four times. Combining the two bounds gives at most $3^m e^{-2Jm/4}\le e^{-Km}$. These bounds apply in any number of planes and to arbitrary distinct lists. By §1 the unweighted chain has exponential cost.

**Deterministic sparse comparison.** Even the analogue of diffusion (3) holds. Omit the tested observation at $z$. The latent posterior is Ising with fields $\lambda a_y$ elsewhere and zero field at $z$. For backgrounds agreeing on a radius-$s$ window, condition on arbitrary latent boundary signs of that window in the plane. At any still unassigned site with $|a_y|>1/2$ the probability of opposing its local field is at most $\alpha=\exp[-2(\lambda/2-4J)]$, whatever the remaining conditioning. This follows first for all neighbors given and then by averaging. Two such site marginals can be coupled with disagreement probability at most $\alpha$.

Explore from the boundary disagreements, revealing a neighboring unassigned spin in both copies by maximal coupling of its conditional marginals. Use independent uniforms per site, putting the disagreement interval first. Once no unexplored site neighbors a disagreement, the remaining conditional laws coincide by nearest-neighbor factorization. A disagreement reaching $z$ requires a simple path to the boundary of length at least $s-O(1)$ of disagreeing sites. Sparsity as in diffusion §2, excluding labels touching $z$, gives at most $\epsilon$ times the path's site count plus $O(1)$ weak-field sites on it, by using the label based at each such site in direction one. Every other step needs its own uniform below $\alpha$. Summing $4^j\alpha^{(1-\epsilon)j-O(1)}$ over path lengths $j\ge s-O(1)$ gives exponential smallness, also after averaging arbitrary boundary laws. If the window covers the torus the difference is zero. The conditional observed density at $z$ is a mixture of the two one-site densities with this latent posterior mixing parameter. The log ratios at arbitrary replacements and the $U_e$ expression in diffusion §2 are Lipschitz in the parameter at fixed $k$ by positivity and compactness. This verifies the comparison even though the unobserved signs can carry phase information.

**Macroscopic cut under a smooth tilt.** Use an even $n$ and a square $\Lambda$ of side $n$ in one plane, with $P\ge 1000n$. Decompose the observed dual cut edges on the torus into edge-disjoint simple cycles by a fixed rule, possible by even degrees around primal squares. For $0<\delta<1/2$, let $S$ be the sum of squared lengths of cycles shorter than $\delta n$ crossing any internal bond of $\Lambda$. Each short cycle lifts to a planar loop enclosing at most its length squared many primal sites. If every cycle cutting an internal bond is short, the observed signs on $\Lambda$, up to one common sign, are given by the parity of those enclosed regions. Indeed the two fields then have exactly the same internal cuts on the connected square. In particular the minority count in $\Lambda$ is at most $S$.

For $u=1/(\delta n)$ the array price implies
\[
      \mathbb E_\xi e^{uS}
        \le \exp\left[4n^2 u \sum_{j\ge4}4^j j^2 e^{-(K-1)j}\right].       \tag{10}
\]
Expand the product of $1+(e^{u j^2}-1)1_{\{\text{cycle selected}\}}$ over short simple dual cycles cutting an internal bond. Co-occurring cycles use disjoint edges, so their joint probability is at most $e^{-K\sum j}$. Root at an oriented crossing, giving at most $4n^2 4^j$ candidates of length $j$, and use $e^{uj^2}-1\le uj^2 e^j$. This proves (10) including possible nesting. The series times four is below $10^{-3}$ at sufficiently fine $k$.

First take $\delta=1/4$. Existence of a cycle of length at least $n/4$ cutting an internal bond costs at most $4n^2\sum_{j\ge n/4}4^j e^{-Kj}$ by the same count. Thus with probability tending to one the minority count is $\le .01 n^2$. Also $\xi(1-|a_z|)$ is arbitrarily small for large fixed $k$ by the noise bound. Markov's inequality and sign symmetry imply
\[
                   \Pr_\xi\!\left(n^{-2}\sum_{z\in\Lambda} a_z\ge .9\right)\ge1/4
\]
for large $n$. Let $\tau_z$ equal $-1$ on the right half of $\Lambda$ and $+1$ elsewhere. Changing both hidden and observed spins by the central signs $\tau_z$ preserves the noise factors and Haar and costs at most $6Jn$ in the log weight, from $3n$ boundary bonds. Consequently for $A_n=n^{-2}\sum_{z\in\Lambda}\tau_z a_z$, $\Pr_\xi(A_n\ge .9)\ge e^{-6Jn}/4$.

Use $f_n=\exp(H_0 n A_n/2)$, $H_0=100J$, depending only on the selected square. The bound $|\nabla a_z|\le1$ gives
\[
                    \mathcal E_\xi(f_n)\le(H_0^2/4)\,\xi f_n^2 .          \tag{11}
\]
Under the probability tilted by $f_n^2$, $A_n\ge .75$ with probability tending to one, since the failure probability is $\le4e^{(6J-.15H_0)n}$. This forces at least $n^2/4$ sites of each observed sign in $\Lambda$. If every cycle cutting an internal bond is shorter than $\delta n$, (10) bounds the original probability of this split together with that restriction by $\exp[-(.25-.001)n/\delta]$. The tilt costs at most $e^{H_0 n}$ because $\xi f_n^2\ge1$ by symmetry and Jensen. Taking $\delta=1/(10H_0)$ shows that a cycle of length at least $\delta n$ cutting an internal bond occurs with tilted probability tending to one. All parameters at fixed $k$ are fixed before $n\to\infty$.

**Fit to the event without a terminal ball.** Starting at that internal bond take a segment of $\lfloor\delta n\rfloor$ distinct dual edges. Consecutive crossed bonds have bases at distance at most two. Join their bases and connect to a fixed root of the square at cost at most $2n+2\delta n+O(1)$ sites. Choose the first dyadic $s$ with $bs>32n$. Enlarge the connected set to exactly $4n$ sites about the root. Then $bs/16\le 4n<bs/8$, and the set fits in the window. It has more than $4nd$ warm marks for large $n$ at the chosen $k$, since $\delta$ is of order $\ell^{-3}$ and $d=X^{-2}/4$. This single nonterminal ball supplies the whole required fraction for, say, $r=\lfloor n/(4b)\rfloor$. The left side of (1) divided by $\xi f_n^2$ diverges, while (11) bounds the right side uniformly. If global sign-even tests are desired replace $f_n$ by $\sqrt{(f_n^2+f_n(-U)^2)/2}$. Cauchy–Schwarz preserves (11) and the chain event is even.

The successful *local* event that a cut segment as above exists uses only a fixed finite square at each fixed $n$. Its sign ties have probability zero in every weak limit by the one-site noise. Thus its tilted lower bound passes first as $P\to\infty$ at fixed $n$, then $n\to\infty$. In particular (1) fails even on a limiting law ergodic under shifts along axis four, since distinct $(1,2)$ planes are independent and identically distributed in that limit. There is no need to select a phase by conditioning on the entire torus.

## 5. Scope and prior art

The variational idea of favoring a large droplet at modest gradient cost has direct precedent in [Bodineau and Martinelli, §4, especially (4.12)](https://arxiv.org/pdf/math-ph/0202013v1#page=8) for kinetic Ising in a pure phase. The posterior comparison uses the [van den Berg–Maes disagreement-percolation method](https://doi.org/10.1214/aop/1176988728). For related functional inequalities via capacities see [Cattiaux, Gentil and Guillin, §2.1](https://perso.math.univ-toulouse.fr/cattiaux/files/2013/11/cattiaux-gentil-guillin.pdf#page=3). The defective weighted form here charges a particular family of events. I used direct entropy and contour bounds in place of assuming an equivalence to a global functional inequality.

The spin example uses coexistence in a family of independent planes. It has no uniform stochastic gap hypothesis, so it leaves open any proof of (1) using such an additional hypothesis. Appending an independent spectator cannot refute (1) for events reading only the original field if that field already satisfies the unrestricted estimate, by conditioning on the spectator. Conversely a gapless spectator can survive such a restricted estimate. These are reasons to keep the propagation argument, the control of the long-time residual, and physical spectral transfer as separate questions. For the genuine field a concrete next test is (3) on a free neighborhood or its preceding-field heat-bath variant on the locally defined $Z_a$, with the travel factor of §2. No mass gap or uniform restricted inequality for Wilson follows here.
