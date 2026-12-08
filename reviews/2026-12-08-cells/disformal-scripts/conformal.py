# Conformal analogue: matter metric A(phi)^2 g, canonical free scalar + dust, flat, V=0, M=1.
# Einstein frame (cosmic time t): 3H^2 = phidot^2/2 + rho, rho = rho0*A/a^3, phiddot + 3H phidot = -(lnA)' rho
# Matter frame: a_m = A a, dtau = A dt.  Check q_m = [q_E - alpha'/(1+alpha)]/(1+alpha), alpha = dlnA/dlna.
import math
def run(beta2, phi0, x0, rho0=1.0, Nspan=0.6, n=60000):
    lnA = lambda p: 0.5*beta2*p*p
    dlnA = lambda p: beta2*p
    # state in e-folds N: phi, x = dphi/dN ; H^2 = rho/(3 - x^2/2)
    def rhs(N, y):
        p, x = y
        beta = dlnA(p)
        return (x, -1.5*(1 - x*x/6)*(x + 2*beta))
    y = [phi0, x0]; N = 0.0; h = Nspan/n
    out = []
    lnt = 0.0; tau = 0.0
    for i in range(n+1):
        p, x = y
        rho = rho0*math.exp(lnA(p) - 3*N)
        H = math.sqrt(rho/(3 - x*x/2))
        A = math.exp(lnA(p))
        out.append((N, p, x, H, A, tau))
        # RK4
        k1 = rhs(N, y); k2 = rhs(N+h/2, [y[j]+h/2*k1[j] for j in range(2)])
        k3 = rhs(N+h/2, [y[j]+h/2*k2[j] for j in range(2)]); k4 = rhs(N+h, [y[j]+h*k3[j] for j in range(2)])
        y = [y[j] + h/6*(k1[j]+2*k2[j]+2*k3[j]+k4[j]) for j in range(2)]
        tau += h*A/H     # dtau = A dt = A dN/H  (first order, fine for h small)
        N += h
    return out
out = run(beta2=3.0, phi0=-0.15, x0=1.2)
h = out[1][0]-out[0][0]
worst = 0; acc = []
for i in range(2000, len(out)-2000, 2000):
    N, p, x, H, A, tau = out[i]
    # numerical matter-frame q: H_m = (1/a_m) da_m/dtau = H(1+alpha)/A ; q_m = -1 - dlnH_m/dln a_m
    def lnHm(j):
        N_, p_, x_, H_, A_, _ = out[j]; al = 3.0*p_*x_
        return math.log(H_*(1+al)/A_), N_ + 0.5*3.0*p_*p_
    (l1, m1), (l0, m0) = lnHm(i+50), lnHm(i-50)
    qnum = -1 - (l1-l0)/(m1-m0)
    beta = 3.0*p; alpha = beta*x
    alphap = 3.0*x*x - 1.5*beta*(1 - x*x/6)*(x + 2*beta)
    qE = 0.5 + x*x/4
    qf = (qE - alphap/(1+alpha))/(1+alpha)
    worst = max(worst, abs(qnum-qf)); acc.append((round(N,3), round(alpha,3), round(qE,3), round(qf,3)))
print('max |q_m numeric - formula| =', worst)
print('(N, alpha, q_E, q_m):', acc[::3])
# minimal cumulative conformal-factor change for acceleration sustained over |N| e-folds with alpha_0=0, q_E>=1/2
for Nn in (0.01, 0.1, 0.5, 1.0):
    print('sustained over', Nn, 'e-folds: ln(A_past/A_now) >=', Nn - 2*(1-math.exp(-Nn/2)), ' alpha_past <=', math.exp(-Nn/2)-1)
H0 = 70/3.0857e19*3.156e7
print('H0 [1/yr] =', H0, ' 1.5 H0 =', 1.5*H0, ' ratio to LLR 1.5e-13/yr:', 1.5*H0/1.5e-13)
