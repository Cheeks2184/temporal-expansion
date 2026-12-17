# A short-axis purity of 0.943 suffices

Independent statement-first review, 16 December 2026, GPT-6.3 Astra. The question at checkout `9bd1ed16` supplied the threshold, the suggestion to try integer rescaling and a binary Rényi comparison. No proposed proof was supplied. The following is an independent analytic derivation. I checked the numerical margins by rational arithmetic. No Lean replay or Wilson estimate is claimed.

## Result and scope

**Yes**, with $c=1/100$ and $n\ge 10^4$. In fact every spatial torus with integer sides $M_j\ge2n$ works. Assume one permutation-symmetric array $0<Z<\infty$ on integer four-tori with, for each axis $i$ and fixed transverse sides, the **same** nonnegative spectrum for every length $t$ of axis $i$,
\[
 Z(\ldots,t,\ldots)=\sum_\alpha \lambda_\alpha^t .
\]
Use ordinary multiplicities and convergent sums. Lengths at least $n$ suffice. The test is
\[
 P(n)=Z(2n,2n,2n,2n)/Z(n,2n,2n,2n)^2\ge 943/1000 .
\]
Write $\rho_\alpha=\lambda_\alpha/\lambda_0$ in decreasing order for the time transfer at the target spatial sizes. Then the top is simple,
\[
 \rho_1\le e^{-c/n},\qquad
 \sum_{\alpha>0}\rho_\alpha^L\le e^{-cL/n}
 \quad (L\ge \lceil\max_j M_j/2\rceil).
 \tag{1}
\]
The bound is on the physical transfer rate in lattice steps. With only one positive eigenvalue the excited trace vanishes and the rate convention is $+\infty$. This criterion alone cannot ensure a finite excited edge.

## Binary comparison

At an array point $A$ with $A_i$ even define $D_i(A)=2\log Z(A_i/2,A_{-i})-\log Z(A)$, using the indicated coordinate in its original position. Write $p$ for the normalized weights of the half-length trace, $C=\sum p_\alpha^2=e^{-D_i}$, and $q_\alpha=p_\alpha^2/C$ for the full-length weights. Use
\[
 b(x)=(1,x)/(1+x),\quad
 E(x)=-\log\|b(x)\|_2^2=2\log(1+x)-\log(1+x^2),\quad
 B(x)=x^2(1-2\log x),\quad B(0)=0 .
\]
Both scalar functions increase on $[0,1]$. If $D_i\le E(x)$, $0\le x<1$, choose $y\le x$ with $D_i=E(y)$. The maximum $t$ of $p$ satisfies $t\ge C>1/2$, and $C\le t^2+(1-t)^2$ gives $t\ge1/(1+y)$. Thus the excited sum relative to the largest weight is at most $y$.

For $1<s<2$ the power sum of $p$ is at most that of $b(y)$, and for $s>2$ it is at least that of $b(y)$. Here is a countable proof. Exclude the trivial point mass. Put $z=(C-t^2)/(1-t)$ and apply Jensen to $u^{s-1}$ on the other entries sampled with probabilities $p_\alpha/(1-t)$. This bounds the power sum above for $1<s<2$, below for $s>2$, by
\[
 F_s(t)=t^s+(1-t)z^{s-1}.
\]
Between $1/(1+y)$ and $t$, with $C$ fixed, $v=t/z\ge1$. The derivative is $z^{s-1}[s v^{s-1}+s-2-2(s-1)v]$. The bracket vanishes at 1 and its derivative in $v$ is $(s-1)(s v^{s-2}-2)$. This proves both comparisons by evaluation at the binary endpoint.

Consequently, for $1<r\le2$, if $A^{i,r}$ scales side $i$ by $r$ with both half-lengths integral,
\[
 D_i(A^{i,r})=2\log\sum p_\alpha^r-\log\sum p_\alpha^{2r}
 \le E(y^r)\le E(x^r).
 \tag{2}
\]
Also $H_r(q)=-\log(\sum q_\alpha^r)/(r-1)\le H_r(b(y^2))\le H_1(b(y^2))\le B(x)$. The first inequality uses the $2r$ comparison, the second follows by Jensen, and the last uses $\log(1+w)\le w$. No derivative of an infinite trace or entropy at order one is needed.

## One integer step

For $i\ne j$, stretching $j$ by $s>1$ gives the exact identity
\[
 D_i(A^{j,s})=s D_i(A)+(s-1)
 [H_s(q_j(A))-2H_s(q_j(A_i/2,A_{-i}))].
 \tag{3}
\]
Here $q_j$ means the normalized weights at the **displayed full** $j$ length. Drop the subtracted term. The first entropy is bounded by $B(x)$ whenever $D_j(A)\le E(x)$. Only the old $j$ must be even for this bound. Equation (3) follows by taking the log of the power sum in the two traces separately.

