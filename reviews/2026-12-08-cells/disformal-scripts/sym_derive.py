# Independent symbolic rederivation from the minisuperspace Lagrangian
#   L = -3 M^2 a adot^2 / N + a^3 N P(X) - a^3 e(n) sqrt(N^2 - D phidot^2),
#   X = phidot^2/(2N^2), n = J/a^3   (dust: e = m n ; canonical: P = X)
# No formula from the notes is used until the final comparisons.
import sympy as sp

a, ad, add, u, ud, N, M, D, Jn = sp.symbols('a adot addot u udot N M D J_n', real=True)
Pf = sp.Function('P'); ef = sp.Function('e')
X = u**2/(2*N**2)
n = Jn/a**3
L = -3*M**2*a*ad**2/N + a**3*N*Pf(X) - a**3*ef(n)*sp.sqrt(N**2 - D*u**2)

def at1(expr):
    return sp.simplify(expr.subs(N, 1).doit())

# lapse constraint  dL/dN = 0
C = at1(sp.diff(L, N))
# scalar momentum (conserved charge)
Pch = at1(sp.diff(L, u))
# a-equation: d/dt(dL/dadot) - dL/da = 0
dLdad = at1(sp.diff(L, ad))
ELa = (sp.diff(dLdad, a)*ad + sp.diff(dLdad, ad)*add) - at1(sp.diff(L, a))
add_sol = sp.solve(ELa, add)[0]
# phi-equation: dP/dt = 0
ud_sol = sp.solve(sp.diff(Pch, u)*ud + sp.diff(Pch, a)*ad, ud)[0]

b = sp.sqrt(1 - D*u**2)
# generic symbols for P, P_X, P_XX, e, p, with n e_n = e + p
Pv, r_, Pxx, e_, p_ = sp.symbols('Pv r Pxx e p', real=True)
Xs = sp.Symbol('X', positive=True)

def reduce(expr):
    expr = expr.doit()
    # replace derivatives of P and e
    xi = sp.Symbol('xi')
    rep = {}
    for d in expr.atoms(sp.Derivative, sp.Subs):
        pass
    expr = expr.replace(lambda z: isinstance(z, sp.Subs), lambda z: z)  # keep
    return expr

# do concrete substitution by choosing symbolic placeholders through explicit functions
# P(X) -> generic via Taylor-free trick: use undefined function and then substitute derivatives
Xv = u**2/2
def subsP(expr):
    expr = expr.doit()
    xi = sp.Dummy('xi')
    out = expr
    # Subs(Derivative(P(xi),xi), xi, X) patterns
    for s in list(out.atoms(sp.Subs)):
        fn = s.expr
        if fn.has(Pf):
            order = fn.derivative_count if hasattr(fn, 'derivative_count') else 1
            out = out.subs(s, r_ if order == 1 else Pxx)
        elif fn.has(ef):
            order = fn.derivative_count
            if order != 1:
                raise SystemExit('second derivative of e not expected')
            out = out.subs(s, (e_ + p_)/n)
    for d in list(out.atoms(sp.Derivative)):
        if d.has(Pf):
            out = out.subs(d, r_ if d.derivative_count == 1 else Pxx)
        if d.has(ef):
            out = out.subs(d, (e_ + p_)/n)   # n e_n = e + p
    out = out.subs(Pf(Xv), Pv).subs(ef(n), e_)
    return sp.simplify(out)

rho = sp.simplify(3*M**2*ad**2/a**2 - subsP(C)/a**3)          # constraint written as 3M^2H^2 - rho = 0
print('rho_total =', sp.simplify(sp.solve(subsP(C), ad**2)[0]*3*M**2/a**2))
rho_tot = sp.simplify(sp.solve(subsP(C), ad**2)[0]*3*M**2/a**2)
add_s = subsP(add_sol)
# pressure from 2 addot/a + H^2 = -p/M^2
ptot = sp.simplify(-M**2*(2*add_s/a + ad**2/a**2))
print('p_total  =', ptot)
print('charge   =', subsP(Pch))
K = sp.simplify(subsP(sp.diff(Pch, u))/a**3)
print('K        =', K)
dudlna = sp.simplify(subsP(ud_sol)*a/ad)
print('K du/dlna / (-3u) =', sp.simplify(K*dudlna/(-3*u)))

# deceleration parameters
H2 = rho_tot/(3*M**2)
qE = sp.simplify((rho_tot + 3*ptot)/(2*rho_tot))
dlnb_dlna = sp.simplify(sp.diff(sp.log(b), u)*dudlna)
qm = sp.simplify(qE + dlnb_dlna)

# ---- note 48 formula: q_m = q_E + 3(b^-2 - 1) G/K, K = F + D e/b^3, G = r - D p/b
F = r_ + u**2*Pxx
Kn = F + D*e_/b**3
Gn = r_ - D*p_/b
print('note-48 K matches :', sp.simplify(K - Kn) == 0)
print('note-48 q_m diff  :', sp.simplify(qm - (qE + 3*(1/b**2 - 1)*Gn/Kn)))
print('note-48 rho diff  :', sp.simplify(rho_tot - (u**2*r_ - Pv + e_/b)))
print('note-48 p   diff  :', sp.simplify(ptot - (Pv + b*p_)))

# ---- canonical scalar + fluid (note 21): P = X, r=1, Pxx=0
can = {Pv: u**2/2, r_: 1, Pxx: 0}
qm21 = sp.simplify(qm.subs(can))
qE21 = sp.simplify(qE.subs(can))
print('note-21 q_E diff  :', sp.simplify(qE21 - (2*u**2 + e_/b + 3*b*p_)/(u**2 + 2*e_/b)))
s21 = 1/b**2
print('note-21 q_m diff  :', sp.simplify(qm21 - (qE21 + 3*(s21 - 1)*(1 - D*p_/b)/(1 + D*e_/b**3))))

