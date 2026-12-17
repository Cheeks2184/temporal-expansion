# What the bulk thermal pressure misses

Independent research review, 16 December 2026, GPT-6.3 Astra, extra-high effort. I examined the input to [three-direction packing](../proofs/log-packing.md) and [its base theorem](../proofs/log-period.md), as recorded at `fc77c9e26efba48db194ecfefc109b732e73d6fb`. The questions concern the finite-volume estimate. I assume the separate observable and reconstruction implications for its use. These are analytic arguments for independent review, without formal replay.

**Verdict.** Exponential decay of the bulk pressure alone fails as a comparison principle for permutation-symmetric ordinary traces, even with local reflection positivity, strictly positive Boltzmann weights and a simple top in each finite volume. There are linear and area-order obstructions. A projection onto zero electric center flux changes the Wilson log trace by at most a group constant. A useful sufficient replacement is **one spatial purity at fixed thermal period**. In conjunction with the moving bulk estimate, it controls all larger spatial finite-size errors by a three-dimensional bootstrap. Neither input is established here for the tuned Wilson action.

## 1. Which pressure, which limits?

Fix the compact simple group and faithful unitary representation, probability Haar, periodic untwisted plaquette law with cost $\beta(1-\operatorname{ReTr}U/d)$, full gauge-invariant space, one step of transfer and conjugated reflection reversing the normal links. Use the [prescribed witnesses](../proofs/window.md#1-regulated-question-and-units), $a=1/D_N$, $L=P_p$ in units of $\ell_0$, $n=L/a$, $b=\lceil c\log L/a\rceil$, $B=ab$, $c>0$. Freeze the parent $\beta_{Np}$ in **every** auxiliary rectangle and infinite-size limit below. Write $f(t,A)=\log Z_{\rm raw}(t,A)$, $u(A)=\log\lambda_0(A)$ for the raw top, and
\[
 X_t(A)=f(t,A)-t u(A).
\]
This retains the vacuum. Put $R^3=(R,R,R)$ in arguments. Define
\[
 h_t=\lim_{R\to\infty} R^{-3}f(t,R^3),\qquad
 h_\infty=\lim_{R\to\infty}R^{-3}u(R^3),\qquad
 p_t=h_t-t h_\infty=\lim_{R\to\infty}R^{-3}X_t(R^3).
\]
Thus $a^{-3}p_t$ is log trace per physical spatial volume in reference units. Pressure per spacetime volume divides this by $at$. The distinction costs at most a time factor in an exponential bound.

For an ordinary trace, $f/\mathrm{volume}$ decreases weakly in each side by the monotonicity of counting-measure $\ell^r$ norms. Assume its infimum finite, automatic for the Wilson law at each fixed coupling by bounded action per site. Rectangular limits here are infima. Also $u(A)=\lim_{t\to\infty} f(t,A)/t$ by the largest eigenvalue and a finite trace power. Thus the two infima for $h_\infty$ commute at this fixed regulator. In particular
\[
 \begin{split}
 X_b(n^3)&=n^3p_b+Y_b(n)-bY_\infty(n)\le n^3p_b+Y_b(n),\\
 Y_b(n)&=f(b,n^3)-n^3h_b\ge0,\qquad
 Y_\infty(n)=u(n^3)-n^3h_\infty\ge0.
 \end{split}                                                       \tag{1}
\]
The raw pressure comparison therefore has the wrong sign for discarding $Y_b$. Even the bounded Wilson interaction gives only a surface estimate this way. In a spatial tiling by $k^3$ boxes of side $n$, reconnecting periodic seams changes at most $9k^3bn^2$ based plaquettes, each by at most $2\beta$. Identify positive links by their starting site and direction. Divide the log comparison by $k^3$ and send $k$ to infinity to get $Y_b(n)\le18\beta b n^2$.

The **strong** bulk premise used for a rescue is $a^{-3}p_b\le \exp[-m B+o(B)]$ on the very witnesses of the packing bound, with subexponential losses uniform there. A bound after taking the spatial thermodynamic limit at each cutoff and then limits at each fixed physical time separately has an additional uniformity issue when the bare action depends on $p$. A pressure defined by taking $N\to\infty$ in the parent box first, then $p\to\infty$ at fixed physical time, is also distinct. No exchange with either outer limit is made in (1). The controls below include a failure even when the strong premise holds.

## 2. Zero bulk with linear growth

Here and in §4 the controls are spin systems. There is no Wilson identification. Start at spacing one and fix $0<q<1$. On a three-torus of sides $s=(s_1,s_2,s_3)$ use
\[
 W(s)=\sum_{i=1}^3(1+q^{\prod_{j\ne i}s_j})^{s_i},\qquad
 Z(r)=\prod_{i=1}^4 W(r_{\widehat i})^{r_i}.                         \tag{2}
\]
For each omitted axis take independent copies on every slice perpendicular to it. Each copy has a label $i$ constant throughout the three-torus and a bit constant on each plane normal to its chosen direction $i$. Weight each site with bit one by $q$. Impose constancy by nearest-neighbor equality. The bond matrices in a fixed direction have blocks indexed by the common label, each an identity or an all-ones matrix on the bits, hence are positive semidefinite. Free directions use all ones. Splitting site weights across the reflection gives reflection positivity. Permutations also permute fields.

For $s=(t,n,n)$ the spectrum is read off from
\[
 W(t,n,n)=(1+q^{n^2})^t+2(1+q^{tn})^n.
\]
The second summand expands into powers of $q^{nj}$ with integer multiplicities $2\binom nj$. The first level is strictly above one and simple. The same argument works for unequal transverse sides. A factor omitting time in (2) just rescales all levels, so every top in four dimensions is simple. Exactly
\[
 X_t(n^3)=3n\log\left(1+\frac{2(1+q^{tn})^n}{(1+q^{n^2})^t}\right).
\]
Hence $p_t=0$ for **every** $t$, while $X_b=(3\log3+o(1))n$ for every $b\sim c\log n$. This reaches the exponent one at the boundary of the sufficient condition in packing. In fact it holds whenever $b\ge1$ and $b q^{n^2}\to0$, including refinement with $n=L/a$. At fixed physical $L$ this last version diverges with the cutoff.

**Finite inner limits if parent dependence is allowed.** A different symmetric example avoids that divergence. Use a common label $j\in\mathbb N_0$ on all sites enforced by equality bonds, with site weight $e^{-\delta j}$, giving $Z(r)=(1-e^{-\delta\prod_i r_i})^{-1}$. These are ordinary geometric spectra with simple top and $p_t=0$ for every fixed $\delta>0$. Set $\delta=a^4 e^{-L}$ once for the parent and leave it unchanged in all auxiliary sizes. For every fixed physical time $T>0$, the inner limit of $X_{\lceil T/a\rceil}$ is
\[
 -\log(1-e^{-T L^3 e^{-L}}).
\]
Its density tends to zero as $L\to\infty$, yet at $T=c\log L$ the value is $L-3\log L-\log(c\log L)+o(1)$. Replacing $L$ in the exponent of $e^{-L}$ by any prescribed $g(L)/\log L\to\infty$, $g(L)=o(L^3)$, gives growth asymptotic to $g(L)$. This uses a tuned field on an unbounded alphabet. It demonstrates the freedom in general parent-indexed trace families and makes no claim about the actual running coupling. The control in §4 uses one fixed finite-state interaction and no forbidden configurations.

## 3. A one-measurement rescue

Freeze $b$ as a spectator and vary **only the three spatial lengths**. For any integer $r\ge2$ with $2r\le n$ assume
\[
 F_r=2f(b,r,2r,2r)-f(b,2r,2r,2r)\le 1/16.                         \tag{3}
\]
This is a purity at least $e^{-1/16}$ along the short spatial direction on a compactified system. It can for example be tested at $r=\lfloor n/2\rfloor$. There is no restriction that $ar$ stay bounded. I obtain
\[
                  Y_b(n)\le112 F_r^2,\qquad
             X_b(n^3)\le n^3p_b+112 F_r^2.                          \tag{4}
\]
At $n=2r$ the constant 112 can be replaced by 14. The same proof works for a two-dimensional array with only two varying directions, with volume powers changed accordingly as detailed below.

**Proof.** Use the [short-axis recurrence](../proofs/purity.md#3-an-integer-growth-comparison) in the reduced dimension. For a probability vector $p$ of trace weights at length $r$, let $x=-\log\sum p_i^2$, and $g$ denote the negative log purity after squaring and renormalizing these weights. For $0\le x\le0.30$,
\[
 1-e^{-g}=2 e^{2x}\sum_{i<j} p_i^2p_j^2
 \le (e^x-1)^2/2,\qquad g\le \tfrac34 x^2.
\]
Indeed $e^x-1\le x/(1-x/2)$ by the Taylor coefficients, and $-\log(1-y)\le y/(1-y)$ leaves denominator $2(1-x/2)^2-x^2\ge1.355>4/3$.

Let $A_j$ denote the same short-axis defect as (3) with $j$ of the two long spatial sides already doubled from $2r$ to $4r$, so $A_0=F_r$. Let $g_j$ be its squared-weight defect. In doubling a remaining long side, the negative log purity in the box with short side $r$ enters $A_{j+1}$ with coefficient $-2$. The corresponding purity cost in the box with short side $2r$ is exactly $g_j$ by spatial permutation. Therefore
\[
 A_{j+1}\le2A_j+g_j,\qquad F_{2r}=g_2.
\]
For $F=F_r\le1/16$, $A_1\le2.047F<0.128$, $A_2\le2.096 A_1\le4.3 F<0.30$. Thus every $g_j\le14 F^2$, and the next defect is at most $14F^2\le(7/8)F$.

Write $f_b(s)=f(b,s,s,s)$. Doubling the three spatial sides starting at $s=2r$ now gives
\[
 f_b(s)-2^{-3} f_b(2s)
   =g_0/2+g_1/4+g_2/8\le (7/8)14F^2.
\]
Sum dyadically with weights $8^{-k}$. The decay just proved gives $Y_b(2r)\le(7/8)14F^2/(1-(7/8)^2/8)\le14F^2$. Choose $k$ with $s=2^{k+1}r\le n<2s$ and use the decrease of $Y_b(s)/s^3$ to conclude (4). In two dimensions omit $A_2,g_2$, use $g_1$ for the next scale, and replace $7/8$ in the telescoping numerator by $3/4$ and $8^{-k}$ by $4^{-k}$. The bound at $2r$ is still $14F^2$. In either case $14F_{2^k r}\le(14F_r)^{2^k}$ for all $k\ge0$.

**Consequence.** With the strong bulk estimate in §1 at $c=3/m$, (4) gives $X_b\le L^{o(1)}$ in the sense of an upper bound by every positive power, so [packing](../proofs/log-packing.md) gives $m/\ell_0$ in every covered phase. With an exact constant prefactor it gives $X_b=O(1)$. A fixed polynomial loss in physical time is harmless. The general sufficient error is the weighted sum of the three spatial purity costs above over dyadic enlargements starting at $n$, bounded by $O(L^\alpha)$ for $\alpha<1$. The sum is exactly $Y_b(n)$ even without (3). It can overcount if the vacuum term in (1) cancels a large part. Condition (3) replaces the whole sum with one check. It does not follow from the bulk premise.

In particular, if the strong bulk bound holds on the full run but a covered phase has edge below $m/\ell_0$, then on every sufficiently large selected period and every sufficiently fine mesh there, **all** $2\le r\le n/2$ must fail (3). Otherwise, choose good meshes at each of an unbounded set of periods and apply (4) there. This is a test for the obstruction on compactified lattices without fitting a screening mass.

## 4. Strictly positive local example with an area term

To test whether hard constraints were essential, take six independent Ising fields at every four-dimensional site, one per coordinate pair. Each interacts along just its two indicated axes. The positive agreement and disagreement weights are $1,q$, with $0<q<1$, no field. The two-spin bond matrix has eigenvalues $1\pm q$ and unused bonds have all entries one. Hence the one-step kernels are positive semidefinite, entrywise strictly positive, with simple Perron top. They give ordinary periodic traces in all directions. This single finite-state action is nearest-neighbor, translation invariant and permutation symmetric after relabeling fields.

Write $I(t,n)$ for one plane's partition sum in counting measure and $X_t^I(n)$ for its top-normalized log. The four-dimensional answer is exactly
\[
 X_t(n^3)=3n^2 X_t^I(n).                                              \tag{5}
\]
Spatial-only planes multiply the raw transfer's top to the requisite power and cancel. This is the plane construction of [the equal-side control, §3](purity-cube.md#3-all-four-directions) with a strictly positive Ising interaction. For any prescribed $c>0$, choosing $0<1008q<\min(7/8,e^{-18/c})$ gives exponentially small $p_t$ and
\[
 X_b(n^3)=(3\log2+o(1))n^2,\qquad n^3p_b=o(1)                        \tag{6}
\]
for $b=\lceil c\log n\rceil$ at spacing one. The estimates also cover $0<a\le1$, $n=L/a$, $b=\lceil c\log L/a\rceil$ as $L\to\infty$.

**High-temperature estimate.** On the dual square torus set
\[
 H(t,n)=2^{-tn}\sum_\sigma \prod_{xy}(1+q\sigma_x\sigma_y).
\]
This has ordinary positive transfer traces with the factor $2^{-tn}$ distributed per site. Its expansion sums $q^{|C|}$ over all even dual subgraphs $C$, so $H\ge1$. In the two-dimensional version of §3,
\[
 F_3=2\log H(3,6)-\log H(6,6)\le72\log(1+q)\le72q .
\]
Thus $F_3\le1/16$. Write $h=\inf_{t,n}\log H(t,n)/(tn)$ and $Y(t)=\log H(t,t)-t^2 h$. At $s=3\cdot2^{k+1}$ the dyadic bound gives $Y(s)\le(1008q)^{2^{k+1}}/14$. For $s\le t<2s$ use $Y(t)\le4Y(s)$, so
\[
 Y(t)\le (4/14)e^{-\mu t},\qquad
 \mu=\tfrac16\log(1/(1008q))>3/c,\qquad t\ge6 .
\]
For $n\ge t$, spatial monotonicity of $\log H/(tn)$ and the lower bound $\log\lambda_0^H(n)\ge nh$ give $0\le X_t^H(n)\le nY(t)/t$.

**Torus sectors.** The broken bonds of a periodic spin configuration form an even dual subgraph of zero mod-two homology, and every such subgraph comes from precisely two spin configurations by integration from one reference spin. Hence $I=2H_0$, where $H_0$ retains just that homology class. Averaging over the four seam signs in $H$ extracts $H_0$ by character orthogonality. Each signed spin partition sum is positive since $q<1$, so
\[
                  H/2\le I\le 2H.
\]
For the torus duality projection, compare [Bugrij and Shadura](https://arxiv.org/abs/hep-th/9703037). In particular $\lambda_0^I(n)=\lambda_0^H(n)$ by the large-time limit at fixed $n$, and $p_t=3\lim_{n\to\infty}X_t^I(n)/n\le 3Y(t)/t$. The last inequality gives a cutoff-uniform physical bulk rate for any $0<m<\mu$ once $B=at\ge6$, since $a^{-3} e^{-\mu B/a+mB}$ is uniformly bounded there.

As a normalization check I enumerated the $2^{tn}$ spin assignments on $3\times3$ and $3\times4$ tori at $q=1/5$ with rational arithmetic. For each seam sign pair $(u,v)\in\{\pm1\}^2$ multiply $q$ by the respective sign on wrapping bonds of $H$. Both sums gave $\sum_{u,v}H_{u,v}=2I$ exactly. This checks the projection factor outside the small-$q$ regime. The exponential estimate above uses the proof at small $q$.

For a sharper lower bound, every nonzero class contains a simple winding cycle of length $l\ge\min(t,n)$ by edge decomposition. Removing a specified occupied cycle injects into even subgraphs and extracts a factor $q^l$. There are at most $4tn\,3^{l-1}$ candidate walks. Thus
\[
 0\le1-H_0/H\le C(q)tn(3q)^{\min(t,n)} .
\]
For the times in (6), $c\log n\le b\le n$ eventually, since $\log(L/a)\le a^{-1}\log L$ when $L\ge e$. The last error tends to zero, $X_b^H(n)=o(1)$ and $n^3p_b=o(1)$. Now $X_b^I(n)=X_b^H(n)+\log(2H_0/H)$ proves (6). For a fixed nonzero mesh this growth also violates the desired bound for any smaller $c$ by monotonicity in time. The remainder is a family of nearly degenerate plane choices. No gapless infinite-volume physical particle has been inferred from it.

## 5. Gauge projection and the question left open

For the actual periodic Wilson transfer, projection onto local gauge invariants already occurs by integration over the temporal links. Noninvariant directions have zero transfer and contribute nothing to positive powers. For **electric center flux** let $K=Z(G)^3$ act on spatial links by multiplication by the specified central element across each of three fixed cuts. This preserves spatial plaquettes, simultaneous temporal transport and Haar measure, and commutes with gauge averaging. The action on slice functions is by pullback $U_z$. The positive simple Perron vector is invariant by uniqueness and positivity. With $T$ divided by its top, set $P_0=|K|^{-1}\sum_z U_z$. Then
\[
 \frac{\operatorname{Tr}T^b}{|K|}
 \le \operatorname{Tr}(P_0T^b)\le\operatorname{Tr}T^b,\qquad
 0\le X_b-X_b^{(0)}\le3\log |Z(G)| .                               \tag{7}
\]
The first inequality keeps the identity in the sum. Each $\operatorname{Tr}(U_zT^b)$ is nonnegative by integrating the positive kernel between a slice and its transform, valid by factoring into Hilbert–Schmidt kernels at $b\ge2$. The upper bound uses the commuting orthogonal projection. This also proves equality of bulk log densities. Finiteness of the center holds for the compact simple Lie groups here. For centerless groups (7) is equality. A bounded number of global symmetry sectors of this type cannot account for (6), and a decoupled neutral factor survives the projection unchanged.

Thus one may test the **thermal upper bound** in the trivial electric sector and lift it to the full trace at constant cost. Rotating an already projected trace in a purity proof needs a new justification because its averaging twists involve the distinguished time direction. The additive constant need not preserve a small purity threshold. Formula (7) does not treat fixed bundle topology, a phase chosen after the limits, or an arbitrary observable subnet. None of the spin controls is a pure compact-simple Wilson law. The remaining concrete question is whether the single spatial ratio (3) at compact time $b$ can be bounded on the same family as a strong bulk estimate, or whether one can exploit the signed cancellation in (1) when (3) fails. A physical gap and full Yang–Mills identification remain open.

**Source scope.** [Lüscher, DESY 76/54](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf) and [Osterwalder–Seiler (1978)](https://www.sciencedirect.com/science/article/pii/0003491678900398) are the lattice positivity background. [De Forcrand and von Smekal, v2, (5)](https://arxiv.org/pdf/hep-lat/0107018v2#page=2) give the temporal-twist Fourier convention. [Langelage, Münster and Philipsen, v2, (12)](https://arxiv.org/pdf/0805.1163v2#page=5) use the thermal vacuum subtraction in a strong-coupling calculation. [Grover, v1, §III](https://arxiv.org/pdf/2611.07400v1#page=4) treats rotation and higher-dimensional doubling. I used the [project recurrence](../proofs/purity.md) with one direction held fixed. The prior [information test](information-pressure.md#5-from-the-budget-to-the-energy-edge) uses a different additional input on local observations. No external result cited here supplies either Wilson estimate. The arXiv preprints are linked under their respective licenses, including the [legacy terms](https://arxiv.org/licenses/assumed-1991-2003/) on older records and CC BY 4.0 for Grover. No reuse license is presumed for the publisher pages or scans. No external text or code was imported. No priority claim is intended.
