# Audit of the diagonal seam and spatial continuity

Independent review by GPT-6.3 Astra, 16 December 2026 (Chicago). I saw the proposed argument. The [spatial review](retained-spatial.md) has SHA-256 `67dde48f3cf69c34fafbe15f768adf480f2e5b7956340dd590cb04166ac5a16f` and the [band proof](../proofs/retained-band.md) has SHA-256 `4aac2a5142b3338574ec25944e50d462867fe6cda1f1b1d1c8e94a765398773f` at initial HEAD `b4d349ca18cc311406e83b151977c10a55e0a021`. I use their equation numbers with a document name. This is an analytic audit with exact finite checks, without a new Lean replay.

**Verdict.** The spatial review passes under its stated hypotheses. The strictly interior Wilson obstruction is real. It does not exhibit a fixed retained vector with discontinuous translations. The bounded-ratio implication through the component cone passes, including the odd-subdivision issue. I found no unconditional proof on the matched retained space.

**Further result for independent review.** Sections 4–6 below use the Cartesian reflection forms to remove the need for uniformity in the *outer* period. Even a bound of order **any fixed power of the physical side on the log ratio** after the inner limit suffices for continuity and the same component cone. A local analytic version avoids partition functions. The inner estimate on the Wilson cubes is still open. Section 3 gives an exact obstruction to replacing it by a general assertion of diagonal positivity inside a Cartesian quarter of a torus.

## 1. Auxiliary space and the discontinuous part

I used the simply connected compact simple group in the fixed faithful unitary representation of dimension $d$. Keep probability Haar independently on positive links, inverse on reversal, the entire periodic trace, and price $s(g)=1-\operatorname{ReTr}(g)/d$ once per increasing pair at each basepoint. The same matched $\beta_{NpN}$ multiplies the sum on side $n=P_pD_N$ sites. Use time last, support-moving translations, reflection through zero with conjugation and inversion on reversed links, length unit $\ell_0$, $a_i=D_i^{-1}$, energies and momenta in $\ell_0^{-1}$, $\hbar=c=1$. Take the mesh limit at each selected physical side, then send that side to infinity. No sector is removed, including the full eigenspace of $T$ at one. I assume the matched construction, signed estimates and isometries in the band proof where invoked.

I checked the [November Lean source](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean) at the indicated commit (Apache 2.0 with notices). Under `YangMills/`, see `WilsonLattice.lean:11–57,70–77` and `LatticeFields.lean:20–27,49–57`. Under `YM/`, see `Lattice/Scale.lean:21–96`, `RG/Block.lean:29–74` and `Push/GRID_APPROXIMATION/{Geometry.lean:93–150,Iterate.lean:21–49,105–126}`. These fix the normalization, logarithmic running, divisibility by four, odd subdivisions, shared frame and bond choices, finer coupling and collar convention. The [previous audit](retained-band-audit.md) details the disjoint-site argument. The top cone of a cylinder with both endpoints above $1/2+\delta_i$ (equality allowed) stays above $1/2$, for $\delta_i=30a_i(J_i+5)$. Dependence on several tags *within* one cone is retained. For finer offsets translate only after pulling to a **fixed** resolving grid. The remaining finer maps then intertwine that displacement. This proves spatial (1) without fractional covariance of a single step.

For a single axis, the principal lifts $q_j$ minimize absolute value in their congruence classes. The classes nest, so $|q_j|$ increases weakly, and bounded lifts stabilize once the period in frequency exceeds twice their bound. On the escaping part the normalized Dirichlet kernel is bounded by $\pi/[(2m_j+1)a_j|q_j|]$. Dominated convergence gives the sinc multiplier on the stable part and zero elsewhere. Taking the radius to zero projects onto exactly the continuous vectors by the triangle inequality for a continuous orbit. Expanding the squared differences checks the factor two in spatial (2). The band identity allows a dense projected list at level $k$, including its stationary vectors. The physical mixed embedding is already spatially continuous by averaging the phase norms with a bounded norm majorant on the compact character space.

