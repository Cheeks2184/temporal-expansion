# Weak-coupling Wilson curvature with arbitrary exterior data

**Reviewed preliminary theorem.** The [thermal moment bound](wilson-moments.md) removes the logarithms. This first argument uses only a deterministic drop estimate, and §4 establishes the sharp power of the collar.

Fix a positive-dimensional compact simply connected Lie group in a fixed faithful unitary representation as in [the box filling estimate](wilson-filling.md). Use the action $E$ and normalized chord $r$ there. Take any boundary data on the tangential links of a four-dimensional lattice cube $B_R(0)$. Give its other links the Wilson law with density proportional to $\exp(-\beta E)$ relative to normalized product Haar. The same conclusion holds conditional on all exterior links on a larger lattice, including a torus when the cube embeds with its incident faces. No averaging over the boundary, translation invariance, choice of topological sector at infinity or reflection positivity is used.

For constants depending only on this representation, if
\[
 \beta\ge\beta_0,\qquad C_0(\log\beta)^{3/2}/\sqrt\beta\le t\le 2,
 \qquad R\ge C_1 t^{-1/2},
\]
then for any positive unit plaquette $p$ based at zero,
\[
       \Pr(r(U_p)>t)\le C e^{-c\beta t^2}.                         \tag{1}
\]
For $t$ also below a fixed $t_*>0$ the reverse bound with different constants holds,
\[
       \Pr(r(U_p)>t)\ge c e^{-C\beta t^2}.                         \tag{2}
\]
The collar power $1/2$ in (1) cannot be improved uniformly in the boundary, even for the defining $SU(2)$ action. Bounds (1)–(2) concern bare lattice plaquettes at unit mesh. They do not give a spectral bound or estimate the density after infinitely many changes of mesh.

## 1. Conditional action drops

