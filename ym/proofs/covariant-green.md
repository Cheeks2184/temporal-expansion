# Exponential decay of covariant Green kernels on retained Wilson fields

**Analytic theorem, independently reviewed.** On the unit four-grid take a connected compact Lie group and a fixed nonzero finite-dimensional continuous unitary representation $\rho$ with no invariant vector. The adjoint of a compact connected simple group is one example. Write
\[
 D_i f(x)=\rho(U_i(x))f(x+\hat i)-f(x),\qquad
 L=D^*D=8(I-P_U).
\]
Here $P_U$ is simple random walk with parallel transport. This is the covariant Laplacian on **vertex sections** in a sampled Euclidean field. For a region $\Lambda$ use zero exterior and kill the walk at the first exit. Write $G_U^\Lambda$ for its zero-energy Green kernel. The kernel on the full grid exists pointwise by scalar transience, with no bounded inverse assumed.

For each of the laws below, all $x,y\in\Lambda$ and $1\le p<\infty$, I obtain
\[
 \left(\mathbb E\|G_U^\Lambda(x,y)\|_{\rm op}^p\right)^{1/p}
   \le \frac{C}{(1+r)^2}\exp\!\left[-c\,r
                  \sqrt{\frac{\log(1+p/X)}p}\right],
             \qquad r=|x-y|_\infty .                                \tag{1}
\]
The same bound with a different $C$ applies to $D G_U D^*$ in the full lattice with $x,y$ the positive edge bases. Constants depend on the group, fixed representation and the uniform smoothness constants specified below, independent of $X,p,\Lambda,x,y$. At $p=1$ the guaranteed rate is of order $X^{-1/2}$. These estimates bound moments of the **operator norm** of each matrix kernel, even with the two endpoints in different frames.