For spatial (3), at a strict gap between the projected intervals reflect the left array into the positive Cartesian half and retract the right one a fixed grid distance $b$ inside the gap. The two empty arcs give positivity even for one extra top step via the nonnegative Wilson slice transfer with the Haar gauge projection. On fixed lifted arrays the norms of all forward iterates are bounded by the cap. Symmetry and Schwarz make those norms log convex, hence nonincreasing, including descent at zeros. The positive-root law and $\sup_{E\ge0} E e^{-bE/2}=2/(eb)$ give continuity at the desired gap. This uses only the coordinate transfer, with perpendicular displacements and nonnegative integer physical heat powers held fixed. Averaging there inserts the continuous projection without changing the coefficient. Polynomial density on $[0,1]$ identifies the resulting complex measures including any endpoint atoms. Thus the **discontinuous component** has the asserted finite spatial range, also for spectral projections.

For $w=DPv\ne0$ in the open band, test against all perpendicular Laurent monomials and heat powers. Conditional on the spectators $Y$, the fine angular law has only finitely many nonzero Fourier coefficients, since $|l|a_j>W$ forces zero. The constant coefficient is one. The corresponding nonnegative polynomial is positive Haar-almost everywhere, including when its top coefficient vanishes. Removing its density gives a product-measure model. Folding into $D_j/D_k$ arcs gives that many orthogonal copies of the same coarse joint measure class, all in the level-$k$ band by the band identity. This gives infinite multiplicity almost everywhere **relative to the spectator law on $w$ times angular Haar**. No equivalence to the entire maximal spectator law follows. The exclusion tests in §2 of the review use exactly this qualification.

