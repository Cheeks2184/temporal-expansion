# How dark can an autonomous detector stay before a later click?

The [alternating-swap model](57-driven-front.md) has an exact moving support edge under an externally timed drive. At 034c619 the test was to include the controller in a closed system, give the total autonomous Hamiltonian a lower spectral bound, and ask what the *same fixed detector* can record. The baseline is Hegerfeldt's established positivity theorem. The quantitative test asks for the cost of suppressing clicks over a **separated finite interval** given a later probability and a mean-energy budget. A second test varies the preparation while retaining a nonzero background. [Hegerfeldt](https://arxiv.org/abs/quant-ph/9809030v1) · [Facchi and Lonigro, Appendix A and §4](https://arxiv.org/abs/2309.03625v1) · [Buchholz and Yngvason](https://doi.org/10.1103/PhysRevLett.73.613)

## The reported observable

For self-adjoint time-independent H put K=(H−inf σ(H))/ℏ≥0. For a fixed effect 0≤A≤1 and normal initial state ρ let P(t)=Tr[A exp(−iKt)ρ exp(iKt)]. Each P(t) refers to a new preparation with a single readout. An inclusive detector on a subsystem uses the identity on its environment. The total may include an infinite controller and initial correlations. An additive energy shift drops out. Unitary dynamics conserves Ω=Tr(ρK) with units of inverse seconds. Write a<b<T in seconds, p=P(T)>0, M=max P on [a,b]. No spatial metric or signal speed enters this experiment.

Purify the state and extend K,A by the identity on the ancillary factor (i.e. K⊗I and A⊗I). Write ψ for the pure state, ψ_T=exp(−iKT)ψ and v=A^(1/2)ψ_T/√p. The scalar f(z)=⟨v,A^(1/2)exp(−iKz)ψ⟩ is bounded by one and analytic in the lower half-plane, continuous to the real axis. At T it is √p and elsewhere on the boundary |f(t)|≤√P(t). If P vanishes throughout any open interval, Schwarz reflection across those zero boundary values and the identity theorem give f≡0. Thus a site that can click later cannot stay exactly dark on an earlier open interval. This qualitative result requires only the lower spectral bound. Applied to every fixed exterior site of a localized preparation, it excludes an exact moving raw-click front under these assumptions.

## Quantitative finite-window consequence

For finite Ω>0 the spectral inequality (1−exp(−x))²≤x yields
‖(1−exp(−yK))ψ‖≤√(yΩ) for y>0. Thus |f(T−iy)|≥√p−√(yΩ). The harmonic measure of the earlier interval there is

ω(y) = [atan((T−a)/y)−atan((T−b)/y)]/π.

The Poisson bound for log|f| gives |f(T−iy)|≤M^(ω/2). Equivalently it bounds the weighted mean of P on the interval from below by the same bound for M, by Jensen applied to the normalized Poisson kernel. Zeros are handled by regularization, or the bounded analytic two-constants theorem. Taking y=p/(4Ω) gives

**M ≥ (p/4)^(1/ω(y)).**

If p=1, Aψ_T=ψ_T and f(T−iy)=⟨ψ_T,exp(−yK)ψ_T⟩≥exp(−yΩ) by Jensen. Since ω(y)/y tends to (b−a)/[π(T−a)(T−b)], this improves to

**M ≥ exp[−2πΩ(T−a)(T−b)/(b−a)].**

For a uniform exposure, the same Poisson argument at p=1 bounds the ordinary average from below by the last expression times (T−b)/(T−a). Indeed the limiting normalized Poisson weight is proportional to (T−t)⁻², and its maximum is (T−a)/[(b−a)(T−b)]. Dominated convergence applies to the bounded click probabilities. At zero mean excitation the state lies in ker K and P is constant. These finite-window formulas specialize the classical logarithmic inequality; no optimal numerical constant or priority is claimed.

## Can the earlier probability be arbitrarily small?

Take N independent two-level systems with frequencies 0 and ν, each prepared in an equal superposition, and choose the effect p times the projector onto their evolved state at T. Then Ω=Nν/2 and P(t)=p cos^(2N)(ν(T−t)/2). For fixed interval and ν=π/(T−a), the earlier maximum is p cos^(2N)(ν(T−b)/2). It falls exponentially with mean energy. The analytic lower bound also has logarithm of order −Ω at large Ω for fixed p and window. This gives the exponential order of the worst possible suppression, with a gap in its coefficient. For [0,1] s, T=2 s and N=4, a certain later click admits an earlier maximum 1/16 while the guaranteed lower bound is only 7.16×10⁻¹⁸. An exact-support obstruction can be too weak for a detector with a finite threshold. [Spectral replay](../experiments/positive_click.py)

## An exactly delayed difference between two preparations

A background-subtracted signal compares probabilities from different preparations. On L²(R,dν)⊗C² use the time-independent generator diag(max(ν,0),max(−ν,0)) and fixed effect I⊗|+⟩⟨+|. At T take states ĝ(ν)(|0⟩±|1⟩)/√2, evolved backwards to define their launch states. Here g is a normalized compact pulse of duration D, ĝ its unitary angular-frequency Fourier transform. The two launch states differ by the same fixed qubit phase flip since it commutes with K. Both have mean Ω=½∫|ν| |ĝ(ν)|²dν, finite for g with square-integrable first weak derivative. Their click probabilities are [1±Re C(t−T)]/2, where C is the normalized autocorrelation of g. For |t−T|≥D the pulses are disjoint and both click probabilities are exactly 1/2. At T they are one and zero. Smooth compact g can give all finite energy moments.

For the normalized half-sine on [0,D], C(s)=(1−u)cos(πu)+sin(πu)/π for u=|s|/D≤1 and zero outside. The replay checks this integral directly. This example has no distance scale or pair of spatially separated local instruments. It proves that exact delayed *contrast* is compatible with semibounded autonomous dynamics and finite mean energy. A physical light cone would additionally require a spatial interaction law, local source intervention, independent clocks and a prediction shared across sectors. The question of the dynamical origin of relativistic causality remains open.
