# LV1 compact replay

**Assignment.** GPT-6 Luna, xhigh, priority requested. Read-only replay of the homogeneous independent and composite equations. The following is the worker's returned report, with the workspace link made relative.

**Question:** Does imposing A=UY preserve the independent homogeneous solution space as volume V changes? I compared rates and the explicit volume response of the action in the final LV1 item of [ROADMAP.md](../../ROADMAP.md).

I varied e as a positive auxiliary density. In the independent case, q=Ȧ/e=1 and p_Y=V²Ẏ/e are conserved. At V=1, the composite constraint fixes the shared initial speed to Ẏ=1/√5. Setting e₀=2/√5>0 in both cases gives p_Y(1)=0.5>0 and composite diagonal momentum P_diag=p_Y+U p_A=2.5.

| V | Independent Ẏ | Composite Ẏ | Independent ∂L/∂V | Composite ∂L/∂V |
|---:|---:|---:|---:|---:|
| 1 | 0.447214 | 0.447214 | −0.894427 | −0.894427 |
| 2 | 0.242536 | 0.707107 | −0.970143 | −0.441942 |
| 4 | 0.124035 | 0.894427 | −0.992278 | −0.111803 |

The independent branch keeps (p_Y,q)=(0.5,1). The composite branch keeps only P_diag=2.5; its (p_Y,p_A) changes from (0.5,1) at V=1 to (1.25,0.625) at V=2 and (2,0.25) at V=4. Thus the two agree at the matched initial point but have different rates, momentum decomposition, and volume source away from it. Here “source” means the generalized response ∂L/∂V=−V(1−Ẏ²)/e; the model does not by itself specify a gravitational stress tensor.

**Result:** The replay supports the roadmap’s proposed discriminant: the substitution retains a diagonal conserved momentum, not the two independently conserved momenta, and does not preserve the homogeneous trajectories over changing volume. This is a conditional computed result, not an empirical finding.

**Command:** Ran one serial, read-only python3 -c calculation using the formulas above; no repository files were written. The checkout was at requested revision 9854332 at start. Its branch pointer advanced to beb6fc2 during the replay; ROADMAP.md, research/214-four-reference-volume.md, and the relevant ledgers are unchanged between those revisions. The pre-existing deletion reviews/2026-12-08-primary-fit/explanation.md remains untouched.

**Resources:** Process-max events stayed at 30,487,153; OOM counters stayed at zero. The cgroup was below its process cap before and after the calculation.