Set $x_* = 0.03026$, $x_m=x_*\exp[-c(m-n)/n]$. At step $m\ge n$ use lengths
\[
 A(m)=(2m,\min(2m,M_1),\min(2m,M_2),\min(2m,M_3)).
\]
I claim $D_i(A(m))\le E(x_m)$ for every axis still of length $2m$. At $m=n$ this follows by symmetry and $(1+x_*^2)/(1+x_*)^2<0.943$. For a target axis reaching $2(m+1)$ change **that axis first** by $r=1+h$, $h=1/m$. By (2) its defect becomes at most $E(x^r)$, $x=x_m$. Then change the other axes one at a time by factors at most $r$. Each change adds 1 or 2 sites, or is omitted. The order may be chosen separately for each target because the final array entry is identical.

The following bounds keep the entropy costs valid on all mixed rectangles. Write $K=1.003 B(x)$. For $0<x\le x_*$,
\[
 E'(u)=\frac{2(1-u)}{(1+u)(1+u^2)}>1.88\quad(0\le u\le1.001x_*),\qquad
 E(x)+K<2.183x .
 \tag{4}
\]
Indeed $3.497<-\log x_*<3.5$. Alternating log bounds give $E(x)\le2x-2x^2+0.7x^3$ since $2/3+x/2<0.7$. The resulting upper bound $2-2x+0.7x^2+1.003x(1-2\log x)$ increases up to $x_*$ and is at most $2-2x_*+0.7x_*^2+1.003\cdot8x_*<2.183$. For the logarithm bounds use $S(t)=\sum_{k=0}^{20}t^k/k!$ and $U(t)=S(t)+t^{21}/(21!(1-t/22))$. Direct rational substitution gives $x_*U(3.497)<1<x_*S(3.5)$.

After $k\le3$ changes each **untouched** axis of length $2m$ has defect at most
\[
 E(x)+(r^k-1)(E(x)+K)\le E(1.001x).
\]
This is an induction by (3). The next stretched axis was untouched, so its entropy costs at most $B(1.001x)\le K$. The displayed right inequality follows from (4) and $r^3-1\le3.00031h$, since $3.00031\cdot2.183/10^4<1.88\cdot0.001$. In particular the first change also has this cost for the untouched axes.

Applying (3) to the target after (2) now costs at most $(r^3-1)(E(x)+K)$ beyond $E(x^r)$. But
\[
 x_{m+1}=x^r e^{h(-\log x_*-c)},\qquad
 x^h\ge1-3.5/n\ge0.99965,
\]
so $E(x_{m+1})-E(x^r)\ge1.88\cdot3.487\cdot0.99965\,hx>3.00031\cdot2.183\,hx$. The claimed induction follows, including the last one-site change for any odd target. No value of $Z$ at a fractional length has been used.

Take $m=\lceil\max_j M_j/2\rceil$. The binary maximum-weight bound in time gives $\sum_{\alpha>0}\rho_\alpha^m\le x_m\le e^{-cm/n}$. Raising the sum to $L/m\ge1$ proves (1).

**Controls.** For $V=\prod_i A_i$, replacing the ordinary traces by positive weighted spectral measures would admit $Z=1+0.01\sum_{k\ge1}2^{-k}e^{-V/k}$. It has $P\ge1/1.01^2$ and a gapless tower in every direction at every spatial size. Ordinary multiplicities exclude this example. A multiplicity-two top forces $P\le1/2$ at the seed. A decoupled factor multiplies purities and cannot hide its small gap from the full trace. For a genuine two-level example take $Z=1+u^V$ and fix $u$ by $u^{8n^4}=0.03$. Then $P=(1+0.03^2)/1.03^2>0.943$ while Grover's total ratio $Q=(1+0.03^2)/(1+0.03^{1/8})^{16}<0.001$ at this same $n$.

## Wilson trajectory and passage to physical time

