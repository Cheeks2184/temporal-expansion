# Independent numerical replay of compensated horizon entry

GPT-6 Luna, xhigh, priority role. Starting revision `4a32a7ad2697315f9933c5498cb65bc39eeb7d2a`. Bounded read-only assignment, using note 407 and its review, before receiving the new derivation. Numerical review only. The worker returned the following results (its β below denotes dark-to-radiation density, whereas note 409 uses dark-to-total density).

Replayed both compensated columns from the exact fluid closure and Einstein equations. With N=ln a, d=δρ_d/F, v=ℋθ_d/k² and Δ=c_s²−c_a², the dark equations are

    d_N=3Φ_N−3Δd−(9Δ+q²)v
    v_N=c_s²d+Φ+(3c_s²−1+g)v.

Eliminating radiation with the Einstein constraint gives

    Φ_NN+(g+4)Φ_N+[q²/3+2(g+1)]Φ
      =(α/2)[(c_s²−1/3)d+3Δv].

Here x=10⁻⁴r⁶, B=ρ_plateau/ρ_r=10⁻⁴r⁴, β=B/√(1+x), H²/H_r²=1+β, q²=K_r²/(1+β), c_s²=1/(1+x), c_a²=−3/(1+x), and α=3Bx/[(1+x)³ᐟ²(1+β)]. The initial columns were (v,d)=(1,−4),(0,1), with Φ=Φ_N=0. Radiation density and momentum compensate the dark perturbations.

Python 3 standard-library RK4 replay, 2001 uniform-N sample points, 16 RK4 substeps per interval, all numerical-library thread limits set to 1. Metric variables were integrated as Φ/α₀,Φ_N/α₀, with α₀=3Bx. Coarse-to-fine maximum changes in the reported differences were at most 1.91×10⁻¹⁴.

| Launch (v,y) | Quantity | Endpoint exact minus leading | Grid maximum absolute difference |
|---|---|---:|---:|
| (1,0) | v | +1.063333e−6 | 1.063333e−6 |
| | d+4v | −1.868479e−7 | 5.496000e−7 |
| | Φ/α₀ | −7.858784e−8 | 7.858784e−8 |
| | Φ_N/α₀ | −9.402694e−7 | 9.402694e−7 |
| (0,1) | v | +2.135411e−7 | 2.135411e−7 |
| | d+4v | −3.423576e−8 | 1.149393e−7 |
| | Φ/α₀ | −1.609593e−8 | 1.609593e−8 |
| | Φ_N/α₀ | −1.920936e−7 | 1.920936e−7 |

Resource snapshot at app-t3code.slice. The max event counter stayed at 30,487,153, pids.current went from 260 to 302 and pids.max was 2769. The standard-library replay completed. I made no repository edits.
