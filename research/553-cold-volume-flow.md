# 553 · Three-dimensional growing flow without a common reflection center

**LV2/P2.** [Protocol 04bedd4](../predictions/cold-volume-flow.md). Consider any finite real, mean-zero periodic seed for [549](549-all-order-cold-growth.md) on a fixed three-torus. Let S be the sum of absolute Fourier coefficients of the linear density extrapolated to evaluation, counting both signs. For S≤2/5 we obtain a classical irrotational growing solution up to evaluation with minimum map singular value above .527 and volume Jacobian above .146. The sufficient domain is independent of frequencies and phases. The [older Eulerian criterion](549-all-order-cold-growth.md) would require S<1/e even for equal lengths. Compare [Rampf et al. §6](https://arxiv.org/abs/1504.00032) on convergence in scale-factor time. Here the expansion parameter is seed amplitude at fixed background. No sharp radius or unconditional comparison of time radii is claimed.

## Cofactor identity

Use [552](552-cold-moving-wave.md)'s label map x=q+s, displacement gradient X and normalized acceleration gradient Z. Let L be trace and the three curl components. Write B(X)=tr(X)I−X. In three dimensions

    adj(I+X)=I+B(X)+adj X,
    L(Z)=(tr X,0)−L[Z B(X)]+(tr[X B(X)]/2,0)−L[(Z−X/3)adj X].

The trace correction is the second elementary invariant and X adj X=(det X)I. We discarded a preliminary estimate below .47 for the gradient norm because XB(X) need not be symmetric. Subtracting half X from Z inside the entire quadratic product would introduce a spurious curl term. Only the scalar trace receives this correction. At order two X₁=Z₁ is symmetric, so X₁ B(X₁) is symmetric and the factor one half applies to the entire order.

A single gradient coefficient A=a⊗p with real unit direction p and complex a has |L(A)|=|a| in Euclidean norm. The inverse acts on pairs with curl perpendicular to p. Compatibility follows because the curl source is the pullback of a closed two-form. Explicitly, with F=I+X, antisymmetry of Z adj F corresponds to the curl of g in spatial coordinates multiplied by J. Its divergence on labels need not vanish for an arbitrary trial field. At degree n the lower orders already satisfy the spatial curl equation. The identity div_x curl_x g=0, multiplied by J and written as div_q(adj F curl_x g)=0, therefore implies transverse compatibility at degree n, since adj F/J=I+O(s). The same argument works as a formal series. The mean of every nonlinear source vanishes, as each term involves periodic minors of gradients (integrate one derivative by parts). Thus L inversion is legitimate.

For complex coefficients use a specific norm throughout. Take the infimum of Σ|c_j| |a_j| over decompositions into complex scalars c_j times **real** Euclidean vectors a_j. It agrees with Euclidean length for a real vector times one phase. Real contractions remain contractions, and any real bilinear bound passes to complex inputs by distributing the two decompositions. For inversion one may first project every curl summand perpendicular to the output, a real contraction. This avoids assuming a real cross-product identity for arbitrary complex vectors.

For real C=b⊗q and A=a⊗p with unit directions, the row qᵀB(A)=(a·p)qᵀ−(q·a)pᵀ has norm ≤|a| by resolving q along and perpendicular to p. Hence |L[C B(A)]|≤|b||a|. The ordered expansion of adj X for A and a second term d⊗t gives (p×t)⊗(a×d)/2 by the epsilon formula. Left multiplication by C and application of L costs at most |b||a||d|/2. These estimates extend by the decomposition above.

## Majorant and spatial mean

Inflate the seed to s=1.0001 S. Use the same retarded factors c_n=11/[n(6n+5)] as in 552 and count all modes in the stated norm. Initialize x₁=w₁=s, h₁=2s/3. The quadratic cost for Z₁ in the left slot uses that its trace output is halved and curl unchanged, hence w₁=s. At order two both slots are linear. For n≥2 set

    b₂=s²/2,    b_n=[xw+x²h/2]_n for n>2,
    z_n=b_n/(1−c_n),   x_n=c_n z_n,   w_n=z_n+x_n/2,   h_n=z_n+x_n/3.

Brackets select series coefficients. For N=16,20 let T=.01, c=c_{N+1}. Add cT,(1+c/2)T,(1+c/3)T to the partial sums of x,w,h respectively to get P,W,H. The [exact check](../experiments/cold_volume_flow.py) verifies

    PW+P²H/2 − (s²/2 + Σ_{n=2}^N b_n) < (1−c)T,     P<.473.

The extra subtraction accounts for the generic quadratic product counting s² at degree two. Induction over partial tails bounds all omitted z by T. At S=.4 the tail slacks at N=16 and 20 are above .00066 and .00294 respectively. The same bound for smaller seeds follows by coefficientwise domination. Run python -m experiments.cold_volume_flow.

Choose zero label mean for s(q,τ) and g, distinguishing displacement from the scalar budget s above. This agrees with periodic Newtonian gravity. Indeed ⟨g⟩_q=⟨g(1+δ)⟩_x and ⟨g δ⟩_x=0 by integration by parts using curl-free g and div g=−δ. Thus the spatial mean force vanishes as well. The growth series converges with derivatives as in 552. The norm bound gives a global inverse and J≥(1−P)³. For completeness the Eulerian vorticity along trajectories solves the linear stretching equation with damping λ−1≥1/2, perturbed by a velocity gradient integrable into the past. Bounded growing data therefore imply zero vorticity.

**Judgments.** Conditional proved-math supporting corollary after [independent review](../reviews/2026-12-12-transfer/cold-volume-flow.md). Both histories pass the same sufficient single-stream test. No prediction about an observed realization, superior fit or derivation of initial amplitudes follows. Finite frequency support controls differentiability for each seed separately. Absolute Fourier mass can grow with box size at fixed variance. A realistic statistical replacement and feedback of other species remain open.
