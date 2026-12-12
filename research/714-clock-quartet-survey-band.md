# 714 · When can the growth band support a rolling clock?

**LV2/P1 and P4.** [Protocol 47ce967](../predictions/clock-quartet-survey-band.md). Take the original rolling law on the prescribed ideal bath of [622](622-clock-thermal-rate.md), using [623](623-clock-thermal-onset.md)'s rate bounds. Take the same Fourier support and h₀=H₀/(100 km/s/Mpc)=.6716280741 as [593](593-clock-offset-box.md), without that note's displaced scalar or primordial spectrum. This is an initial-state test for dark fluctuations on scales used in growth calculations. It does not model a survey window or the measured amplitude of matter.

## Instantaneous test

The comoving torus side is 1000/h₀ Mpc and .05≤k/h₀≤.20 in inverse Mpc. The signed count 132940 agrees by squared shells and octant reflections. Using ℏc/Mpc=6.394932×10⁻³⁰ eV, write ℓ for the physical side and f=Ha²/Hᵣ in [.90,1.01]. The leading rolling values are μ=√(ρ⋆r)a³, Z=1 with [165](165-restricted-early-interactions.md)'s constants. Use [712](712-clock-quartet-endpoint.md)'s raw pair, D=μ/(5H), giving

    γ=5H·132940/(μ²ℓ³)=1.501102×10⁻⁵ f (10⁻¹⁰/a)¹¹.

The true integrated displacement in the leading model is √(ρ⋆r)/Hᵣ times ∫₀ᵃ s⁴/f(s) ds. It lies between D f(a)/1.01 and D f(a)/.90 if the same envelope extends to zero. The ideal bath has nondecreasing f so D is then a lower bound. The diagnostic uses D throughout, without requiring this extension to describe primordial physics.

By [709](709-clock-quartet-band.md) the single-center two-interval .99 threshold is crossed between 3.9503×10⁻¹¹ and 3.9921×10⁻¹¹. Here 1/γ is the concentration parameter. The crossing is unique on the ideal expanding bath since d ln f/d ln a=(1−3w)/2 lies in [0,.5]. At 3×10⁻¹¹ (about 5.59 MeV in 622) it is at most .13113. The two intervals are impossible there and .01 mean overshoot requires average squared rate noise above 24.47μ² by 712. Even enlarging D by 1.01/.90 leaves both failures. These are separate obstructions for all normal states of this shell. A later launch changes them.

## A single state from a finite launch

Let Q be the linear field variation. The matched leading potential on this bath satisfies V_q=−6Hμ and V_qq=−6H²(3+H′/H) with prime d/d ln a. This follows by differentiating V=ρ⋆(1−ra⁶) and q′=μ/H. As in [700](700-clock-quartet-trace.md) take the leading linear nonzero-mode equation with no metric perturbations. For the normalized displacement d=5HQ/μ and rate u=Q̇/μ of each mode,

    d′=(H′/H−3)d+5u,
    u′=−6u+[6(3+H′/H)−y²]d/5,    y=k/(aH).

This uses the rolling reconstruction on the supplied geometry. Keeping an earlier, different potential while changing the geometry would give a different problem. Until a=10⁻⁶, y<.070. The background equation of state gives −2≤H′/H≤−1.5. The symmetric part of the matrix plus identity has diagonal entries ≤−3.5 and −5 and absolute off-diagonal ≤3.4. It is negative definite, so each fundamental matrix contracts by at least the inverse expansion factor in norm.

Launch independent real Gaussian pairs with equal normalized variances γ_launch/(2·132940) and zero symmetric cross-covariance. These saturate the mode uncertainty and fix an additional preparation. At a launch of 4.2×10⁻¹¹ the point standard deviations are ≤s=.32508. For launches of 10⁻¹⁰ and 1.5×10⁻¹⁰ they are ≤.002754 and .000297. The contraction and translation symmetry preserve each upper bound through 10⁻⁶. Every physical gradient component divided by μ has standard deviation ≤.070s/5. At each site use separate local readings as in [710](710-clock-quartet-gaussian.md). The two interval failure probabilities are each ≤2Φ(−1/s), the mean negative part is ≤s exp(−1/(2s²))/√(2π), and the rate variance is ≤s². Timelikeness fails with probability at most

    Φ(−.9/s)+6Φ(−.1·5/(√3·.070s)),

by requiring positive rate above .1μ and all three gradient components below .1μ/√3 in absolute value. All four probability or overshoot costs are below .003 and the squared rate passes unity. This gives a sufficient launch epoch, without locating the first possible common-state preparation.

Run python -m experiments.clock_quartet_survey_band. The [driver](../experiments/clock_quartet_survey_band.py) cross-checks the unit conversion with SciPy constants and the archived lattice. Extremely small printed tails round to zero. The analytic inequalities suffice.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-survey-band.md). Fixed geometry, finite shell, matched reconstruction, kinetic normalization and initial state are assumptions. A GR scalar with the same leading stress and canonical prescription ties. ΛCDM lacks the extra rolling pair. No survey exclusion, predictive preference or explanatory saving follows. A successful launch leaves interactions with shorter modes, metric and radiation perturbations, simultaneous spatial reliability and the origin of that state open. The strong potential derivative in 165 has not been removed.