Use one November [realization](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/Existence.lean), group, faithful matrix representation of dimension $d$, and period refinement $p_j$. For matching use the matching witness itself. [WilsonLattice](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/WilsonLattice.lean) uses normalized Haar and $\exp[-\beta_{Np}\sum_\square(1-\operatorname{ReTr} U_\square/d)]$ once per unoriented plaquette. Use its **unnormalized integral** on every auxiliary rectangle at the single actual $\beta_{Np}$, even if the rectangle is absent from the trajectory. The extensive constant cancels. The character expansion of the plaquette weight has nonnegative coefficients by tensor powers of the representation and its conjugate. Temporal convolution is positive, spatial half-weights sandwich it, and temporal link integration projects onto the gauge-invariant slice space. This gives the trace with all allowed flux sectors, as in [the transfer review](lattice-frontier.md#2-priority-for-periodic-cubes--a-free-energy-difference-of-order-one). Continuous kernels on compact slices suffice for trace powers from order two on.

Fix the reference length $\ell_0$, $a_N=\ell_0/D_N$, $D_N$ the denominator. By [CutoffTrajectory](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/CutoffTrajectory.lean) the actual side $L=P_p D_N$ is divisible by four. The [running condition](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/LatticeFields.lean) fixes a leading slope uniformly in $p$ and permits period dependence. A sufficient missing input is one finite physical $\ell>0$ such that for all sufficiently large $j$, eventually in $N$ at that $p_j$, there is an integer $10^4\le n=n(N,p_j)\le\ell/a_N$ passing this test. No resizing of $\beta$ is allowed in proving (1). Then $L\ge2n$ eventually, the physical rate is at least $\mu=c/\ell$, and $\delta_L=\sum_{\alpha>0}\rho_\alpha^L\le e^{-\mu\ell_0 P_p}$. The last bound vanishes in the outer period limit. It need not vanish in the inner mesh limit.

**Check on the observable passage.** One can avoid an extra uniform convergence assumption at moving half-period separations in [Step B of the transfer review](lattice-frontier.md). Use its **uncentered** ordered slab $A$ of width $w$ in steps, normalized transfer $T$, $Z'=\operatorname{Tr}T^L$, $X=A T^k A^*$ and $C(k)=\operatorname{Tr}(X T^{L-2w-k})/Z'$. The last axis is time, with the source's reflected links and star tokens. For $0<k_0\le k$, $u>0$ in steps and $s=L/2-2w-k>0$ with $k+u<L-2w$,
\[
 C(k)-C(k+u)
 \le e^{-\mu a_N(k-k_0)}C(k_0)
 +\sqrt{\delta_L\,\operatorname{Tr}(X T^s X T^s)}/Z'.
\]
In the eigenbasis, the vacuum-vacuum term cancels. With outer index zero, bound excited inner indices by (1) and the shorter separation. For excited outer indices discard the subtracted nonnegative terms and apply Cauchy–Schwarz to $\sum_{i>0}\rho_i^{L/2}\rho_i^s X_{ii}$. For any fixed physical separation represented by $0<b<s$ in steps,
\[
 \operatorname{Tr}(X T^s X T^s)\le
 \operatorname{Tr}(X T^b X T^{2s-b}).
\]
This is pairwise AM–GM using $|X_{ij}|=|X_{ji}|$. The right side divided by $Z'$ is a four-slab correlation at **fixed** physical separations. Thus the actual [fixed-period returns](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/YangMills/FiniteVolume.lean) and then pointwise period limits bound it for each test. Use translated rounded placements, stencils strictly inside the slabs and the exact microscopic reflection. No uniform bare operator norm enters.

By the [point-word pairing and density](../proofs/window.md), the limiting left side at physical $t,t+v$ is a phase average with spectral multiplier $e^{-tE}(1-e^{-vE})$. Its exponential upper bound as $t\to\infty$ excludes every compact subinterval of $(0,\mu)$ in the average. Continuous nonnegative energy bumps there have continuous phase integrals by uniform polynomial approximation in $e^{-\ell_0 E}$ and bounded word norms. Full support excludes the same intervals in every phase, word by word. Density and the phase vacuum projection give the physical lower bound. Nontriviality and a finite upper edge use the separate field hypotheses there. Nothing here proves the seed along weak coupling, the identification of pure Yang–Mills, or necessity of the unprojected test in a multiphase theory.

## Prior art and disposition

* [Grover v1, §III and Appendix A](https://arxiv.org/pdf/2611.07400v1#page=4) uses the total ratio $Q=Z((2n)^4)/Z(n^4)^{16}$ with $1-Q\le1/450$. [Ospina, rStation v1, Proposition 4.7](https://rstation.ai/problems/yang_mills/papers/4) reports $1-Q\le1/69$ and freezing sides for arbitrary aspect ratios. Here $Q$ factors into purities and includes $P(n)$ as its last factor, so $Q\le P(n)$. The constants concern different inputs and different guaranteed rates.
* **The same short-axis ratio is prior art.** [Bhattacharjee et al., v3, (10.3), Theorems 11.2–11.3 and 12.1](https://www.preprints.org/frontend/manuscript/5d32494805c6a439438e12fb9593307a/download_pub#page=69) use $-\log P\le1/4097$, also a small-pressure iteration, and discuss the same quantifier order. Their [v4 abstract](https://www.preprints.org/manuscript/202611.1282/v4) leaves weak coupling open. Their [fractional steps source](https://github.com/anaxia-research/4Y-M/blob/8cbd1a565f86f4d5f52b4b38c86d199abf7a4db7/YangMills/FractionalSteps.lean) uses convex elongation and a chain starting at normalized log pressure $0.0020336$. Thus neither a short axis nor fractional resizing alone warrants a novelty claim. I inspected the v3 text, v4 abstract and the linked source, without replaying their certificates.
* The finite binary extremum is a case of [Sakai–Iwata, Theorems 1–2](https://arxiv.org/pdf/1605.00019#page=22). The proof here handles countably many weights directly. I found no matching $0.943$ one-axis threshold in the sources searched. That is a limited search result. The step worth independent scrutiny is (2) combined with the small cost in (3) at every mixed rectangle and the exponential induction, including all constants.
