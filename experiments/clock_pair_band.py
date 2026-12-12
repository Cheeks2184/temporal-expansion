"""Finite-k ideal plasma controls. All three harmonics share one integration."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from experiments.lepton_weak_freezeout import START, plasma

BAND = np.array([.01, .04, .07])


def replay(n, step, limit, hot):
    nu, photon = 7*np.pi**2/40, np.pi**2/15
    entropy = 4*photon*(2.7255*8.617333262e-11)**3/3
    dec = (entropy/plasma(START,n)[1])**(1/3)
    cold = nu*(dec*START)**4
    fraction = cold/(cold+photon*(2.7255*8.617333262e-11)**4)

    def at(a):
        return np.log(START/brentq(lambda t: a**3*plasma(t,n)[1]/entropy-1,
                                   1e-6, START, xtol=1e-17))

    launch, end = at(1e-10), at(1e-6)
    ceiling = 0.

    def bath(t, kind):
        # Return d ln(a)/dt, a sqrt(rho), r, fluid sound speed squared,
        # free energy fraction and the two enthalpy coefficients.
        temp = START*np.exp(-t)
        rho, s, heat = plasma(temp, n)
        p = temp*s-rho
        if kind == 'hot':
            rho += nu*temp**4
            p += nu*temp**4/3
            s += 4*nu*temp**3/3
            heat += 4*nu*temp**3
            a = ((entropy+4*nu*(dec*START)**3/3)/s)**(1/3)
            gas = 0.
        else:
            a = (entropy/s)**(1/3)
            gas = cold/a**4
        total = rho+gas
        r = (1+(3*p+gas)/total)/2
        f = gas/total
        return heat/(3*s), a*np.sqrt(total), r, s/heat, f, 1+r-2*f, 2*f

    ref = bath(end,'free')[1]

    def background(t,kind):
        if isinstance(kind,float):
            return 1., BAND*np.exp(t), 1., 1/3, kind, 2*(1-kind), 2*kind
        rate,scale,*rest = bath(t,kind)
        return rate, BAND*(ref/scale), *rest

    def unpack(t,y,kind):
        rate,x,r,c,f,qg,qn = background(t,kind)
        h,dg,dn,vg,vn,vd,I,*tail = y.reshape(-1,3)
        # v_i = w_i + h. The energy constraint is monitored, not substituted.
        mom = qg*vg+qn*vn
        err = 3*mom+qg*dg+qn*dn+x*x*(h-1)
        slip = 3*f*tail[0]
        obs = np.array([h-1,h-1-slip,mom/(1+r)-h,vd-mom/(1+r),I])
        return err,obs

    def evolve(t0,t1,y,kind):
        nonlocal ceiling
        def rhs(t,z):
            rate,x,r,c,f,qg,qn = background(t,kind)
            h,dg,dn,vg,vn,vd,I,*tail = z.reshape(-1,3)
            mom = qg*vg+qn*vn
            slip = 3*f*tail[0]
            rows = [1-(2+r)*h+slip+mom, -x*x*(vg-h), -x*x*(vn-h),
                    -(1+r-3*c)*vg+c*dg+mom,
                    -r*vn+dn/3-x*x*tail[0]/2+mom,
                    -(1+r)*vd+I+mom,
                    -9*I+3*(mom-(1+r)*vd)-x*x*(vd-h)]
            # Free brightness F_l/x². Hot gas slots are unused until the split.
            rows.append(-2*r*tail[0]+8*(vn-h)/15-3*x*tail[1]/5)
            for ell in range(3,limit+1):
                hi = tail[ell-1] if ell < limit else 0.
                rows.append(-2*r*tail[ell-2]+x*(ell*tail[ell-3]-(ell+1)*hi)/(2*ell+1))
            return rate*np.array(rows).ravel()

        sol = solve_ivp(rhs,(t0,t1),y.ravel(),method='DOP853',max_step=step,
                        atol=1e-15,rtol=1e-12)
        assert sol.success
        for t,z in zip(sol.t,sol.y.T,strict=True):
            ceiling = max(ceiling,abs(unpack(t,z,kind)[0]).max())
        print("through",kind,ceiling)
        return sol.y[:,-1].reshape(-1,3).copy()

    zero = np.zeros((limit+6,3))
    y = zero.copy()
    y[0] = 1/3
    _,x,_,_,_,qg,_ = background(-hot,"hot")
    y[1] = x*x*(1-y[0])/qg
    y = evolve(-hot,0.,y,'hot')
    before = unpack(0.,y,'hot')[1]
    y[2],y[4] = y[1],y[3]
    y[7:] = 0.
    np.testing.assert_allclose(unpack(0.,y,'free')[1],before,atol=1e-13,rtol=0)
    incoming = unpack(end,evolve(0.,end,y,'free'),'free')[1]
    _,x,_,_,_,qg,_ = background(launch,'free')
    y = zero.copy()
    y[1] = x*x/qg
    reset = unpack(end,evolve(launch,end,y,'free'),'free')[1]
    controls = []
    for f in (float(fraction),.40):
        y = zero.copy()
        y[0] = 1/(3+.8*f)
        # At finite start the Hamiltonian constraint requires an O(x²) density.
        y[1] = y[2] = (BAND*np.exp(-hot))**2*(1-y[0])/2
        y[7] = -4*y[0]/15
        controls.append(unpack(0.,evolve(-hot,0.,y,f),f)[1])
    diff = reset-np.array([*controls,incoming])
    print(n,'constraint',ceiling,'maxima by control and mode',abs(diff).max(axis=1))
    print('signed matched difference',diff[0])
    assert ceiling < 1e-10
    return diff


if __name__ == '__main__':
    a,b = replay(96,.04,6,12),replay(192,.02,10,14)
    print('movement', abs(a-b).max(), 'all readings pass',abs(b).max(axis=1)<1e-8)
    assert abs(a-b).max()<1e-10 and np.array_equal(abs(a)<1e-8,abs(b)<1e-8)
