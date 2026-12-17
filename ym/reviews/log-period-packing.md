# Review of three-direction packing at logarithmic time

16 December 2026. **Assignment.** Challenge the proposed improvement to $3(1-\alpha)/c$ using independently shifted transverse probes and deletion of near-collisions. I received the strategy, including the instruction to repeat at fixed times. The baseline is [log-period.md](../proofs/log-period.md), SHA-256 `e8ec8f2bbb10250072dddc3472555a6c7bfbe337197e8efd7ec42218883cfd99`, uncommitted over `8596c86b3bdfa15b2087f86995a542467ec60e3d`. This is an independent analytic argument for the improvement, conditional on the physical and approximation hypotheses of that draft.

**Verdict.** The improvement holds. Two issues matter. In a transverse projection a column probe can be close to **any** row probe. Counting all those choices costs a factor of order $k$ per coordinate per probe. Also, interpolation of the surviving sum initially leaves a prefactor depending on the sup norm of the bounded approximation. A second interpolation on the single probe removes that prefactor before the tolerance is sent to zero.

## Fixed conventions and repetition

Use one group, representation, actual isotropic periodic Wilson trajectory, hierarchy and refinement as in [the word criterion](../proofs/window.md#1-regulated-question-and-units). Use reference lengths $\ell_0$, mesh $a=1/D_N$, side $L=P_p$, $n=L/a$, the same $\beta_{Np}$ throughout, and the full transfer $T$ divided by its largest eigenvalue, with the gauge projector retained. Set $Z_s=\operatorname{Tr} T^s$, $X_s=\log Z_s$, $b=\lceil c\log L/a\rceil$, $c>0$. Suppose $X_b\le C_X L^\alpha$, $0\le\alpha<1$, for arbitrarily fine meshes at each of an unbounded subsequence of the selected periods. All rotated transfers are on the original cube. Use reflection with conjugation, reversing links as appropriate, in time and in the first spatial axis.

For a uniformly bounded local positive-time substitute $F$ from §5 of the draft take
\[
 A=\prod_{i=1}^3(1-\tau_i)^6 F,\quad
 M=2^{18}\max(1,\sup\|F\|_\infty),\quad
 k=2\lceil L^\alpha/2\rceil,\quad H=L/k,\quad R=\lfloor\sqrt H\rfloor,
 \quad \epsilon=(\log H)^{-1/2}.
\]
The $\tau_i$ translate by one reference unit. Fix a support radius $S\ge 1$ in physical units about a lattice anchor large enough to include all shifts and link endpoints. The time slab width $w$ in steps has bounded physical length and strictly interior support. Constants may depend on these fixed bounds. Use the draft's time correlation $C_A(u)$ with free gap $u$ steps, complementary gap $n-2w-u$ and denominator $Z_n$.

Take $k$ first-axis cells of $d=\lfloor n/k\rfloor$ steps, leaving $r=n-kd$. In an odd cell choose an anchor among $j=\lfloor H/8\rfloor$ consecutive unit-spaced positions centered to within one mesh step at the cell middle. Choose each transverse coordinate independently among $N_0=\lfloor L/4\rfloor+1$ integers starting at zero. In even cells use the reflected and conjugated copy with the reflected anchor in the cell. All choices across cells are independent. The $J=(jN_0^2)^k$ labels $\gamma$ give products of $k$ probes, with correlations $C_\gamma(u)$ and sup norms at most $M^k$.

For any admissible fixed gap, let $D$ be the odd-cell first-axis transfer with both members of the time pair inserted, averaged over one cell's choices. Spatial reflection commutes with time reflection and time shift, giving $D^*$ in even cells. Translation invariance and independence give
\[
 Z_n C_A(u)=\operatorname{Tr} DT^{n-d},\qquad
 J^{-1}\sum_\gamma C_\gamma(u)=
 Z_n^{-1}\operatorname{Tr}(DD^*)^{k/2}T^r\ \ge\ C_A(u)^k.             \tag{1}
\]
Here is a short proof covering the remainder $r$. In a transfer eigenbasis with eigenvalues $\lambda_i$, scalar Jensen in the spectral measure of $DD^*$ gives
$\langle i|(DD^*)^{k/2}|i\rangle\ge |D_{ii}|^k$. Hölder gives
\[
 |\textstyle\sum_i\lambda_i^{n-d}D_{ii}|^k
 \le (\textstyle\sum_i\lambda_i^r |D_{ii}|^k) Z_n^{k-1}
\]
since $n-d=r/k+n(1-1/k)$. For $r=0$ take $T^0=I$ even on the kernel. The insertion kernels are dominated by $M^2 T^d$ pointwise, so $D$ is Hilbert–Schmidt and the traces are finite. No fractional transfer inequality is needed.

## Deleting exceptional configurations

In each transverse coordinate call an index crowded if another index is within $R$ inclusive. Keep $\gamma$ in $\mathcal G$ if in **each** transverse coordinate at most $\epsilon k$ indices are crowded. Write $p=1-|\mathcal G|/J$.

Expose one projection in index order. Flag arrivals within $R$ of an earlier point. Each conditional flag probability is at most $q=k(2R+1)/N_0\le12/\sqrt H$. Unflagged points are mutually more than $R$ apart. Every crowded unflagged point lies within $R$ of a flag, and one flag covers at most two unflagged points. Thus more than $\epsilon k$ crowded indices require more than $\epsilon k/3$ flags. The probability of flags at any specified $m$ indices is at most $q^m$ by successive conditioning. For large $H$ a union bound gives
\[
 p\le 2^{k+1} q^{\epsilon k/3},\qquad p^{1/k}\longrightarrow 0.    \tag{2}
\]
This also works when $k=2$. Requiring *no* collision in general could lose nearly the entire sample.

Use the original denominator $J$ for
$Q(u)=J^{-1}\sum_{\gamma\in\mathcal G}C_\gamma(u)$.
It is nonnegative and log-convex by the time-transfer expansion and Hölder. At each gap the probability bound is $0\le C_\gamma(u)\le M^{2k}$. By (1),
\[
 C_A(u)\le Q(u)^{1/k}+M^2 p^{1/k}.                                \tag{3}
\]
The second term tends to zero at fixed accuracy. This does **not** give the needed power of $L$ at $u=b$.

## Row sums on the surviving labels

Fix a row $\gamma$ and a surviving column $\eta$. In the first coordinate set
$s_{1i}=\min(R,|x_i^\eta-x_i^\gamma|)$ in physical units, comparing anchors in the **same** cell. In a transverse direction $h=2,3$ put
\[
 s_{hi}=\min\{R,\min_m |x_{hi}^\eta-x_{hm}^\gamma|\}
\]
for noncrowded column indices and zero for crowded ones in that direction. The interval of transverse coordinates avoids any shorter wraparound distance. For the time Gram matrix of the draft at zero gap, each axis separately gives
\[
 |G_{\gamma\eta}|\le (Z_b/Z_n) B^k\prod_i(1+s_{hi})^{-6}.           \tag{4}
\]
Only **column** probes need differentiated bounds. Indeed, every column anchor with $s=s_{hi}\ge s_0=128(S+1)$ is at least $s$ from all other anchors in that projection. First-axis neighboring cells are separated at the anchors by at least $H/2$ eventually. For each such column use an interval of radius $\lfloor s/(4a)\rfloor$ steps. These intervals are disjoint and avoid all remaining supports. Leave a free gap of $b$ steps in a cell margin on the first axis, or in the unused transverse arc on either other axis. This fits because $H\gg\log L$ and $R=o(H)$. Group the remaining probes within the complementary intervals and bound their kernels by the product of their sup norms times the corresponding free transfer kernel. No spatial separation among these remaining probes is required.

Inside a reserved interval the other two differences are part of a bounded insertion. With $h_0=1/a$ the relevant shift acts by the difference of left and right multiplication by $T^{h_0}$, up to sign. Expand its sixth power using left and right multiplication by $1-T^{h_0}$ instead. The free lengths on both sides after allowing the six shifts are $v\ge s/(8a)$ steps. For $1\le m\le6$,
\[
 \|T^v(1-T^{h_0})^m\|\le (m h_0/(ev))^m.
\]
The zeroth bound is one. The binomial sum therefore costs at most $M(96/e)^6 s^{-6}$ per isolated probe. For example $B=M^2\max\{(1+s_0)^6,(192/e)^6\}$ suffices in (4), using trace norm $Z_b$ on the free gap. Reflection only reverses the shift or conjugates coefficients.

Take the geometric mean of (4) for the three axes. This leaves power two per retained coordinate, with just one factor $Z_b/Z_n$. Summing over each first-axis position costs at most $4+j/(1+R)^2\le5$ since $\sum_{m\in\mathbb Z}(1+|m|)^{-2}<4$. For a transverse noncrowded coordinate, the sum over positions costs at most
$4k+N_0/(1+R)^2\le5k$ by summing the kernel centered at every row anchor and adding the capped tail. For a crowded coordinate use $N_0\le kH$. Sum over at most $2^k$ choices of the exceptional set per projection, of size at most $\epsilon k$, dropping the other restrictions after making this choice. Thus the row sum in each transverse projection costs at most $(10k)^k H^{\epsilon k}$. Hermitian symmetry and $j\ge H/16$, $N_0\ge L/4$ eventually give
\[
 \|G_{\mathcal G}\|\le (Z_b/Z_n)(500 B k^2 H^{2\epsilon})^k,
 \quad
 \frac{\|G_{\mathcal G}\|}{J}
 \le (Z_b/Z_n)(128000 B H^{-3+2\epsilon})^k .                     \tag{5}
\]
This pays for permutations in both projections, without assuming matching permutations.

With $W=n-2w$ and $\delta=2b/W$, the Gram bound (3) of the draft now yields
\[
 Q(b)^{1/k}\le
 (128000 B H^{-3+2\epsilon})^{1-\delta} M^{2\delta}
 \exp(3 X_b/k).                                                     \tag{6}
\]
One can pad excluded labels with zero operators to keep denominator $J$. Explicitly, $P_{ij}=Z_n^{-1}\sum_{\gamma\in\mathcal G}|(B_\gamma)_{ij}|^2$ obeys $P_{ij}\le JM^{2k}/Z_n$ and $\lambda_j^W P_{ij}\le\|G_{\mathcal G}\|$ by the Hilbert–Schmidt Gram bound. Interpolate with weights $\delta,1-\delta$ and sum against $\lambda_i^b\lambda_j^b$. This gives (6) using $Z_n\ge1$. Since $X_b/k\le C_X$, $\delta=O(\log L/L)$ and $\log H=(1-\alpha)\log L+O(1)$, (6) is at most $\exp[-(\mu-o(1))ba]$ with $\mu=3(1-\alpha)/c$.

## Two interpolations and the phase conclusion

Fix a positive integer time $t$, one strictly ordered grid word, and a tolerance $\rho>0$. Choose a **single family** of substitutes as above with absolute error at most $\rho$ in the two difference pairings at $0,t$. This uses only finitely many shifts of the same substitute and separated products as in [the approximation audit](pressure-audit.md#obtaining-bounded-probes-on-the-published-run). In particular, one can reduce individual product tolerances by the finite sum of absolute coefficients. Denote the iterated limits of the literal difference pairings by $C_*(0),C_*(t)$. No approximation at any other time is required.

For an arbitrary fixed integer $v>t$, eventually $v/a<b$. Log-convexity of $Q$ between $0,b$, $Q(0)\le M^{2k}$, (6) and **then** (3) give
\[
 C_A(v/a)\le
 M^{2(1-v/(ab))}\exp[-(\mu-o(1))v]+ M^2 p^{1/k}.
\]
Interpolate the **single** probe between $0,v/a$ to bound
$C_A(t/a)\le C_A(0)^{1-t/v}C_A(v/a)^{t/v}$. Take fine good meshes at fixed period first, then unbounded good periods, using the literal iterated limits and the two errors. Upper limits suffice for the substitutes. By (2),
\[
 C_*(t)\le \rho+(C_*(0)+\rho)^{1-t/v} M^{2t/v} e^{-\mu t}.
\]
Send $v\to\infty$ with the same substitutes, **then** $\rho\downarrow0$. This yields $C_*(t)\le C_*(0)e^{-\mu t}$ even if $M$ grows arbitrarily fast with accuracy. Taking $v$ of order $\log L$ in (3), or sending $\rho$ to zero first in the bound with $M$, would leave an uncontrolled error.

Under the stated reconstruction hypotheses $C_*(t)$ is the phase average of the physical heat pairing of $g_\chi=\prod_i(1-U_i)^6 v_{\chi,W_*}$, where $U_i$ are unit spatial translations. A nonnegative continuous cutoff bounded by one in $e^{-E}$ supported at energies $E\le\mu'<\mu$ has continuous phase expectation by uniform polynomial approximation and bounded zeroth moments. Positive weight in any phase would give positive average weight by full support and hence a lower bound $c_0 e^{-\mu't}$, $c_0>0$, contradicting the integer-time inequality. Exhaust $[0,\mu)$ with such cutoffs. Totality of grid words therefore forces joint spectral support in $0<E<\mu$ onto the union of planes $p_i\in2\pi\mathbb Z$. An arbitrarily small boost moves any candidate point off these planes while keeping it in the band, since the spatial derivative with respect to rapidities is $\pm E I_3$ at zero. Lorentz invariance of the full joint support excludes such points. The cone and unique invariant vacuum in each phase identify the zero-energy spectral projection with the vacuum projection. The [separate nontriviality argument](../proofs/window.md#2-why-the-point-words-see-the-physical-space) gives a finite positive edge assuming its unit, trace and faithfulness hypotheses.

Thus the physical lower bound in **every covered phase** is $3(1-\alpha)/(c\ell_0)$. As a corollary, $X_b\le L^{o(1)}$ suffices for $3/(c\ell_0)$ by applying the result for each fixed $\alpha>0$ and exhausting the open band.

## Adversarial checks and prior art

* A shared time-independent binary label adds $\log 2$ to the log trace and can leave an uncentered correlation constant. Spatial differences remove the label. The conclusion permits distinct phases. A spatially constant quantum oscillator of arbitrarily small positive frequency also evades all the differences and has bounded thermal log trace at these times, but contradicts boost covariance. A decoupled gapless spectator omitted from the words breaks totality. The theorem needs each of these qualifications.
* For the ordinary free massless scalar on a spatial three-torus with zero mode omitted, the modes with $1\le 2\pi |m|ba/L\le2$ alone contribute order $(L/\log L)^3$ to $X_b$, violating the hypothesis. This is a scale check. Neither this control nor the proof constrains the first nonzero finite-torus level separately.
* [Biskup, Theorem 5.8](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=50) gives the chessboard estimate for reflected block dissemination. Equation (1) is a direct one-direction transfer proof with a remainder. [Grover, v1, §III](https://arxiv.org/pdf/2611.07400v1#page=4) uses rotated transfers and purities under doubling. [Ospina, v1, §5, H1–H2](https://rstation.ai/problems/yang_mills/papers/4) combines a uniform finite-volume gap with a sublinear normalized log trace for a converse. [Bhattacharjee et al., v4](https://www.preprints.org/manuscript/202611.1282/v4) report a one-scale finite-torus ratio criterion. The [independent information estimate](log-period-independent.md) uses one spatial direction. I did not find this three-projection packing and fixed-time deletion argument in the material checked. No priority claim or independent validation of those constructions is intended.

The required tuned Wilson bound on $X_b$ remains open, as does full continuum identification. This review supplies no numerical estimate or formal replay.
