# Independent review of the canonical transfer and conserved momenta

**LV2/P3 · pressure at equal density.** Accept [507](../../research/507-conserved-momentum-control.md) as a computed supporting check and [508](../../research/508-annular-canonical-transfer.md) as a conditional proved-math and computed supporting corollary. A wrong cubic stress normalization would undermine the proposed kinetic correction. A smooth canonical copy through redshift one at the locally required dust fraction would defeat the proposed obstruction. Neither challenge succeeded. Keep P3 open.

I reviewed the working files as GPT-6.3 Astra at high effort on base `fa1efc10981470a45161b80fa3dd6fb03e5b3938`, against the [momentum](../../predictions/annular-kinetic-control.md) and [canonical](../../predictions/annular-canonical-transfer.md) registrations. The checkout advanced to `bf24aad` during review. I rechecked the corrected 402 link in 508. The registrations and both scripts were unchanged. Reviewed SHA-256 values follow.

| File | SHA-256 |
| --- | --- |
| 507 | `896b1688c7ccf74124a5c029ac7aad8f65d7e828292c6df3dcc00c87b845c9f1` |
| 508 with corrected link | `f1a80db0424ced3d73bd984a38751efba0db6f5fdf55db9f3e86d99b80f87d9d` |
| [Kinetic replay](../../experiments/annular_kinetic_control.py) | `8b33a20b18d37f6dcdd62712c942ffeb935e808fe2817570e0237a0fe353eb02` |
| [Canonical replay](../../experiments/annular_canonical.py) | `0eacbad35f6447eb63a8784d3f0386dd3919f6dfc6e5b6b28c4bf809f2be88ee` |

## Independent angular expansion

Use one particle per initial proper volume in units where its initial energy is one. The shell has mass squared 1−z. Integrate over initial cosine μ with measure dμ/2 on [−1,1]. Transforming conserved covariant momentum to orthonormal momentum gives exactly the inverse volume exp(−3Ht). The energy weight already includes the mass-shell factor, so no further time-dependent angular Jacobian enters. The radial trace-free stress is the radial principal pressure minus one third of the trace, or **two thirds** of the radial minus transverse pressure.

Separate isotropic redshift from strain. Put b=z exp(−2Ht), e=√(1−z+b), x=t²−2λt³/3. Squared momentum is b[1+A x+B x²/2+O(x³)] with A=1−3μ², B=1+3μ². Then ⟨A⟩=0, ⟨B⟩=2, ⟨A²⟩=4/5. For either isotropic weight W(L) the excess at fourth order is

    [t⁴] ΔM = z W′(z) + (2/5) z² W″(z).

For W=√(1−z+L) and L/(3√(1−z+L)) this gives z(5−z)/10 and z(10−9z+3z²)/30. Each is 3/2 times the respective Q of [504](../../research/504-massive-annular-moments.md), as required by E:E=6. There is no inhomogeneous volume compression in this control.

Independently expanding only to first order in x gives radial trace-free stress C(t)x+O(x²), where

    C(t) = exp(−3Ht) [−2b/(3e) + 2b²/(15e³)].

The second term comes from the directional energy denominator. I verified symbolically with general H that C(0)=−2Qρ and C′(0)=6H(Qρ+Qp). The cubic coefficient therefore also contains +4λQρ/3. This checks the sign and Taylor normalization in [506](../../research/506-kinetic-stress-reconstruction.md). At z=0 the anisotropy vanishes, with Qp/Qρ approaching 2/3 from positive z. At z=1 the moments are 4/15 and 4/45 and C redshifts as exp(−4Ht). At H=0 the cubic term loses the independent information on Qp. The shell is an ideal measure or narrow-shell limit. This checks neither the vanishing annular flux divergence nor the reconstruction of a general off-axis shear tensor.

## Can the local copy avoid the dust shift?

Use smooth dust proper time on the [499](../../research/499-expanding-compensated-annulus.md) plateau and a uniform canonical launch. With q=φ̇ the scalar has no spatial gradient to contribute at leading order. Repeated spatial derivatives annihilate each uniform Taylor coefficient. Raychaudhuri and the field equation give uniform θ through order two, uniform q through order three, then Δθ=−ΔT τ³/3 and Δq=qZ at leading order. The first varying φ is of order five, so potential differences and gradient energy cannot change either fourth-order coefficient. The uniform change of dust offsets the scalar density change pointwise on the initial slice. Both momentum densities vanish, the excess profile is intact and positive dust becomes more abundant. Total proper dust mass changes.

