from math import cos, exp, log, pi, sqrt

FNU = 0.4
N0 = -log(4.0)


def legendre(n, x):
    p0, p1 = 1.0, x
    if n == 0:
        return p0, 0.0
    for ell in range(2, n + 1):
        p0, p1 = p1, ((2 * ell - 1) * x * p1 - (ell - 1) * p0) / ell
    deriv = n * (x * p1 - p0) / (x * x - 1.0)
    return p1, deriv


def gauss_legendre(n):
    nodes, weights = [], []
    for j in range(1, n + 1):
        x = cos(pi * (j - 0.25) / (n + 0.5))
        for _ in range(100):
            p, dp = legendre(n, x)
            step = p / dp
            x -= step
            if abs(step) < 2e-16:
                break
        p, dp = legendre(n, x)
        wt = 2.0 / ((1.0 - x * x) * dp * dp)
        nodes.append(x)
        weights.append(wt)
    pairs = sorted(zip(nodes, weights))
    return [v[0] for v in pairs], [v[1] for v in pairs]


def bg(N):
    a = exp(N)
    x = 1e-4 * a**6
    R = 1e-4 * a**4
    s = 1.0 / (1.0 + x)
    rad = 1.0 / (1.0 + R * sqrt(s))
    beta = 1.0 - rad
    ratio = rad * s**1.5
    alpha0 = 3.0 * R * x
    alpha = alpha0 * ratio
    e = 2.0 * beta - alpha / 2.0
    kr = 2.0 * a
    h2 = kr * kr * rad
    K = sqrt(h2)
    shear_w = 6.0 * FNU / (kr * kr)
    return a, s, rad, ratio, alpha0, alpha, e, kr, h2, K, shear_w


def moments(A, B, mu, wt):
    f0 = f1 = f2 = f3 = 0.0
    for i in range(len(mu)):
        m = mu[i]
        p2 = (3.0 * m * m - 1.0) / 2.0
        p3 = (5.0 * m * m * m - 3.0 * m) / 2.0
        q = wt[i] / 2.0
        f0 += q * A[i]
        f1 -= q * m * B[i]
        f2 -= q * p2 * A[i]
        f3 += q * p3 * B[i]
    return f0, f1, f2, f3


def rhs_angle(N, z, mu, wt, raw):
    n = len(mu)
    a, s, rad, ratio, alpha0, alpha, e, kr, h2, K, shear_w = bg(N)
    d, v, pd, pv, phi = z[:5]
    A, B = z[5:5+n], z[5+n:]
    nu_d, nu_f1, nu_f2, nu_f3 = moments(A, B, mu, wt)
    sigma = nu_f2 / 2.0
    nu_v = 3.0 * nu_f1 / (4.0 * K)
    rad_v = (1.0 - FNU) * pv + FNU * nu_v
    psi = phi - shear_w * sigma
    phi_rate = -psi + 2.0 * rad * rad_v + (alpha / 2.0 if raw else ratio / 2.0) * v
    if raw:
        dd = -12.0*s*d - (36.0*s+h2)*v + 3.0*phi_rate
        dv = (-2.0+e+3.0*s)*v + s*d + psi
        dp = -4.0*h2*pv/3.0 + 4.0*phi_rate
        vp = (-1.0+e)*pv + pd/4.0 + psi
        dA = [K*mu[i]*B[i] + 4.0*phi_rate for i in range(n)]
        dB = [-K*mu[i]*A[i] - 4.0*K*mu[i]*psi for i in range(n)]
        dphi = phi_rate
    else:
        dd = -12.0*s*d - (36.0*s+h2)*v + 3.0*alpha0*phi_rate
        dv = (-2.0+e+3.0*s)*v + s*d + alpha0*psi
        dp = -4.0*h2*pv/3.0 + 4.0*phi_rate - 10.0*pd
        vp = (-11.0+e)*pv + pd/4.0 + psi
        dA = [-10.0*A[i] + K*mu[i]*B[i] + 4.0*phi_rate for i in range(n)]
        dB = [-10.0*B[i] - K*mu[i]*A[i] - 4.0*K*mu[i]*psi for i in range(n)]
        dphi = phi_rate - 10.0*phi
    return [dd, dv, dp, vp, dphi] + dA + dB


def rhs_ideal(N, z):
    v, y, P, J = z
    a, s, rad, ratio, alpha0, alpha, e, kr, h2, K, shear_w = bg(N)
    return [(-2.0+e-s)*v+s*y+alpha0*P,
            (8.0*(s-1.0)+4.0*e-h2)*v-8.0*s*y+alpha0*(4.0*P+3.0*J),
            -10.0*P+J,
            0.5*ratio*((8.0*s+4.0/3.0)*v+(s-1.0/3.0)*y) - (h2/3.0+2.0*e)*P-(13.0+e)*J]


def rk4(f, N, z, h, *args):
    k1 = f(N, z, *args)
    z2 = [z[i] + 0.5*h*k1[i] for i in range(len(z))]
    k2 = f(N+0.5*h, z2, *args)
    z3 = [z[i] + 0.5*h*k2[i] for i in range(len(z))]
    k3 = f(N+0.5*h, z3, *args)
    z4 = [z[i] + h*k3[i] for i in range(len(z))]
    k4 = f(N+h, z4, *args)
    return [z[i] + h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6.0 for i in range(len(z))]