The noisy control also passes. The odd ratios give nested centered cells with no ambiguous addresses. Distinct output bits use distinct input bits, each path to the top eventually has only center losses with summable deficits, and the noncentral losses at a fixed level are summable in fidelity. Thus the density product has a positive minimum there. Conditional on the signs, unused paths remain independent even after observing all coarse bits. A fixed finite set of signs can be read from order $R^3$ transverse repetitions each, with exponentially small error in $R^3$ and constants depending on the addresses. The tower inequality costs at most twice the replacement error. The reflected form discards the time-list signs and retains all spatial signs by transverse averaging in the positive half, so $T=1$ and an individual sign has orthogonal distinct translates. This tests coordinate symmetry, positive noise and probe-dependent localization. It has an artificial top law and countably many bits per site. Neither this control nor [the independent chains](retained-stability.md#6-spatial-translations-examples-and-scope) show discontinuity for Wilson links.

## 2. The actual Wilson obstruction and the conditional proof

Let $m=n/2$, $R(t,x)=(x,t)$ and $g=(m,m)$. The two transverse plaquettes at $z=(m-h,0)$ and $z+g$ have every endpoint at $q=t-x=m-h\bmod n$, for fixed integer $h>0$ and sufficiently large $m$. The displacements $z-Rz$ and $z+g-Rz$ reduce up to signs to $(m-h,m-h)$ and $(h,h)$. The transverse indices are unchanged. Thus the reflected square of the difference of $A=\exp(-\beta s(U_{23}))$ is exactly twice the far covariance minus twice the near covariance. Centering cancels identically.

I used the [fixed-box total variation estimate](../proofs/maxwell-local.md) (SHA-256 prefix `631a088d593afda5`) as an analytic input, with its [audit](maxwell-integrated.md). For each fixed separation, the matched running allows $M=\lfloor\beta^{1/32}\rfloor$ and a fixed tree box containing both faces. In the normalized real trace metric, $\beta s$ tends pointwise on scaled tree coordinates to half the squared linear curl. The bounded test permits TV replacement and then dominated convergence. At nonzero frequency the exact-form projection is exterior multiplication by the difference symbol followed by its adjoint, divided by its squared norm. Its $23,23$ entry is $(\widehat p_2^2+\widehat p_3^2)/\sum\widehat p_i^2$, of mean $1/2$. Inserting the Laplace integral for the reciprocal gives two factors $e^{-2u}I_h(2u)$ in the longitudinal directions and a strictly positive transverse integral for every $u>0$. Absolute convergence follows by integrating the nonnegative multiplier first. The resulting covariance $c(h,h)$ is positive. The two-Gaussian determinant gives
\[
 C_\infty(h,h)=\big[(3/2)^2-c(h,h)^2\big]^{-\dim G/2}
                         -(3/2)^{-\dim G}>0.
\]
For the far term the centered real slice multiplication operator has expansion with weights $|A_{ab}^{\rm cen}|^2\lambda_a^{n-t}\lambda_b^t/Z$ in the simultaneous basis of transfer and spatial shift. Displacement adds phases of modulus one. At zero displacement this positive sum is convex and symmetric about $m$ in the open time interval. Hence its value at $m-h$ is bounded by that at any fixed earlier positive integer $r$. Take the inner limit first and then $r\to\infty$, using Riemann–Lebesgue for the fixed-separation multiplier. The limit of the proposed square is $-2C_\infty(h,h)<0$. This argument needs no mixing or Gaussian approximation across a half-period. Both the separation along the glide and the microscopic choice of probe preclude using this to reject a fixed lifted-window limit.

**Gluing.** On the cylinder of tangent period $n(1,1)$ the square normal identification differs from the diamond one by $g$, of order two. Only transverse links belong to a cut. A crossing $tx$ face consists of two paths between successive tangent vertices. Ordering both paths in the same tangent direction gives the kernel $e^{-\beta}\exp((\beta/d)\operatorname{ReTr}(PQ^*))$, positive by its real tensor series with unit diagonal. All remaining faces are assigned to one side or split evenly on the boundary. Translation of the far seam permutes both the Haar variables and the feature factors unitarily. Thus the unnormalized square pairing inserts that unitary between the two diamond half-vectors. Schwarz gives spatial (5) with exactly one factor $Z_\diamond/Z_\square$, at least one by the unit tests. The period generators also give a time period $m$ shifted by $-m$ in space, and a pure spatial period $2n$. Dropping the twist in the positive trace and then using $\operatorname{Tr}S^{2n}\le(\operatorname{Tr}S^n)^2$ along that spatial axis proves (7). Both actions must use the original bare coupling.

**Holomorphy and the cone.** With the assumed uniform comparison the square form descends by Schwarz. A normal delay $h(1,-1)$ changes the diagonal mirror to $q=h$, a translate by $h e_t$, so no extra factor of two is needed in the positive-root argument. Each tangent displacement on the nested grids is isometric on the diamond quotient. The uniform separate bounds on the two normal variables imply joint real continuity by Cauchy estimates and extend to each new fixed real argument by uniqueness of normal-family limits. To cover every grid offset $u$, vary just one diagonal parameter by $u$ and remove the extra time by norm continuity at a positive time. The narrower-buffer space with threshold $\delta_i+a_i$ admits a one-step predecessor of every original cylinder for large $i$. The original subspace reduces the self-adjoint native shift, and its generators are orthogonal to the kernel. This rules out transfer zero throughout the inductive limit.

In the two log coordinates, shifting the larger Fourier frequency gives decay $\exp[-(\pi/2)\max(|\xi|,|\eta|)]$ with the stated Gaussian constant. The domain is the **sum** of the absolute imaginary parts below $\pi/2$. For $1\pm z/a$ the arguments have opposite signs and their difference is acute exactly for $|z|<a$. Thus every smaller relative disk has a uniform bound. Nonnegative centered differences, Fatou and Cauchy justify the even moments without any prior momentum integrability. Summing them with the cosh coefficients and sending $a$ to infinity excludes $c|p|>E$ for each $0<c<1$. This proves spatial (8) on the dense list and hence on the whole space. It implies the stated stationary invariance, the $\ell^1$ estimate and no folding below $g_k<\pi D_k$. It gives neither the Euclidean ball nor a positive mass threshold.

## 3. Can Cartesian positivity repair the diagonal inside one quarter?

The proposed $4\times4$ example checks. For the realignment $Y_{BR,LT}=X_{BT,LR}$ I get leading minors $2,3,4,12$. The central block after cubing and realignment has eigenvalue $57-66=-9$. This alone does not test the full local Cartesian reflection hypotheses.

**New exact control.** Take the scalar Gaussian on the $12\times12$ Cartesian torus with precision $5I-\mathrm{Adj}$, unit mass squared. It is positive definite and has both site and link Cartesian reflection positivity. For sites split at the fixed layers and condition on them. For links each crossing bond contributes $e^{uv}$ after assigning the diagonal terms to the separate halves, a positive kernel by the tensor expansion (or first truncate the fields symmetrically). The open square has diagonal positivity by conditioning on the diagonal sites. Nevertheless take the linear reading with $(t,x,\text{weight})$ given by
\[
                 (3,1,5),\ (4,1,-19),\ (5,2,12),\ (5,4,-1).
\]
Every point lies **strictly** in $0<x<t<6$. The reflected expectation against $R$ is $-30977/74594520$. Symmetric clipping gives bounded counterexamples by ordinary $L^2$ convergence. Thus even full Cartesian positivity plus local diagonal splitting do not give this finite Cartesian-quarter assertion.

There is also a finite-volume gauge check outside the charter's simple groups. On the four-dimensional $12^4$ periodic $U(1)$ Wilson model, take the unit real cosine mode in the two transverse coordinates at wave vector $(2\pi/6,0)$ of $\sqrt\beta\operatorname{Im}U_{23}$ on each indicated slice. The mode has transverse squared lattice frequency one. The compact link torus maps by the plaquette homomorphism onto a connected subtorus with Lie algebra $\operatorname{im}d_1$. Product Haar pushes to normalized Haar there. The total price has a unique minimum on that image at its identity, nondegenerate with Euclidean Hessian in the tangent space. Finite-dimensional Laplace scaling gives the standard Gaussian there with convergence of second moments by quadratic domination in a chart and exponential decay outside. In particular the projected $23$ covariance multiplier is $1/(1+\widehat p_t^2+\widehat p_x^2)$, with no zero-mode issue. Hence the same negative number is the limit of the indicated reflected square. Each test is bounded at fixed $\beta$ and rescaling away the $\sqrt\beta$ retains its sign. This gives no inequality or obstruction at fixed lifted windows in the ordered simple-group limit.

**Replay.** Run from this worktree. The arithmetic below uses only integer and rational operations. The second check reduces the Green function to 28 orbits, with the four neighbors counted with multiplicity.

```bash
sha256sum ym/reviews/retained-spatial.md ym/proofs/retained-band.md
git -C "$HOME/.cache/ym-research/OpenAI-YM-20261104/lean" rev-parse HEAD
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B - <<'PY'
from fractions import Fraction as F
from itertools import product
def det(A):
    if not A: return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in A[1:]])
               for i,x in enumerate(A[0]))
def mul(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def realign(X):
    return [[X[2*(i//2)+j%2][2*(j//2)+i%2] for j in range(4)]
            for i in range(4)]
X=[[2,1,1,1],[1,2,2,1],[1,2,2,1],[1,1,1,5]]
Y=realign(X)
assert [det([r[:i] for r in Y[:i]]) for i in range(1,5)]==[2,3,4,12]
assert [r[1:3] for r in realign(mul(X,mul(X,X)))[1:3]]==[[57,66],[66,57]]
n=12
def orbit(i,j): return tuple(sorted((min(i%n,-i%n),min(j%n,-j%n))))
v=sorted({orbit(i,j) for i,j in product(range(n),repeat=2)})
L=[]
for i,j in v:
    nbs=[orbit(i+u,j+w) for u,w in [(1,0),(-1,0),(0,1),(0,-1)]]
    L.append([F(5*(p==(i,j))-nbs.count(p)) for p in v]+[F(i==j==0)])
for k in range(len(v)):
    L[k]=[x/L[k][k] for x in L[k]]
    for h in range(len(v)):
        if h!=k: L[h]=[a-L[h][k]*b for a,b in zip(L[h],L[k])]
G={p:r[-1] for p,r in zip(v,L)}
A=[(3,1,5),(4,1,-19),(5,2,12),(5,4,-1)]
Q=sum(c*d*G[orbit(t-y,x-s)] for t,x,c in A for s,y,d in A)
assert Q==F(-30977,74594520)
print(Q)
PY
```

## 4. A weaker comparison at the inner limit

**Original conditional argument for review.** Use an iterated multiplicative limit, for example the iterated ultralimits in band §1. Write $P=P_p$ for the physical side in reference units, $n=PD_N$, and $\mathscr R$ as in spatial §4. It suffices for spatial continuity and spatial (8) that for some $C,\gamma<\infty$, $\gamma\ge0$,
\[
               \limsup_{N\to\infty}\log\mathscr R(N,P)
                      \le C P^\gamma                                      \tag{A}
\]
along the selected large periods. Inner and outer eventual sets for the chosen limits suffice. In particular an extensive $O(P^3)$ bound on the vacuum-normalized thermal log trace at **one fixed positive time** on the actual spatial sections would do. For large $P$, that time in sites is below $m$, and spatial (7) is at most twice the log trace at $m$ by positivity and inclusion of the top eigenvalue. Monotonicity gives the assertion. No decay in physical time is required here.

Fix one bounded cylinder of cap at most one and the shift $b$ of spatial §5, large enough for both diagonal clearances. Let $A$ be its top pullback. At fixed large $P$ take the inner limit of
\[
 f_P(t,x)=\mathcal L_{N\mid P}\,\mathbb E_\square
      [(\Theta_t A)\,\tau_{2b+t}\sigma_x A] ,
\]
where $\Theta_t$ denotes the time mirror at zero. Initially $t,x\in L$. Fix a grid number $W>0$ strictly larger than the width of the lifted spatial box. Use $S=P/100$ below. All chosen shifts and cuts fit on sufficiently large parents.

Here are the precise separate analytic bounds used in place of a global partition comparison.

* In Cartesian variables $t,x-W$ or $t,-x-W$, on the real square $(0,S)^2$ each variable separately extends to $0<\operatorname{Re}z<S$ with bound one. The same time extension holds at every fixed real grid displacement $x$, including zero.
* In diagonal variables $s,r$ with $t=s+r$, $x=r-s$, on the real square $(0,S)^2$ each variable separately extends to the same strip with bound $K_P$, where $\log K_P\le C' P^\gamma$. This local condition on the tested coefficients alone can replace (A). Constants may depend on the cylinder.

**Finite-period justification.** No infinite-time contraction is available at fixed $P$. Use the finite positive half-form, Cartesian for the first assertion or diamond for the second. On the right reading include the fixed tangent displacement. For a coordinate cut place the base readings strictly on opposite sides using the clearance at $W$ or in time. In the diagonal case take the two base readings of spatial §5. Let $u_j$ be the class of the right reading shifted by $j$ top steps in the normal direction (by $j(1,\mp1)$ in the diagonal plane). Take $0\le j\le M+1$, $M=\lceil S D_N\rceil+2$. The caps bound the norms by one. The Gram entries depend only on $i+j$ by translation and reflection. The shifted matrix $\langle u_i,u_{j+1}\rangle$, $0\le i,j\le M$, is positive by the one-step mirror or coordinate transfer.

On the span of $u_0,\ldots,u_M$, shift each generator by one and project orthogonally back to the span. This is well-defined since a null relation shifts to a vector orthogonal to the span by the Hankel identity. The compression $B$ is positive and $B^j u_0=u_j$ for $0\le j\le M$. The desired left functional $l$ has norm at most one for Cartesian cuts or $\mathscr R$ in the diamond norm by spatial (5) on the whole span. Hence $l(B^{D_N z}u_0)$ is a strip interpolation, with zero eigenvalues assigned zero for $\operatorname{Re}z>0$. Spectral Hölder between $\|u_0\|$ and $\|u_M\|$ bounds its modulus by $\|l\|$ throughout. Inner normal-family limits are unique from the fixed grid values. Real joint continuity, then separate extensions for all real arguments, follow by Cauchy estimates and normal families. This proves the two bullets under (A).

For grid $0<t<S$ and $x\in L$ with both $(t\pm x)/2$ in $(0,S)$ but possibly outside $L$, approximate $s=(t-x)/2$ by grid $s_j$ and take $r_j=s_j+x$. The time extension at fixed $x$ identifies the diagonal value with $f_P(t,x)$. Thus the two continuations agree on their real overlap despite the odd denominators. Only this overlap and the regime $t,|x|=o(P)$ are used below.

## 5. Using Cartesian bounds at the sides of a widening strip

For either pair of strip variables $v,w$ in §4 put
\[
       u_S(v)=\log\tan(\pi v/(2S)).
\]
The map takes $0<\operatorname{Re}v<S$ to $|\operatorname{Im}u|<\pi/2$ by first mapping onto the right half-plane. The log-coordinate Fourier argument of spatial §5, with the Gaussian centered at the **real parts of the evaluation point**, extends the function jointly to
\[
 \epsilon=\pi/2-|\operatorname{Im}u_S(v)|-|\operatorname{Im}u_S(w)|>0,
 \qquad |f|\le C_0 M_0\epsilon^{-2}.                                \tag{B}
\]
Here $M_0$ is the separate bound. Indeed the residual integral is bounded by a constant times the integral of $e^{-\epsilon\max(|\xi|,|\eta|)}$. The centered Gaussian costs at most a constant on division. Uniqueness from the real square identifies all choices of center. For $|v|=o(S)$ the angle differs from $\arg v$ by $O(|v|^2/S^2)$, directly by expanding $\tan z/z$.

Fix $0<\rho<1$, choose $1<\lambda<1/\rho$ and an integer $d_0>2\gamma+2$. Choose $c>0$ small enough that
\[
 \sqrt{1+c^2}<\lambda,\qquad \lambda c<1/4,\qquad
                    d_0\arctan c<\pi/3.
\]
Take $R>W+1$, $B_0>8\lambda^2 R$, and
\[
 D\ge D_0>\max(2R,2WB_0/(R-W),2W\lambda/c,1).
\]
The following estimates first keep $D$ fixed. Let $Y=\sqrt P$. In the upper region
\[
 z=x+iy,\qquad 0\le y\le Y,\qquad |x|\le R+c y,
 \qquad \tau(z)=D+\sqrt{B_0^2-\lambda^2 z^2},                        \tag{C}
\]
use the principal root. Write $u$ for its real part. We have $\lambda y\le u\le B_0+\lambda y$, $u\ge B_0/2$ and $\operatorname{Im}\tau=-\lambda^2 xy/u$. The first bounds follow from the squared root formula, or
$u^2-\lambda^2y^2=B_0^2u^2/(u^2+\lambda^2 x^2)$. For $y\le B_0/(2\lambda)$ use $|x|<B_0/(2\lambda)$ to see the lower bound $B_0/2$, and for larger $y$ use $u\ge\lambda y$. Thus $|\operatorname{Im}\tau|\le y/2$.

**Interior.** The diagonal variables $(\tau\pm z)/2$ have positive real parts, and imaginary parts of opposite signs or zero. Their angle difference has cosine
\[
              \frac{|\tau|^2-|z|^2}{|\tau+z|\,|\tau-z|}.
\]
This is bounded below by a positive constant since $|z|\le R+\sqrt{1+c^2}\,y$ and $|\tau|\ge D+\lambda y$. The $u_S$ angle corrections tend uniformly to zero at fixed $D$. Thus (B) defines $g_P(z)=f_P(\tau(z),z)$ across (C), bounded by $C_1 K_P$. On its real base the modulus is at most one by the real probabilities and continuity.

**Sides.** At $x=\pm(R+cy)$ use the Cartesian pair $\tau$ and $v=\pm z-W$, with the sign of $x$. Their imaginary parts are opposite or zero. We have
\[
 \begin{aligned}
 \operatorname{Re}(\tau\bar v)
   &=D(|x|-W)-Wu+ |x|(u^2-\lambda^2 y^2)/u \\
   &\ge D(R-W)-WB_0+(Dc-W\lambda)y
     \ge D(R-W+cy)/2 .
 \end{aligned}
\]
Hence the gap from $\pi/2$ in the sum of the absolute arguments is at least $c_1 D/(D+B_0+y)$ with $c_1>0$ independent of $D,P$. The finite-strip angular error is $O((D+B_0+Y)^2/P^2)=o_D((1+Y)^{-1})$. Applying (B) now costs only $C_2(1+y)^2$, independent of $D$ when $P$ is sufficiently large for that $D$. The two extensions agree by uniqueness near the real base and continuation along each side, which remains strictly inside their common domain. This is where the Cartesian reflection forms are essential.

**Top.** Fix $H>\max(1,R/c)$. The real part of $(H-iz)^{d_0}$ is at least $(H+y)^{d_0}/2$ throughout (C). Apply the maximum modulus principle to
\[
     \frac{g_P(z)}{(H-iz)^2}
       \exp\left[-\frac{2\log^+(C_1 K_P)}{Y^{d_0}}
                       (H-iz)^{d_0}\right].
\]
On the sides and base it is bounded by a common constant and on the top by one. The exponential tends to one at each fixed $z$ since $d_0/2>\gamma$. The lower region uses $H+iz$ instead, without requiring a reality convention on the probe. Thus for fixed $D\ge D_0$ and $y\ge0$,
\[
           \limsup_{P\to\infty}|f_P(D+\sqrt{B_0^2+\lambda^2 y^2},\ \pm iy)|
                \le C_3(H+y)^2 .                                 \tag{D}
\]
The constants are independent of $D,y$. All the continuations have been at the inner limit. There is no assertion of uniqueness of an analytic continuation from finitely many lattice points at a single finite cutoff.

## 6. From (D) to the whole continuous representation

Take any sufficiently large integer $t$, set $y=\rho t$ and $D=t-\sqrt{B_0^2+\lambda^2y^2}$. This is above $D_0$ for all sufficiently large $t$ because $\rho\lambda<1$. At each sufficiently large fixed $P$, the function $x\mapsto f_P(t,x)$ on $L$ is positive definite by Cartesian time reflection with the shifted mirror, applied to arbitrary finite combinations of spatial translates. It is continuous near zero by the diagonal extension at this fixed $P$. Therefore it extends continuously to the spatial circle of length $P$ by the positive-definite difference inequality. Its positive Fourier measure $\nu_{P,t}$ has mass at most one. The same diagonal extension is analytic on every strictly smaller disk than $|z|<t$ for all sufficiently large $P$ depending on the relative radius and $t$, by (B) with $(t\pm z)/2$. Choose radius strictly between $\rho t$ and $t$.

At **fixed** $P$ all even Fourier moments are finite by centered differences and Fatou as in spatial §5. Dominated convergence then identifies them exactly with the signed even derivatives. Summing the even Taylor series gives
\[
 \int\cosh(\rho t p)\,d\nu_{P,t}(p)
    =\tfrac12\{f_P(t,i\rho t)+f_P(t,-i\rho t)\}.
\]
By (D) its outer upper limit is at most $C_3(H+\rho t)^2$. The measures are tight for this fixed $t$ and give a uniform second-moment bound on the tail of periods. Passing the Fourier coefficients to the chosen outer limit therefore gives continuity at zero of $\langle v,T^{2b+t}U(x)v\rangle$ on $L$. This makes $T^{b+t/2}v$ a continuous vector. The kernel argument of §2 and commutation of the continuous projection with $T$ give continuity for $v$, hence for the dense span and its closure.

For every such $t$, the limiting spatial measure is the $p$ marginal of $e^{-(2b+t)E}d\mu_v(E,p)$ by uniqueness of the continuous characteristic function. One can take the weak limit along the same outer ultrafilter using tightness, or subsequences realizing the countably many coefficients. Lower semicontinuity for the cosh test gives
\[
             \int e^{-(2b+t)E}\cosh(\rho t p)\,d\mu_v
                           \le C_3(H+\rho t)^2 .
\]
Divide by the polynomial on the right and send integer $t\to\infty$. Fatou excludes $\rho|p|>E$. Taking countably many $\rho\uparrow1$ proves $|p|\le E$ in each direction. In particular the outer growth allowed by (A) disappears from the final cone. The argument uses the constraint on every large **physical** side under consideration. A bound of order $n^3$ in sites fails the inner hypothesis. A finite but uncontrolled constant at each $P$ cannot simply be discarded in the maximum principle.

## 7. Prior work, limitations and reopening

[Biskup, §§5.4–5.5, pp. 56–58](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf#page=56) discusses the obstruction to mixing direct and diagonal torus reflections and changes the period geometry in a pressure argument. [Kazakov and Zheng, v4, §3.2](https://arxiv.org/pdf/2404.16925v4#page=20) develop the crossing-plaquette expansion. More specifically, [Eriksson, v1, Remark 4.1, p. 8](https://airr.science/papers/ARR-2026-70PXF1E9VQ9S49KY/ARR-2026-70PXF1E9VQ9S49KY-v1.pdf#page=8) already identifies the antipodal glide for the four-dimensional periodic Wilson bootstrap and excludes diagonal blocks. That December 9 preprint is [listed as unreviewed by peers, CC BY 4.0](https://airr.science/papers/ARR-2026-70PXF1E9VQ9S49KY/). Its rotated torus has two full diagonal periods. Spatial §4 uses a half-length normal period to preserve volume. The geometric warning does not itself prove the bounded, strictly interior negative Wilson limit of §2 above. I rely on none of the numerical bootstrap claims. No priority claim or redistribution of the external sources.

A direct estimate of the second analytic bullet in §4, even restricted to a dense cylinder list, would avoid a partition function comparison. In particular it would be enough to control the norm of the left functional on the **one** finite normal orbit used in the interpolation, uniformly in the tested real tangent offsets at each $P$, with log cost $O(P^\gamma)$ through the inner limit. The gluing calculation bounds that norm by the full ratio and gives no converse. Coordinate positivity alone supplies the side estimates, with the finite control in §3 ruling out a simple positivity repair. I have no Wilson proof of either the local bound or (A). The [same-coupling scalar issue](purity-rg.md) remains relevant. Allowing a decoupled additional sector or multiple stationary vectors can spoil the reverse physical inclusion, and a massless scalar satisfies the component cone. No spectral gap, exhaustion of the retained space by physical fields, or full Yang–Mills identification follows from this audit.
