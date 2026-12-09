## Result

At main `64bd41d31f1fb9fb58818124b763d51fb4a52f17`, I found no earlier note that states the general obstruction for a conserved density times an eigenenergy of a finite-dimensional Hamiltonian with polynomial entries in \(n\). The nearest results address related, narrower constructions:

- [Note 280](<../../research/280-coulomb-action-stress.md>) derives the same \(Tn/\sqrt{n^2+v^2}\) shape from a regular Coulomb orbit’s action-energy relation. It uses a radial orbit and an added material prescription, not an eigenvalue of a finite polynomial matrix.
- [Note 194](<../../research/194-compatibility-clock.md>) derives an approximate version of the shape from a polynomial momentum-coupling matrix. It treats momentum-dependent oscillator modes, not a Hamiltonian polynomial in the conserved density.
- [Note 207](<../../research/207-proper-clock-load.md>) compares a different loaded-brane stress response and does not establish this spectral obstruction.

## General algebra

Assume \(T,v\ne0\), and that the proposed energy density is \(nE(n)=Tn/\sqrt{n^2+v^2}\) on an open interval. Then the eigenenergy must equal \(E(n)=T/\sqrt{n^2+v^2}\). For an \(N\times N\) matrix \(H(n)\) with polynomial entries, its characteristic polynomial \(\det(EI-H(n))\) is monic in \(E\), with coefficients in \(\mathbb C[n]\). Thus every eigenvalue is integral over \(\mathbb C[n]\).

But \(T/\sqrt{n^2+v^2}\) has minimal polynomial over \(\mathbb C(n)\)
\[
E^2-\frac{T^2}{n^2+v^2}.
\]
It is irreducible: \(n^2+v^2=(n-iv)(n+iv)\) has simple roots, so \(T^2/(n^2+v^2)\) is not a square in \(\mathbb C(n)\). Its minimal-polynomial coefficient \(-T^2/(n^2+v^2)\) is not in \(\mathbb C[n]\). Since \(\mathbb C[n]\) is integrally closed, this eigenenergy is not integral over \(\mathbb C[n]\). It therefore cannot be an eigenvalue of any such finite-dimensional polynomial matrix on an open interval.

This is an exact-match obstruction; it does not exclude approximate matches on a bounded density range or matrices with non-polynomial entries.

## Two-state check

For \(h(n)=\Delta\sigma_x+gn\sigma_z\), the eigenvalues are \(\pm\omega(n)\), where \(\omega=\sqrt{\Delta^2+g^2n^2}\). The ground-state prescription gives
\[
\rho(n)=-n\omega(n),\qquad
p=n\rho'(n)-\rho(n)=-\frac{g^2n^3}{\sqrt{\Delta^2+g^2n^2}}.
\]
The target has
\[
\rho_{\rm target}=\frac{Tn}{\sqrt{n^2+v^2}},\qquad
p_{\rm target}=-\frac{Tn^3}{(n^2+v^2)^{3/2}}.
\]
The signs already prevent density matching for \(T,n>0\) on the ground branch. More generally, matching the magnitude of the per-particle energy would require
\[
(\Delta^2+g^2n^2)(n^2+v^2)=T^2
\]
throughout an interval. Its \(n^4\) coefficient forces \(g=0\), then its \(n^2\) coefficient forces \(\Delta=0\), contradicting \(T\ne0\). The excited branch also fails the pressure match: its pressure is \(+g^2n^3/\omega\).

## State and scope

The requested revision is the current worktree’s `HEAD`. I preserved its pre-existing deletion of `reviews/2026-12-08-primary-fit/explanation.md`. The initially named cgroup path was absent; the process’s actual nested `app-t3code.slice` reported 945/2,769 PIDs and zero OOM events. No files were changed.
