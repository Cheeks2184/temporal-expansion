# Independent review of the smooth second-order density bound

**LV2/P2 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [543](../../research/543-smooth-second-order.md) at `5fdc434161bc498ae31913e7a6fe59b51b9876dc` against [registration 1eddc4c](../../predictions/acoustic-second-order.md). **Accept as a conditional proved-math supporting corollary.** A factor of two in the mixed wave, a free growing homogeneous solution or a failure of the uniform barrier would invalidate the registered conclusion. All three challenges are resolved under the stated preparation. No correction required.

## Which amplitude is bounded?

Take two labeled linear waves of real cosine amplitudes Aₚ and Aᵩ **at the evaluation epoch**. Each positive Fourier coefficient is half that amplitude. The two ordered pairs contributing at p+q give 2(Aₚ/2)(Aᵩ/2)F₂, and adding the conjugate gives real cosine amplitude AₚAᵩF₂. Thus dividing the sum-wave error by one incoming amplitude leaves the other amplitude times |ΔF₂|. With D/a→1 the initial coefficients multiplying D are Aᵢ/D at this epoch. This is why the kernel is X/D². The difference wave uses −μ and has the same error, but the registration tests each coefficient separately. A pointwise sum of the two errors would require a separate budget. Coincident or opposite wavevectors have zero kernel difference, so degeneracies in counting real modes cannot spoil the bound.

With positive infall divergence the symmetrized continuity source is αDD′ and the Euler source is β(D′)². Subtract the particular term αD² directly. For Z=X−αD² the remaining force is LZ=(β−α)(D′)², where β−α=μ²−1. In dust domination L(a²)=(7/2)a², fixing Z/D²→(β−α)2/7. This recovers the sign and removes the entire ratio term even for arbitrarily squeezed inputs. It controls an absolute difference of signed kernels. The kernels themselves can be large or negative.

## Barriers and past endpoint

The [rounded history](../../research/534-acoustic-phase-band.md) has (1−m)/m=(69/31)a³√(x/0.85) with x=17/(17+3a⁶). For ΛCDM replace the square root by one and set x=1. Both give m′=−3xm(1−m). The growing solution starts with D,D′ positive and D″=gD at any first zero of D′, precluding a crossing. For y=m^γ the residual divided by y increases with x at γ=7/12. At fixed minimum x its second derivative in m is γ(1−γ)m^(−1−γ)[m^(2γ−1)−3/2]. The lower endpoint residual exceeds 1.5·0.61−0.51−0.5+0.25·0.85·0.69=0.051625. The upper barrier γ=1/2 has strictly negative residual for m<1. Since f+y+c→5/2, the bounded past branch removes the initial term in the integrating factor. These comparisons are strict at every finite a in the two histories.

I checked the sign of the inverse by factoring L=(∂_N+f+c)(∂_N−f). Put Y=D²δ and R=Y′−fY. Then

    R′+(f+c)R = (3/7)(m−f²)D²,      (Y/D)′ = R/D.

At the past endpoint the source is O(a⁵). The particular R is O(a⁵), whereas the homogeneous R grows as a^(−3/2) toward the past and violates bounded Y/D². The remaining integration constant in Y/D must also vanish. Both integrals preserve order, including for U=C D²a^0.79 whose U/D and (∂_N−f)U vanish there. Merely requiring X→0 would admit an arbitrary addition bD and a kernel error b/D. This is a real failure of a weaker launch condition.

For t=m^(1/6), 6t⁶≤1+t+…+t⁵ gives the claimed source ceiling. Integrating (ln(1−m))′≥0.7905 **backwards** from today gives 1−m≤0.69a^0.79. I checked 0.31⁵>0.61¹² and 0.5¹²<0.31⁷<0.51¹² by rational arithmetic. The concave lower bound on 4f+c exceeds 3.37 at both endpoints and 2f²+g>0.965. Even using 0.96 gives LU/U>4.2464 and 0.69/(14·4.2464)=0.01160647002…<0.01161. Hence 0≤A|ΔF₂|≤0.002322<0.0025 throughout the specified domain.

**Independent regression.** I integrated the orthogonal case directly in N with single-threaded classical RK4 on (D,P,X,V), using derivatives (P,gD−cP,V+DP,gX−cV) and starting values (a,a,5a²/7,3a²/7). For (N_start,step) equal to (−8,0.005), (−12,0.0025) and (−14,0.00125), the present X/D²−5/7 agreed within 6×10⁻¹² across runs for each history. The finest values were 0.001799227266 for ΛCDM and 0.001894084611 for rolling dust. This checks the normalization and sign at one angle and epoch. The inequalities supply the continuum result.

## Prior art, relevance and judgments

[Hartmeier and Garny, Eqs. (2.47)–(2.49)](https://arxiv.org/pdf/2308.06096#page=14) already give exactly this angular decomposition with η=ln D, ξ=β−α and Dᶠ₂,₁=D²λ. [Matsubara](https://arxiv.org/abs/astro-ph/9510137) gives second-order solutions for matter and Λ. The useful addition is the signed uniform error certificate for both specified histories. It is worth retaining because [463](../../research/463-nonparallel-cold-kernel.md) tested selected waves with different input histories and finite launches. Its values and this bound address different closures.

- **Empirical viability remains open** against flat ΛCDM. Neither smooth single-fluid calculation tests an observed growth or lensing vector. A linear transfer bound cannot certify the omitted quadratic forces.
- **Predictive superiority is unsupported.** Each exact smooth history passes the registered EdS shortcut test with its own linear growth. This internal tolerance gives no ranking on withheld data and implies no equality of the two exact histories.
- **Explanatory superiority is unsupported.** Give ordinary GR the same smooth expansion, conserved minimally coupled dust, Newtonian Poisson law, irrotational flow and fastest growing preparation. It reproduces the entire result with no extra kernel function. ΛCDM supplies a vacuum density while the rolling model supplies its dark normalization and transition. The envelope uses only common bounds on the background and derives none of those inputs.
