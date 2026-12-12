# 653 · What a healthy local scalar replacement must relinquish

**LV2/P3.** [Protocol 9663823](../predictions/clock-driven-scalars.md). Use the two homogeneous reference masks in [650](650-clock-peierls.md), f_A=f_B=1. The time supports remain ordered. There is no spacelike separation in this comparison. It measures the zero mode of [651](651-clock-causal-transfer.md). The question differs from [129](129-spectator-family.md), which matches distinct unforced histories, and [232](232-axion-gauge-pressure.md), which changes the initial expansion. For examples of multifield kinetic models see [Langlois and Renaux-Petel](https://arxiv.org/abs/0801.1085).

## Pressure before internal relaxation

Assume a smooth local dark action depending on a finite collection of scalar values q and their first derivatives, with no derivatives of the metric, direct couplings to the probes or explicit background dependence. Take all q homogeneous, with no spatial winding. In proper time the homogeneous Lagrangian per comoving cell is a³L(q,v), v=q̇. Isotropy and metric variation give

    π=L_v,    p=L,    ρ=v·π−L,    W=ρ+p=v·π.

Use a positive definite velocity Hessian G=L_vv and finite smooth coefficients in a neighborhood of the background. Match the compact rolling ρ,p on an unforced interval, writing g=−p/ρ, h=1−g, W=hρ>0. The dark fields need not follow a one-dimensional attractor. Here π is momentum per proper volume, and the canonical momentum is a³π.

Let y=δ ln a at fixed proper time in each experiment. Write z for variations of q and a³π. Their first-order equations are obtained by inverting the Legendre map and evolving d(a³π)/dt=a³L_q. Thus ż is a bounded linear combination of z and y, with no source proportional to ẏ. At fixed q and canonical momentum a small y induces δπ=−3πy. Consequently

    δρ_local=−3W y+O(|z|),    δp_local=−3D y+O(|z|),    D=πᵀG⁻¹π>0.

The pressure result persists with velocity mixing or a turning field path. For the compact homogeneous perturbation fixed charge and winding give δρ_compact=−3W y and δp_compact=9gW y exactly at linear order since dp/dρ=−3g. These signs are opposite at every regular rolling point.

## What the reference volume measures

Take the same source potential εF_A(T) in the ordinary sector and zero incoming variations. Use I_j of 650. The perturbed energy e of the time reference including its potential obeys ė=−6H(e−F_A)−6E ẏ with E its unperturbed kinetic density. The spatial references respond only to y. Thus Raychaudhuri gives ÿ=F_A/M² plus bounded linear terms in e,y,z. Conservation propagates the initial Friedmann constraint. Integration of this regular linear system with nonnegative source gives e,ẏ=O(I₀), y=I₁/M²+O(I₂) and z=O(I₂). These estimates apply to the compact system with the z terms omitted.

Take differences compact minus local, denoted by a prefix Δ. The direct forcing cancels. Integrating the difference of the e equations gives Δe bounded by a constant times |Δy| plus its time integral, by parts on EΔẏ. Hence Δÿ equals −3(3gW+D)I₁/(2M⁴) plus O(I₂) and bounded terms in Δy and Δe. Two integrations and the bounded Volterra estimate give Δy=O(I₃), then

    Δy=−(3gW+D) I₃/(4M⁴)+O(I₄).

At the receiver, T has been forced in both histories. The equal proper-time difference of its rate variations is Δe divided by the positive background rate, since the explicit potential is common. Therefore ΔT=O(I₄). After the pulse the perturbed conserved quantity a³Ṫ has the same first variation in both experiments, by integrating −a³ F_A′(T) on the background. Conversion to fixed T and the volume Jacobian of 650 now yield

    Δ(R_A B)= (3/2M⁴) ∫ F_B(T) (3gW+D) I₃ dVol₄ + O(∫ F_B I₄ dVol₄).

There is no free receiver calibration in this difference. In particular the homogeneous response is necessarily different for sufficiently short positive pulses.

## Size and boundary

For the matched [local fixed-coefficient scalar](576-clock-local-tracker.md), D/W=L_v/(vL_vv)=g, the squared rest speed. The response difference then has coefficient 6gW/M⁴=−6ph/M⁴ as in 650. For any fixed candidate above, as both time windows shrink to the same regular epoch, the ratio of its compact-minus-local discrepancy to this reference discrepancy tends to

    (3gW+D)/(4gW)>3/4.

The strict inequality holds at sufficiently short duration for each such action. There is no common duration over unbounded masses or kinetic condition numbers. If the physical cutoff prevents short pulses the estimate alone gives no observable lower bound. A singular Hessian, spatial material gradients, derivative couplings to gravity, changing ordinary couplings, extra constraints or source-dependent incoming data lie outside the comparison.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-driven-scalars.md). Local multiplets in this class may reproduce one expansion history and its growing fluctuations. They cannot also duplicate the compact response to arbitrary homogeneous ordinary probes. This restricts what an exact causal replacement can retain. No measurement requires that response and no observational exclusion, predictive advantage or explanatory saving follows.
