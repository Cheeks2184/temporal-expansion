# Independent determinant computation

GPT-6 Luna xhigh, priority tier requested, began at 6553438. Separate calculation for the LV1/D49 pass. The following is the numerical and analytic report returned by the execution cell.

> At the initial checkout revision 6553438, I checked one real scalar in natural units, with KK momenta (2πk+ω)/L. Removing the decompactified term, the proper-time determinant is
>
> V_J(ω) = −L/(64π^(5/2)) Σ_{k≠0} cos(kω) ∫₀^∞ ds s^(−7/2) exp[−m²s−k²L²/(4s)]
> = −3/(4π²L⁴) Σ_{n≥1} cos(nω) exp(−nmL)[1+nmL+(nmL)²/3]/n⁵.
>
> Thus the twisted minus periodic contribution is positive. For gᴱ=(L/L*)gᴶ, the 4D potential transforms as Vᴱ=(L*/L)² Vᴶ. Therefore ΔVᴱ has prefactor 3L*²/(4π²L⁶). The mL in the sum is the Jordan-frame mass times circumference.
>
> Let F=L⁻⁶ Σ a_n exp(−z_n)(1+z_n+z_n²/3)/n⁵, where a_n=1−cos(nω), z_n=nmL. At fixed ω,
>
> ∂m F=−m/(3L⁴) Σ a_n exp(−z_n)(1+z_n)/n³,
>
> ∂L F=−1/L⁷ Σ a_n exp(−z_n)[6+6z_n+(7z_n²+z_n³)/3]/n⁵.
>
> A direct Simpson integration of the proper-time integral for one ±n winding pair at mL=0.7 gave 0.0703146685324881, versus 0.0703146685364509 from the closed form (relative difference 5.64×10⁻¹¹).
>
> README documents the general offline verification command python3 -m unittest discover -s tests -v and individual experiment replays; I found no README-specific replay for this scalar sum. I did not run the full suite.
>
> At the initial resource check, app-t3code.slice showed 731/2,769 PIDs, unlimited memory, and zero OOM/oom-kill events; disk had 11 GB available. The shared worktree had a pre-existing deleted review file, left untouched. The branch head later read as fbf933e instead of the initial 6553438; I made no repository edits, so the numerical check is independent of that change.
