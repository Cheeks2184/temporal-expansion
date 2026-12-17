# Sharp moments of a thin Wilson rectangle

**Independent mathematical challenge, GPT-6.3 Astra, 16 December 2026.** I received the question and a cubic bound by reflection. I used the conventions of [the larger-box draft](../proofs/maxwell-scale.md) and [the axial-tree review](maxwell-scale.md#4-thin-rectangles-and-an-axial-tree), respectively SHA-256
`fecdae7ce0664f64802d6fbadea0e118a62fe9e064efa378015f359c4bd7c2d0` and
`7223db4e3c7c71bacf8adb6c64c368fd9faf3d8fb6bc8922a12546a824dab483` at checkout `aa4573ba280e598dab1d5838d7aaaec297a0971c`. The arguments below are analytic proposals for separate review. No formal certification or priority claim.

**Verdict.** The quadratic estimate holds. For every fixed faithful $G\subset U(d)$ of positive Lie dimension, every $\beta\ge1$, every untwisted periodic four-lattice with sides at least two and every $1\le r\le N$ along a period $N$,
\[
 c_G\min\{1,(r/\beta)^2\}
 \ \le\ \mathbb E\|1-U_{1\times r}\|^4
 \ \le\ C_d\min\{1,(r/\beta)^2\}.                                    \tag{1}
\]
In particular, the length exponent is sharp on large tori with $1\ll r\ll\beta$. The upper bound holds for all $\beta>0$ and also for finite groups. More generally,
\[
   \big(\mathbb E\|1-U_{1\times r}\|^p\big)^{1/p}
          \le C_d\sqrt{pr/\beta},\qquad p\ge2 .                          \tag{2}
\]
The side assumption $\min L_j\ge\log\beta$ is unnecessary. As usual with short periods, count each positively based link and plaquette once, even when two parallel links join the same pair of sites. If a period of one is allowed under the question's logarithmic condition, then $\beta\le e$ and the requested upper estimate follows from $\|1-U\|\le2$.

The essential step is to transport a test direction along the two long sides. The Wilson action in that direction is an exact Gaussian **kernel**. Fourier transformation bounds a complex source by the cost of a Gaussian shift. A finite polynomial space keeps the trace finite and recovers the desired moment exactly.

## 1. The path variable and its moment

All lengths are in sites. Use probability Haar on positive links, inverses on reversed links, all sectors, the real space $E=M_d(\mathbb C)$ of dimension $D=2d^2$ with $(A,B)=d^{-1}\operatorname{ReTr}(A^*B)$, and action $\beta\sum_f\|1-U_f\|^2/2$. Choose the long direction as transfer time. Write $x,y$ for successive spatial slice fields, $u$ for the intervening array of temporal links and $V(x)$ for the spatial plaquette cost without $\beta$. Put
\[
  (u\cdot y)_{ij}=u_i y_{ij}u_j^{-1},\qquad
  W(x,u,y)=e^{-\beta(V(x)+V(y))/2}
      \prod_{a}e^{-\beta\|x_a-(u\cdot y)_a\|^2/2},\qquad
  T(x,y)=\int W(x,u,y)\,du .
\]
The product is over spatial bonds. This is the [standard transfer](electric-test.md#1-the-two-derivatives) with reflection reversing temporal links and swapping the two slices. The scalar transfer $T$ is positive semidefinite. Before integrating $u$ the kernel at $u=1$ is positive by Gaussian Fourier transformation on the real matrix coordinates. It commutes with gauge rotations of the slice. Integrating $u$ composes it with the orthogonal projection given by Haar averaging. Thus $T$ is Hilbert–Schmidt and
\[
       Z=\operatorname{Tr}T^N=\|T\|_{\mathcal S_N}^N>0 .
\]
Here $\mathcal S_N$ denotes the Schatten class. All traces below use the same finite thermal period with no vacuum projection.

Fix the short bond $e=(i,j)$ and write $R_u A=u_i A u_j^{-1}$, an orthogonal representation of the slice gauge group on $E$. For successive temporal arrays $u_k$ put $Q_0=I$, $Q_{k+1}=Q_kR_{u_k}$. For real deterministic weights $w_k$ define
\[
  Y=\sqrt\beta\sum_{k=0}^{r-1}w_k Q_k(x_{k,e}-R_{u_k}x_{k+1,e}),
  \qquad s^2=\sum_{k=0}^{r-1} w_k^2 .
\]
With every $w_k=1$, $Y=\sqrt\beta(x_{0,e}-Q_rx_{r,e})$, so $\|Y\|=\sqrt\beta\|1-U_{1\times r}\|$ by right multiplication by $(Q_rx_{r,e})^*$. At $r=N$, $x_N=x_0$ but $Q_N$ still contains the two temporal holonomies.

Use a uniform auxiliary direction $\theta$ on the real unit sphere of $E$. A step maps it to $R_u^{-1}\theta$, so at step $k$ the direction is $Q_k^{-1}\theta$. On the complex $L^2$ of slice and sphere, set
\[
 (\mathcal K_z f)(x,\theta)=\int W(x,u,y)\, e^{z h(x,\theta,u,y)}
                f(y,R_u^{-1}\theta)\,dy\,du,\qquad
 h=\sqrt\beta(\theta,x_e-R_u y_e).                                      \tag{3}
\]
The exponent summed over $r$ weighted steps is $z(\theta,Y)$.

Let $P_m$ project in the sphere variable onto restrictions of polynomials of degree at most $m$, of dimension $b_m\le\binom{D+m}{m}$. Let $K_z=P_m\mathcal K_zP_m$ on that range, and $J$ embed the scalar slice space as functions constant on the sphere. Define
\[
 F_m(z)=Z^{-1}\operatorname{Tr}\!\left[
       J^* K_{zw_0}\cdots K_{zw_{r-1}} J T^{N-r}\right].                \tag{4}
\]
The compressed kernels in $x,y$ are bounded finite matrices and entire in Hilbert–Schmidt norm, by compactness for each fixed $\beta$ and locally uniform power series. Products of $N\ge2$ such factors, with bounded endpoint maps, give entire traces by Schatten Hölder. In particular the cyclic kernel integrals in (4) are justified by the Hilbert–Schmidt trace pairing.

For each $0\le j\le m$ we have exactly
\[
              F_m^{(j)}(0)=\mathbb E\int(\theta,Y)^j\,d\theta .          \tag{5}
\]
Indeed, in the differentiated product start at the right with a constant in $\theta$. Each rotation preserves degree and taking $l$ derivatives on a step multiplies by a polynomial of degree $l$. The accumulated degree never exceeds $j$, so all intermediate projections act as identities. The remaining product has the ordinary cyclic Wilson density and the sum of the transported insertions from (3). In particular one must **reset** the direction with $J,J^*$ even at $r=N$. Taking the trace on the auxiliary space without this reset would weight the closing rotation. No equality of generating functions beyond order $m$ is needed.

## 2. The complex source costs only a quadratic factor

For all real $a,b$,
\[
        \|K_{a+ib}\|_{\mathcal S_N}
         \le e^{a^2/2}\|K_{ib}\|_{\mathcal S_N}
         \le e^{a^2/2} (b_m Z)^{1/N}.                                  \tag{6}
\]
Here the real number $b$ is a frequency and $b_m$ is the auxiliary dimension. The distinction between operator positivity and an entrywise bound is important when $N$ is odd.

To prove this, remove just the factor $e^{-h^2/2}$ from $W$ in (3) at $z=0$, leaving the orthogonal complement on $e$. Denote this new lifted operator by $L$. It is positive semidefinite. At fixed $\theta$ and $u=1$ its spatial kernel on the marked link is
\[
        \exp[-\tfrac\beta2\|(I-\theta\otimes\theta)(x_e-y_e)\|^2],
\]
positive by the Gaussian characteristic function. The other link kernels and the spatial half-weights preserve positivity. This defines a bounded positive operator acting separately at each $\theta$. It commutes with
\[
                f(y,\theta)\longmapsto f(u^{-1}\cdot y,R_u^{-1}\theta)
\]
by simultaneous rotation of the matrix difference and the direction. Averaging these unitaries gives a commuting orthogonal projection. Changing the integration variable to $u\cdot y$ shows that composition with this projection gives exactly $L$. No Schatten assertion is needed on the uncompressed sphere space.

Let $M_q$ be multiplication by $e^{iq\sqrt\beta(\theta,x_e)}$ and set $B_q=P_m M_q L M_q^*P_m\ge0$ on the compressed space. The multiplier on its step is $e^{iqh}$ because the terminal direction is $R_u^{-1}\theta$. For a real standard Gaussian $\xi$ the scalar identity
\[
   e^{-h^2/2+(a+ib)h}=e^{a^2/2}\mathbb E_\xi[e^{-ia\xi}e^{i(\xi+b)h}]
\]
therefore gives
\[
   e^{-a^2/2}K_{a+ib}=\mathbb E_\xi[e^{-ia\xi} B_{\xi+b}],
        \qquad K_{ib}=\mathbb E_\xi B_{\xi+b}\ge0 .
\]
The integrals exist at least in weak operator sense by uniform boundedness. Cauchy–Schwarz in the positive forms and in $\xi$ bounds the absolute pairing of the first operator between $f,g$ by
$\langle f,K_{ib} f\rangle^{1/2}\langle g,K_{ib}g\rangle^{1/2}$.
Thus $e^{-a^2/2}K_{a+ib}=K_{ib}^{1/2} C K_{ib}^{1/2}$ for a contraction $C$. Indeed the pairing descends to a bounded form on the range of $K_{ib}^{1/2}$, extends to the closure, and can be set to zero on its orthogonal complement. Schatten Hölder gives the first inequality of (6).

For the second, the matrix kernel $K_{ib}(x,y)$ has operator norm at most $T(x,y)$, since the phase and the pullback of the sphere rotation are unitary before compression. Positivity now gives
\[
 \|K_{ib}\|_{\mathcal S_N}^N=\operatorname{Tr}K_{ib}^N
 \le b_m\int\prod_{k=0}^{N-1} T(x_k,x_{k+1})\,\prod_{k=0}^{N-1}dx_k
 =b_m Z,\qquad x_N=x_0 .
\]
This uses the finite matrix trace inside the cyclic integral, bounded by its dimension times the product of operator norms. Replacing the positive operator by a generic signed kernel at this step would not justify the equality on odd periods.

## 3. Extraction and consequences

Apply (6) to each factor of (4) and Schatten Hölder with $N$ factors, using $\|J\|=1$. The entire normalization cancels, leaving
\[
       |F_m(z)|\le b_m^{r/N}\exp\big((\operatorname{Re}z)^2s^2/2\big).
\]
For even $m\ge2$ and $s>0$, use Cauchy's formula at radius $\sqrt m/s$ with (5) to get
\[
        \mathbb E\int |(\theta,Y)|^m\,d\theta
              \le m!\,b_m^{r/N}(e s^2/m)^{m/2}.                         \tag{7}
\]
Here $e$ in the numerical factor is Euler's number. The case $s=0$ is immediate. Since $\int |(\theta,Y)|^2\,d\theta=\|Y\|^2/D$, Jensen bounds the left side below by $D^{-m/2}\mathbb E\|Y\|^m$. For $m=4$ the exact spherical factor is $3/[D(D+2)]$, by rotation invariance or the radial decomposition of a standard Gaussian. In particular an admissible upper constant in (1) is
\[
   C_d=\max\left\{16,\frac{e^2}{2}D(D+2)\binom{D+4}{4}\right\}.
\]
For fixed $D$, $b_m^{1/m}$ stays bounded. Taking roots in (7), using $r/N\le1$, $m!\le m^m$ and rounding $p$ up to an even integer yields $(\mathbb E\|Y\|^p)^{1/p}\le C_d s\sqrt p$. This gives (2). In fact, for any $0<c<1/2$,
\[
       \mathbb E\exp\!\left(c\beta\,\|1-U_{1\times r}\|^2/r\right)
                 \le C_{d,c} .
\]
Indeed for $m=2k$ the exact spherical factor is $(1/2)_k/(D/2)_k$ with rising factorials, obtained by taking the ratio of the $2k$-th moments of one component and the radius of a standard Gaussian. Its reciprocal grows only polynomially in $k$, as does $b_{2k}$. By (7) the $k$-th term in the exponential series for $c\|Y\|^2/s^2$ is bounded by a polynomial in $k$ times $c^k(2k)!(e/(2k))^k/k!$, which is $O((2c)^k)$ times a polynomial by Stirling's formula. The weighted form controls deterministic linear combinations of transported one-step differences in the same strip. It makes no independence claim.

In particular any ordered axial chord built from at most three conjugated strips of length at most $M$ has $L^p$ distance to identity at most $C_d\sqrt{pM/\beta}$ by bi-invariance and Minkowski. Conditioning on an event of probability at least $1/2$ increases this by at most $2^{1/p}$. On a fixed small chart the corresponding scaled log therefore has fourth moment $O_d(M^2)$. This directly supplies the moment input in [the axial estimates](maxwell-scale.md#4-thin-rectangles-and-an-axial-tree). It does not by itself certify the other changes of variables or a larger total-variation range.

## 4. A matching lower bound and controls

Assume $\dim G>0$ with the faithful fixed representation. Let $H$ be the orthogonal complement in $\mathbb C^d$ of the vectors fixed by $G^\circ$. It has positive dimension and is $G$-invariant by normality. For one link $g$ conditional on all others write its Haar density as $p(g)$. For $X$ in a fixed orthonormal Lie algebra basis let $\partial_X$ act by $g\mapsto g\exp(tX)$. Uniformly in the other links,
\[
      |\partial_X^2\log p|\le C_G\beta,\qquad
      \mathbb E_p(\partial_X\log p)^2=-\mathbb E_p\partial_X^2\log p
                 \le C_G\beta .
\]
Only the six incident plaquettes contribute and each second derivative of their fixed smooth cost is bounded. The identity integrates $\partial_X^2 p$ against Haar.

For any unit vector $v\in H$, some basis element $X$ satisfies $\|Xv\|^2\ge c_G>0$, by compactness and the absence of common Lie algebra fixed vectors on $H$. Use the ordinary vector norm here. With $f(g)=gv$ and $\bar f=\mathbb E_p f$, Haar integration by parts gives
\[
 \|Xv\|^2
 =-\mathbb E_p\,\operatorname{Re}\langle f-\bar f,
             gX^2v+(\partial_X\log p)gXv\rangle
 \le (1-\|\bar f\|^2)^{1/2} C_G\sqrt{1+\beta}.
\]
Consequently $\|(\mathbb E_p g)|_H\|_{\rm op}\le1-c_G/(1+\beta)$ with a possibly smaller constant. This also holds on reversal by taking adjoints.

Condition on all links except those on one long side. No two of the $r$ selected links share a plaquette, since they are parallel at the same transverse position and at distinct times. Each occurs exactly once in the loop, including at $r=N$, and the opposite side is disjoint. Thus they are conditionally independent with the preceding one-link laws. Multiply the conditional means on $H$, keeping the remaining unitary factors. On $H^\perp$ use just norm at most one. Averaging gives
\[
   \mathbb E\|1-U_{1\times r}\|^2
      \ge \frac{2\dim H}{d}\left(1-e^{-c_G r/(1+\beta)}\right).
\]
Jensen yields the lower bound in (1). This uses the side-conditioning argument of Chatterjee cited below with a quantitative Fisher information estimate.

**Uniformity check.** A single constant independent of the representation dimension would fail even on the full Wilson law. Take the diagonal torus $U(1)^d\subset U(d)$ and $\beta=d$. Its $d$ coordinates are independent scalar Wilson systems at coupling one, because the action uses the normalized trace. For $r=1$ the last lower estimate in the scalar system gives an absolute positive lower bound on the expected normalized squared distance of the diagonal plaquette. Its fourth moment is therefore bounded away from zero as $d\to\infty$, including on sides above $\log d$. This is consistent with (1) for each fixed representation. The lower bound also needs a nontrivial identity component, as the trivial group already shows.

**Limits of the argument.** For a cyclic density $\prod T(x_i,x_{i+1})$, even strict positivity and symmetry of $T$ do not ensure a forward Markov chain on the observed slices. Given $x_0,\ldots,x_k$, the density of $y=x_{k+1}$ is proportional to $T(x_k,y)T^{N-k-1}(y,x_0)$ for $k\le N-2$. Take $N=3$ and a two-state kernel with diagonal 2 and off-diagonal 1. For $x_1=0$ the conditional probability of $x_2=0$ is $4/5$ if $x_0=0$ and $1/2$ if $x_0=1$. The proof retains the closing factor throughout. The Gaussian identity uses the actual Wilson action. An arbitrary reflection-positive system need not admit the same insertion. No continuum limit, spectral gap, phase selection, or commutation of limits follows. In particular (2) becomes uninformative for $r\gg\beta$.

**Exploratory check of (5)–(6).** A small transfer calculation tested the closing convention, separately from the proof. Use $N=3$, $\beta=1.7$, two opposite spatial bonds $x_1,x_2$ taking values in the cube roots of unity, a uniform relative gauge rotation $g$ in the same group acting by $(g x_1,\bar g x_2)$, and toy potential $V(x)=0.36(1-\operatorname{Re}(x_1 x_2))$. Mark the first bond. For replay use the nine Fourier modes $-4,\ldots,4$ of the circle and 96 equally spaced angles to compress (3), replacing the source exponential by its degree-four series for (5). Compare $4!$ times the fourth coefficient of (4) with $3/8$ times the mean of $|Y|^4$ by summing over all $9^3 3^3$ paths and relative rotations. For $w=(1,1,1),(1,-.75,.3),(1,-1)$ the derivatives were respectively $.75091886,1.12487348,1.78970746$, with absolute discrepancies below $3\cdot10^{-14}$ before rounding. At $a=.43,b=.71$ the two successive ratios in (6) were $.91717$ and $.97307430$. **Integration correction.** The original second number $.92138$ was the cube of the second norm ratio, as identified in the [independent replay](wilson-strip-audit.md#2-independent-numerical-controls). These are floating-point checks of a reduced model, with no rigorous enclosure or four-dimensional simulation.

## Prior art checked

* [Bali, hep-ph/0001312v2, (4.20)](https://arxiv.org/pdf/hep-ph/0001312v2#page=31) records the classical rectangular bounds on the **mean trace** and cites Simon and Yaffe. [Naor, Peres, Schramm and Sheffield, math/0410422v1, Lemma 4.3](https://arxiv.org/pdf/math/0410422v1#page=9) give a forward and backward martingale decomposition for stationary reversible chains. The cyclic conditioning above obstructs a direct invocation. Both arXiv records link to [assumed nonexclusive distribution terms](https://arxiv.org/licenses/assumed-1991-2003/).
* [Faria da Veiga and O’Carroll, arXiv:2205.07376v2, Theorem 4 and §VI.5](https://arxiv.org/pdf/2205.07376v2#page=31) treat generating functions of scaled traced plaquette fields via multiple reflection. The present insertions transport one direction through the temporal links and sum matrix differences before taking a moment. [Chatterjee, arXiv:2006.16229v5, Lemmas 12.2–12.3](https://arxiv.org/pdf/2006.16229v5#page=32) proves a fixed-coupling perimeter upper bound on the trace by conditional contraction of links on one side. Section 4 gives the explicit $1/(1+\beta)$ contraction deficit needed here, on the subspace moved by $G^\circ$. Both arXiv records link to [nonexclusive distribution terms](https://arxiv.org/licenses/nonexclusive-distrib/1.0/).
* I found no statement of (6) or (7) for transported strip insertions in this limited check. No third-party text or code incorporated. A separate audit should check in particular positivity after deleting the single directional Gaussian, the finite-degree compression in (5), and the reset of the direction at a full period.