* Take any Wilson Gibbs measure at $X=\beta\ge 2$ with the fixed matrix action. Alternatively take a finite box with arbitrary tangential boundary and the Dirichlet kernel in that box or any subregion. No simple connectivity, state uniqueness or choice of an invariant vacuum is needed.
* Take the matched retained law at any sufficiently fine depth $k$ and $X=\widehat\beta_k$, conditional on the [November history and schedule](coarse-shield.md#2-what-is-used-from-the-construction). Use any embedded Dirichlet box on the periodic cubes, or the full grid in an ordered local limit with fixed $k$. No claim on a periodic zero-energy inverse follows by replacing the killed kernel by a wrapped one.

A rate for this inverse can coexist with spectrum at zero. This is **not** a test of the support of the reconstructed Hamiltonian. The estimate gives spatial localization of the projection onto gauge directions in the adjoint case.

## 1. A small probability of a nearly fixed direction

Here is the density input. In any fixed bounded set of free links, conditional on the rest, let the joint density $w$ relative to probability Haar obey the following inequality along simultaneous left multiplications by exponentials. For any fixed finite number of varied links and any starting values $U$,
\[
 \left.\frac{d^2}{ds^2}\log w((e^{s A_e}U_e)_e)\right|_{s=0}
                                 \ge -C X\sum_e |A_e|^2.            \tag{2}
\]
For the Wilson density this follows by differentiating the finite plaquette products and counting bounded incidence. For a genuine last blocking, [the kernel](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM/RG/Block.lean#L39-L76) is a positive mixture over incoming fields and shared tags of products of translates of $\exp(-\kappa\beta_{Np,k+1}s)/Z$ where $s$ is the fixed link price. Conditioning reweights the mixture. The second log derivative of a positive mixture is the average second log derivative plus a nonnegative variance. The schedule gives $\beta_{Np,k+1}\le4X$ on the admitted tail. This proves (2), also for marginal densities on fixed windows. The needed conditional probability inequalities pass to local limits as explained below.

At a site $z$ choose $J$ loops, with $J>2\dim_\mathbb C\rho+2$. Use stems of lengths $1,\ldots,J$ along direction one, a positive $23$ plaquette at the end of each stem, then return along the stem. The loops have a common base and each contains a distinct private positive edge used just once in the forward direction. Let $H_i$ be the group holonomies of these loops. Set
\[
          B_z=\min_{|v|=1}\sum_{i=1}^J |(\rho(H_i)-I)v|^2 .
\]
For $0<b\le1$,
\[
       \Pr\!\left(B_z\le b^2/X\mid
                  \text{all links other than the private edges}\right)
                                      \le C b^{J-2\dim_\mathbb C\rho}. \tag{3}
\]
Only use the test where all private edges are free.

To prove it let $h=h_0/\sqrt X$ with $h_0>0$ small. Vary the private edges independently by $e^{h A_i}$, with $A_i$ uniform on the algebra unit ball in a fixed invariant inner product. For a **fixed** initial configuration, each holonomy becomes $e^{h A'_i}H_i$ where $A'_i$ has this same law by conjugation. For fixed unit $v$ the chance of $|(\rho(e^{h A'_i}H_i)-I)v|\le C_1 b h$ is at most $C_2 b$. In fact for each unit $w$ one has $\max_{|A|=1}|d\rho(A)w|\ge c>0$ by compactness, connectedness and absence of invariants. Project the perturbed vector with $w=\rho(H_i)v$ onto the real unit direction of this derivative at zero. In the selected algebra direction the derivative of the projection is at least $ch/2$ throughout the unit ball by smoothness and small $h_0$. Integrate along its parallel lines.

For a simultaneous nearly fixed unit vector the **unperturbed** tuple satisfies $|(\rho(H_i)-I)v|\le C h$ for each $i$. In the real norm
\[
               N(v)=|v|+h^{-1}\max_i |(\rho(H_i)-I)v|
\]
such vectors therefore lie in a bounded ball. Use a $b$-net of this subset with centers on the unit sphere and cardinal at most $(C/b)^{2\dim_\mathbb C\rho}$ by the normed-space volume bound. It is chosen before the perturbations. Replacing a witness by its net point changes each perturbed residual by at most $C b h$, by the definition of $N$ and the size of the perturbations. Independence and the preceding line estimate now prove (3) for these random shifts uniformly in the initial tuple. A net of the full sphere in the unscaled norm could lose a power of $X$.

Finally (2) implies
\[
             w(U)\le C\,[w(e^{hA}U)+w(e^{-hA}U)]/2 .
\]
Use the lower Taylor inequalities and cancel the two opposite slopes by the arithmetic-geometric mean. Multiply by the bad-event indicator and integrate in $U,A$. By Haar invariance and symmetry of the shifts the right side uses precisely the shifted-event estimate just proved. This proves (3) for the original conditional law. For local limits one may first integrate the conditional estimate against nonnegative continuous tests off the private edges, using the **open** event with strict inequality. Portmanteau gives the same bound, and decreasing a slightly larger threshold gives the closed event. Approximation or a monotone class extends the conditioning. In particular disjoint loop neighborhoods can be charged successively, without unconditional independence.

## 2. A loss on return steps

Fix an even $b_0=2J+8$. Let $P_0$ denote the free scalar walk on all of $\mathbb Z^4$. For every pair $z,w$ the norm of $(P_U^\Lambda)^{b_0}(z,w)$ is bounded by $P_0^{b_0}(z,w)$. On the diagonal there is a gain,
\[
       \|(P_U^\Lambda)^{b_0}(z,z)\|
                 \le P_0^{b_0}(z,z)(1-c B_z),                       \tag{4}
\]
where $c>0$ can be chosen to keep $1-c B_z\ge1/2$. If any return path of length $b_0$ is missing, its probability $8^{-b_0}$ alone pays for this gain, using $B_z\le4J$. In this case set $B_z=1$ if necessary, without reading any links. This convention covers the layer where a private edge might be a prescribed tangential link since a path to the exterior and back then fits in $b_0$ steps.

Otherwise the return average, divided by $P_0^{b_0}(z,z)$, is self-adjoint by path reversal and nonnegative by the even power. Among its paths are the $J$ loops, padded with backtracks. For each unit $v$ the deficit of the real quadratic form from one is the conditional average of half the squared displacement of $v$. The selected paths alone bound it below by $cB_z$, proving (4).

For $p\ge1$ the conditional $p$th moment of $1-cB_z$ is at most $(1+p/X)^{-c'}$. Indeed (3) gives a fixed probability of $B_z\ge c_0/X$, which suffices on every bounded range of $p/X$. For large $p/X$, integrate the distribution bound $\Pr(B_z\le t)\le C(Xt)^\alpha$ with $\alpha=(J-2\dim_\mathbb C\rho)/2>0$ against $c p e^{-cpt}\,dt$. The estimate also holds for the deterministic replacement $B_z=1$.

For an ordinary free walk sampled every $b_0$ steps, let $N_l$ denote the number of **distinct** sites at which at least one of the first $l$ sampled steps is a self-return. For each fixed sampled path choose a subset of such sites with disjoint loop neighborhoods by bounded-degree packing. Its size is at least $c N_l$. Keep a single factor in (4) at each such site and discard every other gain. Successive conditional expectations and the $p$th root yield the weight
\[
             e^{-\lambda N_l},\qquad
                      \lambda=c_1\frac{\log(1+p/X)}{p}\le1 .        \tag{5}
\]
By the matrix triangle inequality and Minkowski this bounds the $L^p$ norm of the transported path sum after multiplying each free scalar path probability by the weight. In particular, for $S$ the ordinary nearest-neighbor walk started at $x$,
\[
 \big\|\|G_U^\Lambda(x,y)\|_{\rm op}\big\|_p
 \le \tfrac18\sum_{l\ge0}\sum_{i=0}^{b_0-1}
         \mathbb E_x[1_{\{S_{b_0l+i}=y\}} e^{-\lambda N_l}].          \tag{6}
\]
Indeed use the matrix power for each full group of steps and the free bound on the remainder. Paths outside $\Lambda$ can be included with nonnegative weights. The scalar series at $\lambda=0$ converges. The choices of sites to charge were made from free paths, never by inspecting the field.

## 3. Crossing a distance of order the inverse square root

Here is a direct estimate on (6) that retains the free inverse-square factor. Write $Z_l=S_{b_0 l}$ and take $L=\lceil A/\sqrt\lambda\rceil$ for a sufficiently large fixed $A$. After permuting and reversing scalar axes, the first coordinate displacement from $x$ to $y$ equals $r$. Use disjoint strips along this coordinate, beginning at levels
\[
                x_1+ (4j+2)L,\qquad j=0,1,\ldots,
\]
up to $x_1+r/2$. At the first sampled time reaching or exceeding each such level, start an attempt. The overshoot is at most $b_0$. Count self-returns before the first exit from the band of distance $L$ around the level, during at most $H=\lfloor c_2 L^2\rfloor$ sampled steps. Every attempt finishes before reaching the next level for $L>2b_0$. The one-dimensional projected walk reaches each level almost surely by the elementary centered random walk oscillation theorem, or by stopping the bounded-increment martingale between that level and a lower barrier tending to minus infinity.

With probability bounded below by a positive constant after each start, at least $c_3L^2$ distinct sites are charged by that attempt. To verify this, first ignore exits. Self-returns have independent indicators with a fixed positive mean. The expected sum of squared occupation counts over the $H$ starting sites, counting repetitions, is at most
\[
                  H\left(1+2\sum_{i\ge1}\Pr_0(S_{b_0 i}=0)\right)
                     \le C H .
\]
Thus with probability at least $3/4$, there are at least $c H$ returns and the sum of the squared site counts is at most $C' H$, by Chebyshev and Markov with suitable constants and $H$ large. Cauchy–Schwarz yields $c' H$ distinct return sites. The probability of any exit within these steps is at most $C H/(L-b_0)^2$ by the martingale maximal inequality. Choose $c_2$ small and then $A$ large. This proves the claim including the stopping rule.

The bands are disjoint, so the rewards in $N_l$ add. Conditional on each start the expected exponential weight of its contribution is at most a constant $q<1$, since $\lambda L^2\ge A^2$. Iterate by the strong Markov property up to the first sampled crossing of $x_1+3r/4$. For $r\ge16L$ this gives an expected weight at most $C e^{-c r/L}$. A path contributing to (6) must reach the crossing by time $l$ since $i<b_0$. Its remaining expected number of visits to $y$, including all remainders, is bounded by $C(1+r)^{-2}$ uniformly in the crossing position, by the free Green estimate and bounded overshoot. Discard the subsequent gains. For $r<16L$ use the free estimate directly. This proves (1).

## 4. Gauge projection and scope

On the full grid the orthogonal projection onto $\overline{\mathrm{ran}\,D}$ is the strong limit of $D(L+t)^{-1}D^*$ as $t\downarrow0$ by polar decomposition. The massive kernel converges pointwise to $G_U$ by the free walk majorant. Each entry of the resulting projection involves at most four Green entries with unitary factors within one site of the corresponding edge bases. This gives (1) up to constants. In particular applying it to a point-supported vector in the adjoint link tangent space projects onto the closed space of infinitesimal gauge transformations, with an exponentially small expected far tail. The complementary projection has the same off-diagonal estimate.

The proof measures a fixed-color field moving in the sampled environment. The projected vertex directions in the adjoint case are redundant gauge directions. A scalar invariant subspace would contribute the ordinary massless Green function and violate (1). Neither control on the interacting singlet channel nor a bounded inverse of $L$ has been proved by this argument. In the retained problem $X=\bar\beta+b_G\log D_k$ and the length $O(\sqrt X)$ in (1) for fixed moments is measured in units $\ell_0/D_k$. A vanishing physical length for these kinematic kernels does not set a glueball scale.

**Prior work.** The walk expansion is the zero-potential case of the graph parallel-transport formalism in [Kassel and Lévy](https://arxiv.org/abs/1607.05201). The scalar comparison with weak killing is related to the square-root law for independent potentials of [Kosygina, Mountford and Zerner](https://arxiv.org/abs/0903.4928). Here the loss comes from averaging returns in a matrix kernel, and the link law can be correlated. [Greensite et al.](https://arxiv.org/pdf/hep-lat/0504008#page=1) study localization of eigenvectors numerically. A Green kernel norm estimate averaged over fields does not prove their eigenvector claims. The [adversarial audit](../reviews/covariant-green-audit.md) verifies (1)–(6) and the [independent proof](../reviews/covariant-screening.md) gives a stronger estimate. The [second audit](../reviews/covariant-moment-audit.md) verifies a uniform upper length $C(\sqrt X+(p/\log(2+p/X^2))^{1/4})$, even for the sum of norms of the lazy matrix kernels divided by 16. In particular the same order $\sqrt X$ works through $p=X^2$. No formal certification or priority claim.