Uniformity is consequential. Even if relaxed for a single smooth real scalar on the connected compact launch slice, keeping the same comoving dust with only a homogeneous shift, uniform scalar density and isotropic trace pressure and zero momentum implies q Dφ=0 and q²+|Dφ|²/3 constant. For positive constant the two branches are disjoint. A real φ has an extremum, forcing the homogeneous branch everywhere by continuity. A prescription restricted to isolated events, a tilted dust flow or additional compensating momentum would require a fresh argument.

At fixed total enthalpy F the two ratios are q²/F and (q²+ṗ/θ)/F. The second uses the original equal-time denominator and the earlier comparison event on the second history for positive Z. Matching gives q²=yFd and ṗ=3θq². Thus m*=F−q²=m+(1−m)d², V=q²/2+y(1−m) and V′=−2θq. Either velocity sign works. For fixed m the required q² would instead be Fd and the first ratio fails. The ratios share a denominator and differ by a time slope. They do not constitute two independent measurements.

## Exact background challenge

Set Y=H²/H₀². I differentiated the target directly using p=−Y−aY′/3 and K=Y+p−m*/a³. At launch K=yFd, K′=6K and p′=9K, now with primes in a. Hence q̇=3Hq and the reconstructed potential indeed gives the required V′ in field units. For fixed m rather than m* the background alone permits positive kinetic energy at all finite a>0. It is the local equal-time match that removes this freedom.

For m* the rescaled quantity a³K/[(1−m)d]=(a⁶/S)^(3/2)−d rises strictly since (a⁶/S)′=6ya⁵/S². K itself need not rise everywhere. Its zero is simple. On approach from above q scales as √(a−a*), while φ−φ* scales as (a−a*)^(3/2). At the zero dV/da approaches −K′/2 by conservation, so the field slope diverges. A sign switch cannot continue a smooth solution even up to the endpoint. Any closed subinterval strictly above the zero admits the stated local reconstruction. No continuation of an inhomogeneous annulus follows.

Numerical roots of the differentiated Y expression at 45-digit working precision give a*=0.812251341604516 and 0.738312851226918 in shared and split order. The respective dK/da at the zeros are 0.4938073 and 0.1069922. At a=1/2 I get −0.201242501736388 and −0.0277401022773535. Both table rows agree including dust and redshift. Precision here checks arithmetic on rounded inputs only.

As y approaches one, a* tends to zero. As y approaches zero, a* tends to (3/5)^(1/6). At the excluded endpoints the exact histories reduce to dust plus vacuum or pure dust, respectively, and the local nonzero-velocity argument degenerates. The z=1 obstruction is specific to the calibrations tested. **Numerical caveat for reuse.** At y=10⁻¹⁹ the Python denominator rounds to zero. Near one, subtracting m from rounded m* can drop the entire dust increment. Use −expm1((5/3) log1p(−y)) and the explicit increment (1−m)d² for extreme inputs. Neither issue affects the registration.

I replayed both modules serially with one numerical thread, using offline SymPy 1.14.0 for the kinetic script. The three tests in [test_annular_ricci.py](../../tests/test_annular_ricci.py) passed. These are regression and algebra checks. No sky data were used.

## Prior art, relevance and decisions

[Heinzle and Uggla, Eqs. 2–5](https://arxiv.org/pdf/gr-qc/0512031) give the Bianchi I conserved-momentum solution and stress measure. [Lewis and Challinor](https://arxiv.org/abs/astro-ph/0203507) develop the massive collisionless hierarchy. Keep 507 as a normalization regression alongside the kinetic reconstruction. [Kunz et al.](https://arxiv.org/pdf/0908.3197) discuss the ambiguity in splitting total dark stress. [Starobinsky, Eq. 19](https://arxiv.org/pdf/astro-ph/9810431) already gives the canonical reconstruction with dust. The useful application in 508 is that the prepared local coefficient fixes the split and thus the range of the reconstruction. Neither general method is novel.

**Empirical viability remains open.** There is no calibrated finite-time local experiment, absolute expansion residual or observational tolerance test here for the rolling, canonical or flat ΛCDM models.

**Predictive superiority is unestablished.** The canonical scalar ties both leading ratios and can reproduce the homogeneous history on the positive interval. Its failure on the full registered interval is an exact model comparison. It gives no held-out score. The same collisionless inputs give the same kinematic correction in either metric theory with the prescribed geometry.

**Explanatory superiority is unsupported by this comparison.** Both use Einstein gravity, minimal coupling, conserved dust, the same geometric preparation and readout. The clock uses a volume law, reference calibration, winding and charge. The canonical comparator supplies a changed dust abundance, scalar state and a potential reconstructed from the target. Supplying GR the same constrained material reproduces the clock result. Neither the kinetic correction nor exclusion of this restricted copy derives the clock inputs or removes the need for an independent comparison with a vacuum scale.
