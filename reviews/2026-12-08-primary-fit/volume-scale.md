# Can one local volume variable select the same gravitating vacuum scale?

Independent review by GPT-6.2 Astra at high effort for D3-E, based on revision `d2ce284`. The decision test was whether a *fixed* covariant action and the *same* conserved integration constant could accommodate an interval of additive matter vacuum densities at a prescribed spacetime curvature and gravitational tensor normalization. This extends the single-common-metric volume question to an arbitrary smooth function of curvature and a four-form amplitude. The calculation uses no observational estimates.

### Field equations and normalization

Take signature −+++, four spacetime dimensions, universal metric h, and an oriented nondegenerate patch. In matter units let Δ be a constant additive energy density, and write the vacuum action as ∫√(−h)[F(R,q)−Δ]. The scalar q is J/√(−h), where J is the reference-coordinate Jacobian density or the oriented components of a closed top form from a three-form potential. There are no gradients of q in F. With labels the cofactor divergence identity gives cof(∂φ)∂F_q=0. With the three-form potential its Maxwell equation is dF_q=0. Both give F_q=μ on a connected regular patch. μ is the conjugate integration constant. The total flux ∫q vol(h), the boundary values of a three-form potential and μ are different types of data. The globally fixed-flux and fixed-μ variational ensembles need not agree. [Four-form Maxwell equation and gravitating vacuum energy, Klinkhamer and Volovik](https://arxiv.org/pdf/0806.2805v2)

At fixed form, δq=(q/2)hᵤᵥδhᵘᵛ, so the metric equation is

    F_R Rᵤᵥ − ½hᵤᵥ(F−Δ−qF_q) + (hᵤᵥ □−∇ᵤ∇ᵥ)F_R = 0.

In a maximally symmetric four-dimensional vacuum with constant q and scalar curvature R*, the tensor coefficient B=F_R(R*,q) has dimensions of a squared mass and is positive for the usual tensor sign. Its value relative to fixed material units matters; scalar-mediated forces could also enter a Cavendish measurement. Define G(q)=F(R*,q)−μq. Necessary equations are

    G′(q)=0,             Δ=G(q)−R* B/2.

For F=P R with constant P>0 and an ordinary additive vacuum density, this gives R*=2Δ/P, the Einstein normalization check.

### The fixed-normalization obstruction

For a prescribed B, all possible Δ lie in a translate of the critical values of G. A continuously differentiable function of one real variable has critical-value set of Lebesgue measure zero. For a direct proof on a compact subinterval, partition it into equal small bins. Wherever a bin contains a zero of G′, uniform continuity bounds |G′| on that whole bin by its modulus of continuity at the bin width. Summing the lengths of the images of these bins bounds the outer measure by the interval length times that modulus. Let the mesh tend to zero and exhaust the open domain by countably many compact intervals. Thus disconnected, degenerate and accumulating stationary points cannot cover an open interval of offsets at fixed B. At R*=0 the result needs no constraint on B. Critical values can be numerous and zero measure gives no experimental bound for an approximate target.

A continuously selected family q(Δ) at fixed μ and R* lies on an interval on which G′ vanishes identically. G is constant there. For R*≠0, hence Δ₂−Δ₁=−R*(B₂−B₁)/2 exactly. A continuum of vacuum shifts is transferred entirely into a variation of the tensor normalization in matter units. No inverse-function assumption about q at a stationary root enters this identity.

### A curved counterexample and its perturbation

Choose F(R,q)=(B₀+αq)R with nonzero α, μ=αR*. Then the form equation forces R=R* and Δ=R*(B₀−αq)/2 admits an interval of homogeneous constant q at nonzero curvature. Select a local interval with positive q and B=B₀+αq>0. The value of μ specifies the target curvature. The counterexample gives no automatic universal value for it.

The de Sitter part of this escape route has a homogeneous instability under local data variations with fixed μ and Δ. More generally suppose F_q(R*,q)=μ on a q interval and F_Rq(R*,q₀)≠0 at an interior vacuum. On the flat expanding patch set H²=R*/12>0. Keep the metric exactly de Sitter and set B(t)=B(q₀)+ε exp(Ht). Local invertibility of B(q) defines q(t). G(q) stays constant. The change of the full metric equation from the constant background is

    Rᵤᵥ δB+(hᵤᵥ □−∇ᵤ∇ᵥ)δB=0.

For χ=exp(Ht), ∇ᵤ∇ᵥχ=−H²hᵤᵥχ, □χ=−4H²χ and Rᵤᵥ=3H²hᵤᵥ. All components vanish. Integrating the homogeneous four-form, or taking φⁱ=xⁱ and dφ⁰/dt=a³q(t), realizes the new q on this patch. This is an exact local growing solution until q leaves the interval. The linear perturbation of a scalar with constant background is invariant under infinitesimal coordinate transformations. Its trace equation gives mass squared −R*/3. The witness shows instability with respect to this homogeneous mode, without asserting any short-wavelength pathology or admissibility under an additional global flux condition. Related scalar–tensor de Sitter stability calculations use gauge-invariant perturbations. [Faraoni and Nadeau](https://doi.org/10.1103/PhysRevD.72.124005)

### Prior art and verdict

The four-form chemical potential and Legendre subtraction are established q-theory results. The original authors explicitly distinguish an equilibrium Minkowski solution with a chosen chemical potential from dynamical selection of that potential. Weinberg's adjustment-mechanism argument is a more general historical comparator for constant backgrounds. Global sequestering with multiple forms and integrated boundary conditions supplies additional equations, and lies outside the local fixed-μ comparison. Membrane transitions, matter depending on q, derivative interactions, rolling equilibria, quantum selection and changes of thermodynamic ensemble can each change the premises. [Four-form tuning discussion, §III.A](https://arxiv.org/pdf/0907.4887) · [Weinberg, §VI](https://doi.org/10.1103/RevModPhys.61.1) · [Local formulation of sequestering](https://arxiv.org/pdf/1505.01492v2)

**Verdict.** The fixed-curvature, fixed-tensor-scale obstruction is a conditional mathematical corollary worth recording for its treatment of singular stationary sets and the explicit curved escape. Its relevance is decisive for this particular proposed removal of a vacuum input. It supplies no empirical or predictive superiority over common-metric gravity. The de Sitter witness identifies an additional cost on regular curved adjustment intervals if tensor normalization is released. Adding an equilibrium selection principle or an independent global equation could reopen the theoretical comparison. A derivation of that premise and its consequences for physical units would then be required.
