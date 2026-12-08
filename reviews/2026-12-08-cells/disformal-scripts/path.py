import math, random
random.seed(7)
def quad(f, x0, x1, n=2000):
    h = (x1-x0)/n; s = f(x0)+f(x1)
    for i in range(1, n): s += (4 if i%2 else 2)*f(x0+i*h)
    return s*h/3
# (A) scalar-only exact test, many Delta>=0 cases: H_E = a^-3 (H_o=1): dt = a^2 da, dtau = b a^2 da
worst = 0; n = 0
for trial in range(6000):
    c = 2 + 10**random.uniform(-3, 2)
    b = lambda a: math.sqrt(1 + c*a**-6)
    aeg = 1 - 10**random.uniform(-6, -0.3)
    chi_g = quad(lambda a: b(a)*a, aeg, 1.0, 600)
    # choose tensor emission so that it arrives within [0, 1.5] of the photon arrival margin
    aOT = 1 - random.uniform(0, 1)*(1-aeg)*random.choice([1e-3, 1e-1, 1])   # arrival of tensor (<= photon arrival a=1)
    aT2 = aOT*aOT - 2*chi_g
    if aT2 <= 0: continue
    aT = math.sqrt(aT2)
    if aT > aeg: continue
    lag = quad(lambda a: b(a)*a*a, aT, aeg, 600)
    n += 1
    worst = max(worst, (1-1/b(1.0))*aeg*chi_g/(lag/b(aeg)))
print('scalar-only exact: cases', n, 'max LHS/RHS =', worst)
# (B) D8 on the zero-charge dust branch: r = r_o a^3, H_m = sqrt(1+r^2) (units 6kM^2=1), q_m<0, q_E>=1/2
worst = 0; n = 0
for trial in range(6000):
    ro = random.uniform(0.01, 0.999)
    r = lambda a: ro*a**3
    Hm = lambda a: math.sqrt(1 + r(a)**2)
    ae = 1 - 10**random.uniform(-5, -0.2)
    chi_g = quad(lambda a: 1/(a*a*Hm(a)), ae, 1.0, 600)
    # tensor: chi_T(aT -> aOT) = int r/(a^2 Hm) da ; pick aOT<=1 then solve aT by bisection
    aOT = 1 - random.uniform(0, 1)*(1-ae)*random.choice([1e-3, 1e-1, 1])
    f = lambda aT: quad(lambda a: r(a)/(a*a*Hm(a)), aT, aOT, 600) - chi_g
    lo, hi = 1e-4, ae
    if f(lo) < 0 or f(hi) > 0: continue
    for _ in range(60):
        mid = 0.5*(lo+hi)
        if f(mid) > 0: lo = mid
        else: hi = mid
    aT = 0.5*(lo+hi)
    lag = quad(lambda a: 1/(a*Hm(a)), aT, ae, 600)      # dtau = da/(a Hm)
    B = math.log(1/ae); G = 2*(1-math.exp(-B/2))/B
    DA = ae*chi_g
    n += 1
    worst = max(worst, DA/(lag*(B + 1/(1-G))))
print('D8 on zero-charge branch: cases', n, 'max D_A / (lag*[B+1/(1-G)]) =', worst)
