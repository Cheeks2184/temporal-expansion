# Independent review of 750 · A thermal boundary for rolling perturbations

**LV2/P1 · Accept as a conditional proved-math supporting corollary.** GPT-6.3 Astra, high effort. I checked [750](../../research/750-clock-pair-surface.md) at `5b80921ed56fc22b51064227cb1958f9cda7ef8f` against the [registration](../../predictions/clock-pair-surface.md) at `0f2fc55`. A reversed normal, a residual dependence on the initial dark split at fixed constraints, or a failure of the incident or endpoint estimates would defeat the proposed replacement. I found none on the registered nonzero band. I used analytic estimates and scalar arithmetic only, with no sky data.

## Normal, displacement and density

Write τ for Newtonian conformal time and T for the displacement of the event from τₘ. At fixed baryon number per coupled entropy, [744](../../research/744-clock-pair-matter.md) makes the entire bath density a strictly increasing function of photon temperature. Write Dᵢ=δρᵢ/(ρᵢ+pᵢ). Evaluating density at τₘ+T adds −3ℋT in these units for each separately conserved component. Hence 3ℋT=Dγ on the uniform-temperature surface. The sign is also fixed by an overdensity reaching the target density later in an expanding bath.

The future unit normal covector is proportional to −∂μ(τ−τₘ−T). With zero Newtonian shift, nⁱ/n⁰=∂ⁱT to first order. Its divergence is −k²T, giving w_d=−ℋT in [742's convention](../../research/742-clock-pair-memory.md). Uniform dark density also requires D_d=3ℋT. Thus I=D_d+3w_d=0 and v_d=w_d+h=−dγ/3 since Dγ=dγ+3h. All quantities here refer to the **resulting** preparation. The two conditions are independent. Setting I alone to zero does not place the dark rest slice at the thermal event. Taking the bath velocity instead of the normal leaves the residual vγ+dγ/3, which even at the original reset is x²/(3qγ)≠0. Independent baryon entropy would invalidate the identification of the two bath surfaces.

## Can the old dark state really be discarded?

Use the density and momentum combinations of the two affected components at fixed geometry, slip and other species,

    C = qγ dγ + q_d(I−3v_d),       J = qγ vγ + q_d v_d.

The momentum constraint fixes J given the metric derivative and other velocities. The Hamiltonian constraint then fixes C. Solving directly without the old split gives

    dγ,new = C/(qγ+q_d),         v_d,new = −dγ,new/3,
    I_new = 0,                   vγ,new = (J−q_d v_d,new)/qγ.

Both denominators are positive. This construction removes the old dark functions at fixed totals. It still needs those totals or equivalent geometric and ordinary data. Checking in differences gives ΔJ=qγΔvγ+q_d B=0 and ΔC=qγΔdγ+q_d(A−3B)=0. With A=−I and η=q_d/qγ this yields exactly (1+η)B=−v_d−dγ/3−ηI/3. Freezing the old thermal surface instead leaves a normal-alignment error η(I+3B)/3. The unchanged neutrino quadrupole preserves slip. No homogeneous charge changes for a nonzero harmonic. Separate conservation in each development propagates the constraints, as in [745](../../research/745-clock-pair-gravity.md). Joining the two developments with an impulse would require a separate component flux or matching law.

## Incident barriers

For 10⁻⁸≤a≤10⁻⁶ I rechecked the trace estimate of [749](../../research/749-clock-pair-restart.md). The rest density ceiling divided by the neutrino floor at the endpoint gives at most 1.15·10⁷/[(7π²/40)160⁴]<.01016 and scales as a. The pair trace relative to photons is below 30·21²·22 exp(−21)/π⁴<2.27·10⁻⁶, decreasing for larger mass to temperature ratio. The dark trace costs at most 4β≤2·10⁻¹⁹ of the total. Thus 2−q<.006. Monotonicity earlier and integration later give x≤.07/100^.994<.000720. I retained X=.00073 in the face tests below.

Throughout the incident interval [745](../../research/745-clock-pair-gravity.md) gives 1.49<q≤2, s>.999 and q_d≤7.5·10⁻⁵⁶. The free fraction f≤21/29 follows from Tν≤Tγ. For the equilibrium particles the ratio of pressure to energy temperature derivatives averages p²/(3E²) with positive weights. Baryon loading lowers it, so 0≤cᵢ²≤1/3. Initially dγ=x²/qγ<3.334x², and all other entries vanish. The constrained expression of [747](../../research/747-clock-pair-angular.md) costs at most (10+120q_d+4)x²/3<5x² for |M|. The terms come respectively from ordinary densities, dark density and x²Φ.

Using [743's rows](../../research/743-clock-pair-band.md) with the finite s corrections, I get the following upper bounds for outward modulus derivatives at first contact in ln a. For the last four rows the table divides both derivatives by x².

| Face | State derivative at most | Barrier derivative at least |
| --- | ---: | ---: |
| h | −2.5549 | 0 |
| G₂ | −.1626 | 0 |
| Gℓ for ℓ≥3 | −1.7626 | 0 |
| ordinary dᵢ | 3.000016 | 4.9 |
| ordinary vᵢ | −7.13 | 29.4 |
| v_d | −9.70 | 29.4 |
| I | −71.72 | 29.4 |

The quadrupole costs 8(3+30X²)/15+1.8X beyond damping. Higher streaming rows have absolute weights summing to x. Bounded weighted shifts and finite forcing preserve the space of sequences tending to zero, so a positive angular supremum at contact is attained. The ordinary shear costs at most .9x², and the I row uses −270s+3(5+60)+3+30X². These inequalities hold at ties and for complex Fourier amplitudes. They require the prescribed reset. For instance one could add a compensated dark velocity with A=0 and fixed nonzero B at the start while preserving both constraints, violating the moving barrier as k tends to zero.

## Launch and endpoint margins

The exact solution gives |A|≤30x² and |B|≤[(30+5/3)+10η]x²/(1+η)<32x². The latter uses positivity alone. Thus both are below 1.70528·10⁻⁵, well inside .001.

I checked the early restart estimate needed here independently. Let D=1.71·10⁻⁵ bound both changes and N=ln(a/10⁻⁸). In 745's weighted maximum norm the compensated ordinary initial difference is at most 4ηD≤10⁻⁵⁴D. The complete difference grows at most as exp(1.5N)D. The ordinary block has the same growth ceiling and receives only q_d Δv_d through M. Its norm is at most exp(1.5N)(10⁻⁵⁴+7.5·10⁻⁵⁶ N)D<2·10⁻⁵¹D. Hence |ΔM|<5·10⁻⁵¹D. Each of Φ, Ψ and ordinary weighted velocity differs by less than 6·10⁻⁵¹D, including the shear and h conversions.

For the dark differences v,I, the combinations P=(6v+I)/5 and Q=−(v+I)/2 diagonalize the radiation limit with rates −3 and −8. Writing δ=2−q and ε=1−s, the respective residual coefficients on (v,I) are ((9δ−x²)/5,3ε/5) and (−2δ+x²/2,−4ε). The inverse rows cost 1.4 and 3.4. At x≤.07 the residual norm is bounded by 1.4(2δ+x²/2)+14ε<.021. The external terms from ΔM and x²Δh cost below 2·10⁻⁵⁰D before rescaling. Multiplying by exp(3N) and integrating costs below 10⁻⁴²D. Thus the rescaled maximum is at most (1.4+10⁻⁴²) exp(.021 ln 100)D<1.55D.

At the endpoint the relative velocity error is below 3.72·10⁻¹¹ including the ordinary contribution. The density error is below 3.4·1.55·10⁻⁶D=9.0117·10⁻¹¹. All five errors clear 10⁻⁸ uniformly. This check needs no assumption about a later restart or numerical resolution of tiny q_d.

## Prior art, relevance and judgments

I searched for matching on local matter surfaces, Newtonian velocity and free hierarchy conventions, and early dark perturbation attractors. [Deruelle and Mukhanov](https://arxiv.org/abs/gr-qc/9503050) and [Copeland and Wands](https://arxiv.org/abs/hep-th/0609183) treat physical transition surfaces and matching. [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) supply the velocity and streaming conventions. [Ballesteros and Lesgourgues](https://arxiv.org/abs/1004.5509) study early dark initial conditions and loss of sensitivity to them. I found no equivalent compensated thermal projection with this finite-band bound. The methods are established. The specific result is worth retaining because it exhibits one sufficient boundary choice inside the earlier abstract box.

- **Empirical viability remains open.** The comparator is the specified finite-gravity reset from 10⁻¹⁰, evaluated at 10⁻⁶ for 0<x_final≤.07 per unit seed. Agreement controls a linear preparation error. It supplies no observational adequacy test of either cosmology or validation of the extrapolated reference state.
- **Predictive superiority is untested against flat ΛCDM.** No withheld measurement enters. GR with identical conserved stress and boundary conditions ties on the shared readings. A vacuum has no intrinsic I or rolling velocity.
- **Explanatory superiority is unsupported.** Einstein dynamics, thermal history, matter species, primordial seed, geometry and other incident modes are common inputs. The restricted description still supplies its volume premise, charge and transition scales, rolling constitutive law, matching epoch, density and normal conditions, and choice of compensating bath. GR given the same material and conditions recovers the projection above. ΛCDM supplies a vacuum density and needs no rolling pair. A physical derivation of the thermal alignment and epoch with conserved exchanges could change this judgment. P1 remains open.
