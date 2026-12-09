"""Compact radial potential and eight smaller copies in the units A=b=M=s_e=1."""
from math import exp, fsum, isclose, pi, sqrt

RHO_EXTERIOR = sqrt(2)
K_INITIAL = -1.
H_INITIAL = sqrt((3+RHO_EXTERIOR)/3)


def radial_state(radius, support_radius):
    # Multiplying the rescaled potential by support_radius^2 preserves its Hessian.
    t = (radius/support_radius)**2
    gap = 1-t
    if gap <= 0.002:
        # The smooth exponential and its first two derivatives are below 1e-200 here.
        return RHO_EXTERIOR, 1., sqrt(2)
    bump = 0.004*exp(-1/gap)
    first = -bump/gap**2
    second = bump*(1/gap**4 - 2/gap**3)
    tangential = 2*first
    radial = tangential + 4*t*second
    trace = radial + 2*tangential
    density = RHO_EXTERIOR - 2*H_INITIAL*trace + 2*radial*tangential + tangential**2
    s = abs(K_INITIAL)/sqrt(density**2-K_INITIAL**2)
    return density, s, sqrt(1+s*s)


def moments(support_radius, copies, cells):
    dr = support_radius/cells
    mass, winding, charge, denominator, gradient = [], [], [], [], []
    for i in range(cells):
        r = (i+0.5)*dr
        measure = 4*pi*r*r*dr*copies
        density, s, lapse = radial_state(r, support_radius)
        outer = radial_state(r+dr/2, support_radius)[2]
        inner = radial_state(r-dr/2, support_radius)[2]
        grad = (outer-inner)/dr
        mass.append(measure * (density-RHO_EXTERIOR))
        winding.append(measure * (s-1))
        charge.append(measure * (lapse*density-2))
        denominator.append(measure * (s*lapse**2-2))
        gradient.append(measure * (s+lapse**2/s)*grad**2)
    return tuple(map(fsum, (mass, winding, charge, denominator, gradient)))


def main():
    for cells in (512, 1024, 2048):
        one = moments(1, 1, cells)
        eight = moments(0.5, 8, cells)
        assert abs(one[0]) < 1e-10
        assert all(isclose(x, y, abs_tol=1e-12) for x, y in zip(one[:-1], eight[:-1]))
        assert isclose(eight[-1], 4*one[-1], rel_tol=1e-12)
        for side in (8, 16, 32):
            volume = side**3
            delta_k_dot = 2*(eight[-1]-one[-1])/(2*volume+one[3])
            # Exterior pressure is -1/sqrt(2) and N_e^2=2.
            delta_ricci = 3*delta_k_dot/sqrt(2)
            print(f"cells={cells} side={side} delta_R''={delta_ricci:.9g} "
                  f"volume_times_delta={volume*delta_ricci:.9g}")


if __name__ == "__main__":
    main()
