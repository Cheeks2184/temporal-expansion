# 497 · Can a stationary well be the whole gravitating box?

**LV2/P3.** [421](421-static-winding-in-a-well.md) and [427](427-stationary-clock-tilt.md) test material existence in a prescribed static environment. Test whether the closed box itself can solve Einstein gravity, including a small stationary shift with nonzero twist. A maximal graph would rule this out under strictly positive total normal energy. The obstruction to positive scalar curvature on a three-torus is established by the [Schoen–Yau and Gromov–Lawson results](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/826.pdf). [Kleban and Senatore](https://arxiv.org/abs/1602.03520) discuss the cosmological Hamiltonian constraint and topology. The question here is local in the space of stationary metrics.

Take an open time slab around zero times a smooth compact T³ without boundary. With a timelike Killing vector write the smooth metric as

    g = −n²(dt+ω)² + h,

with n>0, h Riemannian and ω a one-form, all time independent. Fix n,h and let ω vary near zero. This is a small stationary deformation with the Killing time normalization fixed, independent of whether ω is exact. In Einstein gravity with reduced Planck mass M count any cosmological term on the energy side. Assume ordinary matter has nonnegative energy on every timelike normal and no negative term outweighs the dark contribution. The regular rolling material has ρ>0 and ρ+p>0. For unit normal m the measured dark energy ρ+(ρ+p)[(m·u)²−1] is therefore strictly positive even with tilt.

## A maximal graph for small stationary shift

For t=F(x) set q=ω+dF. The induced metric γ=h−n²q⊗q is positive definite when n²|q|²_h<1. Its volume density relative to h is √(1−n²|q|²_h). Varying F gives

    div_h [n² q♯ / √(1−n²|q|²_h)] = 0.

This is zero mean curvature. Vertical variations suffice because the timelike Killing field has everywhere nonzero normal projection. The displayed operator always has zero h-integral. Work on mean-zero Hölder functions F of class C^{3,α} (three derivatives with Hölder exponent 0<α<1), one-forms of class C^{2,α} and mean-zero target C^{1,α}. At F=0,ω=0 the derivative in F is div_h(n² grad_h). Its kernel consists exactly of constants by integration by parts. Uniform ellipticity, compactness and the zero-mean restriction give a bounded inverse by the elliptic Fredholm alternative and Schauder regularity. The implicit function theorem gives a small spacelike solution for every sufficiently small ω in that norm, smooth for smooth data. It lies in the slab by continuity. This includes the direct static slice at ω=0. A small exact time relabeling adds a gradient to ω and shifts F oppositely. The graph condition depends on q alone.

On this graph the Hamiltonian constraint with tr K=0 gives

    R[γ] = 2 T(m,m)/M² + KᵢⱼKⁱʲ > 0

everywhere, impossible on T³. Thus the whole stationary box and its sufficiently small stationary deformations are excluded under these hypotheses, even when the [winding inequality](421-static-winding-in-a-well.md) has strict slack. No uniform radius of the shift neighborhood as the box grows is claimed.

**What survives.** On an arbitrary compact toroidal slice there is a point with R≤0, hence (tr K)²≥3T(m,m)/M² there by the trace-free decomposition. This is a pointwise bound somewhere, with either sign. It permits a nearly static local region within a time-dependent cosmology. A finite patch with boundary, a time-dependent expanding background, a large stationary twist or stress violating the assumed energy inequality escapes at least one premise. The argument does not predict local variations of Newton's constant or a solar-system residual.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-11-transfer/stationary-torus.md). The inconsistency concerns an attempted stationary global realization. The same obstruction holds in GR with positive Λ and nonnegative ordinary energy. Local empirical viability stays open and neither cosmology gains predictive or explanatory superiority. Next formulate a local approximation that retains external expansion and distinguish the time dependence forced by the background from incoming radiation.

The review proposes a global extension via prescribed mean curvature barriers. Its additional theorem application awaits independent verification. The result adopted here is the small-shift statement only.
