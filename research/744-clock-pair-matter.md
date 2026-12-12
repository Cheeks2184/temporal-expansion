# 744 · Matter in the thermal matching calculation

**LV2/P1 and P2.** [Protocol 6111fde](../predictions/clock-pair-matter.md). Extend [743](743-clock-pair-band.md) with pressureless cold matter and baryon rest mass. Compare the two refined [training points](../data/induced-primary-fits.json), keeping the dark component passive. For tight coupling and baryon loading see [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072). This uses the infinite momentum-exchange limit with negligible baryon heat capacity. The plasma thermodynamics are ideal at zero chemical potential, ignoring the small charge asymmetry needed by real baryons.

## Closed equations

The baryons follow the coupled bath with uniform baryon number per unit bath entropy. Let s and C denote its thermal entropy density and heat capacity per volume, excluding baryon rest energy. At fixed entropy per baryon, dρ_b/dT=ρ_b C/(Ts) by number conservation and dρ_thermal/dT=C. Therefore the coupled squared sound speed is

    c²=(s/C) Ts/(Ts+ρ_b).

Add ρ_b to the fluid density and leave pressure unchanged. The equilibrium temperature law is unchanged. Across the local uniform-temperature split the daughter density perturbations in enthalpy units agree because both start uniform there. Their common velocity follows from tight locking and release without impulse. Baryon number per coupled entropy is constant separately on each side of release. The cold component has its own d_c,v_c with c²=σ=0 in 743's equations. Its contribution to M and the energy constraint is weighted by q_c=3ρ_c/(2ρ). At the compensated reset d_c=v_c=0 and the coupled fluid carries x²/q_fluid. Before the split the incoming mode starts with d_c=d_fluid=x²(1−h)/q. No relative baryon entropy or independent cold mode is imposed.

Use ρ_j=3ω_j(100 km/s/Mpc)²/(8πG a³) with H converted to MeV. Rolling and vacuum use (ω_b,ω_c)=(.02254336,.11733023) and (.02250641,.11788655), rounded here. The matched control replaces pairs and the hot coupled phase by the final comoving photon and free neutrino densities throughout, retaining baryon loading and the cold component. Its start is at a=10⁻⁶ exp(−hot), with leading radiation potentials and the finite density correction. In the omission test the radiation control and the full model have the same endpoint x, hence slightly different comoving k. The result is a comparison at fixed horizon ratio.

## Replay

Run python -B -m experiments.clock_pair_matter. The [driver](../experiments/clock_pair_matter.py) checks the training checksum and the zero-matter limit using [743's extended solver](../experiments/clock_pair_band.py). Each number below is the maximum absolute difference from the reset across all three modes and all five readings per unit seed.

| Matter inputs | Incoming through split | Matched radiation plus matter | Incoming with matter omitted |
|---|---:|---:|---:|
| Rolling | 5.0350·10⁻¹¹ | 2.33492·10⁻⁹ | 1.71430·10⁻⁴ |
| ΛCDM | 5.0350·10⁻¹¹ | 2.33493·10⁻⁹ | 1.72065·10⁻⁴ |

At x=.07 omission also changes I by 1.4770·10⁻⁸ and 1.4825·10⁻⁸ respectively. The maximum constraint error is below 4.8·10⁻¹⁷ and grid movement below 8.5·10⁻¹⁵. All three modes pass both matter-retaining comparisons and fail the omission test. Rerunning 743 with unused cold tracer slots changes roundoff, with constraint residual below 4.7·10⁻¹⁷ and identical decisions.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-pair-matter.md). The reviewer found that using fixed comoving k instead reverses the signed I discrepancy at the largest mode while preserving the omission failure. The shortcoming is shared by radiation-only controls. Each ordinary GR calculation uses the same input species and reproduces the metric response, while I and V for the vacuum calibration are auxiliary test-field readings. No sky validation, predictive preference or explanatory saving follows. Finite momentum exchange, realistic heating, additional species and a controlled finite dark response remain open.
