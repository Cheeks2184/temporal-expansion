# Independent charged-horizon replay

GPT-6 Luna, xhigh, native luna_worker. Returned report for the registered question at 6f33725, with note 357 available by 5ea2698. The effective service tier was not independently measured.

> For x=r², horizons solve P(x)=x³/L²−mx+q²=0. At fixed q≠0, the minimum regular-horizon mass is m_ext=3|q|^(4/3)/(2^(2/3)L^(2/3)), attained at R_e⁶=L²q²/2. Regularity allows every m≥m_ext; it does not fix a unique mass.
>
> At r_t⁶=L²q², the mass subtraction is at least 3/2^(2/3)≈1.88988 times either positive term. For g=L²f/r², g(r_t)=2−mL²/r_t⁴: the transition is outside the outer horizon for m_ext≤m<2r_t⁴/L², on it at equality, and between horizons above that. Example L=|q|=1,m=2.1: x_+=1.085844>r_t²=1, while f(r_t)=−0.1. Also, throughout the exterior g<1, whereas the proposed normalized lapse squared 1+(r_t/r)⁶>1.
>
> A moving wall obeys −1=−fṪ²+ṙ²/f, hence Ṫ=√(f+ṙ²)/f and dτ/dT=f/√(f+ṙ²); the static conversion dτ/dT=√f applies only when ṙ=0.
>
> Resource check before/after calculation: PASS; actual nested cgroup showed 1,719/2,769 PIDs before, 1,716 after, unchanged pids.events max 30487153, zero OOM kills, 6.1 GiB available. Initial assumed cgroup path was absent; /proc/self/cgroup identified the nested path.
>
> env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 with stdlib-only horizon bisection and wall-normalization assertions: PASS; m_ext=1.889881574842, g(r_t)=0.110118425158 at extremality, and induced moving-wall norm −1.
>
> Read-only source check: PASS; [Mukherji–Peloso, Eqs. 1–10](https://arxiv.org/pdf/hep-th/0205180v4) gives the charged AdS metric and induced proper-time brane evolution.
