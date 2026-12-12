# 552 · Following the flow resolves the large unequal pair

**LV2/P2.** [Registration b359e44](../predictions/cold-moving-wave.md). Keep [551](551-cold-unequal-wave.md)'s Newtonian growing solution. Work on the plane of the two waves, constant in the third direction. Compare [Rampf, Villone and Frisch](https://arxiv.org/abs/1504.00032) on time analyticity and [Saga, Taruya and Colombi](https://arxiv.org/abs/2111.08836) on crossed waves. We need amplitude convergence of particular Eulerian observables, uniform over the two growth histories.

## Pulled-back gravity

Let x=q+s(q,τ) be the map from uniform mass coordinates, τ=ln D. Write X=∂q s, J=det(I+X). Normalize the acceleration g by

    s″+(λ−1)s′=λg,    div_x g=−δ=1−1/J,    curl_x g=0.

All vector fields on labels are odd by inversion symmetry. This fixes translation and, after inversion, removes a harmonic force. Write Z=∂q g and L(M)=(tr M,M21−M12). Multiplying the spatial equations by J gives exactly in two dimensions

    L(Z)=(tr X,0)−L[(Z−X/2) adj X].

Indeed adj(I+X)=I+adj X and X adj X=(det X)I. All nonlinear averages vanish by periodicity since each product is a sum of Jacobian minors. For nonzero label momentum the gradient coefficient is a real matrix b⊗p̂. L is an isometry on that space onto the divergence and curl pair. For two such coefficients A,B, A adj B has rank at most one and |L(A adj B)|≤|A| |B| in Frobenius norm. Thus the inversion loses no derivatives and does not require an Eulerian velocity bound at every generated frequency.

## A scalar recursion

At degree n take sums over modes of individual Frobenius bounds after dividing out yⁿ, y=D/D_eval≤1. Use capitals for fields and lower case for majorants. The linear seed at evaluation has A=.2 per real cosine, Z₁=X₁=X′₁. Thus x₁=v₁=2A for displacement and velocity gradients and w₁=A for Z−X/2. The retarded equation for X′/yⁿ has damping n−1+λ and forcing λZ/yⁿ. Hence v_n≤n c_n z_n and x_n≤c_n z_n with

    c_n=11/[n(6n+5)],     n≥2,

using λ≤11/6 and a second integration for X. Substituting into the gravity equation gives a contraction in the unknown normalized Z_n with factor c_n<1 for fixed lower degrees. Choose

    z_n=Σ_{i+j=n} x_i w_j /(1−c_n),
    x_n=c_n z_n,    v_n=n x_n,    w_n=z_n+x_n/2.

At n=2 replace the numerator by A²(1−μ²). The source is just minus the initial determinant, a product of cosines times this coefficient. Only mixed waves occur.

Inflate each degree by rⁿ with r=1.0001. Sum inflated x,w through N=16 into P,W. Let H be the sum of inflated x_i w_j with i,j≤N and i+j>N. With c=c_{N+1}, the [driver](../experiments/cold_moving_wave.py) checks T=3H and

    H+P(1+c/2)T+cT[W+(1+c/2)T] ≤ (1−c)T,      P+cT<1.

Induct on the finite tail endpoint, using only earlier terms for the quadratic source. This encloses all inflated z beyond N by T. The velocity tail costs at most (N+1)cT. Inflation and linear growth of Fourier support justify spatial differentiation. The evolution then gives the requisite time derivatives. The map is globally invertible on the covering plane by the strict Lipschitz displacement bound and periodic on the torus. The equations enforce irrotationality by the homogeneous vorticity equation with regular growing preparation. Pushing forward and expanding at fixed output reproduces the unique retarded recursion of 550 order by order, since the normalized higher orders stay bounded in the past. This does not require a common Eulerian absolute majorant over all outputs.

## Target amplitudes

For k≠0 mass conservation gives density coefficient ⟨exp(−ik·x)⟩ in label average. Normalized infall U=−div_x s′ gives −⟨J′ exp(−ik·x)⟩. Majorize the phase k·s by a series h with coefficients |k| x_n since every nonzero lattice length is at least one. Divide its second coefficient by √21 since both mixed lengths are at least that large. Use the exact linear phase norm A(|1+5μ|+|1+μ/5|) for the sum and A(3+3|μ|/5) for 3p. Bound J′ by the nonnegative series (1+x)v from the determinant derivative. The majorants are exp(h) and exp(h)(1+x)v. For each subtract its own low coefficients through N from an upper bound for its total, using the inflated tails above. These are series bounds on the sum of absolute Fourier coefficients. At each phase power m remove the common complex factor (−i)ᵐ/m!. The remaining field (k·s)ᵐ, optionally multiplied by J′, is real at each degree. The two signs of its target are conjugate. Bound twice one magnitude by the absolute sum before adding the terms over m. This justifies division by A even though the entire phase is complex.

Run python -m experiments.cold_moving_wave. Reflection interchanges the difference and sum targets. The signed orders through sixteen use 550's interval supersolutions. The absolute normalized tail costs less than .000105 in every case.

| μ | Full minus quadratic density / A | Full minus quadratic infall / A |
| ---: | --- | --- |
| −½ | [.00109,.00160] | [.00160,.00210] |
| 0 | [−.00143,−.00089] | [−.00205,−.00147] |
| +½ | [−.02732,−.02612] | [−.02579,−.02446] |

All third-harmonic controls exceed .043 in both fields. At the sum only the positive-angle pair breaches .0025, in both fields. Thus loss of the previous certificate did not imply crossing. A convergent flow can still give an unacceptable quadratic truncation.

**Judgments.** Conditional proved-math supporting corollary after [independent challenge](../reviews/2026-12-12-transfer/cold-moving-wave.md). Both smooth histories use the same irrotational matter, growth boundary and imposed waves. Neither has a predictive or explanatory advantage here. Empirical viability stays open. This pressureless result excludes other species' perturbations, multistreaming and general initial spectra. It supplies no bound for the full restricted clock or for a survey likelihood.
