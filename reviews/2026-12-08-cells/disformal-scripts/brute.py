# Brute-force numerical attacks on the claims (python stdlib only).
import math, random
random.seed(20261208)

print('== item 1/5: scalar-only numbers ==')
r_c = 1/math.sqrt(3)
print('r_o/(1-r_o) at r_o=1/sqrt3 =', r_c/(1 - r_c), '-> 10 s ceiling [light-s] =', 10*r_c/(1 - r_c))
yr = 365.25*86400
print('1 yr + 10 s ceiling [ly] =', (yr + 10)/yr*r_c/(1 - r_c))
Mpc_ly = 3.261563777e6
DA = 40.7/(1.009783)**2
print('D_A [Mpc] =', DA, ' ratio to 1yr ceiling =', DA*Mpc_ly/((yr + 10)/yr*r_c/(1 - r_c)))

# direct numerical test of (1-r_o) D_A <= r(E_gamma) * lag for exact stiff background.
# Einstein time: a = (3 H t)^(1/3) with H_o=1 at a=1 -> dt = a^2 da ; b = sqrt(1 + c a^-6), c=-s_o>2
def quad(f, x0, x1, n=4000):
    h = (x1 - x0)/n; s = f(x0) + f(x1)
    for i in range(1, n):
        s += (4 if i % 2 else 2)*f(x0 + i*h)
    return s*h/3
worst = -1e99; nacc = 0
for trial in range(4000):
    c = 2 + 10**random.uniform(-3, 2)             # -s_o > 2  (accelerating at reception a=1)
    b = lambda a: math.sqrt(1 + c*a**-6)
    aeg = random.uniform(0.3, 0.999)              # photon emission scale factor
    aT = aeg*(1 - 10**random.uniform(-6, -1))     # tensor emitted earlier (lag >= 0)
    lag = quad(lambda a: b(a)*a*a, aT, aeg, 400)  # material proper time lag
    chi_g = quad(lambda a: b(a)*a, aeg, 1.0)      # photon comoving distance: dtau/a = b a da
    # tensor comoving distance from aT to a_OT equals chi_g: (a_OT^2 - aT^2)/2 = chi_g
    aOT = math.sqrt(2*chi_g + aT*aT)
    if aOT > 1.0:      # tensor arrives after the photon -> Delta<0, hypothesis fails
        continue
    nacc += 1
    r_o = 1/b(1.0); r_e = 1/b(aeg)
    lhs = (1 - r_o)*aeg*chi_g; rhs = r_e*lag
    worst = max(worst, lhs/rhs)
print('scalar-only: cases with Delta>=0:', nacc, ' max (1-r_o)D_A / (r_e*lag) =', worst, '(claim: <=1)')

print('\n== item 2: dust, direct integration independent of K/q formulas ==')
# units k=1, mu=1, M chosen; solve charge P = u(a^3 - 1/b) for u on the branch, H_E from constraint
def u_of_a(P, a, u_guess):
    u = u_guess
    for _ in range(200):
        bb = math.sqrt(1 + u*u)
        f = u*(a**3 - 1/bb) - P
        df = (a**3 - 1/bb) + u*u/bb**3
        du = -f/df
        u += du
        if abs(du) < 1e-15*(1 + abs(u)): break
    return u
def lnHm(P, a, ug):
    u = u_of_a(P, a, ug); bb = math.sqrt(1 + u*u)
    rho = u*u/2 + 1/(a**3*bb)
    return 0.5*math.log(rho) - math.log(bb), u
def qm_numeric(P, a, ug, h=1e-5):
    l1, _ = lnHm(P, a*math.exp(h), ug); l0, _ = lnHm(P, a*math.exp(-h), ug)
    return -1 - (l1 - l0)/(2*h)
def qm_formula(a, u):
    bb = math.sqrt(1 + u*u); r = 1/bb
    rho_d = 1/(a**3*bb); K = 1 - 1/(a**3*bb**3)
    qE = (rho_d + 2*u*u)/(2*rho_d + u*u)
    return qE + 3*(r*r - 1)/K, K
mx = 0
for trial in range(2000):
    x = random.uniform(0.05, 0.98); p = random.uniform(-min(x**3, x)*0.98, 5)
    r = math.sqrt(1 - x*x); u = x/r; A = r*(1 + p/x); a = A**(1/3)
    P = u*(a**3 - r)
    qf, K = qm_formula(a, u)
    if K < 1e-3: continue
    qn = qm_numeric(P, a, u)
    mx = max(mx, abs(qn - qf))
print('max |q_m(numerical dlnH_m/dlna) - q_m(formula)| over 2000 random dust states =', mx)

# persistence scan: for p>0 the set {x: N>0} must be an up-set in x; for p<0 always accelerating
def Npoly(x, p): return x**3*(5 - 4*x*x) + p*(-1 + 5*x*x - 2*x**4) + p*p*x*(3*x*x - 2)
def qm_xp(x, p):
    return (1 + x*x + 2*p*x)/(2 - x*x + p*x) - 3*x*x*(p + x)/(p + x**3)
