# 472 · Feedback of a mixed neutrino source through both gravitating species

**LV2/P2.** [466](466-correlated-neutrino-cold-pair.md) applied the force of a correlated thermal perturbation to cold matter. Test whether response of the thermal species to that new gravitational field can exhaust the source allowance. Keep only the difference induced by this driver, at second order in the incident waves. The two initial quadratic differences vanish. Work in the same subhorizon nonrelativistic Vlasov–Poisson and pressureless closure from z=3 to z=0.25. The [registered comparison](../predictions/thermal-pair-feedback.md) at 605a7cb uses no new observation. For the collisionless linear response approach see [Bird et al.](https://arxiv.org/abs/1803.09854).

## Retarded comparison

Let N=ln a, c=2+d ln H/dN, g=3Ωcb/2, r=ρν,rest/ρcb constant. S is the imposed mixed rest-number density of note 466 per squared incoming amplitude. Write Y=Xc+rXν for the total Poisson source in cold units. For zero initial differences the cold response to this source is K Y, with

    K(N,t)=g(t) ∫ₜᴺ exp[−∫ₜᵘ c(v) dv] du.

Indeed differentiating the retarded integral gives Xc″+c Xc′=gY. In superconformal time s, a momentum kick produces a displacement proportional to s(N)−s(t). Transforming back yields the same K because ds/dN=1/(a²H) and c=d ln(a²H)/dN. A thermal particle free-streams between kick and readout. Averaging its Fourier phase over the unperturbed velocity probability law multiplies K by χ(k[s(N)−s(t)]), the characteristic function of the comoving velocity distribution. Its modulus is at most one even when the average oscillates. Call this kernel J. This response acts on the homogeneous population. Acting on an already linear distribution with the new second-order force is cubic and excluded here.

    Y = r S + (K+rJ)Y,       Y₀ = r S + K Y₀.

Y₀ already contains all cold iterations. On the interval c≥0 and g≤G=1.5/(1+r). Thus both kernels are bounded in absolute value by G(N−t). Each ordered word of length n applied to a bounded source has norm at most GⁿL²ⁿ/(2n)! times its supremum, L=ln(3.2), by iterated integration. This proves convergence and uniqueness on the interval. In the difference of the two series the all-K word cancels. The remaining weight is (1+r)ⁿ−1, regardless of noncommutation. Multiplying by A=0.2 to express the error relative to one incoming cold amplitude gives

    A |Y−Y₀| ≤ A r sup|S| [cosh(√1.5 L) − cosh(√G L)].

The subtraction here counts the words containing a thermal response. Subtracting two independent upper bounds on the solutions would be invalid. At fixed S and L the error is O(r²) since the original density is already weighted by r. A separately prepared cold source of order unity could instead generate an O(r) thermal correction.

## Replay and limits

The [driver](../experiments/thermal_pair_feedback.py) solves for extrema of the piecewise cubics representing S and ln[Ωcb(1+r)] and of the quadratic drag, including both endpoints. The minimum drag exceeds 0.5516 and the maximum combined rest fraction is below 0.9643. These checks concern the numerical interpolants. The [18 rows](../data/thermal-pair-feedback.csv) reproduce the reference endpoints within 10⁻¹⁰. The added bound is below 6.006×10⁻⁷. Adding it to the sum of absolute direct and induced cold endpoint contributions gives at most 0.000105977, below 0.00025. The largest spread over the three discretizations for each model and angle is below 5.82×10⁻⁹. No interpolation error bound on an unknown continuous physical source is inferred from the grid check.

**Judgments.** Conditional supporting corollary. The specified driver clears this additional feedback screen for both fits. Empirical adequacy and predictive ranking remain open. The Einstein reference supplied with the same pressureless dynamics, phase-space state, background and mixed source shares the response. There is no explanatory saving. The physical initial quadratic state, double deflection by two late linear forces, ordinary nonlinear cold source, relativistic stresses and survey transfer remain separate obligations.

[Independent review](../reviews/2026-12-11-transfer/thermal-pair-feedback.md) accepts the sign, operator derivation and 18 archived rows. It checks the stored bounds without regenerating the input histories. The [mixed-species response literature](https://arxiv.org/abs/1412.2764) already supplies the distinction between incoming and driven vertices.