Let $\mathfrak d(Q)$ be the difference between the current action in the closed box $Q$ and its minimum at the current tangential boundary. For every cube $Q=B_u(z)$ contained in the conditional region, $u\ge 1$, uniformly conditionally on the complement of its free links, one has
\[
       \Pr(\beta\mathfrak d(Q)>C u^4\log\beta + v)\le e^{-v},
        \qquad v\ge 0,\quad \beta\ge 2 .                            \tag{3}
\]
Indeed, rescale the weight by the exponential of the minimum action times $\beta$. The integrand is at most one, at most $\exp(-C u^4\log\beta-v)$ on the event. Around one minimizing configuration integrate over a product of link balls of radius $\beta^{-1}$. Each has Haar measure at least $c\beta^{-\dim G}$ by smooth coordinates. The action increases by at most $C u^4/\beta$ by the triangle inequality, bounded derivative of the plaquette action and a bounded incidence count. This bounds the rescaled integral from below by $\exp(-C' u^4\log\beta)$, proving (3). The statement is uniform for all conditional kernels specified by the Wilson density. Only the links on the tangential boundary appear from outside.

## 2. Summation over scales and possible centers

Use (8) of the [interior estimate](wilson-curvature.md#4-a-deterministic-estimate-for-large-central-curvature), with constants $C_2,K,\delta$. Let $L=\lceil A/\sqrt t\rceil$ with $C_2/A^2<1/4$ and $A\ge 2$. Take $C_1$ large enough that $B_{KL}\subset B_R$. The required tests consist of this one box and $B_{8u}(z)$ for $z\in B_L$ and dyadic $1\le u\le L$. All are contained in $B_{KL}$. Their number is bounded by $C L^4(1+\log L)$ and hence by a fixed polynomial in $\beta$. Use (3) with $v$ increased by the logarithm of the number of tests and absorb that increase into the volume term. A union bound, with no independence assumption, shows that except with probability at most $e^{-v}$,
\[
 \begin{split}
 \mathfrak d(B_{KL})&\le C_3 L^4(\log\beta)/\beta+v/\beta,\\
 Z_L&=\max_{z\in B_L}\sum_{u\le L,\ u\ {\rm dyadic}}
              u^{-2}\sqrt{\mathfrak d(B_{8u}(z))}\\
    &\le C_4\beta^{-1/2}\big((\log\beta)^{3/2}+\sqrt v\big).
 \end{split}                                                        \tag{4}
\]
The deterministic volume loss is paid once per dyadic scale, and the deviation loss has summable coefficient $u^{-2}$.

Set $v=c\beta t^2$. Choose $c>0$ sufficiently small that $4c<\delta/2$ and $C_2 C_4\sqrt c<1/4$. The remaining term in the first line of (4) is at most $C_5(\log\beta)/(\beta t^2)$, which is less than $\delta/2$ after increasing the constants in the theorem. The other term of $C_2 Z_L$ costs at most $t/4$ by increasing $C_0$. Hence the maximum positive plaquette chord at zero is at most $C_2(L^{-2}+Z_L)< t$ off the exceptional set. This proves (1), including for the maximum, with all constants chosen before the boundary and volume.

## 3. Lower bound and several plaquettes

Pick a link in $p$. Let $\mathcal G$ be the event that all six incident plaquettes have chord at most $t$. Their positive bases lie within one step of zero. Enlarge $C_1$ to leave room for the translated boxes in (1). Thus $\Pr(\mathcal G)\ge1/2$ uniformly for large $\beta$. Take $t_*$ small enough that a fixed one-parameter subgroup contains an element of chord $3t$ for every $0<t\le t_*$. Left multiply the chosen link by that element. This preserves product Haar and is invertible. Each of the six holonomies moves by chord exactly $3t$, by invariance under conjugation and inversion. In the image of $\mathcal G$ their chords lie in $[2t,4t]$. The increase in $E$ is at most $48t^2$. Integration over the image proves (2).

For $j$ specified faces with disjoint cubes of radius $\lceil C_1/\sqrt t\rceil$ about their bases, inside the volume, the bounds for simultaneous exceedance are the $j$th powers of (1) and (2) in their respective ranges. Condition successively on complements of the free links of these cubes. Each other test is measurable on that complement. This also gives conditional versions in any larger volume with these cubes free of interior pins. There is no assertion about uniform conditional probabilities with adjacent links fixed.

## 4. Necessity of the collar scale

In defining $SU(2)$ choose $X=\operatorname{diag}(i,-i)$. In $B_R$ take $U_2(x)=\exp(a x_1 X)$ and the other links identity. Hold the resulting tangential links fixed. Every $12$ face has holonomy $\exp(a X)$, the remaining faces are flat. Write $n=(2R)^2$ and let $a=\eta/n$ for fixed $0<\eta<1/2$.

In each $12$ plane at fixed last two coordinates the boundary holonomy has geodesic angle $\eta$ on the round unit three-sphere of unit quaternions. It is an ordered product of conjugates of the $n$ plaquettes, by cancelling internal links one row at a time with a connecting path to each row. Equivalently, remove one boundary square at a time along a row and replace the boundary by the path along the remaining square edges. Thus the angles $\theta_i\in[0,\pi]$ of the squares satisfy $\sum_i\theta_i\ge\eta$. If any $\theta_i\ge\pi/2$ the cost is at least $1>n(1-\cos a)$. Otherwise strict convexity and monotonicity of $1-\cos\theta$ on $[0,\pi/2]$ give
\[
              \sum_i(1-\cos\theta_i)\ge n(1-\cos a),
\]
with equality requiring every angle to be $a$. Summing over the planes shows that the displayed field is an absolute minimizer, and **every** minimizer has central $12$ chord $2\sin(a/2)$.

For fixed $R$ the conditional measures concentrate on any neighborhood of the minimizing set as $\beta\to\infty$, by compactness and positive Haar volume of open sets. At $t_R=\sin(a/2)$ the exceedance probability therefore tends to one. Choose a sequence of sufficiently large $\beta_R$ so this probability is above $1/2$, the lower threshold on $t_R$ holds and $\beta_R t_R^2\to\infty$. Since $t_R\asymp R^{-2}$, any proposed collar $o(t^{-1/2})$ would include these examples and contradict (1). This comparison fixes the power in the radius. It gives no obstruction to improving the logarithms in the lower threshold on $t$.

## 5. Interpretation

The Wilson density makes a large *available decrease* unlikely, even if a rough boundary forces a large action. Controlling decreases down to the unit scale is what connects this comparison to one interior face. On a periodic translation-invariant lattice stronger single-face estimates at the typical fluctuation scale follow by different arguments, for instance the [transported thin-rectangle calculation](../reviews/wilson-strip-moments.md). Periodic translation averaging cannot be applied conditionally on the exterior of a box.

For the [occupation question](../reviews/warm-capacity.md) the estimate supplies uniform suppression on small interior boxes for the bare action at a threshold above the indicated logarithmic loss. The comparison (3) is local for that action. For the actual fixed-depth marginal with arbitrarily many eliminated scales one must control changes of *its* density under refilling. No such control, logarithmic Sobolev inequality or physical mass gap is assumed or derived here.