def readout(N, z, mu, wt, raw):
    n = len(mu)
    a, s, rad, ratio, alpha0, alpha, e, kr, h2, K, shear_w = bg(N)
    d, v, pd, pv, phi = z[:5]
    A, B = z[5:5+n], z[5+n:]
    q = alpha0 if raw else 1.0
    d, v, pd, pv, phi = d, v, pd/q, pv/q, phi/q
    A = [x/q for x in A]
    B = [x/q for x in B]
    nu_d, nu_f1, nu_f2, nu_f3 = moments(A, B, mu, wt)
    sigma = nu_f2 / 2.0
    nu_v = 3.0*nu_f1/(4.0*K)
    rad_d = (1.0-FNU)*pd + FNU*nu_d
    rad_v = (1.0-FNU)*pv + FNU*nu_v
    psi = phi - shear_w*sigma
    phi_rate = -psi + 2.0*rad*rad_v + ratio*v/2.0
    sigma_rate = 4.0*h2*nu_v/15.0 - 3.0*K*nu_f3/10.0
    W = (phi+psi)/2.0
    WN = phi_rate - shear_w*(sigma_rate-2.0*sigma)/2.0
    phiH = -1.5*(rad*(rad_d+4.0*rad_v)+ratio*(d/3.0+v))/h2
    return W, WN, phi, psi, phiH


def run_angle(column, nang, steps, raw=False):
    mu, wt = gauss_legendre(nang)
    v0, y0 = column
    d0 = y0 - 4.0*v0
    a, s, rad, ratio, alpha0, alpha, e, kr, h2, K, shear_w = bg(N0)
    rd0 = -ratio*d0/(3.0*rad)
    rv0 = -ratio*v0/(4.0*rad)
    scale = alpha0 if raw else 1.0
    A = [rd0*scale for _ in mu]
    B = [-4.0*K*rv0*scale*m for m in mu]
    z = [d0, v0, rd0*scale, rv0*scale, 0.0] + A + B
    h = -N0 / steps
    stride = steps // 256
    samples, residuals = [], []
    for index in range(steps+1):
        if index % stride == 0:
            N = N0 + index*h
            out = readout(N, z, mu, wt, raw)
            samples.append(out)
            residuals.append(out[2]-out[4])
        if index < steps:
            z = rk4(rhs_angle, N0+index*h, z, h, mu, wt, raw)
    return samples, max(abs(r) for r in residuals)


def run_ideal(column, steps):
    v0,y0=column
    z=[v0,y0,0.0,0.0]
    h=-N0/steps
    stride=steps//256
    samples=[]
    for index in range(steps+1):
        if index % stride == 0:
            samples.append((z[2],z[3]))
        if index<steps:
            z=rk4(rhs_ideal,N0+index*h,z,h)
    return samples


def diff_arrays(a,b,j):
    return max(abs(x[j]-y[j]) for x,y in zip(a,b))


if __name__ == '__main__':
    print('independent solver: discrete ordinates + classical RK4; Legendre Gauss-Legendre quadrature; alpha0=3e-8 a^10')
    for col in ((1.0,0.0),(0.0,1.0)):
        print('column',col)
        refs=run_ideal(col,8192)
        runs={}
        for nang in (16,32,64):
            samples,res=run_angle(col,nang,4096)
            runs[nang]=samples
            dw=[abs(s[0]-r[0]) for s,r in zip(samples,refs)]
            dwn=[abs(s[1]-r[1]) for s,r in zip(samples,refs)]
            ix=max(range(257),key=dw.__getitem__)
            amax=exp(N0+ix*(-N0)/256)
            print('  n=%d: max|dW|=%.12g at a=%.12g; max|dWN|=%.12g; endpoint=(%.12g, %.12g); max|Phi-PhiH|=%.4g' % (nang,max(dw),amax,max(dwn),samples[-1][0]-refs[-1][0],samples[-1][1]-refs[-1][1],res))
        for lo,hi in ((16,32),(32,64)):
            print('  angular %d->%d: max sample deltas (W, WN)=(%.4g, %.4g)' % (lo,hi,diff_arrays(runs[lo],runs[hi],0),diff_arrays(runs[lo],runs[hi],1)))
        # Hold ordinate count fixed and refine the RK4 mesh.
        coarse,_=run_angle(col,64,2048)
        fine,_=run_angle(col,64,8192)
        print('  time 2048->4096 (from stored 4096 run) max sample deltas (W, WN)=(%.4g, %.4g)' % (diff_arrays(coarse,runs[64],0),diff_arrays(coarse,runs[64],1)))
        print('  time 4096->8192 max sample deltas (W, WN)=(%.4g, %.4g)' % (diff_arrays(runs[64],fine,0),diff_arrays(runs[64],fine,1)))
        raw,_=run_angle(col,32,4096,raw=True)
        scaled=runs[32]
        print('  raw vs alpha0-normalized: max sample deltas (W, WN)=(%.4g, %.4g)' % (diff_arrays(raw,scaled,0),diff_arrays(raw,scaled,1)))
        a,s,rad,ratio,alpha0,alpha,e,kr,h2,K,sw=bg(N0)
        v,y=col; d=y-4*v; rd=-ratio*d/(3*rad); rv=-ratio*v/(4*rad)
        initial_density=rad*rd+ratio*d/3
        initial_momentum=2*rad*rv+ratio*v/2
        initial=run_angle(col,64,4096)[0][0]
        print('  initial constraints density=%.4g momentum=%.4g PhiH=%.4g WN=%.12g expected=%.12g' % (initial_density,initial_momentum,initial[4],initial[1],FNU*ratio*v/5))