# ---- dust (note 12): p=0, e = mu/a^3 (sigma)
qm12 = sp.simplify(qm21.subs(p_, 0)); qE12 = sp.simplify(qE21.subs(p_, 0))
K12 = sp.simplify(K.subs(can).subs(p_, 0))
rr = 1/b
print('note-12 q_m diff  :', sp.simplify(qm12 - (qE12 + 3*(rr**2 - 1)/K12)))

# ---- scalar only (note 11): e = 0
qm11 = sp.simplify(qm12.subs(e_, 0))
s = D*u**2
print('note-11 q_m       :', sp.factor(qm11), '  diff vs (2+s)/(1-s):', sp.simplify(qm11 - (2 + s)/(1 - s)),
      '  diff vs 3r^2-1:', sp.simplify(qm11 - (3/(1 - s) - 1)))

# ---- note 15: q_m(s,K) with D=-k, k u^2=(1-s)/s, k rho_d=(1-K)/s, rho_d=e/b
ss, KK, k = sp.symbols('s K k', positive=True)
uu = sp.sqrt((1 - ss)/(ss*k))
bb = 1/sp.sqrt(ss)
rho_d = (1 - KK)/(ss*k)
expr = qm12.subs({D: -k}).subs(e_, rho_d*sp.sqrt(1 + k*u**2)).subs(u, uu)
expr = sp.simplify(expr)
target = (3 - KK - 2*ss)/(3 - 2*KK - ss) - 3*(1 - ss)/KK
print('note-15 q_m diff  :', sp.simplify(expr - target))
A_, B_ = sp.symbols('A B')
Q = KK*(3 - KK - 2*ss) - 3*(1 - ss)*(3 - 2*KK - ss)
ident = 16*Q.subs({KK: 1 - A_/4, ss: 1 - B_/4}) - (3*A_*(1 - B_) + 5*B_*(1 - A_) + A_*(1 - A_) + 3*B_*(1 - B_))
print('note-15 16Q identity residual:', sp.expand(ident))

# ---- note 12 zero-charge branch: r = a^3/(k mu), dust e = mu/a^3
mu, rsy = sp.symbols('mu r', positive=True)
a3 = rsy*k*mu
uz = sp.sqrt((1/rsy**2 - 1)/k)
chg = subsP(Pch).subs(can).subs({p_: 0, D: -k, e_: mu/a**3})
print('zero-charge: charge =', sp.simplify(chg.subs(u, uz).subs(a, a3**sp.Rational(1, 3))))
qmz = sp.simplify(qm12.subs({D: -k, e_: mu/a**3}).subs(u, uz).subs(a, a3**sp.Rational(1, 3)))
print('zero-charge q_m diff:', sp.simplify(qmz - (-1 - 3*rsy**2/(1 + rsy**2))))
Kz = sp.simplify(K12.subs({D: -k, e_: mu/a**3}).subs(u, uz).subs(a, a3**sp.Rational(1, 3)))
print('zero-charge K =', Kz, ' rho_d*k =', sp.simplify((k*mu/a**3/sp.sqrt(1 + k*u**2)).subs(u, uz).subs(a, a3**sp.Rational(1, 3))))
Hm2 = sp.simplify((rho_tot.subs(can).subs({p_: 0, D: -k, e_: mu/a**3}).subs(u, uz).subs(a, a3**sp.Rational(1, 3)))/(3*M**2)*rsy**2)
print('zero-charge H_m^2 diff:', sp.simplify(Hm2 - (1 + rsy**2)/(6*k*M**2)))

# ---- note 12 (x,p) chart and polynomial N
x, p = sp.symbols('x p', real=True)
Kxp = (p + x**3)/(p + x); S = 3*x**2*(p + x)/(p + x**3); qExp = (1 + x**2 + 2*p*x)/(2 - x**2 + p*x)
# check chart against (s,K) formula: s = 1-x^2, K=Kxp
print('chart q_m diff:', sp.simplify((qExp - S) - target.subs({ss: 1 - x**2, KK: Kxp})))
Npoly = sp.expand(sp.simplify((S - qExp)*(p + x**3)*(2 - x**2 + p*x)))
print('N(x) diff:', sp.expand(Npoly - (x**3*(5 - 4*x**2) + p*(-1 + 5*x**2 - 2*x**4) + p**2*x*(3*x**2 - 2))))
tt = sp.Symbol('t')
co = sp.Poly(sp.expand(sp.simplify((1 + tt)**5*Npoly.subs(x, tt/(1 + tt)))), tt).all_coeffs()[::-1]
print('ascending t coefficients:', [sp.factor(c) for c in co])

# ---- note 48 DBI vacuum
bsym = sp.Symbol('b', positive=True)
Dn = sp.Symbol('D', real=True)
Xb = (1 - bsym**2)/(2*Dn)
dbi = {Pv: (1 - bsym)/Dn, r_: 1/bsym, Pxx: Dn/bsym**3, e_: 0, p_: 0}
qdbi = sp.simplify(qm.subs(dbi).subs(u, sp.sqrt(2*Xb)).subs(D, Dn))
print('DBI vacuum q_m diff:', sp.simplify(qdbi - (7 + 3*bsym - 6*bsym**2)/2))
bc = (3 + sp.sqrt(177))/12
print('b_c =', sp.N(bc, 10), ' e-folds <', sp.N(-sp.log(1 - bc**-2)/6, 8))