viol = 0; tested = 0
for ip in range(1, 1201):
    p = 10**(-4 + 8*ip/1200)          # p in (1e-4, 1e4)
    prev = None
    for ix in range(1, 4000):
        x = ix/4000
        acc = qm_xp(x, p) < 0
        assert acc == (Npoly(x, p) > 0)
        if prev is True and not acc: viol += 1
        prev = acc; tested += 1
print('positive charge: grid points', tested, ' violations of "accelerating set is an up-set in x":', viol)
viol = 0
for trial in range(200000):
    x = random.uniform(1e-3, 0.999); p = -random.uniform(0, 1)*x**3   # regular: p + x^3 > 0
    if p + x**3 <= 1e-9: continue
    if qm_xp(x, p) >= -1: viol += 1
print('negative charge: violations of q_m < -1 on the regular branch:', viol)

# true dynamical check: integrate backwards in ln a using only the charge, look for sign change of q_m
bad = 0; runs = 0
for trial in range(300):
    x = random.uniform(0.05, 0.95); p = 10**random.uniform(-3, 2)
    if qm_xp(x, p) >= 0: continue
    r = math.sqrt(1 - x*x); u = x/r; a = (r*(1 + p/x))**(1/3); P = u*(a**3 - r)
    runs += 1
    for step in range(400):
        a *= math.exp(-0.01); u = u_of_a(P, a, u*1.03)
        q, K = qm_formula(a, u)
        if K <= 0 or u <= 0: break
        if q >= 0: bad += 1; break
print('dynamical backward integrations from accelerating states:', runs, ' that later (earlier in time) decelerate:', bad)

print('\n== item 3: brute force (s,K) ==')
def qm_sK(s, K): return (3 - K - 2*s)/(3 - 2*K - s) - 3*(1 - s)/K
best = 9; arg = None; n = 3000
for i in range(1, n):
    s = i/n
    for j in range(1, n):
        K = j/n
        if qm_sK(s, K) < 0:
            R2 = 1/min(s, K)
            if R2 < best: best, arg = R2, (s, K)
print('grid min of (max/min speed)^2 over accelerating states =', best, 'at', arg, ' ; 4/3 =', 4/3)
cnt = 0
for i in range(2_000_00):
    s = random.uniform(0.75, 1); K = random.uniform(0.75, 1)
    if qm_sK(s, K) < 0: cnt += 1
print('random points in [3/4,1]^2 with q_m<0:', cnt)
# threshold density for local loss of hyperbolicity: rho_th/rho_mean = 1/(1-K); k*rho_E = (3-s-2K)/(2s)
mn = 9; mnK = 9
for i in range(1, 1500):
    s = i/1500
    for j in range(1, 1500):
        K = j/1500
        if qm_sK(s, K) < 0:
            mn = min(mn, (3 - s - 2*K)/(2*s)); mnK = min(mnK, 2/(3 - s - 2*K))
print('min over accelerating dust states of k*rho_Einstein,total =', mn,
      ' ; min/max of rho_th/(3 M^2 H_m^2 b^3) in (2/3,2), min found', mnK)

print('\n== item 4a: canonical scalar + fluid, brute force ==')
def qm_fluid(t, y, h): return (2*t + y + 3*h)/(t + 2*y) - 3*t*(1 + h)/(1 - y)
best = 9; arg = None
for trial in range(3_000_000):
    t = random.random(); y = random.random(); h = random.choice([0.0, 10**random.uniform(-6, 3)])
    s = 1 - t; K = 1 - y; G = 1 + h
    if qm_fluid(t, y, h) < 0:
        R2 = 1/min(s, K/G)
        if R2 < best: best, arg = R2, (s, K, h)
print('random-search min spread^2 with h>=0 =', best, 'at (s,K,h)=', arg)
best = 9
for trial in range(1_000_000):   # drop the pressure-sign hypothesis: h in (-1,0)
    t = random.random(); y = random.random(); h = -random.random()*0.999
    s = 1 - t; K = 1 - y; G = 1 + h
    if qm_fluid(t, y, h) < 0:
        v = K/G
        R2 = max(1, 1/s, 1/v)/min(1, 1/s, 1/v)
        best = min(best, R2)
print('same search with NEGATIVE fluid pressure allowed: min spread^2 =', best)

# note 21 sharpness family: derivative checks
def fam(d, k=1.0, w=0.8):
    e0 = 0.25/(k*0.75**1.5); s = 0.75 - d; y = 1 - s; e = y/(k*s**1.5); p = w*(e - e0); h = k*p*math.sqrt(s)
    return h, 1 + h/y - 3*y*(1 + h)/s, qm_fluid(1 - s, y, h)
dd = 1e-6
h1, q1, q1b = fam(dd); h0, q0, q0b = fam(0.0)
print("note 21 family: h'(0) =", (h1 - h0)/dd, " q_m'(0) =", (q1 - q0)/dd, ' q_m(0) =', q0, ' formula agreement:', abs(q1 - q1b))

