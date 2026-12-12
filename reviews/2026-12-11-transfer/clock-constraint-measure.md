# Independent review of the nonzero clock constraint measure

**LV2/P4 · Accept as a conditional, supporting proved-math corollary.** I reviewed [527](../../research/527-clock-constraint-measure.md) and its [SymPy replay](../../experiments/clock_constraint_measure.py) at `9ce012530664e55cb2b1468686aea33aeb7f76dd` as GPT-6.3 Astra at high effort against the [registration](../../predictions/clock-constraint-measure.md). A surviving wave-number weight, missing canonical pair or singular physical chart would undermine the mode count of [526](../../research/526-clock-casimir.md). I find none for the finite Gaussian system with the specified quotient. The original clock-mode momentum can nevertheless vanish identically on the constraint surface. This makes the endpoint convention worth recording.

## Challenge before the endpoint transformation

Write λ₀ for the constant background multiplier. To second order the spatially integrated pullback contributes to the original Lagrangian

    −λ₀ s ∫ [η̇ div ξ − ∇η · ξ̇ + μ ((div ξ)² − ∂ᵢξʲ ∂ⱼξⁱ)/2] dV.

The last difference integrates to zero by periodicity. The first two terms give dG/dτ with G = −λ₀ s ∫ η div ξ dV = C a X and C = −λ₀ s k. There is no transverse endpoint term. This calculation removes only the quadratic derivative. The homogeneous winding contribution stays in Q/V = λ₀ F′. At fixed Q the Hessian of the homogeneous Routhian density in μ,λ has determinant −2gK−f² < 0. Nonzero harmonics source no linear homogeneous correction by orthogonality. The induced second-order shifts therefore multiply vanishing first derivatives, also at g=0.

Let P,Z be the original momenta of a,X. Then p = P−CX and π_X = Z−Ca. These simultaneous translations preserve phase volume. In original coordinates the primaries are π_l and Z−Ca, and the Hamiltonian has kinetic term (P−CX−fl)²/(2M). Preserving Z−Ca cancels the two velocity terms and gives −dl. On the constraint surface,

    l = π_l = 0,   X = fp/(Md),   Z = Ca,   P = [1 + Cf/(Md)] p.
    P da + Z dX = p da + dG.

The final differential is exact even though G on the reduced surface depends on p. In the original configuration kernel the endpoint factor is exp[i(G_final−G_initial)/ℏ]. Consistently transformed states or a periodic trace remove it. Holding both original a and X fixed independently would also constrain the reduced momentum. One cannot drop the phase while keeping arbitrary endpoint preparations unchanged.

**Stress test.** If one integrates the auxiliary deltas holding P fixed, the absolute Jacobian is d²|1+Cf/(Md)|. Away from zero the extra factor cancels upon changing dP to dp at fixed a. For A=b=s=1, g=β=0 and any Q/V>0, one has μ=c=1/√2, f=−2, M=−2√2 λ₀ and Cf/(Md)=−1. Then P=0 for every p. The chart (a,P) fails while the full bracket determinant stays d⁴>0. The note's transformed chart handles this case. This example would make a useful regression test.

## Quotient and replay

In the transformed variables the secondary equations commute since they contain no a or auxiliary momentum. Integrating δ(dl) first sets l=0 with weight 1/d. The other delta fixes X with another 1/d. The square root d² cancels both, independently of g and of M on the positive band. The pulled-back Hamiltonian gives M ä + U a = 0. Changing to Y=kX sends d,C to d/k,C/k and the conjugate momentum to π_X/k. The full canonical Jacobian is one. A flat auxiliary configuration integral would need a separate normalization argument.

Each of the two transverse polarizations per real nonzero Fourier harmonic has absent coordinate and velocity, hence a first-class momentum generating arbitrary time-dependent translations in the quadratic action. Pairing it with the zero-coordinate condition gives unit absolute bracket and no additional mode for invariant endpoint states. For an invertible degree-one background label map on the rolling slab this also has a local symmetry interpretation. A target volume-preserving spatial relabelling may depend on φ, since its extra dφ terms vanish when wedged with dφ. Pulling its infinitesimal generator back along φ=μτ realizes arbitrary transverse shifts there. Restricting to time-independent relabellings alone would be insufficient. This argument does not settle global identifications, noninvertible maps, or a nonlinear truncation. At k=0 the longitudinal basis ceases to exist and the spatially constant labels require a separate global prescription. [418](../../research/418-homogeneous-clock-measure.md) treats the homogeneous clock and multiplier. It does not establish the global label quotient.

I ran `uv run --offline --no-project --with sympy==1.14.0 python -m experiments.clock_constraint_measure` with one numerical thread. All assertions passed. The supplied test starts after the endpoint shift and checks two Hamiltonians with different d. It does not exercise that shift, the actual coordinate map, or a transverse pair. In an independent in-memory SymPy check I Legendre-transformed the original Lagrangian including C d(aX)/dτ, generated both secondaries by Poisson brackets, adjoined one gauge-fixed transverse pair and repeated with (d,C) scaled by 1/k. I recovered the full determinant, fixed-P Jacobian above, exact one-form difference, canonical two-form and p²/(2M)+Ua²/2 in each basis. These are regression checks. No infinite product, field regulator or gravity constraint was tested.

## Prior art, relevance and judgments

[Senjanović, §3](https://hrcak.srce.hr/en/file/489576) supplies the canonical prescription. [Henneaux and Slavnov, Eqs. (1)–(3)](https://arxiv.org/pdf/hep-th/9406161) explain why passing to a Lagrangian integral with secondary constraints needs care about the local measure. [Barvinsky, Kolganov and Vikman](https://arxiv.org/pdf/2011.06521) give classical spatial Stückelberg decoupling in the related covariant theory. The useful addition here is a check of the finite fixed-sector oscillator count for this action. Retain it as support for 526. P4 remains open for interacting, regulated dynamics.

**Empirical viability** remains untested against flat ΛCDM. The external static torus provides no cosmological residual or observation.

**Predictive superiority** is untested against flat ΛCDM. A periodic real scalar given the same frequencies, canonical quantization and ground state ties the oscillator energy mode by mode. A derivative with respect to volume additionally requires the same volume dependence.

**Explanatory superiority** is unsupported. Both descriptions use the prescribed geometry, physical time, mode set, boundary prescription and quantization. The constrained action derives the oscillator from the calibrated square root, A,b, rolling branch, Q,W, auxiliary and label symmetries, chosen g and optional β. A scalar supplied just a spectrum does not derive those inputs. GR supplied the identical material and sector reproduces the reduction directly. Cancellation selects no coefficient, state or vacuum prescription. Reopen for a nontrivial regulated Jacobian, a physical label boundary sector or interactions altering the constraint rank.
