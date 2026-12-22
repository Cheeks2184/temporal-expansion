"""Independent numerical sanity checks for the Comment's quantitative claims (referee script).
Uses mpmath-free float arithmetic; long sums use Kahan-free math.fsum on chunks."""
import math

def traj(a, q, z, F, D, c1, c2, c5, c4, n):
    """A NON-degenerate coupled orbit: x' = x - a x^3 + c1 x k + c2 k^2 + c5 x^5,
    k' = q k + c4 (x^2 + k) k, with bare entry x0 = z + F z^3, k0 = D z^2.
    Satisfies the paper's local system (mixed) with C = max(|c1|,|c2|,|c5|,c4)."""
    x = z + F * z**3; k = D * z * z
    xs = []
    for _ in range(n):
        xs.append(x)
        x, k = x - a*x**3 + c1*x*k + c2*k*k + c5*x**5, q*k + c4*(x*x + k)*k
    xs.append(x)
    return xs

print("== R5: |P_m + a*A_m - D_*| / (z+w) for non-degenerate, DIFFERENT maps ==")
a, q = 0.3, 0.5
for (z, w) in [(0.02, 0.025), (0.01, 0.0125), (0.005, 0.00625), (0.005, 0.005001), (0.0025, 0.003125)]:
    n = 400000
    X = traj(a, q, z,  2.0, 3.0,  1.5, -1.0,  2.0, 1.0, n)
    Y = traj(a, q, w, -1.0, 0.5, -2.0,  0.7, -1.0, 0.3, n)
    Dstar = abs(1/z - 1/w)
    A = math.fsum(abs(x - y) for x, y in zip(X[:n], Y[:n]))
    P = abs(1/X[n] - 1/Y[n])
    print(f"z={z:<8} w={w:<9} D*={Dstar:10.4f}  a*A_m={a*A:10.4f}  P_m={P:9.5f}  "
          f"defect/(z+w)={abs(P + a*A - Dstar)/(z+w):8.3f}")

print("\n== H3 / SGF Thm I.17: Euler x'=x-a x^3, (h(x_n)-2 a n)/log n -> 3a/2 ==")
a = 0.7; x = 0.3; x0 = x
for n in range(1, 10**6 + 1):
    x = x - a*x**3
    if n in (10**3, 10**4, 10**5, 10**6):
        print(n, (x**-2 - x0**-2 - 2*a*n)/math.log(n), "target", 1.5*a)

print("\n== H2 cost: m*P_m -> d/(1-q) ==")
a, lam, nu, C, q, k = 0.4, 0.4, 0.9, 1.3, 0.6, 7
d = C*(1/(2*lam) + 1/(2*nu)); P = 5.0; S = 0.0
for m in range(0, 10**6):
    n = m + k
    r = C*(1/(2*lam*n + 3) + 1/(2*nu*n + 11))   # x_n^2 + y_n^2 with leading laws
    S += P
    P = q*P + r
    if m + 1 in (10**4, 10**5, 10**6):
        print(m+1, "m*P_m=", (m+1)*P, " sum/log m=", S/math.log(m+1), " target", d/(1-q))

print("\n== S3 window family: max |x_j/f_B(t)-1| over cells vs 2/(m+1); offset 4 a j ==")
a = 0.37
for m in (1, 2, 5, 20, 100):
    p = m*(m+1); worst = 0.0
    for j in range(m):
        xj = (1 + 2*a*p + 2*a*j) ** -0.5
        for hf in (1 + 2*a*(p-j-1), 1 + 2*a*(p-j)):   # h(f_B) at the two cell ends
            worst = max(worst, abs(xj*math.sqrt(hf) - 1))
    print(m, worst, "<=", 2/(m+1), worst <= 2/(m+1) + 1e-15)

print("\n== T1: block sum >= 1/16 and D_* -> 1/2 ==")
for m in (2, 5, 20, 100, 400):
    s = math.fsum((m*m+n)**-0.5 - (m*m+m+n)**-0.5 for n in range(m, m+m*m))
    tot = math.fsum((m*m+n)**-0.5 - (m*m+m+n)**-0.5 for n in range(0, 4000000))
    print(m, "block", round(s, 5), ">=1/16", s >= 1/16, " a*A_(4e6)=", round(0.5*tot, 5),
          " D*=", round(abs(m - math.sqrt(m*m+m)), 5))

print("\n== S4 Hermite interpolant: sup |p'+a p^3| / p^5 on a late cell (Euler nodes, K=0) ==")
a = 0.5; x = 0.05
for _ in range(2000): x = x - a*x**3
y = x - a*x**3; r = y - x + a*x**3; worst = 0
for i in range(1001):
    s = i/1000
    p  = x - a*x**3*s + r*s*s*(3-2*s) + a*(x**3-y**3)*s*s*(s-1)
    dp = -a*x**3 + r*(6*s-6*s*s) + a*(x**3-y**3)*(3*s*s-2*s)
    worst = max(worst, abs(dp + a*p**3)/p**5)
print("sup ratio", worst, " paper's constant 32*(2K+33a^2) =", 32*33*a*a)

print("\n== alternating example: x_n sqrt(2 a n) -> 1 but h-increments alternate 3a, a ==")
a = 0.4; D = 1 + 2*a
h = lambda n: D + 2*a*n + a*(n % 2)
print([round(h(n+1)-h(n), 12) for n in range(1000, 1004)], (h(10**8)**-0.5)*math.sqrt(2*a*10**8))