print('\n== item 4b: fluid persistence (note 27): sign of dF/dlna on F=0 ==')
def Fval(t, y, h): return (1 - y)*(2*t + y + 3*h) - 3*t*(1 + h)*(t + 2*y)
def Fprime(t, y, h, c2):
    s = 1 - t; K = 1 - y; G = 1 + h
    tp = -6*s*t*G/K; yp = -3*(y + s*h) + 9*y*t*G/K; hp = -3*c2*(y/s + h) + 3*h*t*G/K
    e = 1e-6
    Ft = (Fval(t + e, y, h) - Fval(t - e, y, h))/(2*e)
    Fy = (Fval(t, y + e, h) - Fval(t, y - e, h))/(2*e)
    Fh = (Fval(t, y, h + e) - Fval(t, y, h - e))/(2*e)
    return Ft*tp + Fy*yp + Fh*hp
neg = 0; tot = 0; mnv = 9e9
for trial in range(2_000_000):
    t = random.random(); y = random.random()
    den = 3*(1 - y) - 3*t*(t + 2*y)
    if abs(den) < 1e-9: continue
    h = (3*t*(t + 2*y) - (1 - y)*(2*t + y))/den      # solves F=0 (linear in h)
    if h < 0: continue
    c2 = random.choice([1.0, random.uniform(1e-6, 1.0)])
    fp = Fprime(t, y, h, c2); tot += 1
    if fp <= 0: neg += 1
print('F=0 states sampled:', tot, ' with dF/dlna <= 0 (would break persistence):', neg)

print('\n== item 4c: general P(X) + fluid: local brute force ==')
# local data: B=b^2>0 (k=1 so 2X=B-1 for D=-1; also test D=+1), r=P_X, F, Pv, e, p ; constraints listed in note 48
def search(allow_neg_ptot=False, trials=3_000_000, Dsign=-1):
    best = 9; arg = None
    for _ in range(trials):
        if Dsign < 0:
            B = 1 + 10**random.uniform(-3, 1.5); X = (B - 1)/2
        else:
            B = random.uniform(1e-3, 1); X = (1 - B)/2
        b = math.sqrt(B)
        r = 10**random.uniform(-3, 3); F = 10**random.uniform(-3, 4)
        Pv = X*r*random.uniform(0, 1)            # convex with P(0)=0: 0 <= P <= X P_X ; we also allow smaller
        if allow_neg_ptot: Pv = -X*r*random.uniform(0, 3)
        e = random.choice([0.0, 10**random.uniform(-4, 4)]); p = random.choice([0.0, e*random.uniform(0, 1)])
        D = Dsign
        K = F + D*e/b**3; G = r - D*p/b
        rho = 2*X*r - Pv + e/b; pt = Pv + b*p
        if K <= 0 or G <= 0 or rho <= 0: continue
        if (not allow_neg_ptot) and pt < 0: continue
        C = G/K
        qE = (1 + 3*pt/rho)/2
        if qE <= 0: continue                      # keep Einstein-frame deceleration
        qm = qE + 3*(1/B - 1)*C
        if qm < 0:
            S = max(1, B, C)/min(1, B, C)
            if S < best: best, arg = S, (B, C, qE)
    return best, arg
print('P(X), D<0, p_tot>=0: min spread^2 =', search(), ' ; 7/6 =', 7/6)
print('P(X), D>0, p_tot>=0: min spread^2 =', search(Dsign=+1), '(9 means no accelerating state found)')
print('P(X), D<0, p_tot<0 but q_E>0: min spread^2 =', search(allow_neg_ptot=True))

# note 48 sharp family
for m in (10, 100, 1000, 10000):
    k = 1.0; s = 7/6 + 1/m; Xm = (s - 1)/(2*k); b = math.sqrt(s)
    r = 1 + m; F = r + 2*m*(m - 1); Pv = 2*Xm
    p = 1/k; e = b**3*(F - r/s)/k - p
    K = F - k*e/b**3; G = r + k*p/b
    rho = 2*Xm*r - Pv + e/b; pt = Pv + b*p
    qm = (1 + 3*pt/rho)/2 + 3*(1/s - 1)*G/K
    print('  m=%d: e>0 %s, C/b^2=%.6f, q_m=%.6f, -3/m=%.6f, spread=%.6f' % (m, e > 0, G/K/s, qm, -3/m, math.sqrt(s)))

print('\n== item 5: dust path bound numbers ==')
for z in (0.00980, 0.009783):
    B = math.log(1 + z); Gb = 2*(1 - math.exp(-B/2))/B
    print(' z=%.6f: B+1/(1-G) = %.4f -> 10 s: %.1f light-s ; 1yr+10s: %.2f ly' % (z, B + 1/(1 - Gb), 10*(B + 1/(1 - Gb)), (yr + 10)/yr*(B + 1/(1 - Gb))))
print(' 1.01^-3 =', 1.01**-3)
