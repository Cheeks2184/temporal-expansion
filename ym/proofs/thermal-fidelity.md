# A thermal test that cancels frozen levels

**Conditional analytic reduction.** The [independent review](../reviews/thermal-fidelity.md) checks the path comparison and the rate. The [finite transfer regression](../experiments/thermal_fidelity.py) tests the kernel convention. The target here is the physical generator on the [same reconstructed Wilson hierarchy](window.md#1-regulated-question-and-units). A time-independent multiplicity in a transfer trace can be arbitrarily large without affecting the positive energy threshold of local observations. This motivates using the curvature of the log trace. The finite estimate below controls the **whole joint law** of two arbitrary time slabs under changes of their relative position. It gives a gap test independent of a choice of vacuum normalization. The required decay of the curvature in the interacting theory remains open.

## 1. Quantities and prior work

Use a single periodic cube with $n=L/a$ sites per direction, $a=1/D_N$ and $L=P_p$ in units of the prescribed $\ell_0$. Fix the bare coupling $\beta_{Np}$, the faithful matrix representation of $G$, probability Haar, the Wilson action and the spatial $n^3$ section throughout. Let $T$ be the **raw** one-step transfer on the full slice space, with split spatial weights and integrated temporal links. Include all gauge-invariant sectors. As in the [seam audit](../reviews/thermal-wilson-audit.md#1-the-trace-and-the-seam), $T$ is positive semidefinite, has a nonnegative continuous kernel, and is Hilbert–Schmidt. The same proof below works for any positive transfer with these properties and the indicated path law. Write $Z_t=\operatorname{Tr}T^t>0$ for $t\ge2$. Use integers $2\le b<n$ and put
\[
 Y=Y(b,n)=\log\frac{Z_b Z_{2n-b}}{Z_n^2}\ge0.                       \tag{1}
\]
The normalization cancels under $T\mapsto uT$ for $u>0$. Multiplying every trace by the same constant also cancels. The ordinary periodic partition functions determine (1) without calculating the leading transfer eigenvalue.

The root fidelity of the two commuting thermal states $T^b/Z_b$ and $T^{2n-b}/Z_{2n-b}$ is $e^{-Y/2}$. This identity is standard, see [You, Li and Gu, eq. (14)](https://arxiv.org/pdf/quant-ph/0701077#page=4). For $b>2$, (1) also equals
\[
 \int_b^{2n-b}\min(t-b,2n-b-t)\,
              \operatorname{Var}_{p_t}(\log\lambda)\,dt ,
 \qquad p_t(i)=\lambda_i^t/Z_t .
\]
Indeed $\lambda_i$ are the positive eigenvalues with multiplicity. Twice differentiating $\log Z_t$ gives the variance, and integration by parts gives (1). On this compact time range the summands and two derivatives are bounded by constants times $\lambda_i^2$ since $b>2$. The primary argument needs only integer powers and a square root in the spectral calculus. The step requiring justification beyond the fidelity formula is a uniform comparison of path probabilities, even for insertions that fail to commute with $T$.

## 2. Uniform change of two slab positions

Fix nonnegative integer widths $w_1,w_2$. Take the joint probability $P_q$ of all variables in two slabs on the length-$n$ circle, retaining both ends of each and all internal links, with free gaps
\[
                  q,\qquad g=n-w_1-w_2-q .
\]
Identify each slab by translating to its own fixed coordinates. Consider $q'$ and the corresponding $g'$ as well. Suppose **all four** gaps are at least $b/2$. With total variation equal to half the $L^1$ difference,
\[
          d_{\rm TV}(P_q,P_{q'})
         \le \min\{1,\,e^{Y/4}\sqrt{2(e^{Y/2}-1)}\}.               \tag{2}
\]
There is no observable count, spatial volume factor or bound on the total multiplicity in this estimate.

**Proof.** Choose
\[
 \sigma=\frac{\log Z_{2n-b}-\log Z_b}{2(n-b)},\qquad
 K=e^{-\sigma}T,\qquad D=\operatorname{Tr}K^n .
\]
Then $\operatorname{Tr}K^{b}=\operatorname{Tr}K^{2n-b}=D e^{Y/2}$. There is no requirement that $K$ be contractive. For all $s,t\in[b/2,n-b/2]$,
\[
 \|K^s\|_{\rm HS}\le \sqrt D\,e^{Y/4},\qquad
 \|K^s-K^t\|_{\rm HS}^2\le
 \|K^{b/2}-K^{n-b/2}\|_{\rm HS}^2=2D(e^{Y/2}-1).                 \tag{3}
\]
The first inequality follows from log-convexity. The second holds eigenvalue by eigenvalue since $x^v$ is monotone in $v$ for every fixed $x\ge0$, with either direction allowed. Zero eigenvalues contribute zero. No positive kernel for a noninteger power is used.

In this normalization use unnormalized open paths in each slab, with one half of the spatial action at each end. Denote their endpoints in cyclic order by $(x,y),(z,w)$. The density against the open path product measure is
\[
                    K^q(y,z)K^g(w,x)/D .
\]
Here and below integer powers also denote their Haar kernels. For width zero identify the two ends and use one slice Haar measure. Replace first $q$ by $q'$ and then $g$ by $g'$ in the product. For the first absolute error, integrate the two slabs and the gap $g$, then apply Cauchy–Schwarz to the kernels. The result is bounded by
\[
              D^{-1}\|K^q-K^{q'}\|_{\rm HS}\,
                           \|K^{n-q}\|_{\rm HS}.
\]
The second error is bounded by
$D^{-1}\|K^g-K^{g'}\|_{\rm HS}\|K^{n-g'}\|_{\rm HS}$
since the unchanged gap there is $q'$. All the exponents lie in the interval of (3). Positivity of the integer kernels and path weights justifies the integrations after taking absolute values. The mixed product need not be normalized. Adding the bounds and dividing by two proves (2). $\square$

The same estimate applies to moving free length between two chosen gaps in a circle with more insertions. Group everything between the two gaps into two slabs, then take marginals. Repeated such operations cost the sum of their bounds.

## 3. Physical theorem

Keep the [fixed-word coverage and phase hypotheses](log-period.md#5-a-fixed-time-passage-with-no-moving-time-continuum-assumption) on the selected hierarchy. For some $c,\gamma>0$ suppose on an unbounded subsequence of its periods and arbitrarily fine meshes for each such period that
\[
 b=\lceil c\log L/a\rceil,\qquad Y(b,n)\le L^{-\gamma+o(1)}.         \tag{4}
\]
The error in the exponent tends to zero along these outer periods, uniformly on the chosen meshes. Then in **every** covered phase
\[
                    \operatorname{spec}(H)\cap
             (0,\gamma/(c\ell_0))=\varnothing.                      \tag{5}
\]
For instance, it suffices to have the corresponding iterated limit inferior of $Y$ in the mesh at those periods, with an arbitrarily small positive allowance at each inner selection. There is no spatial boost step in this argument.

**Proof.** Fix a bounded substitute $F$ for any strictly time-ordered positive-height word, of sup norm at most $M$ and with support in a fixed physical time slab $(0,r)$. Take $r$ integral and $d=1/a$. Write $\Theta$ for the conjugated time reflection about zero and $\tau_j$ for forward time translation by $j$ **steps**. Set $A=F-\tau_d F$. For $C_U(q)=\mathbb E[(\Theta U)\tau_q U]$,
\[
                C_A(q)=C_F(q)-2C_F(q+d)+C_F(q+2d).
\]
This uses displacement in the opposite direction under $\Theta$ and cyclic translation invariance. Use the same function on the translated slabs. For $q=\lceil b/2\rceil$ the free gaps in all three placements of $F$ exceed or equal $b/2$ at large $L$. Comparing consecutive placements in (2) gives
\[
 0\le C_A(q)\le4M^2 e^{Y/4}\sqrt{2(e^{Y/2}-1)}
                    \le M^2 L^{-\gamma/2+o(1)}.                   \tag{6}
\]
A pair of path functions has absolute value at most $M^2$, which explains the factor two per comparison in the total variation convention. Positivity and log-convexity follow as in [the finite trace expansion](log-period.md#2-a-finite-cube-bound-from-the-gram-matrix) using the common slab $(0,r+1)$ of $A$. In particular for a fixed positive integer $s$ and $sd\le q$,
\[
 C_A(sd)\le C_A(0)^{1-sd/q} C_A(q)^{sd/q}.
\]
Here $C_A(0)\le4M^2$ and $a q=(c/2)\log L+O(a)$. Take the upper limits first in mesh on the successful refinement, then in period. Along any subsequence realizing the upper limit on the left, if the zero-gap correlation has limit zero, its indicated power still tends to zero. Otherwise that power converges to the same positive limit. Thus
\[
             \limsup C_A(sd)\le e^{-\gamma s/c}\limsup C_A(0).
\]
The fixed cap has disappeared. Now take the tolerance to zero for the four separated word pairings at each fixed separation, including zero. The [bounded substitute check](../reviews/pressure-audit.md#obtaining-bounded-probes-on-the-published-run) is needed here. One never approximates singular words at growing displacement.

In reference units the limiting positive measure is the phase average of
$(1-e^{-E})^2\,d\mu_{\chi,F_*}(E)$, where $F_*$ denotes the literal word and $E$ is the spectral variable of $\ell_0 H_\chi$. Its moments against $e^{-sE}$ obey the last inequality for every positive integer $s$. Positive mass on a compact subinterval of $(0,\gamma/c)$ contradicts it as $s\to\infty$. To see the implication in every phase, test with a continuous nonnegative bump in $e^{-E}$ supported inside that interval in energy. Uniform polynomial approximation and continuity of the separated moments give continuity in the character $\chi$. Full support of the averaging law eliminates the bump in every character. The time difference never vanishes at positive energy. Totality of the [ordered words](window.md#2-why-the-point-words-see-the-physical-space) proves (5). The existence and identification of these local fields and nonzero excitations remain separate requirements. $\square$

## 4. Tests for degeneracy and sharpness

These are transfer controls with a simple leading eigenvalue at each regulator. They test the finite inference independently of a relativistic field interpretation. On $D_0\ge2$ labels with the uniform reference measure take
\[
 T=\lambda I+(1-\lambda)P,\qquad
 P=\text{projection onto constants},\qquad 0<\lambda<1 .
\]
The kernel is strictly positive, $Z_t=1+(D_0-1)\lambda^t$, and the exact identity is
\[
 e^Y-1=
 \frac{(D_0-1)\lambda^b(1-\lambda^{n-b})^2}
           {(1+(D_0-1)\lambda^n)^2}.                               \tag{7}
\]
* With $D_0=\lceil e^{L^2}\rceil$ and $\lambda=e^{-a/L}$, (7) is $O(e^{-L^2})$ while $\log Z_b\sim L^2$. Tensoring such a transfer with another adds the two curvature costs. Exactly frozen copies contribute zero. This shows why (4) need not control the absolute log trace or give any uniform finite-volume gap.
* Conversely at $D_0=2$ and $\lambda=e^{-a/\log L}$ the normalized log trace stays below $\log 2$ while $Y\to\log(1+e^{-c})$ for every fixed $c>0$. The [packing test](log-packing.md) and (4) impose distinct requirements.
* For $D_0=2$ and $\lambda=e^{-ma}$ with $m>0$ fixed, $Y\sim L^{-mc}$ in the ordered limits. A sign on the two labels has pairing $(\lambda^q+\lambda^{n-q})/(1+\lambda^n)$, by diagonalizing in the constant and sign basis. At $q=\lceil b/2\rceil$ the pairing changes by order $\sqrt Y$ upon moving to the middle of the circle. In fact the endpoint total variation changes by half this correlation difference. Thus the square-root order in (2) and the rate in (5) cannot be improved using arbitrary positive transfers alone.

The finite criterion concerns response to time displacement. A static multiplier may record phase labels, and its size is irrelevant to (2). A cluster of slowly splitting levels can still defeat (4). No estimate of (1) at logarithmic physical time for the tuned Wilson theory has been established.
